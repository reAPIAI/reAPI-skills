---
name: reapi-mcp-setup
description: "Configure Claude Code, Cursor, Codex CLI, or VS Code to connect to the hosted Streamable HTTP MCP server at https://api.reapi.ai/api/mcp with Bearer auth."
env:
  - name: REAPI_API_KEY
    description: "reAPI API key from https://reapi.ai/settings/apikeys"
    required: true
    secret: true
---

# reAPI Remote MCP Client Setup

Configure Claude Code, Cursor, Codex CLI, or VS Code to connect to the hosted Streamable HTTP MCP server at https://api.reapi.ai/api/mcp with Bearer auth.

- **Category**: `core`
- **Primary Models / Stack**: `134+ live models`, `MCP /api/mcp`
- **Interface**: `POST /api/mcp`

Live model schema & pricing: `https://reapi.ai/models/claude-opus-5-6/llms.txt` · Full price comparison: `https://reapi.ai/model-prices.md`

## When to Use

The user wants an AI coding client to call reAPI tools (`list_models`, `get_model_schema`, `estimate_cost`, `submit_task`, `get_task`, `get_balance`) over MCP without writing HTTP glue.

## Execution Workflow

1. Confirm which client the user runs (`claude-code`, `cursor`, `codex`, `vscode`, or another Streamable HTTP MCP host).
2. Verify `REAPI_API_KEY` exists in the shell or guide the user to create one at `https://reapi.ai/settings/apikeys`. Never print or commit the key.
3. Write the minimal client-native config pointing to `https://api.reapi.ai/api/mcp` with `Authorization: Bearer <key>`.
4. Restart the client session and verify with a free read-only `list_models` or `get_balance` call before submitting any paid generation.

## Reference Pattern

```bash
# Claude Code
claude mcp add --transport http reapi https://api.reapi.ai/api/mcp \
  --header "Authorization: Bearer $REAPI_API_KEY"

# Codex CLI
export REAPI_API_KEY="rk_live_xxx"
codex mcp add reapi --url https://api.reapi.ai/api/mcp \
  --bearer-token-env-var REAPI_API_KEY
```

## Verification Checklist

- Transport is Streamable HTTP (`https://api.reapi.ai/api/mcp`), stateless, one JSON-RPC message per request.
- Do not use OAuth-only MCP connectors without custom `Authorization` header support.
- Confirm paid spend with `estimate_cost` before invoking `submit_task`.
