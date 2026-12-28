#!/usr/bin/env python3
"""
Collect verified entries for awesome-agentic-stack from public GitHub
awesome-lists and GitHub repository search.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
ENTRIES_PATH = DATA_DIR / "entries.json"
SOURCES_PATH = DATA_DIR / "sources.json"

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

# Per-category target caps to keep the directory balanced (total target ~750-950)
CATEGORY_CAPS = {
    "Free & Low-Cost LLM APIs / Routers": 90,
    "MCP Servers — Core & Developer Tools": 200,
    "MCP Servers — Productivity, SaaS & Media": 170,
    "MCP Clients, Hosts, Inspector & SDKs": 100,
    "Agent-to-Agent (A2A) & Multi-Agent Protocols": 65,
    "Agent Frameworks & Orchestration": 120,
    "Evaluation, Benchmarks & Observability": 90,
    "Agent Security, Guardrails & Red-Teaming": 75,
    "Official Specs, Papers & Learning Resources": 75,
}

# Reputable public GitHub repositories to fetch raw READMEs from
UPSTREAM_REPOS: list[dict[str, Any]] = [
    {
        "repo": "modelcontextprotocol/servers",
        "branch": "main",
        "file": "README.md",
        "default_category": "MCP Servers — Core & Developer Tools",
        "license": "MIT",
        "mode": "mcp_servers",
    },
    {
        "repo": "punkpeye/awesome-mcp-servers",
        "branch": "main",
        "file": "README.md",
        "default_category": "MCP Servers — Core & Developer Tools",
        "license": "MIT",
        "mode": "mcp_servers",
    },
    {
        "repo": "wong2/awesome-mcp-servers",
        "branch": "main",
        "file": "README.md",
        "default_category": "MCP Servers — Core & Developer Tools",
        "license": "MIT",
        "mode": "mcp_servers",
    },
    {
        "repo": "punkpeye/awesome-mcp-clients",
        "branch": "main",
        "file": "README.md",
        "default_category": "MCP Clients, Hosts, Inspector & SDKs",
        "license": "MIT",
        "mode": "mcp_clients",
    },
    {
        "repo": "cheahjs/free-llm-api-resources",
        "branch": "main",
        "file": "README.md",
        "default_category": "Free & Low-Cost LLM APIs / Routers",
        "license": "CC0-1.0",
        "mode": "free_llm",
    },
    {
        "repo": "ai-boost/awesome-a2a",
        "branch": "main",
        "file": "README.md",
        "default_category": "Agent-to-Agent (A2A) & Multi-Agent Protocols",
        "license": "MIT",
        "mode": "a2a",
    },
    {
        "repo": "e2b-dev/awesome-ai-agents",
        "branch": "main",
        "file": "README.md",
        "default_category": "Agent Frameworks & Orchestration",
        "license": "Apache-2.0",
        "mode": "agents",
    },
    {
        "repo": "kyrolabs/awesome-agents",
        "branch": "main",
        "file": "README.md",
        "default_category": "Agent Frameworks & Orchestration",
        "license": "MIT",
        "mode": "agents",
    },
    {
        "repo": "a2aproject/A2A",
        "branch": "main",
        "file": "README.md",
        "default_category": "Agent-to-Agent (A2A) & Multi-Agent Protocols",
        "license": "Apache-2.0",
        "mode": "a2a",
    },
    {
        "repo": "public-apis/public-apis",
        "branch": "master",
        "file": "README.md",
        "default_category": "Free & Low-Cost LLM APIs / Routers",
        "license": "MIT",
        "mode": "public_apis_ai",
    },
]

# Targeted GitHub Search API queries to fill out real, high-starred repos across all 9 categories
GITHUB_SEARCH_QUERIES: list[tuple[str, str, int]] = [
    ("a2a agent protocol stars:>15", "Agent-to-Agent (A2A) & Multi-Agent Protocols", 45),
    ("agent2agent OR \"agent card\" stars:>10", "Agent-to-Agent (A2A) & Multi-Agent Protocols", 35),
    ("\"model context protocol\" sdk OR inspector OR client stars:>100", "MCP Clients, Hosts, Inspector & SDKs", 45),
    ("llm evaluation benchmark tracing observability stars:>200", "Evaluation, Benchmarks & Observability", 60),
    ("prompt injection llm security guardrails red teaming stars:>100", "Agent Security, Guardrails & Red-Teaming", 60),
    ("llm gateway OR router openai compatible stars:>300", "Free & Low-Cost LLM APIs / Routers", 40),
    ("local llm runtime ollama vllm stars:>1000", "Free & Low-Cost LLM APIs / Routers", 25),
    ("ai agent framework orchestration stars:>1000", "Agent Frameworks & Orchestration", 50),
    ("awesome-mcp OR awesome-a2a OR agentic ai papers stars:>100", "Official Specs, Papers & Learning Resources", 45),
]

BLOCKED_DOMAINS = {
    "img.shields.io",
    "shields.io",
    "badge.fury.io",
    "badgen.net",
    "travis-ci.org",
    "circleci.com",
    "twitter.com",
    "x.com",
    "discord.gg",
    "discord.com",
    "t.me",
    "youtube.com",
    "youtu.be",
    "linkedin.com",
    "reddit.com",
    "buymeacoffee.com",
    "ko-fi.com",
    "patreon.com",
    "opencollective.com",
    "github.com/sponsors",
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "amzn.to",
    "star-history.com",
    "api.star-history.com",
    "contrib.rocks",
    "repobeats.axiom.co",
    "glama.ai/mcp/servers",
    "smithery.ai/badge",
}

BLOCKED_URL_SUBSTRINGS = (
    "/issues",
    "/pulls",
    "/discussions",
    "/stargazers",
    "/network/members",
    "/releases/tag",
    "utm_source=",
    "ref=",
    "aff=",
    "affiliate",
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".svg",
    ".webp",
)

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F9FF"
    "\U0001FA00-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0000FE00-\U0000FE0F"
    "\U0000200D"
    "]+",
    flags=re.UNICODE,
)

MD_LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
HTML_TAG_RE = re.compile(r"<[^>]+>")


def get_gh_token() -> str | None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    try:
        out = subprocess.check_output(["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL)
        return out.strip() or None
    except Exception:
        return None


def make_session(token: str | None) -> requests.Session:
    s = requests.Session()
    headers = {
        "User-Agent": "awesome-agentic-stack-collector/1.0 (+https://github.com/Istiak-ahamed/awesome-agentic-stack)",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    s.headers.update(headers)
    return s


def canonicalize_url(raw_url: str) -> str | None:
    if not raw_url:
        return None
    url = raw_url.strip().rstrip(".,;:")
    if not url.startswith(("http://", "https://")):
        return None
    if url.startswith("http://"):
        url = "https://" + url[len("http://") :]
    try:
        parsed = urlparse(url)
    except Exception:
        return None
    host = (parsed.hostname or "").lower()
    if not host or "." not in host:
        return None
    if host.startswith("www."):
        host = host[4:]
    if host in BLOCKED_DOMAINS:
        return None
    path = parsed.path or ""
    if host == "github.com":
        if path.endswith(".git"):
            path = path[:-4]
        parts = [p for p in path.split("/") if p]
        if len(parts) < 2:
            return None
        if parts[0].lower() in {"sponsors", "topics", "search", "marketplace", "orgs", "settings", "login", "signup"}:
            return None
        # Keep repo root or tree/blob only if meaningful; normalize repo root cleanly
        if len(parts) == 2:
            path = f"/{parts[0]}/{parts[1]}"
        else:
            path = "/" + "/".join(parts)
    path = path.rstrip("/")
    canonical = f"https://{host}{path}"
    low = canonical.lower()
    for bad in BLOCKED_URL_SUBSTRINGS:
        if bad in low:
            return None
    for bd in BLOCKED_DOMAINS:
        if f"://{bd}" in low:
            return None
    return canonical


def clean_text(text: str, max_len: int = 140) -> str:
    if not text:
        return ""
    # Replace markdown links with their text
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = HTML_TAG_RE.sub("", text)
    text = EMOJI_RE.sub("", text)
    text = text.replace("`", "").replace("**", "").replace("__", "")
    text = re.sub(r"\s+", " ", text).strip()
    text = text.lstrip("-–—:|•· ").strip()
    # Remove trailing badges/language markers like [Python] or (Official)
    text = re.sub(r"\s*\[[^\]]{1,20}\]\s*$", "", text).strip()
    if len(text) > max_len:
        cut = text[: max_len - 1].rsplit(" ", 1)[0].rstrip(".,;:- ")
        text = (cut or text[: max_len - 1]).strip() + "."
    if text and text[-1] not in ".!?":
        if len(text) + 1 <= max_len:
            text += "."
    return text


def clean_name(name: str) -> str:
    name = HTML_TAG_RE.sub("", name)
    name = EMOJI_RE.sub("", name)
    name = name.replace("`", "").replace("**", "").replace("__", "")
    name = re.sub(r"\s+", " ", name).strip()
    return name[:80].strip()


def infer_language(text: str) -> str:
    low = text.lower()
    for lang, pats in [
        ("TypeScript", ("typescript", "ts", "node.js", "nodejs", "javascript")),
        ("Python", ("python", "pypi", "fastapi", "pydantic")),
        ("Go", ("golang", " go ", "(go)", "[go]")),
        ("Rust", ("rust", "cargo")),
        ("Java", ("java", "spring", "kotlin")),
        ("C#", ("c#", "dotnet", ".net")),
    ]:
        for p in pats:
            if p in low:
                return lang
    return ""


def extract_tags(name: str, desc: str, category: str, section: str = "") -> list[str]:
    blob = f"{name} {desc} {section}".lower()
    tag_map = [
        ("mcp", ("mcp", "model context protocol")),
        ("a2a", ("a2a", "agent-to-agent", "agent2agent", "agent card")),
        ("llm", ("llm", "language model")),
        ("free-api", ("free tier", "free api", "free-tier", "no credit card")),
        ("router", ("router", "gateway", "proxy", "openai-compatible")),
        ("local", ("local", "ollama", "llama.cpp", "vllm", "gguf")),
        ("database", ("sql", "postgres", "mysql", "sqlite", "mongodb", "redis", "supabase", "database", "duckdb")),
        ("git", ("git", "github", "gitlab", "bitbucket")),
        ("browser", ("browser", "playwright", "puppeteer", "selenium", "chrome", "scraping", "crawl")),
        ("search", ("search", "rag", "vector", "embedding", "tavily", "brave", "exa")),
        ("cloud", ("aws", "gcp", "azure", "cloudflare", "kubernetes", "docker", "terraform", "vercel")),
        ("productivity", ("notion", "slack", "linear", "jira", "calendar", "gmail", "google workspace", "obsidian", "discord", "trello")),
        ("media", ("image", "video", "audio", "spotify", "figma", "youtube", "ffmpeg", "tts", "speech")),
        ("sdk", ("sdk", "client", "inspector", "cli", "host", "framework")),
        ("multi-agent", ("multi-agent", "swarm", "orchestration", "workflow", "crew")),
        ("evals", ("eval", "benchmark", "testing", "regression", "harness", "arena")),
        ("observability", ("observability", "tracing", "telemetry", "monitor", "opentelemetry", "logging")),
        ("security", ("security", "guardrail", "red-team", "injection", "owasp", "auth", "oauth", "sandbox", "firewall")),
        ("spec", ("spec", "specification", "paper", "arxiv", "course", "guide", "standard")),
    ]
    tags: list[str] = []
    for tag, kws in tag_map:
        if any(k in blob for k in kws):
            tags.append(tag)
        if len(tags) >= 5:
            break
    if not tags:
        if "MCP" in category:
            tags.append("mcp")
        elif "A2A" in category:
            tags.append("a2a")
        elif "Evaluation" in category:
            tags.append("evals")
        elif "Security" in category:
            tags.append("security")
        elif "Free" in category:
            tags.append("llm-api")
        elif "Specs" in category:
            tags.append("learning")
        else:
            tags.append("ai-agents")
    return tags[:5]


def classify_entry(name: str, url: str, desc: str, mode: str, section: str, default_category: str) -> str:
    blob = f"{name} {desc} {section} {url}".lower()

    if mode == "free_llm" or mode == "public_apis_ai":
        return "Free & Low-Cost LLM APIs / Routers"

    if mode == "mcp_clients":
        return "MCP Clients, Hosts, Inspector & SDKs"

    if mode == "a2a":
        if any(k in blob for k in ("spec", "specification", "paper", "guide", "docs", "tutorial", "course")):
            return "Official Specs, Papers & Learning Resources"
        return "Agent-to-Agent (A2A) & Multi-Agent Protocols"

    if mode == "mcp_servers":
        sec = section.lower()
        # Check if it's actually a client/SDK/inspector/spec
        if any(k in sec for k in ("client", "sdk", "framework", "inspector", "cli", "host")):
            return "MCP Clients, Hosts, Inspector & SDKs"
        if any(k in sec for k in ("security", "auth", "guardrail")):
            return "Agent Security, Guardrails & Red-Teaming"
        if any(k in sec for k in ("monitor", "observability", "eval", "tracing")):
            return "Evaluation, Benchmarks & Observability"
        # Split Core & Developer Tools vs Productivity, SaaS & Media
        prod_keywords = (
            "productivity", "communication", "chat", "slack", "notion", "google", "calendar",
            "gmail", "drive", "linear", "jira", "trello", "asana", "airtable", "hubspot",
            "salesforce", "stripe", "shopify", "finance", "crypto", "trading", "weather",
            "travel", "maps", "spotify", "music", "audio", "video", "image", "art", "design",
            "figma", "media", "social", "email", "crm", "marketing", "gaming", "obsidian",
            "apple", "notes", "todo", "customer", "support", "zendesk", "intercom", "cms",
            "wordpress", "cloudflare", "knowledge", "note",
        )
        if any(k in sec for k in prod_keywords) or any(k in blob for k in (
            "notion", "slack", "gmail", "google workspace", "google drive", "google calendar",
            "linear", "jira", "figma", "spotify", "obsidian", "airtable", "hubspot",
            "salesforce", "stripe", "trello", "asana", "cloudflare", "zendesk", "discord",
            "telegram", "whatsapp", "shopify", "wordpress", "youtube", "canva", "miro",
        )):
            return "MCP Servers — Productivity, SaaS & Media"
        return "MCP Servers — Core & Developer Tools"

    # General agent awesome-lists: route accurately across categories
    if any(k in blob for k in ("a2a", "agent-to-agent", "agent2agent", "agent card", "anp", "acp protocol")):
        return "Agent-to-Agent (A2A) & Multi-Agent Protocols"
    if any(k in blob for k in ("guardrail", "prompt injection", "red-team", "red team", "owasp", "agentdojo", "jailbreak", "llm security", "ai security", "safety filter")):
        return "Agent Security, Guardrails & Red-Teaming"
    if any(k in blob for k in ("eval", "benchmark", "observability", "tracing", "telemetry", "tau-bench", "swe-bench", "inspect ai", "langfuse", "phoenix", "helicone", "promptfoo", "deepeval", "ragas")):
        return "Evaluation, Benchmarks & Observability"
    if any(k in blob for k in ("arxiv.org", "deeplearning.ai", "w3.org", "course", "paper", "survey", "awesome-", "specification", "anthropic.com/engineering")):
        return "Official Specs, Papers & Learning Resources"
    if any(k in blob for k in ("ollama", "litellm", "openrouter", "vllm", "llama.cpp", "lm studio", "groq", "together ai", "free llm", "llm gateway", "llm router")):
        return "Free & Low-Cost LLM APIs / Routers"
    return default_category


def fetch_raw_markdown(session: requests.Session, repo: str, branch: str, file_path: str) -> tuple[str | None, str]:
    branches = [branch, "main", "master"]
    files = [file_path, file_path.lower()]
    seen = set()
    for br in branches:
        for fp in files:
            key = (br, fp)
            if key in seen:
                continue
            seen.add(key)
            url = f"https://raw.githubusercontent.com/{repo}/{br}/{fp}"
            try:
                r = session.get(url, timeout=20)
                if r.status_code == 200 and len(r.text) > 200:
                    return r.text, url
            except requests.RequestException:
                continue
    return None, f"https://github.com/{repo}"


def parse_markdown_entries(md: str, repo: str, mode: str, default_category: str) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    current_section = ""
    in_ai_section = mode != "public_apis_ai"

    for raw_line in md.splitlines():
        line = raw_line.strip()
        if not line:
            continue

        # Track headings
        heading_match = re.match(r"^(#{1,4})\s+(.+)$", line)
        if heading_match:
            sec = clean_name(heading_match.group(2))
            current_section = sec
            if mode == "public_apis_ai":
                in_ai_section = "machine learning" in sec.lower() or "artificial intelligence" in sec.lower()
            continue

        if not in_ai_section:
            continue

        # Skip TOC / contributing / license sections
        sec_low = current_section.lower()
        if any(skip in sec_low for skip in ("table of contents", "contents", "contributing", "license", "sponsors", "star history", "community", "acknowledg")):
            continue

        # Parse bullet list items: - [Name](url) - Description
        if line.startswith(("-", "*", "+")) and "](" in line:
            links = MD_LINK_RE.findall(line)
            if not links:
                continue
            name, url = links[0]
            canonical = canonicalize_url(url)
            if not canonical:
                continue
            # Extract text after the first link
            first_match = MD_LINK_RE.search(line)
            rest = line[first_match.end() :] if first_match else ""
            # Strip trailing secondary links if they look like badges/metadata
            desc = clean_text(rest)
            cname = clean_name(name)
            if not cname or len(cname) < 2 or not desc or len(desc) < 12:
                continue
            if cname.lower() in {"here", "link", "docs", "website", "github", "readme", "demo", "more", "source"}:
                continue
            cat = classify_entry(cname, canonical, desc, mode, current_section, default_category)
            entries.append(
                {
                    "name": cname,
                    "url": canonical,
                    "category": cat,
                    "description": desc,
                    "language": infer_language(f"{line} {current_section}"),
                    "license": "",
                    "tags": extract_tags(cname, desc, cat, current_section),
                    "source": repo,
                }
            )
            continue

        # Parse markdown tables: | [Name](url) | Description | ... |
        if line.startswith("|") and "](" in line and not set(line.replace("|", "").strip()) <= {"-", ":", " "}:
            cols = [c.strip() for c in line.strip("|").split("|")]
            if len(cols) < 2:
                continue
            links = MD_LINK_RE.findall(cols[0])
            if not links:
                continue
            name, url = links[0]
            canonical = canonicalize_url(url)
            if not canonical:
                continue
            desc = clean_text(cols[1])
            if len(desc) < 12 and len(cols) > 2:
                desc = clean_text(cols[2])
            cname = clean_name(name)
            if not cname or len(cname) < 2 or not desc or len(desc) < 12:
                continue
            cat = classify_entry(cname, canonical, desc, mode, current_section, default_category)
            entries.append(
                {
                    "name": cname,
                    "url": canonical,
                    "category": cat,
                    "description": desc,
                    "language": infer_language(line),
                    "license": "",
                    "tags": extract_tags(cname, desc, cat, current_section),
                    "source": repo,
                }
            )

    return entries


def search_github_repos(session: requests.Session, query: str, category: str, limit: int) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    url = "https://api.github.com/search/repositories"
    params = {"q": query, "sort": "stars", "order": "desc", "per_page": min(limit, 100)}
    try:
        r = session.get(url, params=params, timeout=20)
        if r.status_code != 200:
            print(f"[warn] GitHub search failed ({r.status_code}) for query: {query}", file=sys.stderr)
            return results
        items = r.json().get("items", [])
    except Exception as exc:
        print(f"[warn] GitHub search error for query '{query}': {exc}", file=sys.stderr)
        return results

    for item in items:
        if item.get("archived") or item.get("disabled"):
            continue
        html_url = item.get("html_url", "")
        canonical = canonicalize_url(html_url)
        if not canonical:
            continue
        raw_desc = item.get("description") or ""
        desc = clean_text(raw_desc)
        if len(desc) < 15:
            continue
        name = clean_name(item.get("name") or item.get("full_name", ""))
        if not name:
            continue
        lang = item.get("language") or ""
        lic = ""
        if isinstance(item.get("license"), dict):
            spdx = item["license"].get("spdx_id") or ""
            if spdx and spdx != "NOASSERTION":
                lic = spdx
        topics = [t.lower() for t in (item.get("topics") or [])[:5] if isinstance(t, str)]
        tags = topics or extract_tags(name, desc, category)
        results.append(
            {
                "name": name,
                "url": canonical,
                "category": category,
                "description": desc,
                "language": lang,
                "license": lic,
                "tags": tags[:5],
                "source": "github-search-api",
            }
        )
    return results


def main() -> int:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    token = get_gh_token()
    session = make_session(token)
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    sources_log: list[dict[str, Any]] = []
    seen_urls: set[str] = set()
    category_counts: dict[str, int] = {c: 0 for c in CATEGORIES}
    collected: list[dict[str, Any]] = []
    raw_total = 0

    def try_add(entry: dict[str, Any]) -> bool:
        nonlocal raw_total
        raw_total += 1
        url = entry["url"]
        cat = entry["category"]
        if url in seen_urls:
            return False
        if cat not in category_counts:
            return False
        if category_counts[cat] >= CATEGORY_CAPS[cat]:
            return False
        seen_urls.add(url)
        category_counts[cat] += 1
        collected.append(entry)
        return True

    # 1. Fetch & parse upstream awesome-lists
    for src in UPSTREAM_REPOS:
        repo = src["repo"]
        print(f"[collect] Fetching {repo} ...")
        md, raw_url = fetch_raw_markdown(session, repo, src["branch"], src["file"])
        if not md:
            print(f"[warn] Could not fetch {repo}", file=sys.stderr)
            sources_log.append(
                {
                    "name": repo,
                    "url": f"https://github.com/{repo}",
                    "raw_url": raw_url,
                    "license": src["license"],
                    "fetched_at": now_iso,
                    "status": "failed",
                    "entries_added": 0,
                }
            )
            continue
        parsed = parse_markdown_entries(md, repo, src["mode"], src["default_category"])
        if src["mode"] == "public_apis_ai":
            parsed = parsed[:25]
        added = sum(1 for e in parsed if try_add(e))
        print(f"  -> parsed {len(parsed)}, added {added} unique")
        sources_log.append(
            {
                "name": repo,
                "url": f"https://github.com/{repo}",
                "raw_url": raw_url,
                "license": src["license"],
                "fetched_at": now_iso,
                "status": "ok",
                "entries_parsed": len(parsed),
                "entries_added": added,
            }
        )

    # 2. Fetch high-starred repos via GitHub Search API to ensure strong depth across all 9 categories
    for query, category, limit in GITHUB_SEARCH_QUERIES:
        if category_counts[category] >= CATEGORY_CAPS[category]:
            continue
        print(f"[search] Querying GitHub for '{category}' ...")
        found = search_github_repos(session, query, category, limit)
        added = sum(1 for e in found if try_add(e))
        print(f"  -> found {len(found)}, added {added} unique")
        sources_log.append(
            {
                "name": f"GitHub Search: {category}",
                "url": "https://api.github.com/search/repositories",
                "query": query,
                "license": "Various (per repository)",
                "fetched_at": now_iso,
                "status": "ok",
                "entries_parsed": len(found),
                "entries_added": added,
            }
        )
        time.sleep(0.5)

    # Sort deterministically by category order then name
    cat_index = {c: i for i, c in enumerate(CATEGORIES)}
    collected.sort(key=lambda e: (cat_index[e["category"]], e["name"].lower(), e["url"]))

    ENTRIES_PATH.write_text(json.dumps(collected, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    SOURCES_PATH.write_text(
        json.dumps(
            {
                "generated_at": now_iso,
                "total_raw_candidates": raw_total,
                "total_unique_collected": len(collected),
                "category_counts": category_counts,
                "sources": sources_log,
            },
            indent=2,
            ensure_ascii=False,
        )
        + "\n",
        encoding="utf-8",
    )

    print(f"\n[done] Collected {len(collected)} unique entries from {raw_total} candidates.")
    for cat in CATEGORIES:
        print(f"  - {cat}: {category_counts[cat]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
