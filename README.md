# fieldserve-ingestion

Batch Python tool (Python 3.12) that loads field-service documents, chunks and tags them, embeds them, and indexes them for retrieval.

Owner: M1

## Pipeline

load > parse > chunk > tag > embed > upsert > register > report

## Commands

```bash
python -m ingest.cli run               # full run
python -m ingest.cli run --doc <id>    # single document
python -m ingest.cli run --dry-run     # no writes
python -m ingest.cli validate          # validate against contracts/
```

## Rules

- Postgres gets rows only (`kb.documents`, chunk metadata).
- Vectors go to Azure AI Search. No pgvector.
- Runs are idempotent: a re-run changes nothing.
