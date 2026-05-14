#!/usr/bin/env python3
"""Run the NASA RAG system end-to-end on evaluation_dataset.txt.

For each question:
  1. retrieve top-k chunks from the chosen Chroma collection,
  2. format the retrieved context,
  3. call the LLM,
  4. score with RAGAS.

Writes per-question rows and an aggregate summary to eval_results.json.

Designed to run with a single execution (no retries) to stay friendly with the
limited Vocareum / OpenAI budget.
"""

from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

import llm_client
import rag_client
import ragas_evaluator


def parse_eval_file(path: Path) -> List[Tuple[str, str, str]]:
    rows: List[Tuple[str, str, str]] = []
    for line in path.read_text().splitlines():
        line = line.rstrip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 3:
            print(f"WARN: skipping malformed line: {line}", file=sys.stderr)
            continue
        rows.append((parts[0].strip(), parts[1].strip(), parts[2].strip()))
    return rows


def aggregate(scores: List[Dict[str, Any]]) -> Dict[str, Dict[str, float]]:
    """Compute mean/min/max per RAGAS metric across all questions."""
    by_metric: Dict[str, List[float]] = {}
    for s in scores:
        if not s or "error" in s:
            continue
        for k, v in s.items():
            if isinstance(v, (int, float)):
                by_metric.setdefault(k, []).append(float(v))
    summary: Dict[str, Dict[str, float]] = {}
    for k, vs in by_metric.items():
        summary[k] = {
            "mean": statistics.fmean(vs) if vs else float("nan"),
            "min": min(vs) if vs else float("nan"),
            "max": max(vs) if vs else float("nan"),
            "n": len(vs),
        }
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="NASA RAG batch evaluation")
    parser.add_argument("--chroma-dir", default="./chroma_db_openai")
    parser.add_argument("--collection-name", default="nasa_space_missions_text")
    parser.add_argument("--n-results", type=int, default=4,
                        help="top-k chunks to retrieve per question")
    parser.add_argument("--model", default="gpt-3.5-turbo")
    parser.add_argument("--eval-file", default="evaluation_dataset.txt")
    parser.add_argument("--output", default="eval_results.json")
    parser.add_argument("--openai-key", default=os.environ.get("OPENAI_API_KEY", ""))
    args = parser.parse_args()

    if not args.openai_key:
        print("ERROR: OPENAI_API_KEY missing. Set env or pass --openai-key.",
              file=sys.stderr)
        return 2
    os.environ["OPENAI_API_KEY"] = args.openai_key

    eval_path = Path(args.eval_file)
    if not eval_path.exists():
        print(f"ERROR: {eval_path} does not exist", file=sys.stderr)
        return 2
    rows = parse_eval_file(eval_path)
    if not rows:
        print("ERROR: evaluation file produced 0 questions", file=sys.stderr)
        return 2

    collection, ok, err = rag_client.initialize_rag_system(
        args.chroma_dir, args.collection_name,
    )
    if not ok:
        print(f"ERROR initializing RAG system: {err}", file=sys.stderr)
        return 2

    out: Dict[str, Any] = {
        "config": {
            "chroma_dir": args.chroma_dir,
            "collection_name": args.collection_name,
            "n_results": args.n_results,
            "model": args.model,
            "eval_file": str(eval_path),
            "openai_base_url": os.environ.get("OPENAI_BASE_URL"),
        },
        "results": [],
    }

    raw_scores: List[Dict[str, Any]] = []
    started = time.time()

    for category, mission_filter, question in rows:
        print(f"\n=== [{category}] {question}")
        retrieval = rag_client.retrieve_documents(
            collection, question, args.n_results, mission_filter or None,
        )
        if retrieval and retrieval.get("documents"):
            docs = retrieval["documents"][0]
            metas = retrieval["metadatas"][0]
        else:
            docs, metas = [], []
        context = rag_client.format_context(docs, metas)

        answer = llm_client.generate_response(
            args.openai_key, question, context, [], args.model,
        )

        scores = ragas_evaluator.evaluate_response_quality(question, answer, docs)
        raw_scores.append(scores)

        out["results"].append({
            "category": category,
            "mission_filter": mission_filter,
            "question": question,
            "context_chunks": [
                {"source": m.get("source"), "mission": m.get("mission")} for m in metas
            ],
            "answer": answer,
            "ragas_scores": scores,
        })

    elapsed = time.time() - started
    out["aggregate"] = aggregate(raw_scores)
    out["wallclock_seconds"] = round(elapsed, 2)

    Path(args.output).write_text(json.dumps(out, indent=2))
    print(f"\nDone. Wrote {args.output} in {elapsed:.1f}s")
    print("Aggregate:")
    print(json.dumps(out["aggregate"], indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
