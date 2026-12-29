# Contributing to `awesome-agentic-stack`

Thank you for helping keep `awesome-agentic-stack` accurate, high-signal, and spam-free.

`data/entries.json` is the **single source of truth**. Do not edit `README.md` directly—it is automatically generated from `data/entries.json`.

## How to Add a Resource

1. **Fork & Clone** the repository:
   ```bash
   git clone https://github.com/Istiak-ahamed/awesome-agentic-stack.git
   cd awesome-agentic-stack
   ```

2. **Add your entry** to `data/entries.json` using this exact schema:
   ```json
   {
     "name": "Project Name",
     "url": "https://github.com/org/repo",
     "category": "MCP Servers — Core & Developer Tools",
     "description": "Concise, objective one-line summary under 140 characters.",
     "language": "TypeScript",
     "license": "MIT",
     "tags": ["mcp", "database", "sql"],
     "source": "community-pr"
   }
   ```

3. **Allowed Categories** (must match verbatim):
   - `Free & Low-Cost LLM APIs / Routers`
   - `MCP Servers — Core & Developer Tools`
   - `MCP Servers — Productivity, SaaS & Media`
   - `MCP Clients, Hosts, Inspector & SDKs`
   - `Agent-to-Agent (A2A) & Multi-Agent Protocols`
   - `Agent Frameworks & Orchestration`
   - `Evaluation, Benchmarks & Observability`
   - `Agent Security, Guardrails & Red-Teaming`
   - `Official Specs, Papers & Learning Resources`

4. **Validate & Rebuild**:
   ```bash
   python scripts/validate.py --skip-network
   python scripts/build_readme.py
   ```

5. **Open a Pull Request** targeting `main`. CI will automatically validate schema, canonical URL uniqueness, and link health.

## Quality Guidelines

- **Real, active resources only**: No placeholders, waitlists, affiliate links, or link-shorteners.
- **Crisp descriptions**: 1 line, <= 140 characters, neutral tone, no marketing hype or emoji clutter.
- **No duplicates**: Canonicalized URLs (lowercase host, no trailing slash, no query params) must be unique.
- **No PR?** You can also submit via the [Resource Submission Issue Form](https://github.com/Istiak-ahamed/awesome-agentic-stack/issues/new?template=submit-resource.yml).
