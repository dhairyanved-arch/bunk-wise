# Publishing an update

The app is live at <https://dhairyanved-arch.github.io/bunk-wise/>. GitHub Pages serves it from the `gh-pages` branch, which is a copy of the `site/` folder.

1. Change the `CACHE` name in `tools/make_site.py`, so phones pick up the new version.
2. Rebuild:

   ```bash
   python3 tools/build.py && python3 tools/make_site.py
   ```

3. Commit the changes and push `main` as usual.
4. Publish the `site/` folder:

   ```bash
   git subtree push --prefix site origin gh-pages
   ```

The live page updates a minute or two later.

## Keep the address the same

Everyone's data is stored in their own browser under this address. If the address changes (a new repository name, a new username or another host), their data stays behind at the old one. They would have to move it themselves with a backup file or link.
