# 30-Day SEO & Ranking Playbook — `awesome-agentic-stack`

Target: Rank on page 1 of Google and GitHub Search within 30 days for high-intent developer queries (`awesome agentic stack`, `awesome mcp servers`, `agentic ai directory`, `a2a protocol tools`, `free llm api list`, `ai agent security resources`).

## 1. On-Page & Technical SEO (Automated in Repo)
- [x] **Keyword-rich GitHub metadata**: Clear description + 20 targeted GitHub topics (`awesome`, `awesome-list`, `mcp`, `model-context-protocol`, `mcp-servers`, `ai-agents`, `agentic-ai`, `a2a`, `llm`, `free-api`, `evals`, `agent-security`, etc.).
- [x] **Clean README architecture**: H1 + summary paragraph with primary/secondary keywords, TOC with anchor links & live counts, alphabetically sorted Markdown tables, and developer FAQ section.
- [x] **Static Searchable Web Directory (`docs/index.html`)**: Fast, zero-dependency GitHub Pages site with `<title>`, `<meta name="description">`, OpenGraph, Twitter Cards, canonical URL, and `application/ld+json` (`WebSite` + `ItemList` schema).
- [x] **Crawler & AI Search Optimization**: `docs/sitemap.xml`, `docs/robots.txt`, and `llms.txt` (both root and `docs/llms.txt`) for Googlebot, Bingbot, GPTBot, ClaudeBot, and PerplexityBot.
- [x] **Weekly Freshness Signal**: Scheduled GitHub Actions link validation (`validate.yml`) keeps the repo active and link-rot free.

## 2. Week 1 — Indexing & Foundation (Requires Repo Owner Action)
1. **Enable GitHub Pages**:
   - Go to `Settings -> Pages -> Build and deployment -> Source: Deploy from a branch -> Branch: main / folder: /docs -> Save`.
   - Confirm live URL: `https://istiak-ahamed.github.io/awesome-agentic-stack/`.
2. **Submit to Google Search Console & Bing Webmaster Tools**:
   - Add property `https://istiak-ahamed.github.io/awesome-agentic-stack/`.
   - Submit sitemap: `https://istiak-ahamed.github.io/awesome-agentic-stack/sitemap.xml`.
   - Request indexing on the homepage URL.
3. **Create a Social Preview Image (1280x640)**:
   - Upload a clean dark monochrome banner under `Settings -> General -> Social preview` to boost CTR on GitHub, X, Reddit, and Hacker News.

## 3. Week 2 — High-Authority Backlinks & Directory Submissions
1. **Awesome-List Meta-Directories**:
   - Submit PR to `sindresorhus/awesome` (once repo meets the 30-day age & contribution guidelines).
   - Submit to `trackawesomelist.com`, `awesomelists.top`, and `mcp.so` / `glama.ai` / `smithery.ai` community resources.
2. **Developer Launch Posts (Do-Follow / High-CTR Signals)**:
   - **Hacker News**: `Show HN: Awesome Agentic Stack – Auto-validated directory of MCP, A2A, evals & free LLM APIs`
   - **Reddit**: `r/LocalLLaMA`, `r/AIAgents`, `r/MachineLearning` (Project tag), `r/LangChain`
   - **Dev.to & Hashnode**: Publish a technical breakdown ("How I built an auto-validated directory of 500+ MCP, A2A, and Agentic AI tools in Python") linking back to both the GitHub repo and GitHub Pages URL.

## 4. Weeks 3–4 — Velocity, Stars & Long-Tail Dominance
1. **Weekly Auto-Curation Commits**: Re-run `python scripts/collect.py && python scripts/validate.py && python scripts/build_readme.py` weekly to add newly trending MCP/A2A repos (freshness boosts both GitHub Search and Google rankings).
2. **Create a GitHub Release (`v1.0.0`)**: Releases get indexed separately and signal maturity.
3. **Cross-link from Profile README**: Pin `awesome-agentic-stack` on `github.com/Istiak-ahamed`.
