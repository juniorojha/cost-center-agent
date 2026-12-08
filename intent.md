# Cost Center Agent

## Business challenge

Finance teams and controllers spend significant time navigating SAP to look up cost center data, hierarchies, and spending information. The goal is an AI agent that answers cost center queries in natural language, returning structured insights directly from SAP S/4HANA in under one minute.

## Business Goals & Success Criteria

| Metric | Baseline | Target | Timeline | Process / Capability | Source |
|--------|----------|--------|----------|----------------------|--------|
| Time per cost center lookup/query | — | < 1 minute | — | Financial Structure Management / Overhead Cost Accounting | user |

## Key Milestones

1. **Agent accepts natural language query** — user asks a question about a cost center (e.g. "Show me all active cost centers in controlling area 1000")
2. **Agent retrieves live S/4HANA data** — agent calls Cost Center APIs and returns structured data
3. **Agent provides cost center hierarchy navigation** — agent can traverse and explain cost center group hierarchies
4. **Agent delivers actionable insights** — agent summarizes cost center details, responsible managers, and budget/spend context

## Business Architecture (RBA)

### End-to-End Process

Finance (Plan to Optimize Financials)

### Process Hierarchy

```
Finance (E2E)
└── Plan to Optimize Financials (generic)
    └── Plan and analyze financials (BPS-412)
        └── Perform planning, budgeting and forecasting
        └── Perform management accounting
```

### Summary

Cost center management maps to the Finance E2E under "Plan and Analyze Financials," covering management accounting and financial structure management capabilities in SAP S/4HANA.

## Fit Gap Analysis

| Requirement (business) | Standard asset(s) found | API ORD ID | MCP Server ORD ID | MCP Server Version | Webhook API ORD ID | Data Product ORD ID | Gap? | Notes / assumptions |
|------------------------|------------------------|------------|-------------------|--------------------|--------------------|--------------------|------|---------------------|
| Read cost center master data | SAP S/4HANA Cloud (Financial Structure Management) | `sap.s4:apiResource:CE_COSTCENTER_0001:v1` | — | — | — | — | No | OData API available; no MCP server found, translation file needed |
| Read cost center hierarchies | SAP S/4HANA Cloud (Financial Structure Management) | `sap.s4:apiResource:CE_COSTCENTERHIERARCHY_0001:v1` | — | — | — | — | No | OData API available |
| Read controlling area | SAP S/4HANA Cloud | `sap.s4:apiResource:API_CONTROLLINGAREA_SRV:v1` | — | — | — | — | No | OData API available |
| Natural language interface for cost center queries | None (standard SAP UI only) | — | — | — | — | — | Yes | Custom AI agent required |

### Key findings

- SAP S/4HANA provides comprehensive Cost Center OData APIs (read, hierarchy, controlling area) — no MCP servers found, so MCP translation files must be generated
- The primary gap is a natural language interface; this requires a custom Python AI agent (A2A)
- Three OData APIs cover the core data needs: `CE_COSTCENTER_0001`, `CE_COSTCENTERHIERARCHY_0001`, `API_CONTROLLINGAREA_SRV`
- SAP Analytics Cloud and SAP PaPM cover planning/analytics but are out of scope for an agent query use case
- No third-party MCP servers relevant to cost center management were found

## Recommendations

### Cost Center AI Agent

#### Executive Summary

Python A2A agent for natural language cost center queries via S/4HANA APIs

#### Recommended Solution

A pro-code Python agent (A2A protocol) that exposes a conversational interface for cost center queries. The agent connects to SAP S/4HANA via MCP tools generated from the Cost Center OData APIs. Users can ask questions like "List all cost centers under hierarchy node X" or "Who is responsible for cost center 10001?" and receive instant structured answers.

#### Recommended solution category

AI Agent

#### Intent fit
85%
