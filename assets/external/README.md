# External / user-supplied artwork

The profile ships **without** any third-party anime images, GIFs or clips: every scene is an original SVG.

If you want to add official-looking GIFs or art of your own:

1. Only use files you created, or that you have explicit permission or a licence to use. Do not download or redistribute anime episodes or clips.
2. Drop the file here (keep GIFs under ~3 MB; GitHub proxies images and large files load slowly on mobile).
3. Add an entry to `../manifest.json` under `externalAssets` (see `externalAssetTemplate`).
4. Reference it from the README with a repo-relative path and real alt text, e.g.
   `<img src="assets/external/my-scene.gif" width="100%" alt="Describe the scene">`
5. Run `python3 scripts/validate.py`.
