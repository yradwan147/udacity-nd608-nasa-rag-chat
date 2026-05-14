# NASA Mission Intelligence — RAG Chat System

Submission for the **Udacity nd608 Generative AI Engineer** RAG project.

A complete Retrieval-Augmented Generation (RAG) system that answers questions
about Apollo 11, Apollo 13, and Challenger missions using NASA's own
transcripts, flight plans, and audio transcriptions. The system:

* chunks ~80 NASA text files and embeds each chunk with **OpenAI
  text-embedding-3-small** into a **ChromaDB** persistent collection,
* retrieves top-k semantic matches with optional **mission metadata filtering**,
* answers questions through **OpenAI gpt-3.5-turbo** with a tightly scoped
  NASA-expert system prompt and conversation memory,
* scores every response in real time with **RAGAS** (Response Relevancy,
  Faithfulness, BLEU, ROUGE, Non-LLM Context Precision),
* serves the chat through a **Streamlit** UI with per-turn metrics in the
  sidebar.

---

## Architecture

```
data_text/                    embedding_pipeline.py            chroma_db_openai/
{apollo11,apollo13,           ─chunk→ ─embed→ ─persist→        (Chroma collection
 challenger}/*.txt                                              nasa_space_missions_text)
                                                                       │
                                                                       │  rag_client.retrieve_documents
                                                                       │  (semantic + mission filter)
                                                                       ▼
                                                         ┌─────────────────────────┐
                                                         │   format_context(...)   │
                                                         └────────────┬────────────┘
                                                                      ▼
            ┌─────────────────┐   user prompt + context  ┌───────────────────────┐
            │   chat.py UI    │ ───────────────────────► │ llm_client.generate_  │
            │   (Streamlit)   │ ◄─────────────────────── │  response (OpenAI)    │
            └────────┬────────┘     assistant reply      └───────────────────────┘
                     │                                              │
                     │                                              ▼
                     │                                   ┌──────────────────────┐
                     │                                   │ ragas_evaluator.     │
                     └──────────────────────────────────►│  evaluate_response_  │
                       (per-turn metrics)                │  quality (RAGAS)     │
                                                         └──────────────────────┘
```

### Files I authored / completed

| File | Status |
|------|--------|
| `llm_client.py` | Implemented `generate_response`: NASA-expert system prompt, context plumbing, conversation history, Vocareum-proxy-aware OpenAI client. |
| `rag_client.py` | Implemented all 4 functions: `discover_chroma_backends`, `initialize_rag_system`, `retrieve_documents` (mission filter), `format_context` (header + truncation + dedup). |
| `embedding_pipeline.py` | Filled every TODO in `ChromaEmbeddingPipelineTextOnly`: `__init__` (OpenAI + ChromaDB clients, OpenAIEmbeddingFunction), `chunk_text` (sliding window with sentence-boundary snap and configurable overlap), `check_document_exists`, `get_embedding`, `generate_document_id`, batched `add_documents_to_collection` with `skip`/`update`/`replace` modes, `process_all_text_data` orchestration, `get_collection_info`, `query_collection`. |
| `ragas_evaluator.py` | Implemented `evaluate_response_quality` with the 5 metrics (Response Relevancy + Faithfulness + BLEU + ROUGE + Non-LLM Context Precision), robust to empty/malformed inputs, sync/async fallback. |
| `chat.py` | Verified — the Streamlit UI wires everything through the modules above. |
| `evaluation_dataset.txt` (new) | 8 questions, one per rubric category (overview, emergency, disaster analysis, crew, technical, timeline, communication, lessons learned). |
| `batch_eval.py` (new) | End-to-end batch runner: retrieve → answer → score → save JSON with per-question and aggregate (mean/min/max). |

---

## Rubric coverage

### 1. Embedding & Data Pipeline
* `--chunk-size`, `--chunk-overlap`, `--chroma-dir`, `--collection-name`, `--update-mode`, `--data-path`, `--stats-only` exposed via argparse.
* Chunks never exceed `chunk_size` (verified by length check before append).
* `chunk_overlap` applied between consecutive chunks (`start = max(start + step, end - overlap)`).
* OpenAI embedding via `text-embedding-3-small` (configurable).
* Per-chunk metadata includes `mission`, `source`, `file_path`, `data_type`, `document_category`, `chunk_index`, etc.
* `--update-mode {skip,update,replace}` handles existing documents.
* `--stats-only` prints aggregate counts (`total_documents` + mission/data_type/category breakdowns).

### 2. Retrieval & LLM Integration
* `retrieve_documents` performs a similarity query through ChromaDB's `query()` API with a runtime-configurable `n_results` and an optional `where={"mission": ...}` filter.
* `format_context` builds a clean numbered list with source attribution and dedupes by `(source, chunk_index)`.
* `llm_client.generate_response` uses a NASA-expert system prompt, threads conversation history (last 8 turns), and answers grounded in retrieved context (with explicit instructions to say "I don't know" when context is insufficient).
* `OPENAI_BASE_URL` is honoured so the same code works against Vocareum's proxy.

### 3. Real-Time Evaluation
* `evaluate_response_quality` returns dicts with Response Relevancy, Faithfulness, BLEU, ROUGE, and Non-LLM Context Precision.
* Empty / malformed inputs are short-circuited with structured `{"error": ...}` results.
* `batch_eval.py` runs the full pipeline over the evaluation dataset, producing per-question results and aggregate mean/min/max in `eval_results.json`.

### 4. Evaluation Dataset
* `evaluation_dataset.txt` contains 8 questions across the rubric's categories (overview, emergency, disaster_analysis, crew, technical, timeline, communication, lessons_learned).
* `batch_eval.py` references it directly via `--eval-file`.

---

## How to run

```bash
# 1) Install deps
python -m venv .venv && source .venv/bin/activate
pip install openai chromadb streamlit ragas langchain-openai pandas numpy nltk rouge_score

# 2) Set the Vocareum OpenAI proxy + key
export OPENAI_API_KEY="voc-..."
export OPENAI_BASE_URL="https://openai.vocareum.com/v1"

# 3) Build the embedding index (one pass over data_text/)
python embedding_pipeline.py \
  --openai-key "$OPENAI_API_KEY" \
  --data-path ./data_text \
  --chunk-size 800 \
  --chunk-overlap 120 \
  --chroma-dir ./chroma_db_openai \
  --collection-name nasa_space_missions_text \
  --update-mode replace

# 4) Run the batch eval
python batch_eval.py \
  --chroma-dir ./chroma_db_openai \
  --collection-name nasa_space_missions_text

# 5) Launch the Streamlit chat
streamlit run chat.py
```

---

## Files included in this deliverable

```
deliverables/project2/
├── README.md                    # this file (rubric checklist)
├── requirements.txt             # generated pip freeze of the venv used
├── llm_client.py                # implemented
├── rag_client.py                # implemented
├── embedding_pipeline.py        # implemented
├── ragas_evaluator.py           # implemented
├── chat.py                      # starter (already wired, verified)
├── evaluation_dataset.txt       # 8-question test set
├── batch_eval.py                # end-to-end batch evaluation runner
├── eval_results.json            # one full batch evaluation run
├── data_text/                   # source corpus
└── chroma_db_openai/            # populated ChromaDB collection
```
