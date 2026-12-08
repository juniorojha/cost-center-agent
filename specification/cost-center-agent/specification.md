# Specification: cost-center-agent

> **Guidelines**: Read all applicable guidelines before executing ANY tasks below:
> - [guidelines.md](../guidelines.md) — Universal execution rules
> - [guidelines-agent.md](../guidelines-agent.md) — Universal agent patterns
> - [guidelines-agent-python.md](../guidelines-agent-python.md) — Python implementation details
> - [guidelines-agent-skills.md](../guidelines-agent-skills.md) — Runtime skills patterns
> - [guidelines-agent-mcp.md](../guidelines-agent-mcp.md) — MCP integration patterns

---

## Basic Setup

- [x] Read the project input (`product-requirements-document.md`, `intent.md`)
- [x] Bootstrap agent code in `assets/cost-center-agent/` using the `sap-agent-bootstrap` skill instructions (invoke from inside `assets/cost-center-agent/`, use copy commands — do NOT create files manually)
- [x] Install dependencies, validate the agent starts and responds at `/.well-known/agent.json`

---

## Runtime Skills

No runtime skills needed — cost center queries are single-step MCP tool calls without multi-step workflow logic or conditional escalation paths.

---

## Project-Specific Tasks

### System Prompt

- [ ] Open `assets/cost-center-agent/app/agent.py` and update the system prompt (`get_system_prompt`) to include:
  - Agent purpose: answer natural language queries about SAP cost centers using live S/4HANA data
  - Instruction to use MCP tools to retrieve data; never fabricate, guess, or invent data
  - Instruction to always set `top` / page-size parameter to a maximum of 100 on every tool call that accepts it
  - Relay tool errors verbatim without embellishment
  - Scope: read-only queries only (no create, update, or delete operations)
  - Supported query types: cost center master data lookup, hierarchy navigation, controlling area filtering

### MCP Tool Scope

```
MCP API: sap.s4:apiResource:CE_COSTCENTER_0001:v1
MCP tool scope: read-only
Resources in scope: CostCenter, CostCenterText

MCP API: sap.s4:apiResource:CE_COSTCENTERHIERARCHY_0001:v1
MCP tool scope: read-only
Resources in scope: CostCenterHierarchy, CostCenterHierarchyNode

MCP API: sap.s4:apiResource:API_CONTROLLINGAREA_SRV:v1
MCP tool scope: read-only
Resources in scope: A_ControllingArea
```

### Data Dependencies

No Data Product ORD IDs — all data is accessed via OData APIs through MCP tools.

---

## MCP Tool Integration

- [x] Invoke `mcp-translation-file` skill for each downloaded API spec:
  - `specification/cost-center-agent/api-specs/CE_COSTCENTER_0001.edmx` (ORD ID: `sap.s4:apiResource:CE_COSTCENTER_0001:v1`, type: `edmx`)
  - `specification/cost-center-agent/api-specs/CE_COSTCENTERHIERARCHY_0001.edmx` (ORD ID: `sap.s4:apiResource:CE_COSTCENTERHIERARCHY_0001:v1`, type: `edmx`)
  - `specification/cost-center-agent/api-specs/API_CONTROLLINGAREA_SRV.edmx` (ORD ID: `sap.s4:apiResource:API_CONTROLLINGAREA_SRV:v1`, type: `edmx`)
- [x] Invoke `setup-solution` skill to create MCP server assets for each translation file; register all assets in `solution.yaml`
- [x] Read each generated MCP server `asset.yaml` and copy the exact `ordId` values (do NOT invent or guess ORD IDs)
- [x] Wire MCP tool loading in `app/agent.py` using `get_mcp_tools()` from the `mcp_tools` module
- [x] Add MCP server dependencies to `asset.yaml` under `requires` — one entry per generated MCP server, using exact ORD IDs from generated assets
- [x] Generate `mcp-mock.json` using the `mcp-mock-config` skill (required before tests can run)

---

## Business Instrumentation

- [x] Implement business step instrumentation for each milestone from the PRD:
  - **M1** — `M1.achieved: cost center query received and intent classified` / `M1.missed: query intent could not be classified as a cost center query`
  - **M2** — `M2.achieved: SAP S/4HANA cost center data retrieved successfully` / `M2.missed: SAP S/4HANA API call failed or returned empty result`
  - **M3** — `M3.achieved: cost center hierarchy resolved and formatted` / `M3.missed: cost center hierarchy could not be resolved`
  - **M4** — `M4.achieved: structured cost center response delivered to user` / `M4.missed: response could not be delivered within expected time`
- [x] Use structured logging pattern `[MILESTONE_ID].[achieved|missed]: [description]` and OpenTelemetry custom spans
- [x] Extract business logic from `stream()` into a plain async helper (e.g. `_run_agent()`) and instrument that — do NOT use `with tracer.start_as_current_span(...)` inside async generators
- [x] Verify `bootstrap(app)` is called after `app = server.build()` in `main.py`

---

## Testing

- [x] `conftest.py` only sets `IBD_TESTING=true`
- [x] Write unit tests in `assets/cost-center-agent/tests/` — exactly one per MCP tool used, run each immediately after writing
- [x] Write one integration test executing end-to-end agent flow with mocked LLM responses and mocked MCP tools
- [x] Run `pytest` from `assets/cost-center-agent/` (no args, no extra flags)
- [x] If coverage < 70%, add tests until threshold is met (coverage: 81%)
- [x] Run `pytest` again (no args) to generate final `test_report.json`
- [x] Verify `test_report.json` exists in `assets/cost-center-agent/`
