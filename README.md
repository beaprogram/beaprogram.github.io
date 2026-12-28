# Engineering Gallery

Personal portfolio of Arup Halder. Plain HTML, CSS and JavaScript with no build step, made for GitHub Pages.

## Run locally

From this folder:

```bash
python3 -m http.server 4173
```

Open http://localhost:4173

## Structure

| Path | What it holds |
| --- | --- |
| `index.html` | All page content, plus one `<template>` per case study near the end |
| `css/styles.css` | Design tokens at the top, then one block per section |
| `js/main.js` | Case study panel, mobile menu, current section highlight |
| `assets/img/` | Project artwork at 1600px and 800px, and the social card |
| `assets/media/` | DecisionRail walkthrough and its poster frame |
| `assets/fonts/` | Geist and Geist Mono, served locally (SIL Open Font License) |
| `artwork/` | Blender Python scripts that render the seven illustrations |
| `resume.pdf` | The file behind both Resume links |

## Common edits

- **Résumé:** replace `resume.pdf`, keeping the name.
- **Add a project:** copy an `<article>` and a `<template id="case-N">`. `data-open` in the article must match N, and N must follow the order on the page.
- **Project text:** edit the matching `<article>` for the gallery and `<template id="case-N">` for the panel.
- **Colours:** change the variables under `:root` in `css/styles.css`.

## Render the artwork again

```bash
cd artwork
pip install bpy
python3 decisionrail.py final
```

Each script writes a 1600 x 1000 PNG. Convert it to WebP before replacing the files in `assets/img/`. `dispatch.py` and `oceansight.py` also write overlay coordinates as JSON; the overlays themselves are inline SVG in `index.html`.

## Keep the numbers current

Every number comes from the README or results file of its project. Check them when a project changes:

- [DecisionRail](https://github.com/beaprogram/Decision-Rail#key-results)
- [Homebase](https://github.com/beaprogram/Homebase#key-results)
- [Dispatch Core](https://github.com/beaprogram/dispatch-core/blob/main/benchmarks/results/RESULTS.md)
- [OceanSight](https://github.com/beaprogram/OceanSight/blob/main/docs/RESULTS.md)
- [WireCheck](https://github.com/beaprogram/wirecheck-qa/blob/main/docs/evidence/phase7-performance-check.md)
- [HFX Connect](https://github.com/beaprogram/hfx-connect#key-results)
- [Agent Platform](https://github.com/beaprogram/agent-platform#tests)

## Publish

GitHub Pages serves the `main` branch from the root folder. A merge to `main` goes live within a few minutes.
