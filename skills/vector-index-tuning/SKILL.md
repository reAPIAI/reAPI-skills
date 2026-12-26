---
name: vector-index-tuning
description: "Tune HNSW (`m`, `ef_construction`, `ef_search`), IVFFlat lists, quantization, and pre-filtering for low-latency high-recall vector search."
---

# Vector Index Tuning (pgvector / HNSW / IVF)

Tune HNSW (`m`, `ef_construction`, `ef_search`), IVFFlat lists, quantization, and pre-filtering for low-latency high-recall vector search.

- **Category**: `llm`
- **Primary Models / Stack**: `pgvector`, `HNSW`, `IVFFlat`
- **Interface**: `Local / SQL`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Vector queries are slow, recall drops under metadata filters, or index builds exhaust RAM.

## Execution Workflow

1. Measure baseline recall@10 against an exact sequential scan on 100 real queries before tweaking index parameters.
2. For `pgvector` HNSW, start with `m = 16`, `ef_construction = 64` (raise to `128` for higher recall), and tune `SET LOCAL hnsw.ef_search = 100` per query.
3. Fix filtered-search starvation: enable `hnsw.iterative_scan = relaxed_order` (pgvector 0.8+) or partition by high-selectivity tenant keys instead of post-filtering tiny subsets.
4. Verify with `EXPLAIN (ANALYZE, BUFFERS)` that the index is actually used and fits in `shared_buffers` / OS page cache.

## Reference Pattern

```sql
CREATE INDEX CONCURRENTLY docs_emb_hnsw_idx
  ON docs USING hnsw (embedding halfvec_cosine_ops)
  WITH (m = 16, ef_construction = 128);
```

## Verification Checklist

- Recall@10 measured before and after tuning.
- Memory footprint checked (`halfvec` / binary quantization considered for >1M rows).
- Filtered queries verified under realistic tenant selectivity.
