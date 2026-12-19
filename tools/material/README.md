# Prompt Desk: Material 3 view

`material.html` is a second page inside the Prompt Desk artifact on claude.ai. It shares
the same code and drafts as `index.html` and only changes the skin. It is generated, never
edited by hand. Regenerate it every time Prompt Desk's `index.html` changes.

    # one-time: npm i @material/web@2.5.0 @material/material-color-utilities esbuild @material-symbols/svg-400
    npx esbuild mwc-entry.js --bundle --minify --format=iife --legal-comments=eof --outfile=material-web-2.5.0.js
    python3 make_material.py index.html m3-tokens.json node_modules/@material-symbols/svg-400/rounded > material.html
    # publish index.html, material.html and vendor/material-web-2.5.0.js to the artifact

- Components: Material Web 2.5.0 (Apache-2.0). Upstream is in maintenance mode, so the version is pinned.
- Colours: tonal-spot scheme from seed #3b6a7a at contrast level 0.25 (`m3-tokens.mjs`, bundle it
  with esbuild before running it under node). Body text is about 16:1 in light and dark modes.
- Icons: Material Symbols Rounded (Apache-2.0). Manuscript font stays Literata.
- The GitHub Writing app does not include this view; `port_writing.py` removes its link.
