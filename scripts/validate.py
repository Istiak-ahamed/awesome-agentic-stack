#!/usr/bin/env python3
"""
Validate data/entries.json schema, canonical URL uniqueness, category allowlist,
and perform fast concurrent HTTP HEAD/GET link checks to quarantine dead links.
"""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import requests

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
ENTRIES_PATH = DATA_DIR / "entries.json"
DEAD_LINKS_PATH = DATA_DIR / "dead_links.json"

REQUIRED_FIELDS = ("name", "url", "category", "description", "language", "license", "tags", "source")

ALLOWED_CATEGORIES = {
    "Free & Low-Cost LLM APIs / Routers",
    "MCP Servers — Core & Developer Tools",
    "MCP Servers — Productivity, SaaS & Media",
    "MCP Clients, Hosts, Inspector & SDKs",
    "Agent-to-Agent (A2A) & Multi-Agent Protocols",
    "Agent Frameworks & Orchestration",
    "Evaluation, Benchmarks & Observability",
    "Agent Security, Guardrails & Red-Teaming",
    "Official Specs, Papers & Learning Resources",
}


def canonical_key(url: str) -> str:
    parsed = urlparse(url.strip())
    host = (parsed.hostname or "").lower()
    if host.startswith("www."):
        host = host[4:]
    path = (parsed.path or "").rstrip("/")
    return f"https://{host}{path}"


def validate_schema(entries: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    seen: set[str] = set()
    for idx, entry in enumerate(entries):
        if not isinstance(entry, dict):
            errors.append(f"[{idx}] Entry is not an object")
            continue
        for field in REQUIRED_FIELDS:
            if field not in entry:
                errors.append(f"[{idx}] Missing field '{field}'")
        name = entry.get("name", "")
        url = entry.get("url", "")
        cat = entry.get("category", "")
        desc = entry.get("description", "")
        tags = entry.get("tags", [])

        if not isinstance(name, str) or not name.strip():
            errors.append(f"[{idx}] Invalid or empty name")
        if not isinstance(url, str) or not url.startswith("https://"):
            errors.append(f"[{idx}] URL must start with https://: {url!r}")
        else:
            key = canonical_key(url)
            if key in seen:
                errors.append(f"[{idx}] Duplicate canonical URL: {url}")
            seen.add(key)
        if cat not in ALLOWED_CATEGORIES:
            errors.append(f"[{idx}] Invalid category: {cat!r}")
        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"[{idx}] Empty description for {name!r}")
        elif len(desc) > 160:
            errors.append(f"[{idx}] Description too long ({len(desc)} chars) for {name!r}")
        if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
            errors.append(f"[{idx}] tags must be a list of strings for {name!r}")
    return errors


def check_url(url: str, timeout: float) -> tuple[str, bool, str]:
    """
    Return (url, is_dead, reason).
    Only marks clearly dead links (HTTP 404, 410, or DNS/NXDOMAIN errors) as dead.
    Rate limits (429), bot-protection (403), or transient timeouts are preserved.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; awesome-agentic-stack-validator/1.0; +https://github.com/Istiak-ahamed/awesome-agentic-stack)",
        "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
    }
    try:
        r = requests.head(url, headers=headers, timeout=timeout, allow_redirects=True)
        if r.status_code in (404, 410):
            # Confirm with GET (some servers return 404 on HEAD only)
            g = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True, stream=True)
            g.close()
            if g.status_code in (404, 410):
                return url, True, f"HTTP {g.status_code}"
            return url, False, f"HTTP {g.status_code}"
        if r.status_code == 405:
            g = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True, stream=True)
            g.close()
            if g.status_code in (404, 410):
                return url, True, f"HTTP {g.status_code}"
            return url, False, f"HTTP {g.status_code}"
        return url, False, f"HTTP {r.status_code}"
    except requests.exceptions.ConnectionError as exc:
        msg = str(exc).lower()
        if any(k in msg for k in ("name or service not known", "getaddrinfo failed", "nodename nor servname", "nxdomain", "failed to resolve")):
            return url, True, "DNS_NXDOMAIN"
        return url, False, f"CONN_WARN: {type(exc).__name__}"
    except requests.exceptions.Timeout:
        return url, False, "TIMEOUT_WARN"
    except requests.RequestException as exc:
        return url, False, f"REQ_WARN: {type(exc).__name__}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate awesome-agentic-stack entries.")
    parser.add_argument("--skip-network", action="store_true", help="Skip live HTTP link checks.")
    parser.add_argument("--dry-run", action="store_true", help="Report dead links without modifying data/entries.json.")
    parser.add_argument("--max-workers", type=int, default=20, help="Concurrent HTTP workers (default: 20).")
    parser.add_argument("--timeout", type=float, default=8.0, help="Per-request timeout in seconds (default: 8.0).")
    args = parser.parse_args()

    if not ENTRIES_PATH.exists():
        print(f"[error] {ENTRIES_PATH} not found.", file=sys.stderr)
        return 1

    entries: list[dict[str, Any]] = json.loads(ENTRIES_PATH.read_text(encoding="utf-8"))
    errors = validate_schema(entries)
    if errors:
        print(f"[error] Schema validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors[:30]:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"[ok] Schema valid for {len(entries)} entries (0 duplicates, 0 format errors).")

    if args.skip_network:
        return 0

    print(f"[net] Running concurrent link checks ({args.max_workers} workers, {args.timeout}s timeout)...")
    dead_map: dict[str, str] = {}
    checked = 0
    total = len(entries)

    with ThreadPoolExecutor(max_workers=args.max_workers) as pool:
        future_map = {pool.submit(check_url, e["url"], args.timeout): e for e in entries}
        for fut in as_completed(future_map):
            url, is_dead, reason = fut.result()
            checked += 1
            if is_dead:
                dead_map[url] = reason
            if checked % 100 == 0 or checked == total:
                print(f"  ... checked {checked}/{total} (dead so far: {len(dead_map)})")

    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    alive_entries: list[dict[str, Any]] = []
    dead_records: list[dict[str, Any]] = []

    for e in entries:
        if e["url"] in dead_map:
            rec = dict(e)
            rec["dead_reason"] = dead_map[e["url"]]
            rec["checked_at"] = now_iso
            dead_records.append(rec)
        else:
            alive_entries.append(e)

    print(f"[net] Complete: {len(alive_entries)} alive, {len(dead_records)} dead quarantined.")

    if not args.dry_run:
        ENTRIES_PATH.write_text(json.dumps(alive_entries, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        # Merge with existing dead_links.json if present
        existing_dead: list[dict[str, Any]] = []
        if DEAD_LINKS_PATH.exists():
            try:
                existing_dead = json.loads(DEAD_LINKS_PATH.read_text(encoding="utf-8"))
            except Exception:
                existing_dead = []
        seen_dead = {d.get("url") for d in existing_dead if isinstance(d, dict)}
        for rec in dead_records:
            if rec["url"] not in seen_dead:
                existing_dead.append(rec)
                seen_dead.add(rec["url"])
        DEAD_LINKS_PATH.write_text(json.dumps(existing_dead, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
