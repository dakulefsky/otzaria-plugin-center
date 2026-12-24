# Handoff
Test: `node --test tests/logic.test.js`. Do not publish without approval.
## Verified from source (otzaria cd57834, otzaria-plugins-store)
- requestInstall: any plugin, app.info.read, https otzaria.org URLs only. Returns dispatch only.
- Catalog ID field is pluginUid; dates publishedAt / fileUpdatedAt.
## Open
- Real Otzaria install/update untested; cause of the load error not reproduced.
- Live catalog schema and first real snapshot unverified.
- Trending rules not reviewed; recent-file-updates view (fileUpdatedAt) not built.
- Design pass, categories, niqqud search, performance, older Python tests not reviewed.
