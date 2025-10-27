# Retail Q&A Tool

A small Q&A application for retail product data and FAQs that uses few-shot prompts and an LLM-backed retriever.

## What it is
- App entrypoint: `app.py` (serves the Q&A interface or CLI).
- Few-shot examples live in `few_shots.py`.
- LangChain / LLM helper utilities in `langchain_helper.py`.
- Contains a SQL script `database/db_creation_atliq_t_shirts.sql` for sample DB/schema.

## Quickstart (Windows)
1. Create and activate a virtualenv:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies (install from a top-level requirements file or add packages used by this project):
   ```
   pip install -r requirements.txt
   ```
   If no requirements file is present, install at least your LLM client and LangChain:
   ```
   pip install openai langchain faiss-cpu
   ```
3. Populate `.env` with API keys (e.g., OPENAI_API_KEY).
4. Run the app:
   ```
   python app.py
   ```

## Files of interest
- `app.py` — runs the Q&A app.
- `few_shots.py` — contains prompt examples used to shape responses.
- `langchain_helper.py` — wrapper for embedding/retrieval/LLM calls.
- `database/db_creation_atliq_t_shirts.sql` — sample schema/data to seed a local DB.

## Notes
- Confirm which web framework `app.py` expects (Flask, FastAPI, or simple CLI) and install its dependency.
- Keep `.env` private and do not commit API keys.