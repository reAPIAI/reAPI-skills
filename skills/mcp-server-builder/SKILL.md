---
name: mcp-server-builder
description: "Design, build, validate, and publish production Streamable HTTP or stdio MCP servers with clean JSON Schemas, auth headers, and Official MCP Registry server.json."
---

# Model Context Protocol (MCP) Server Builder

Design, build, validate, and publish production Streamable HTTP or stdio MCP servers with clean JSON Schemas, auth headers, and Official MCP Registry server.json.

- **Category**: `llm`
- **Primary Models / Stack**: `MCP 2025-12-11`, `Streamable HTTP`
- **Interface**: `Streamable HTTP / stdio`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Creating a new MCP server for internal tools or a public SaaS API.

## Execution Workflow

1. Design 4–8 coarse-grained, intent-driven tools rather than wrapping 100 raw REST endpoints; separate read-only discovery tools from state-changing/billed tools.
2. Define strict JSON Schema inputs with helpful descriptions, explicit defaults, and clear error envelopes.
3. Implement Streamable HTTP transport (prefer over deprecated SSE), validate Bearer/API-key auth on every call, and return concise tool results so context windows stay clean.
4. Add `server.json` conforming to `https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json` (keep `description <= 100` chars) and wire GitHub Actions OIDC publishing.

## Reference Pattern

```json
{
  "$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
  "name": "io.github.your-org/your-mcp",
  "version": "1.0.0",
  "remotes": [{ "type": "streamable-http", "url": "https://api.example.com/mcp" }]
}
```

## Verification Checklist

- Tools distinguish free read-only calls from mutating/paid calls.
- End-to-end JSON-RPC `initialize` → `tools/list` → `tools/call` verified.
- Auth failure returns clean HTTP 401/403 without leaking stack traces.
