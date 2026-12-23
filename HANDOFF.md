# Handoff
Test: `node --test tests/logic.test.js`, `python3 tests/smoke.py` (mocked Otzaria, not real integration).
Package: `zip -r plugin-center.otzplugin manifest.json index.html app.js style.css`
## Open
- Trending needs a public repo and daily Action runs.
- listInstalled item fields are unverified.
- Verify requestInstall parameters, catalog manifestId/originalDate, and image hosts against live data.
- Not built: compatibility/disabled states. Real Otzaria integration untested.
