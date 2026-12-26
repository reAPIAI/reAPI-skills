---
name: graphql-schema-architect
description: "Design clean GraphQL schemas with Relay connections, typed union error payloads, DataLoader N+1 prevention, and query depth/cost limits."
---

# GraphQL Schema & DataLoader Architect

Design clean GraphQL schemas with Relay connections, typed union error payloads, DataLoader N+1 prevention, and query depth/cost limits.

- **Category**: `engineering`
- **Primary Models / Stack**: `GraphQL`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Designing or hardening a GraphQL API for production traffic.

## Execution Workflow

1. Model mutations with dedicated `*Input` types and structured payload unions rather than raw strings or untyped exceptions.
2. Eliminate N+1 database queries by batching child resolvers through request-scoped DataLoaders.
3. Enforce query depth limits, complexity caps, and persisted/allowlisted queries on public endpoints.
4. Audit authorization per object/field rather than assuming top-level query auth covers nested relations.

## Reference Pattern

```graphql
type CreateKeyPayload {
  apiKey: ApiKey
  userErrors: [UserError!]!
}
```

## Verification Checklist

- Zero N+1 query loops under list queries.
- Depth and complexity limits active on public GraphQL endpoint.
