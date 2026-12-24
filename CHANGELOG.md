# Changelog
## 0.3.0 (unreleased)
- One install at a time; recheck installed state before and after; self-update runs last in Update All.
- Install/update via plugin.requestInstall with result tracking; success only after listInstalled shows the version.
- Match installed plugins by pluginUid; skip updates for development installs.
- New uses publishedAt only. Image field `image` first.
- Popular: top 3 on home, vertical top 12 in tab.
- Snapshot: 19:17 UTC, one request per day, 503 skips the day.
- Platform filtering, compatible version in preview, Hebrew status, recently updated filter, clear filters, narrow nav, rebase before snapshot push.

## 0.2.20
- "New" also checks first-seen dates from snapshots.
- Trending says when nothing is rising.
## 0.2.19
- 30-day trending with a week/month switch; weekly ranking rewards acceleration.
- Update All, one confirmation at a time, stopping at the first unverified update.
- Compact popular list and shorter cards.
## 0.2.18
- Cards open the preview directly; the separate preview button is gone.
- Popular is a compact numbered list.
- Messages appear at the bottom of the screen; loading state; clear button on empty results.
- Topic filter removed from the home page (still under All plugins).
## 0.2.17
- My Plugins no longer crashes on an empty entry in the installed list.
- Focus stays inside the preview while its install button updates.
## 0.2.16
- Search ignores niqqud and quote marks.
- A canceled install frees the button after 5s; an open preview updates its button.
- Focus returns to the card after closing a preview.
- No offline claim without catalog data; a selected topic can always be cleared; clearer empty My Plugins.
## 0.2.15
- My Plugins lists updates first.
- Focus and scroll survive background refreshes.
- Fixed clipped home tab in narrow windows and the unstyled preview button; shorter header.
- Added build workflow; no 60s wait when an install cannot be verified.
## 0.2.14
- Added app.info.read (needed for app.getInfo and plugin.listInstalled).
- Trending section from daily download snapshots; raw.githubusercontent.com added to the allowlist.
## 0.2.13 (checkpoint toward 0.3.0)
- Daily picks: always three distinct, equal turns, local date; three static cards replace the carousel.
- "All plugins" opens unfiltered; ranges, topics and search now combine; filters reset between tabs.
- Home shows the top 12.
- Install is reported as done only after listInstalled shows the new version.
- My Plugins shows installed version and update status.
- Logos try every image field; screenshots are not cropped.
- Catalog fetch no longer waits for the installed list.
