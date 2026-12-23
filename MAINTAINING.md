# Running the directory

Python 3.11+ and the standard library are sufficient. The tracked catalog lives in `data/`. Edit the source files and regenerate the README and site.

```sh
python3 scripts/build.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8147 --bind 127.0.0.1 --directory public
```

Preview at http://localhost:8147/. The build replaces the generated `public/` directory. The site needs no application server or analytics. Search, saved projects and filtering run in the browser. Search URLs are shareable. Bookmarks are local to each browser.

## Daily review

1. Open [Daily discovery](https://github.com/mfwarren/awesome-esp32/actions/workflows/discover.yml) and select the newest successful run. Check the source counts and warnings. The summary contains leads and the review artifact contains Markdown and JSON for 30 days. Public Actions reports are visible to others. Treat every link as untrusted.
2. Review the project README, evidence, board version and caveats. Check the license before reusing anything. A lead never writes to the catalog.
3. Add selected entries following [the contribution guide](CONTRIBUTING.md). Merge to main to update the directory.

Discovery runs at 11:17 UTC. It checks three GitHub queries, Hacker News, Hackaday, CNX Software and the public Product Hunt feed. It searches a rolling three-day window where data is available. Results are bounded and feeds may omit posts. It excludes catalog repositories and suppresses previously seen URLs for 90 days when the Actions cache survives. Cache eviction may cause repeats. Failures are reported per feed. Run manually from Actions to retry.

The optional [X recent search](https://docs.x.com/x-api/posts/search-posts-recent) runs only with the Actions secret `X_BEARER_TOKEN`. Confirm API access and usage costs before enabling it. Without a token the report provides a manual X search link. No X credentials belong in the catalog.

[Build and deploy](https://github.com/mfwarren/awesome-esp32/actions/workflows/pages.yml) runs at 11:43 UTC and on main pushes. It refreshes GitHub metadata during deployment. The weekly star sort appears once the Actions cache holds snapshots seven days apart. Missing comparisons are marked with a dash. The committed snapshot supports offline builds. A partial refresh keeps the snapshot for failed entries. A complete API failure leaves the previously deployed site in place. Pull requests only run offline checks. Both workflows support manual dispatch. GitHub may [disable schedules after 60 days of repository inactivity](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule).

## Local refresh

With GitHub CLI authentication, use `GITHUB_TOKEN="$(gh auth token)" python3 scripts/discover.py` to write local review files in `discovery/`. The seen cache is in `.scout/`. Use `GITHUB_TOKEN="$(gh auth token)" python3 scripts/refresh.py` to update the tracked snapshot. On macOS installations with missing Python root certificates, set `SSL_CERT_FILE=/etc/ssl/cert.pem` for those commands.

## Chip guide

Edit `data/chips.psv` to update silicon specifications, kit names and purchase notes. Compare each entry to the current Espressif datasheet. Use maximum main CPU speed, main SRAM in KB, maximum GPIO count across packages and the radio capabilities of the chip alone. Use `None` for USB OTG on chips with only a serial programming port. PSRAM support describes a capability, so also check the exact module suffix.

Each row of `data/builds.psv` defines one general project goal. List suitable chip IDs in preference order. The first goal covers every family. Named builds come from `data/projects.psv` and keep the listed chip order and parts. The picker filters on all required features before suggesting up to four options. The table and the picker both use the same chip records. To check the browser behavior, try `chips.html?build=mesh&need=wifi` and then select 5 GHz Wi-Fi. The recommendation should change from C6 to C5. Add programmable USB to check the no-match state.
