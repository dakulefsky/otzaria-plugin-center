# Handoff
Test: `node --test tests/logic.test.js`, `python3 tests/smoke.py` (mocked Otzaria, not real integration).
Package: `zip -r plugin-center.otzplugin manifest.json index.html app.js style.css`
## Open
- Trending needs a public repo and daily Action runs; 7-day only (no 30-day or acceleration).
- listInstalled item fields are unverified.
- Verify requestInstall parameters, catalog manifestId/originalDate, and image hosts against live data.
- Not built: 30-day trending, update all, compatibility/disabled states, redesign, CI, official validator run.
