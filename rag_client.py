"""RAG retrieval client for the NASA Mission Intelligence project.

Discovers ChromaDB persistent backends on disk, opens a chosen collection,
runs similarity queries with optional metadata filtering, and formats the
retrieved documents into a clean context string for the LLM.
"""

import os
from pathlib import Path
from typing import Dict, List, Optional

import chromadb


_CHROMA_DIR_GLOBS = ("chroma_db*", ".chroma_db*")


def _candidate_chroma_dirs(search_root: Path) -> List[Path]:
    """All on-disk directories that look like Chroma persistent stores."""
    dirs: List[Path] = []
    for pattern in _CHROMA_DIR_GLOBS:
        dirs.extend(search_root.glob(pattern))
    # Keep only directories that actually contain a chroma DB (sqlite or parquet).
    return sorted({d for d in dirs if d.is_dir()})


def discover_chroma_backends(search_root: Optional[str] = None) -> Dict[str, Dict[str, str]]:
    """Discover available ChromaDB backends in the project directory.

    Returns a dict keyed by ``"<dir>::<collection>"`` mapping to per-collection
    metadata (directory, collection_name, display_name, document_count).
    """
    backends: Dict[str, Dict[str, str]] = {}
    root = Path(search_root) if search_root else Path(".")

    chroma_dirs = _candidate_chroma_dirs(root)

    for directory in chroma_dirs:
        try:
            client = chromadb.PersistentClient(path=str(directory))
            collections = client.list_collections()

            for collection in collections:
                # `list_collections()` returns either Collection objects or
                # CollectionModel objects depending on chromadb version; both
                # have a `.name` attribute.
                name = getattr(collection, "name", str(collection))
                try:
                    coll = client.get_collection(name=name)
                    doc_count = coll.count()
                except Exception:
                    doc_count = 0

                key = f"{directory}::{name}"
                pretty_name = name.replace("_", " ").title()
                display_name = (
                    f"{pretty_name} ({doc_count} docs) — {directory.name}"
                )
                backends[key] = {
                    "directory": str(directory),
                    "collection_name": name,
                    "display_name": display_name,
                    "document_count": doc_count,
                }
        except Exception as e:  # noqa: BLE001 - we want to keep going
            # Surface inaccessible dirs in the dict so the UI can show them
            # rather than silently hiding them.
            err_msg = str(e)
            if len(err_msg) > 120:
                err_msg = err_msg[:117] + "..."
            backends[f"{directory}::__error__"] = {
                "directory": str(directory),
                "collection_name": "",
                "display_name": f"{directory.name} (unavailable: {err_msg})",
                "document_count": 0,
            }

    return backends


def initialize_rag_system(chroma_dir: str, collection_name: str):
    """Initialize the RAG system with the specified backend.

    Returns ``(collection, success_bool, error_msg)``. ``chat.py`` expects this
    tuple shape because it unpacks the result.
    """
    try:
        client = chromadb.PersistentClient(path=chroma_dir)
        collection = client.get_collection(name=collection_name)
        return collection, True, ""
    except Exception as e:  # noqa: BLE001
        return None, False, str(e)


def retrieve_documents(
    collection,
    query: str,
    n_results: int = 3,
    mission_filter: Optional[str] = None,
) -> Optional[Dict]:
    """Retrieve relevant documents from ChromaDB with optional mission filter."""
    if collection is None:
        return None

    where_filter = None
    if mission_filter and mission_filter.strip().lower() not in {"all", "any", ""}:
        # Normalise common variants to the form stored by the embedding
        # pipeline ("apollo_11", "apollo_13", "challenger").
        normalised = mission_filter.strip().lower().replace(" ", "_")
        alias = {"apollo11": "apollo_11", "apollo13": "apollo_13"}.get(
            normalised, normalised
        )
        where_filter = {"mission": alias}

    try:
        results = collection.query(
            query_texts=[query],
            n_results=n_results,
            where=where_filter,
        )
    except Exception:
        # Fall back to an unfiltered query if the filter blew up (e.g. unknown
        # metadata key in an older collection).
        results = collection.query(query_texts=[query], n_results=n_results)

    return results


def format_context(documents: List[str], metadatas: List[Dict]) -> str:
    """Format retrieved documents into a clean context string for the LLM."""
    if not documents:
        return ""

    parts: List[str] = ["Context (retrieved NASA mission documents):"]

    # Documents and metadatas come as parallel lists from collection.query.
    paired = list(zip(documents, metadatas or [{}] * len(documents)))

    # Deduplicate by source+chunk to avoid burning context tokens on copies.
    seen = set()
    for idx, (doc, meta) in enumerate(paired, start=1):
        meta = meta or {}
        source = str(meta.get("source", "unknown_source"))
        chunk_index = meta.get("chunk_index", idx)
        dedup_key = (source, chunk_index)
        if dedup_key in seen:
            continue
        seen.add(dedup_key)

        mission_raw = str(meta.get("mission", "unknown"))
        mission = mission_raw.replace("_", " ").title()

        category_raw = str(meta.get("document_category", "general_document"))
        category = category_raw.replace("_", " ").title()

        header = f"\n[{idx}] {mission} | Source: {source} | Category: {category}"
        parts.append(header)

        # Cap each chunk so a runaway document doesn't blow the LLM context.
        max_chars = 1500
        body = doc if len(doc) <= max_chars else doc[:max_chars] + "..."
        parts.append(body)

    return "\n".join(parts)
