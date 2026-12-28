# Build Summary — `awesome-agentic-stack`

Generated on **2026-12-28** for [`Istiak-ahamed/awesome-agentic-stack`](https://github.com/Istiak-ahamed/awesome-agentic-stack).

## Pipeline Metrics

| Metric | Count |
|---|---:|
| Raw candidate links parsed | 6,055 |
| Unique deduplicated entries collected | 950 |
| Live HTTP checks performed | 950 |
| Dead links quarantined (`data/dead_links.json`) | 13 |
| **Final verified live entries (`data/entries.json`)** | **937** |

## Verified Entries per Category

| # | Category | Verified Entries |
|---:|---|---:|
| 1 | Free & Low-Cost LLM APIs / Routers | 64 |
| 2 | MCP Servers — Core & Developer Tools | 197 |
| 3 | MCP Servers — Productivity, SaaS & Media | 169 |
| 4 | MCP Clients, Hosts, Inspector & SDKs | 88 |
| 5 | Agent-to-Agent (A2A) & Multi-Agent Protocols | 64 |
| 6 | Agent Frameworks & Orchestration | 118 |
| 7 | Evaluation, Benchmarks & Observability | 88 |
| 8 | Agent Security, Guardrails & Red-Teaming | 74 |
| 9 | Official Specs, Papers & Learning Resources | 75 |
| | **Total** | **937** |

## Upstream Sources Used

All entries originate from live public GitHub repositories and GitHub Search API queries logged in [`data/sources.json`](data/sources.json):

- `modelcontextprotocol/servers` (MIT) — 12 unique entries integrated
- `punkpeye/awesome-mcp-servers` (MIT) — 545 unique entries integrated
- `wong2/awesome-mcp-servers` (MIT) — 23 unique entries integrated
- `punkpeye/awesome-mcp-clients` (MIT) — 2 unique entries integrated
- `ai-boost/awesome-a2a` (MIT) — 111 unique entries integrated
- `e2b-dev/awesome-ai-agents` (Apache-2.0) — 5 unique entries integrated
- `kyrolabs/awesome-agents` (MIT) — 123 unique entries integrated
- `a2aproject/A2A` (Apache-2.0) — 1 unique entry integrated
- `public-apis/public-apis` (MIT, AI/ML section only) — 25 unique entries integrated
- GitHub Search API (top-starred repos across MCP Clients/SDKs, Free LLM Routers/Gateways, and Official Specs/Papers) — 103 unique entries integrated

## Errors & Notes Encountered

1. `cheahjs/free-llm-api-resources` raw README fetch returned non-200 (`status: failed` in `data/sources.json`); compensated cleanly via `public-apis/public-apis` (AI/ML section) and GitHub Search API queries for LLM routers/gateways.
2. 13 links returned `HTTP 404` / `410` or `DNS_NXDOMAIN` during concurrent live validation and were quarantined to [`data/dead_links.json`](data/dead_links.json).
3. `scripts/validate.py --skip-network` and `scripts/build_readme.py` both exit cleanly with code `0`.

## SEO & Discoverability Assets Generated

- `README.md` — Obsidian/monochrome header, shields.io flat-square badges, TOC with live counts, alphabetically sorted Markdown tables, developer FAQ, and upstream attribution.
- `docs/index.html` — Zero-dependency searchable static web directory with JSON-LD `CollectionPage` + `ItemList`, OpenGraph, Twitter Cards, canonical URL, and `<noscript>` crawler fallback.
- `docs/sitemap.xml` & `docs/robots.txt` — Search engine crawl directives.
- `llms.txt` & `docs/llms.txt` — `llmstxt.org` structured index for AI search engines.
- `SEO_PLAYBOOK.md` — 30-day ranking action plan.
