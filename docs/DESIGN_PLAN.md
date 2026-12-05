# Design & asset plan (Phase 2)

**Constraint set:** GitHub renders Markdown + sanitised HTML + images only. No JS, no custom CSS, SVGs load through the image proxy (no scripts, no external resources). SMIL and CSS animation *inside* an SVG used as `<img>` are supported by browsers, so animation = animated SVG.

| Principle | Decision |
|---|---|
| Theme safety | Every SVG paints its own background, so it reads on GitHub light and dark. Only the snake swaps via `<picture>`. |
| Palette | ocean `#0b2a4a`, midnight `#03070f`, cream `#f1e4c3`, gold `#f2b632`, parchment `#d9c29a`/brown, Zoro green `#3f9f4e`, Sanji flame `#3aa7ff`, Luffy red `#d73a2f` |
| Type | Serif stack (Palatino / Book Antiqua / Georgia) with `textLength` on key titles so layout is stable on every OS. No web fonts, so nothing to block. |
| Characters | Original symbolic fan-art compositions (hat, swords, flame, fork, tangerine, goggles, etc.) rather than reproductions of official art. |
| Scene GIFs | Not bundled: no reliably licensed source. Replaced by 15 original animated SVG scenes. `assets/external/` + `manifest.json` document how to add your own. |
| Weight | 76 SVGs, ~0.5 MB total; the largest is ~29 KB. No raster images. |
| Navigation | One decorative map SVG + eight clickable tile images using `<a href="#id">` to `<h2 id>` anchors (GitHub supports these). |
| Mobile | Full-width images use `width="100%"`; small items (fruits) flow inline at 23%; 2-column tables only where text stays legible. |
| Data honesty | Bounty board is generated from the GitHub API; the unknown values are shown as an em dash until synced. |

Section flow: Hero → Map/nav → Captain (Luffy) → Skills (Zoro) → Fruits → Missions (Sanji) → Crew → Scenes → Bounty → Voyage log → Treasure room.
