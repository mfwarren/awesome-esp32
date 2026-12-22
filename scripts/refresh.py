"""Refresh public repository facts. An unavailable API must not erase prior data."""

import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta

from common import DATA, ROOT, github, rows


def stats(d):
    return {
        "stars": d["stargazers_count"],
        "pushed": d["pushed_at"][:10],
        "created": d["created_at"][:10],
        "archived": d["archived"],
        "checked": datetime.now(UTC).date().isoformat(),
    }


def fetch(repo):
    try:
        return repo, stats(github("repos/" + repo))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("::warning::Could not update", repo, type(exc).__name__)
        return repo, None


def weekly_change(fresh, history, today):
    """Only compare observations exactly seven UTC dates apart."""
    previous = history.get((today - timedelta(days=7)).isoformat(), {})
    current = history.setdefault(today.isoformat(), {})
    for repo, values in fresh.items():
        current[repo] = values["stars"]
        if repo in previous:
            values["week"] = values["stars"] - previous[repo]
    cutoff = (today - timedelta(days=7)).isoformat()
    return {day: counts for day, counts in history.items() if day >= cutoff}


if __name__ == "__main__":
    file = DATA / "stats.json"
    old = json.loads(file.read_text()) if file.exists() else {}
    repos = [p["repo"] for p in rows("projects")]
    with ThreadPoolExecutor(max_workers=4) as pool:
        fresh = {k: v for k, v in pool.map(fetch, repos) if v}
    print(f"Refreshed {len(fresh)} of {len(repos)} entries")
    if not fresh:
        sys.exit("No repositories responded")
    history_path = ROOT / ".history" / "stars.json"
    history_path.parent.mkdir(exist_ok=True)
    history = json.loads(history_path.read_text()) if history_path.exists() else {}
    history = weekly_change(fresh, history, datetime.now(UTC).date())
    history_path.write_text(json.dumps(history))
    for stale in old.values():
        stale.pop("week", None)
    merged = old | fresh
    file.write_text(
        json.dumps({k: merged[k] for k in sorted(repos) if k in merged}, indent=2)
        + "\n"
    )
