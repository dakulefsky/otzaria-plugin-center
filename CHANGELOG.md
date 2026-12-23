# Changelog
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
