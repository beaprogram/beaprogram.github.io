# Arup Halder portfolio

Personal portfolio, published with GitHub Pages at <https://beaprogram.github.io/>.

It is plain HTML, CSS and a small amount of JavaScript. There is no framework, package manager or build step. What is in this folder is exactly what gets published.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | All page content. |
| `styles.css` | Layout, colours, typography and responsive rules. |
| `script.js` | Mobile navigation menu, and the viewer for enlarged screenshots and the demo video. Without it, those links open the files directly. |
| `fonts/` | Schibsted Grotesk, Latin characters, under the SIL Open Font License (`OFL.txt`). |
| `media/` | Project screenshots, the DecisionRail walkthrough video, and `social-card.png` for link previews. |
| `favicon.svg` | Browser tab icon. |
| `resume.pdf` | The résumé. The page does not link to it at the moment, but it stays reachable at `/resume.pdf`. |
| `.nojekyll` | Empty file that tells GitHub Pages to publish the files as they are. Do not delete it. |

## Preview locally

From this folder, run a web server and open <http://127.0.0.1:8000>:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Before publishing a change, check:

- The page at desktop width and at 390 px.
- The Tab key reaches every link and button in order, with a visible focus ring.
- At phone width, the Menu button opens the navigation and Escape closes it.
- Each Enlarge link, the video and the Homebase walkthrough open, and Escape closes them.
- With JavaScript disabled, all content and navigation links are still visible.
- No em dashes: `perl -CSD -ne 'print "$.: $_" if /\x{2014}/' index.html` prints nothing.

## Rules for content

- **Every number needs a public source** in the project's repository, and its context: how many, on what data, on which machine.
- **Every project states its limits.**
- Orange marks a fault, such as an outage or a failed test. Do not use it as decoration.
- Show only images you have the right to publish. The OceanSight photo is from NOAA and in the public domain. The TrashCan dataset images are not cleared for publication.

Numbers to check when a project changes:

| Number | Source |
| --- | --- |
| DecisionRail outage chart | [Recorded backlog](https://github.com/beaprogram/Decision-Rail/blob/main/benchmark/results/spread-25-repoutage-20260913T160905Z.backlog.tsv). The chart is an SVG inside `index.html`, once for wide and once for narrow screens. Second 0 is the `broker_stop` marker. [`run.sh`](https://github.com/beaprogram/Decision-Rail/blob/main/benchmark/run.sh) writes it before the stop command, waits 25 seconds after the stop, starts Kafka again and marks it reachable when it answers, which was 36 seconds after the first marker |
| DecisionRail retries and test count | [README, key results](https://github.com/beaprogram/Decision-Rail#key-results) |
| OceanSight score and size | [Results](https://github.com/beaprogram/OceanSight/blob/main/docs/RESULTS.md) |
| Homebase retrieval | [Evaluation](https://github.com/beaprogram/Homebase/blob/main/ai-service/eval/README.md) |
| Homebase test count | [README, key results](https://github.com/beaprogram/Homebase#key-results) |
| WireCheck table | [Planted-fault check](https://github.com/beaprogram/wirecheck-qa/blob/main/docs/evidence/phase7-performance-check.md) |
| HFX Connect test count | [README, key results](https://github.com/beaprogram/hfx-connect#key-results) |

## Add or change a project

Each project is one `article` between a `PROJECT START` and a `PROJECT END` comment in `index.html`. Copy an existing one, give it a new `id`, and change that `id` in both places (`id` and `aria-labelledby`).

- **With an image:** copy OceanSight. Export the screenshot as WebP at 1440 and 720 pixels wide, write an `alt` text that says what it shows, and a `data-caption` for the enlarged view.
- **Homebase** has a walkthrough instead of a live demo link, because the hosted version often fails after it has been idle. Steps 2 and 3 of the walkthrough are in `data-steps`.
- **Without an image:** copy HFX Connect, which sits in the two-column `pair`.
- Links with the same text need a `visually-hidden` part that names the project.

## Publish

GitHub Pages serves the `main` branch from the root folder. A merge to `main` goes live within a few minutes.
