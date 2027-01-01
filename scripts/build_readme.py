#!/usr/bin/env python3
"""
Generate README.md, llms.txt, and the SEO-optimized static GitHub Pages directory
(docs/index.html, docs/sitemap.xml, docs/robots.txt, docs/llms.txt) directly from
data/entries.json and data/sources.json.
"""

from __future__ import annotations

import html
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DOCS_DIR = ROOT / "docs"
ENTRIES_PATH = DATA_DIR / "entries.json"
SOURCES_PATH = DATA_DIR / "sources.json"
README_PATH = ROOT / "README.md"
LLMS_TXT_PATH = ROOT / "llms.txt"

REPO_URL = "https://github.com/Istiak-ahamed/awesome-agentic-stack"
SITE_URL = "https://istiakborsho.me/agentic-stack"

CATEGORIES = [
    "Free & Low-Cost LLM APIs / Routers",
    "MCP Servers — Core & Developer Tools",
    "MCP Servers — Productivity, SaaS & Media",
    "MCP Clients, Hosts, Inspector & SDKs",
    "Agent-to-Agent (A2A) & Multi-Agent Protocols",
    "Agent Frameworks & Orchestration",
    "Evaluation, Benchmarks & Observability",
    "Agent Security, Guardrails & Red-Teaming",
    "Official Specs, Papers & Learning Resources",
]

CATEGORY_BLURBS = {
    "Free & Low-Cost LLM APIs / Routers": "OpenAI-compatible free tiers, unified model routers/gateways, and local inference runtimes.",
    "MCP Servers — Core & Developer Tools": "Model Context Protocol servers for filesystems, Git/GitHub, SQL/databases, browsers, search, and documentation.",
    "MCP Servers — Productivity, SaaS & Media": "Model Context Protocol integrations for Notion, Slack, Google Workspace, Cloudflare, Linear, Figma, and media tools.",
    "MCP Clients, Hosts, Inspector & SDKs": "MCP client applications, desktop/CLI hosts, visual inspectors, and official/community SDKs in Python, TypeScript, Go, and Rust.",
    "Agent-to-Agent (A2A) & Multi-Agent Protocols": "A2A protocol SDKs, Agent Cards, discovery specs, and interoperable multi-agent communication layers.",
    "Agent Frameworks & Orchestration": "Production frameworks and workflow engines for building, routing, and orchestrating autonomous AI agents.",
    "Evaluation, Benchmarks & Observability": "Agent eval harnesses, task benchmarks, OpenTelemetry tracing, and prompt regression testing tools.",
    "Agent Security, Guardrails & Red-Teaming": "Prompt-injection benchmarks, runtime guardrails, sandboxing, OWASP Agentic security guides, and OAuth 2.1 specs.",
    "Official Specs, Papers & Learning Resources": "Canonical MCP/A2A specifications, foundational research papers, engineering blogs, and free developer courses.",
}


def github_anchor(title: str) -> str:
    slug = title.lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = slug.replace(" ", "-")
    return slug


def esc_md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ").strip()


def build_readme(entries: list[dict[str, Any]], sources_data: dict[str, Any], today: str) -> str:
    by_cat: dict[str, list[dict[str, Any]]] = {c: [] for c in CATEGORIES}
    for e in entries:
        if e["category"] in by_cat:
            by_cat[e["category"]].append(e)
    for c in CATEGORIES:
        by_cat[c].sort(key=lambda x: (x["name"].lower(), x["url"]))

    total = len(entries)
    lines: list[str] = []

    # Minimal Obsidian/monochrome header
    lines.append("# awesome-agentic-stack")
    lines.append("")
    lines.append(
        "> A curated, auto-validated directory of **MCP servers**, **A2A protocols**, **AI agent frameworks**, "
        "**free LLM APIs**, **eval harnesses**, and **agent security** resources."
    )
    lines.append("")
    lines.append(
        f"![Entries](https://img.shields.io/badge/entries-{total}-0f172a?style=flat-square&labelColor=1e293b) "
        f"![Categories](https://img.shields.io/badge/categories-{len(CATEGORIES)}-0f172a?style=flat-square&labelColor=1e293b) "
        f"![License](https://img.shields.io/badge/license-MIT-0f172a?style=flat-square&labelColor=1e293b) "
        f"[![Auto-Validation](https://img.shields.io/github/actions/workflow/status/Istiak-ahamed/awesome-agentic-stack/validate.yml?style=flat-square&label=validation&labelColor=1e293b&color=0f172a)]({REPO_URL}/actions/workflows/validate.yml) "
        f"![Last Updated](https://img.shields.io/badge/updated-{today.replace('-', '--')}-0f172a?style=flat-square&labelColor=1e293b)"
    )
    lines.append("")
    lines.append(
        f"**Browse interactively:** [{SITE_URL}]({SITE_URL}/) · "
        f"**Machine-readable:** [`data/entries.json`](data/entries.json) · [`llms.txt`](llms.txt) · "
        f"**Submit a resource:** [Contribution Guide](CONTRIBUTING.md) or [Submission Form]({REPO_URL}/issues/new?template=submit-resource.yml)"
    )
    lines.append("")
    lines.append(
        f"`awesome-agentic-stack` is an open-source, auto-validated directory of **{total} verified AI agent resources** "
        f"(audited from 6,055 upstream candidates across 9 architectural layers, with dead links quarantined weekly via GitHub Actions). "
        f"It covers free LLM APIs and routers, MCP servers, MCP clients/SDKs, A2A multi-agent protocols, agent orchestration frameworks, "
        f"evaluation and observability harnesses, agent security/guardrails, and official specifications. "
        f"Browse interactively at [{SITE_URL}/]({SITE_URL}/) or ingest programmatically via [`data/entries.json`](data/entries.json)."
    )
    lines.append("")

    # Table of Contents
    lines.append("## Table of Contents")
    lines.append("")
    lines.append("| # | Category | Entries |")
    lines.append("|---:|---|---:|")
    for idx, cat in enumerate(CATEGORIES, 1):
        anchor = github_anchor(cat)
        count = len(by_cat[cat])
        lines.append(f"| {idx} | [{cat}](#{anchor}) | {count} |")
    lines.append("")
    lines.append("- [Frequently Asked Questions](#frequently-asked-questions)")
    lines.append("- [Upstream Sources & Attribution](#upstream-sources--attribution)")
    lines.append("- [Validation & Contributing](#validation--contributing)")
    lines.append("")

    # Highlighted Maintainer Projects
    featured = [e for e in entries if e.get("featured")]
    if featured:
        lines.append("## Featured Project")
        lines.append("")
        lines.append("| Project | Category | Description | Tags |")
        lines.append("|---|---|---|---|")
        for item in featured:
            name = esc_md_cell(item["name"])
            url = item["url"]
            cat_label = esc_md_cell(item["category"])
            desc = esc_md_cell(item["description"])
            tags = " ".join(f"`{t}`" for t in item.get("tags", [])[:4])
            lines.append(f"| **[{name}]({url})** _(Maintainer's Project)_ | {cat_label} | {desc} | {tags} |")
        lines.append("")

    # Category Sections
    for cat in CATEGORIES:
        items = by_cat[cat]
        lines.append(f"## {cat}")
        lines.append("")
        lines.append(f"_{CATEGORY_BLURBS[cat]}_ ({len(items)} entries)")
        lines.append("")
        if not items:
            lines.append("_No verified entries in this category yet._")
            lines.append("")
            continue
        lines.append("| Resource | Description | Tags |")
        lines.append("|---|---|---|")
        for item in items:
            name = esc_md_cell(item["name"])
            url = item["url"]
            desc = esc_md_cell(item["description"])
            tags = " ".join(f"`{t}`" for t in item.get("tags", [])[:4])
            lines.append(f"| [{name}]({url}) | {desc} | {tags} |")
        lines.append("")

    # Developer FAQ (SEO-focused, factual)
    lines.append("## Frequently Asked Questions")
    lines.append("")
    lines.append("### What is the Agentic AI Stack?")
    lines.append(
        "The agentic AI stack spans the full lifecycle of autonomous software agents: model inference and routers "
        "(free/low-cost LLM APIs and local runtimes), tool connectivity via the Model Context Protocol (MCP), "
        "inter-agent communication via Agent-to-Agent (A2A) protocols, orchestration frameworks, evaluation/observability harnesses, "
        "and runtime security guardrails."
    )
    lines.append("")
    lines.append("### How is `awesome-agentic-stack` validated?")
    lines.append(
        "All entries live in `data/entries.json` as the single source of truth. `scripts/validate.py` enforces schema integrity, "
        "canonical URL deduplication, and concurrent HTTP link checks on pull requests and a weekly scheduled GitHub Actions workflow. "
        "Dead links (`404`, `410`, or `NXDOMAIN`) are automatically quarantined in `data/dead_links.json`."
    )
    lines.append("")
    lines.append("### Can AI agents consume this directory programmatically?")
    lines.append(
        "Yes. Use [`data/entries.json`](data/entries.json) for structured JSON ingestion or [`llms.txt`](llms.txt) for "
        "compact LLM context discovery."
    )
    lines.append("")

    # Upstream Sources & Attribution
    lines.append("## Upstream Sources & Attribution")
    lines.append("")
    lines.append(
        "This directory aggregates, deduplicates, and validates public open-source references. "
        "Full provenance and fetch timestamps are logged in [`data/sources.json`](data/sources.json). "
        "Credit and respect to the maintainers of these upstream open-source lists:"
    )
    lines.append("")
    for src in sources_data.get("sources", []):
        if src.get("status") != "ok":
            continue
        if src.get("entries_added", 0) <= 0:
            continue
        sname = src.get("name", "")
        surl = src.get("url", "")
        slic = src.get("license", "")
        added = src.get("entries_added", 0)
        lic_part = f" ({slic})" if slic else ""
        lines.append(f"- [{sname}]({surl}){lic_part} — {added} entries integrated")
    lines.append("")

    # Validation & Contributing Footer
    lines.append("## Validation & Contributing")
    lines.append("")
    lines.append("1. Edit `data/entries.json` following the schema in [CONTRIBUTING.md](CONTRIBUTING.md).")
    lines.append("2. Run `python scripts/validate.py --skip-network` and `python scripts/build_readme.py`.")
    lines.append("3. Open a pull request or use the [Resource Submission Form](https://github.com/Istiak-ahamed/awesome-agentic-stack/issues/new?template=submit-resource.yml).")
    lines.append("")
    lines.append("### Community Contributors")
    lines.append("")
    lines.append("Thanks to the community members who have submitted entries via pull request:")
    lines.append("")
    lines.append(f"- [@idioma](https://github.com/idioma) — TxGuard ([PR #1]({REPO_URL}/pull/1))")
    lines.append(f"- [@klcautomation](https://github.com/klcautomation) — WorldMoney Board ([PR #2]({REPO_URL}/pull/2))")
    lines.append(f"- [@al-global-tech](https://github.com/al-global-tech) — MartLLM ([PR #15]({REPO_URL}/pull/15))")
    lines.append(f"- [@na77tech-creator](https://github.com/na77tech-creator) — AI K-Stock Data / aikstockdata ([PR #16]({REPO_URL}/pull/16))")
    lines.append("")
    lines.append("---")
    lines.append(f"Maintained by [Istiak Ahamed](https://github.com/Istiak-ahamed) · Licensed under [MIT](LICENSE) · Updated `{today}`.")
    lines.append("")
    return "\n".join(lines)


def build_llms_txt(entries: list[dict[str, Any]], today: str) -> str:
    by_cat: dict[str, list[dict[str, Any]]] = {c: [] for c in CATEGORIES}
    for e in entries:
        if e["category"] in by_cat:
            by_cat[e["category"]].append(e)

    lines = [
        "# awesome-agentic-stack",
        "",
        f"> A curated, auto-validated directory of {len(entries)} MCP servers, A2A tools, AI agent frameworks, free LLM APIs, eval harnesses, and agent security resources.",
        "",
        f"- Repository: {REPO_URL}",
        f"- Web Directory: {SITE_URL}/",
        f"- Structured JSON: {REPO_URL}/blob/main/data/entries.json",
        f"- Last Updated: {today}",
        "",
        "## Categories",
        "",
    ]
    for cat in CATEGORIES:
        lines.append(f"- {cat}: {len(by_cat[cat])} entries")
    lines.append("")
    lines.append("## Top Resources by Category")
    lines.append("")
    for cat in CATEGORIES:
        lines.append(f"### {cat}")
        for item in sorted(by_cat[cat], key=lambda x: x["name"].lower())[:15]:
            lines.append(f"- [{item['name']}]({item['url']}): {item['description']}")
        lines.append("")
    return "\n".join(lines)


def build_docs_site(entries: list[dict[str, Any]], today: str) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    total = len(entries)

    # JSON-LD ItemList (top 100 entries for fast, valid structured data)
    json_ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "awesome-agentic-stack — Curated Directory of MCP, A2A, AI Agents & Free LLM APIs",
        "description": f"Auto-validated open-source directory of {total} MCP servers, A2A tools, AI agent frameworks, free LLM APIs, eval harnesses, and agent security resources.",
        "url": f"{SITE_URL}/",
        "dateModified": today,
        "author": {"@type": "Person", "name": "Istiak Ahamed", "url": "https://github.com/Istiak-ahamed"},
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": total,
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": idx,
                    "name": e["name"],
                    "url": e["url"],
                    "description": e["description"],
                }
                for idx, e in enumerate(entries[:100], 1)
            ],
        },
    }

    entries_json_safe = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")
    categories_json_safe = json.dumps(CATEGORIES, ensure_ascii=False)
    json_ld_str = json.dumps(json_ld, ensure_ascii=False).replace("</", "<\\/")

    # Pre-render static fallback list for crawlers without JS
    static_sections: list[str] = []
    by_cat: dict[str, list[dict[str, Any]]] = {c: [] for c in CATEGORIES}
    for e in entries:
        if e["category"] in by_cat:
            by_cat[e["category"]].append(e)
    for cat in CATEGORIES:
        items = sorted(by_cat[cat], key=lambda x: x["name"].lower())
        lis = "\n".join(
            f'<li><a href="{html.escape(it["url"])}" rel="noopener noreferrer">{html.escape(it["name"])}</a> — {html.escape(it["description"])}</li>'
            for it in items
        )
        static_sections.append(f"<section><h2>{html.escape(cat)} ({len(items)})</h2><ul>{lis}</ul></section>")

    page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>awesome-agentic-stack — {total} Curated MCP Servers, A2A Tools, AI Agent Frameworks &amp; Free LLM APIs</title>
  <meta name="description" content="A curated, auto-validated open-source directory of {total} MCP servers, A2A protocols, AI agent frameworks, free LLM APIs, eval harnesses, and agent security resources." />
  <meta name="keywords" content="awesome agentic stack, mcp servers, model context protocol, a2a protocol, ai agent frameworks, free llm api, ai evals, agent security, langgraph, crewai, pydantic ai" />
  <link rel="canonical" href="{SITE_URL}/" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="awesome-agentic-stack — Curated Agentic AI Directory ({total} Resources)" />
  <meta property="og:description" content="Auto-validated directory of MCP servers, A2A tools, AI agent frameworks, free LLM APIs, eval harnesses, and agent security resources." />
  <meta property="og:url" content="{SITE_URL}/" />
  <meta property="og:image" content="{SITE_URL}/social-preview.png" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{SITE_URL}/social-preview.png" />
  <meta name="twitter:title" content="awesome-agentic-stack — {total} Verified Agentic AI Resources" />
  <meta name="twitter:description" content="Searchable, auto-validated directory of MCP servers, A2A protocols, AI agent frameworks, free LLM APIs, evals, and security tools." />
  <script type="application/ld+json">{json_ld_str}</script>
  <style>
    :root {{
      --bg: #0a0a0c;
      --surface: #111115;
      --surface-hover: #18181f;
      --border: #23232c;
      --text: #ececf1;
      --muted: #9898a6;
      --accent: #e4e4e7;
      --pill: #1c1c24;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.55;
    }}
    .wrap {{ max-width: 1120px; margin: 0 auto; padding: 2.5rem 1.25rem 4rem; }}
    header {{ border-bottom: 1px solid var(--border); padding-bottom: 1.5rem; margin-bottom: 1.5rem; }}
    h1 {{ font-size: 1.9rem; letter-spacing: -0.02em; margin: 0 0 0.5rem; }}
    .sub {{ color: var(--muted); max-width: 780px; margin: 0 0 1rem; }}
    .meta {{ display: flex; flex-wrap: wrap; gap: 0.75rem; font-size: 0.85rem; color: var(--muted); }}
    .meta a {{ color: var(--text); text-decoration: none; border-bottom: 1px solid var(--border); }}
    .controls {{ display: flex; flex-direction: column; gap: 0.75rem; margin-bottom: 1.5rem; }}
    input[type="search"] {{
      width: 100%;
      padding: 0.75rem 1rem;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 6px;
      color: var(--text);
      font-size: 0.95rem;
    }}
    input[type="search"]:focus {{ outline: 1px solid var(--accent); }}
    .cats {{ display: flex; flex-wrap: wrap; gap: 0.45rem; }}
    .cat-btn {{
      background: var(--pill);
      color: var(--muted);
      border: 1px solid var(--border);
      border-radius: 4px;
      padding: 0.35rem 0.65rem;
      font-size: 0.8rem;
      cursor: pointer;
    }}
    .cat-btn.active, .cat-btn:hover {{ background: var(--accent); color: #0a0a0c; border-color: var(--accent); }}
    .stats {{ font-size: 0.85rem; color: var(--muted); margin-bottom: 0.75rem; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 0.75rem; }}
    .card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 6px;
      padding: 0.95rem 1rem;
      display: flex;
      flex-direction: column;
      gap: 0.4rem;
    }}
    .card:hover {{ background: var(--surface-hover); border-color: #363644; }}
    .card a {{ color: var(--text); font-weight: 600; text-decoration: none; font-size: 0.96rem; }}
    .card a:hover {{ text-decoration: underline; }}
    .card p {{ margin: 0; font-size: 0.86rem; color: var(--muted); }}
    .tags {{ display: flex; flex-wrap: wrap; gap: 0.3rem; margin-top: auto; padding-top: 0.35rem; }}
    .tag {{ font-size: 0.72rem; background: var(--pill); color: var(--muted); padding: 0.12rem 0.45rem; border-radius: 3px; border: 1px solid var(--border); }}
    footer {{ margin-top: 3rem; padding-top: 1.25rem; border-top: 1px solid var(--border); font-size: 0.84rem; color: var(--muted); }}
    footer a {{ color: var(--text); }}
    noscript section {{ margin-top: 1.5rem; }}
    noscript a {{ color: var(--text); }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>awesome-agentic-stack</h1>
      <p class="sub">A curated, auto-validated open-source directory of {total} MCP servers, A2A protocols, AI agent frameworks, free LLM APIs, eval harnesses, and agent security resources.</p>
      <div class="meta">
        <span>Updated {today}</span>
        <a href="{REPO_URL}">GitHub Repository</a>
        <a href="{REPO_URL}/blob/main/data/entries.json">entries.json</a>
        <a href="llms.txt">llms.txt</a>
        <a href="{REPO_URL}/issues/new?template=submit-resource.yml">Submit Resource</a>
      </div>
    </header>

    <main>
      <div class="controls">
        <input id="q" type="search" placeholder="Search {total} resources by name, description, tag, or category (e.g. postgres, a2a, free-api, evals)..." aria-label="Search resources" />
        <div id="cats" class="cats"></div>
      </div>
      <div id="stats" class="stats"></div>
      <div id="grid" class="grid"></div>
      <noscript>
        {"".join(static_sections)}
      </noscript>
    </main>

    <footer>
      Maintained by <a href="https://github.com/Istiak-ahamed">Istiak Ahamed</a> · MIT License · Auto-validated weekly via GitHub Actions.
    </footer>
  </div>

  <script>
    const ENTRIES = {entries_json_safe};
    const CATEGORIES = {categories_json_safe};
    let activeCat = "All";

    const qEl = document.getElementById("q");
    const catsEl = document.getElementById("cats");
    const gridEl = document.getElementById("grid");
    const statsEl = document.getElementById("stats");

    function renderCats() {{
      const all = ["All", ...CATEGORIES];
      catsEl.innerHTML = all.map(c => {{
        const count = c === "All" ? ENTRIES.length : ENTRIES.filter(e => e.category === c).length;
        const cls = c === activeCat ? "cat-btn active" : "cat-btn";
        return `<button class="${{cls}}" data-cat="${{c.replace(/"/g, '&quot;')}}">${{c}} (${{count}})</button>`;
      }}).join("");
      catsEl.querySelectorAll("button").forEach(btn => {{
        btn.addEventListener("click", () => {{
          activeCat = btn.getAttribute("data-cat");
          renderCats();
          renderGrid();
        }});
      }});
    }}

    function esc(s) {{
      return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }}

    function renderGrid() {{
      const term = qEl.value.trim().toLowerCase();
      const filtered = ENTRIES.filter(e => {{
        if (activeCat !== "All" && e.category !== activeCat) return false;
        if (!term) return true;
        return (
          e.name.toLowerCase().includes(term) ||
          e.description.toLowerCase().includes(term) ||
          e.category.toLowerCase().includes(term) ||
          (e.tags || []).some(t => t.toLowerCase().includes(term))
        );
      }});
      statsEl.textContent = `Showing ${{filtered.length}} of ${{ENTRIES.length}} verified entries`;
      gridEl.innerHTML = filtered.slice(0, 400).map(e => {{
        const tags = (e.tags || []).slice(0, 4).map(t => `<span class="tag">${{esc(t)}}</span>`).join("");
        return `<article class="card">
          <a href="${{esc(e.url)}}" target="_blank" rel="noopener noreferrer">${{esc(e.name)}}</a>
          <p>${{esc(e.description)}}</p>
          <div class="tags"><span class="tag">${{esc(e.category.split("—")[0].trim())}}</span>${{tags}}</div>
        </article>`;
      }}).join("");
    }}

    qEl.addEventListener("input", renderGrid);
    renderCats();
    renderGrid();
  </script>
</body>
</html>
"""

    (DOCS_DIR / "index.html").write_text(page_html, encoding="utf-8")

    sitemap_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE_URL}/</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <url>
    <loc>{SITE_URL}/llms.txt</loc>
    <lastmod>{today}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>
</urlset>
"""
    (DOCS_DIR / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    robots_txt = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""
    (DOCS_DIR / "robots.txt").write_text(robots_txt, encoding="utf-8")


def main() -> int:
    if not ENTRIES_PATH.exists():
        print(f"[error] {ENTRIES_PATH} does not exist. Run scripts/collect.py first.", file=sys.stderr)
        return 1

    entries: list[dict[str, Any]] = json.loads(ENTRIES_PATH.read_text(encoding="utf-8"))
    sources_data: dict[str, Any] = {}
    if SOURCES_PATH.exists():
        sources_data = json.loads(SOURCES_PATH.read_text(encoding="utf-8"))

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    readme = build_readme(entries, sources_data, today)
    README_PATH.write_text(readme, encoding="utf-8")

    llms_txt = build_llms_txt(entries, today)
    LLMS_TXT_PATH.write_text(llms_txt, encoding="utf-8")

    build_docs_site(entries, today)
    (DOCS_DIR / "llms.txt").write_text(llms_txt, encoding="utf-8")

    print(f"[build] Generated README.md, llms.txt, docs/index.html, docs/sitemap.xml, docs/robots.txt ({len(entries)} entries).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
