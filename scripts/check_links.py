"""Weekly link and maintenance check. No network calls on pull requests."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path

import requests

from render import DATA, ROOT, validate

UA = "awesome-local-first-link-check/1.0 (+https://github.com/Onmaynec/awesome-local-first)"
TIMEOUT = (8, 15)


def classify_link(url, session=requests):
    try:
        # Some sites reject HEAD, and a 404 on HEAD alone isn't conclusive.
        with session.head(url, timeout=TIMEOUT, allow_redirects=True, headers={"User-Agent": UA}) as response:
            code = response.status_code
        if not 200 <= code < 400:
            with session.get(url, timeout=TIMEOUT, allow_redirects=True, stream=True,
                             headers={"User-Agent": UA}) as response:
                code = response.status_code
        if code in (404, 410):
            return "dead", str(code)
        if 200 <= code < 400:
            return "ok", str(code)
        return "unknown", str(code)
    except requests.RequestException as exc:
        return "unknown", type(exc).__name__


def github_metadata(repo, session=requests):
    headers = {"User-Agent": UA, "Accept": "application/vnd.github+json"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    try:
        r = session.get(f"https://api.github.com/repos/{repo}", headers=headers, timeout=TIMEOUT)
        if r.status_code != 200:
            return None, f"GitHub API {r.status_code}"
        info = r.json()
        pushed = datetime.fromisoformat(info["pushed_at"].replace("Z", "+00:00"))
        return {"archived": bool(info["archived"]), "pushed_at": pushed.isoformat()}, None
    except (requests.RequestException, ValueError, KeyError, TypeError) as exc:
        return None, f"GitHub API {type(exc).__name__}"


def update_entry(entry, now, session=requests):
    entry = dict(entry)
    previous = entry["status"]
    link, detail = classify_link(entry["url"], session)
    notes = []
    if link != "ok":
        notes.append(f"URL {link}: {detail}")
    # Reuse the last known metadata when GitHub is rate limited or unavailable.
    meta = entry.get("github")
    if repo := entry.get("repo"):
        fresh, error = github_metadata(repo, session)
        if fresh is not None:
            meta = fresh
            entry["github"] = meta
        else:
            notes.append(error)
    old_link = entry.get("link_state", "unchecked")
    entry["link_state"] = old_link if link == "unknown" else link
    if entry["link_state"] == "dead":
        status = "dead"
    elif entry["stage"] == "archived" or (meta and meta["archived"]):
        status = "archived"
    elif meta and now - datetime.fromisoformat(meta["pushed_at"]) > timedelta(days=365):
        status = "stale"
    elif link == "unknown" and previous == "dead":
        status = "dead"
    else:
        status = entry["stage"]
    entry["status"] = status
    if previous != status:
        notes.append(f"{previous} → {status}")
    if status in ("stale", "archived") and status != previous:
        notes.append(f"Review {status} classification")
    return entry, notes


def atomic_write(path, text):
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(text, encoding="utf-8")
    temp.replace(path)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--report", type=Path, default=ROOT / "report.md")
    parser.add_argument("--workers", type=int, default=6, choices=range(1, 13))
    args = parser.parse_args()
    data = validate(json.loads(args.data.read_text(encoding="utf-8")))
    now = datetime.now(timezone.utc)
    entries = []
    rows = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for entry, notes in pool.map(lambda e: update_entry(e, now), data["entries"]):
            entries.append(entry)
            if notes:
                rows.append(f"- {entry['name']} ({entry['url']}): " + "; ".join(notes))
    data["entries"] = entries
    validate(data)
    # A missing server response never erases a known status.
    atomic_write(args.data, json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    report = [
        "# Link check / Проверка ссылок", "",
        f"Checked / Проверено: {now.date().isoformat()} (UTC)",
        f"Entries / Записи: {len(entries)}",
        f"Findings / Замечания: {len(rows)}", "",
    ]
    report.extend(rows or ["No findings / Замечаний нет."])
    atomic_write(args.report, "\n".join(report) + "\n")
    print(f"Checked {len(entries)} links; {len(rows)} findings.")


if __name__ == "__main__":
    main()
