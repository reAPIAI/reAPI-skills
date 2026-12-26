---
name: rag-hybrid-search
description: "Design BM25 + dense vector hybrid retrieval with Reciprocal Rank Fusion (RRF), chunking hygiene, and citation-grounded generation on api.reapi.ai."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# Hybrid Search & RAG Pipeline Architect

Design BM25 + dense vector hybrid retrieval with Reciprocal Rank Fusion (RRF), chunking hygiene, and citation-grounded generation on api.reapi.ai.

- **Category**: `llm`
- **Primary Models / Stack**: `claude-sonnet-5-6`, `gemini-helium`, `deepseek-v4.1-flash-1214`
- **Interface**: `POST /v1/chat/completions`

Live model schema & pricing: `https://reapi.ai/models/gemini-helium/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

Building search or Q&A over docs, codebases, or support tickets where pure vector search misses exact IDs, SKUs, or error codes.

## Execution Workflow

1. Pair lexical search (BM25 / Postgres `tsvector` + GIN) with dense vector search (`pgvector` HNSW) so exact identifiers and semantic queries both recall cleanly.
2. Chunk along structural boundaries (headings, functions, paragraphs) at 300–600 tokens with source URL, title, and updated date attached to every chunk.
3. Fuse ranked candidate lists with Reciprocal Rank Fusion (`1 / (60 + rank_bm25) + 1 / (60 + rank_vec)`) before passing top-K chunks to generation.
4. Require the generator (`https://api.reapi.ai/v1/chat/completions`) to cite chunk IDs verbatim and return 'insufficient evidence' when retrieved chunks do not contain the answer.

## Reference Pattern

```sql
-- Reciprocal Rank Fusion (k = 60)
SELECT id,
  COALESCE(1.0 / (60 + bm25_rank), 0) + COALESCE(1.0 / (60 + vec_rank), 0) AS rrf_score
FROM candidates ORDER BY rrf_score DESC LIMIT 10;
```

## Verification Checklist

- Exact SKU, error code, and flag-name queries rank in top 3.
- Stale documents are filtered or re-indexed on update.
- Citation links resolve to real source URLs.
