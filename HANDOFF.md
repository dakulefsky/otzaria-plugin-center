# Handoff
Test: `node --test tests/logic.test.js`, `python3 tests/smoke.py` (mocked Otzaria, not real integration).
Package: `zip -r plugin-center.otzplugin manifest.json index.html app.js style.css`
## Open
- manifest.json declares no plugin list/install permission. Take exact names from API_REFERENCE.md.
- Verify requestInstall parameters, catalog manifestId/originalDate, and image hosts against live data.
- Not built: trending snapshots, update all, compatibility/disabled states, redesign, CI, official validator run.
