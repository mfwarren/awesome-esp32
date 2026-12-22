"""Refresh public repository facts. An unavailable API must not erase prior data."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import sys
from common import DATA, github, rows

def stats(d):
    return dict(stars=d['stargazers_count'], pushed=d['pushed_at'][:10],
                created=d['created_at'][:10], archived=d['archived'],
                checked=datetime.now(timezone.utc).date().isoformat())

def fetch(repo):
    try:
        return repo, stats(github('repos/' + repo))
    except Exception as exc:
        print('::warning::Could not update', repo, type(exc).__name__)
        return repo, None

if __name__ == '__main__':
    file = DATA / 'stats.json'
    old = json.loads(file.read_text()) if file.exists() else {}
    repos = [p['repo'] for p in rows('projects')]
    with ThreadPoolExecutor(max_workers=4) as pool:
        fresh = {k:v for k,v in pool.map(fetch, repos) if v}
    print(f'Refreshed {len(fresh)} of {len(repos)} entries')
    if not fresh:
        sys.exit('No repositories responded')
    merged = old | fresh
    file.write_text(json.dumps({k:merged[k] for k in sorted(repos) if k in merged},indent=2)+'\n')
