"""IndexSentinel GitHub Action: check live URLs after deploy, fail on SEO regressions."""

import json
import os
import sys
import urllib.error
import urllib.request

RANK = {"low": 1, "medium": 2, "high": 3, "critical": 4}
api = os.environ.get("IS_API", "https://indexsentinelapp.com").rstrip("/")
fail_on = os.environ.get("IS_FAIL_ON", "high").strip().lower()
urls = [u for u in os.environ.get("IS_URLS", "").split() if u.startswith(("http://", "https://"))][:5]
threshold = RANK.get(fail_on, 99)  # "never" -> never fail

if not urls:
    print("::error::No valid http(s) URLs in 'urls' input.")
    sys.exit(1)

failing = 0
worst = "clean"
checked = 0
summary = ["## IndexSentinel SEO check", "", "| URL | Status | Issues |", "|---|---|---|"]
for url in urls:
    req = urllib.request.Request(
        f"{api}/api/public/scan?utm_source=github_action&utm_medium=ci",
        data=json.dumps({"url": url}).encode(),
        headers={"Content-Type": "application/json", "User-Agent": "indexsentinel-github-action/1.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as exc:
        msg = "rate limit reached (free endpoint: 10 checks/hour)" if exc.code == 429 else f"HTTP {exc.code}"
        print(f"::warning::{url}: {msg}")
        summary.append(f"| {url} | skipped | {msg} |")
        continue
    except Exception as exc:  # network errors never fail the build
        print(f"::warning::{url}: {type(exc).__name__}")
        summary.append(f"| {url} | skipped | {type(exc).__name__} |")
        continue
    checked += 1
    incidents = data.get("incidents") or []
    bad = [i for i in incidents if RANK.get(str(i.get("severity", "")).lower(), 0) >= threshold]
    for i in incidents:
        level = "error" if i in bad else "warning"
        print(f"::{level}::{url}: [{i.get('severity')}] {i.get('code')}: {i.get('message')}")
    failing += len(bad)
    if incidents:
        worst = "incident"
    issues = "<br>".join(f"{i.get('severity')}: {i.get('code')}" for i in incidents) or "none"
    summary.append(f"| {url} | {data.get('status', '?')} | {issues} |")

if checked < len(urls):
    print(f"::warning::Only {checked} of {len(urls)} URLs were checked.")
    if worst == "clean":
        worst = "partial" if checked else "skipped"

summary += ["", f"Continuous monitoring and white-label client reports: {api}/?utm_source=github_action&utm_medium=summary"]
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
        fh.write("\n".join(summary) + "\n")
if os.environ.get("GITHUB_OUTPUT"):
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as fh:
        fh.write(f"status={worst}\nincidents={failing}\n")
print("\n".join(summary))
sys.exit(1 if failing else 0)
