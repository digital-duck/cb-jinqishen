# Scripts

Run from the repo root. Python scripts need the `spl123` conda environment.
To generate chapter content, follow [README-test_gen.md](README-test_gen.md).

## Chapters and content

| Script | What it does | Usage |
|---|---|---|
| `check_chapters.py` | Checks chapter graphs: no cycles, one capstone that every node leads to, correct tiers, English and Chinese labels | `python scripts/check_chapters.py [graph.yaml ...]` |
| `concept_graph.py` | Renders `graph.html` from a `graph.yaml`; also inspects, converts and exports graphs | `python scripts/concept_graph.py --domain <graph.yaml> visualize --format html --output <graph.html>` |
| `batch_generate.py` | Generates chapter content with SPL and an LLM; `status` shows what is done | `python scripts/batch_generate.py --domain <id> --level college --language zh` |
| `build_super_graph.py` | Optional: merges all chapter graphs into `public/domains/graph.yaml`. The app does not use the result | `python scripts/build_super_graph.py` |

## Languages

| Script | What it does | Usage |
|---|---|---|
| `apply_content_locale.py` | Copies chapter names and concept labels from `locales/content.yaml` into `catalog.json` and the graphs | `python scripts/apply_content_locale.py [--dry-run]` |
| `check_i18n.py` | Reports missing or broken translations | `python scripts/check_i18n.py [--strict]` |
| `translate_locale.py` | Drafts a new language with an LLM, for human review | `python scripts/translate_locale.py --file ui --lang ja --name 日本語` |

## Web app

| Script | What it does | Usage |
|---|---|---|
| `start-api.sh` | Starts the local backend behind the app's Generate and Export PDF buttons | `bash scripts/start-api.sh` |
| `test_mobile.mjs` | Checks the phone layout, offline reading and notes in Chromium, on the built site | `npm run test:mobile`, or `node scripts/test_mobile.mjs <part>` on the current `dist/` |
| `html2pdf.js` | Prints a generated page to PDF; called by the backend | `node scripts/html2pdf.js --input <html> --output <pdf>` |

## Shared modules (imported, not run)

| Module | What it does |
|---|---|
| `catalog_lock.py` | The only code that writes `catalog.json`, with locking |
| `level_style.py` | Maps a content level to a writing style |
| `vite-site.mjs` | Build step: bundles MathJax, Mermaid and vis-network, and writes the service worker |

## Archived

In `archive/scripts/`. They find the repo from their own location, so move one back to
`scripts/` before running it.

| Script | Why archived |
|---|---|
| `batch_gen_domains.py` | Replaced by `batch_generate.py`, which takes chapter ranges and resumes |
| `test_batch_generate.sh` | Broken: ignores the level and writes to the wrong folder |
| `sync_from_press.py` | Imports textbook chapters from concept-book-press |
| `sync_from_spl.sh` | Copies graphs from SPL.py; this repo's graphs are written by hand |
| `init-app.sh` | One-time setup for a new app made from the template |
