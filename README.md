# ConceptBooks - Food, Breath, Chant - 精气神三级概念微书

Bilingual (EN/ZH) declarative concept-graph micro-books mapping the **East–West Trinity** across **Body (`精`)**, **Breath-Mind (`气` — Energy & Information)**, and **Spirit / Awareness (`神`)**.

Each micro-book compiles independently via SPL with no forced reading order. Just like *三级* in HSK proficiency, these are **three degrees of refinement and resolution**—not rigid floors stacked on top of one another. Together they form a mutually reinforcing daily loop.

## The East–West Trinity

Both Eastern cultivation and Western thought describe human vitality through three complementary tiers:

- **`精` ↔ Body (Material / Physical):** Substrate, food, digestion, cellular repair, and physical reserve (`books/jing-food`).
- **`气` ↔ Mind–Body Interface / Breath & Energy:** The active bridge—respiration, movement (*Ba Duan Jin*), circulation, and nervous-system pacing—both **physical** and **informational**, where daily habit shapes mental state (`books/qi-breath-form`).
- **`神` ↔ Spirit / Awareness:** Clarity, stillness, presence, and relational unity—accessible religiously or secularly via breath counting (`books/shen-mind`).

## The Universal Story: From Grain to Spirit (酿酒与炼神)

Every civilization learned how to turn simple food into something subtle: grapes or rice, given time and warmth, ferment and transform—and when distilled, the rising vapor condenses into what English literally calls **"spirit"** (*aqua vitae*, the "water of life").

Medieval Western alchemists chose the word *spirit* (from Latin *spiritus*, "breath") because the invisible vapor leaving the still looked like breath leaving a body. Centuries earlier, Daoist *neidan* (内丹) used the exact same metaphor:

- **Grape or Rice (`精` · Body):** Dense, nourishing material substrate.
- **Fermentation & Heat (`气` · Breath-Mind):** Transformation in motion—both energetic and informational.
- **Distilled Spirit (`神` · Spirit):** Subtle, clear, penetrating awareness.

Good spirit comes from good grain, steady heat, and unhurried distillation. Start with any tier, practice a little each day, and let habit do the quiet work.


## Quick start

### 0. Register with OpenSpec-Store

```bash
openspec-store register ~/projects/digital-duck/cb-jinqishen --id jinqishen --store ~/openspec/graph-store
```


### 1. Frontend only (read-only — no book generation)

```bash
npm install
npm run dev
```

### 2. Full stack (frontend + book generation)

**Terminal 1 — backend** (requires the `spl123` conda env from SPL.py):

```bash
conda activate spl123
pip install -r requirements-api.txt
bash scripts/start-api.sh
```

**Terminal 2 — frontend:**

```bash
npm install
npm run dev
```

Vite proxies `/api` to the backend automatically in dev mode (see `vite.config.js`).

---

## Adding a new domain

1. Add the domain's directory under `public/domains/{id}/` with `input/graph.yaml`
   (see the graph schema in `CLAUDE.md`).
2. Add an entry to `public/domains/catalog.json`.
3. Check the graph, render `output/graph.html` and generate content: see
   [scripts/README-test_gen.md](scripts/README-test_gen.md). All scripts are listed in
   [scripts/README.md](scripts/README.md).

---

## Deployment (GitHub Pages)

The site is static: the Vite build in `dist/` holds the pages, the graph navigators and every
pre-generated concept book under `public/domains/`. The backend API is a local tool and is not
deployed. The published address is **https://digital-duck.github.io/cb-jinqishen/**.

### Publish (every time)

1. **Commit the content first.** The build reads your working folder, not git, so uncommitted
   (even half-written) books in `public/domains/` would be published. Check with `git status`.
2. **Build and push to the `gh-pages` branch:**

   ```bash
   npm install         # once, or after package.json changes
   npm run deploy      # vite build && gh-pages -d dist --no-history --dotfiles
   ```

   This replaces the `gh-pages` branch with the new `dist/` as a single commit (`--no-history`),
   and keeps `.nojekyll` (`--dotfiles`) so GitHub does not process the files. It touches only
   `gh-pages`; `main` is not changed. It pushes over SSH with your normal git credentials.
3. **Push your source** as usual: `git push origin main`. Deploying does not do this.
4. **Wait about a minute**, then open the address above. A hard refresh (Ctrl-Shift-R) skips the
   browser's cached copy.

To look at the build before publishing: `npm run build && npm run preview`, and open the
address it prints (it includes the `/cb-jinqishen/` path).

### Read on a phone

Open the published site on the phone (the dev server will not do: offline reading needs HTTPS).

1. **Install.** Chrome: menu **⋮** → **Add to Home screen** → **Install**. Samsung Internet: menu **☰** →
   **Add page to** → **Home screen**, or the install icon in the address bar. Menu names vary a little by version.
2. **Go offline.** Open the app from its icon and tap **Download for offline** on the home page. If it stops, tap
   **Continue download**. After publishing changes, tap **Update offline copy**.
3. **Proofread.** On a page, tap **Note** and type the correction. **Export notes** on the home page shares all of them;
   see "Proofreading on a phone" in `scripts/README-test_gen.md`. Notes stay on that phone until you export them.

Online, pages always show the latest published text. A new version of the app itself appears the second time you open it.

### One-time setup (first deploy only)

Do this once, after the first `npm run deploy` has created the `gh-pages` branch:

1. On GitHub open the repo, then **Settings -> Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Set **Branch** to `gh-pages` and the folder to `/ (root)`, then **Save**.

Or from a terminal:

```bash
gh api -X POST repos/digital-duck/cb-jinqishen/pages -f "source[branch]=gh-pages" -f "source[path]=/"
```

GitHub Pages on a private repository needs a paid plan; this repo is public, so it is free.
Check the state any time with `gh api repos/digital-duck/cb-jinqishen/pages`.

### Things to know

- **The base path is the folder name.** `vite.config.js` sets `base` to the name of the folder the
  repo is cloned into, because Pages serves a repo at `/<repo-name>/`. The folder must be named
  `cb-jinqishen`, the same as the GitHub repo. In a folder with another name every script and
  image URL on the published site breaks (a blank page). Fix the folder name, not the config.
- **Everything in `public/` goes live.** The repo and the site are both public, so a book or a
  graph under `public/domains/` is readable by anyone once deployed. Keep anything private
  outside `public/`.
- **Pages are cached.** `index.html` and `catalog.json` can lag a few minutes after a deploy.
- **Not deployed:** `api/`, `spl/`, `scripts/`, `openspec/`, `docs/` and `archive/`. Only
  `index.html`, `src/` (bundled) and `public/` reach the site.
- **New domain not showing?** It needs an entry in `public/domains/catalog.json` (see
  "Adding a new domain"), and it must be in the working folder when you run `npm run deploy`.
- **Undo a bad deploy:** fix the content, then run `npm run deploy` again. The previous
  `gh-pages` commit is replaced, since the branch keeps no history.

---

## Acknowledgments

This three-micro-book architecture (*Jing / Food*, *Qi / Form & Breath*, *Shen / Stillness & Chant*), East–West alchemy metaphor were developed in collaboration with Gemini, building on [cb-meta-health](https://github.com/digital-duck/cb-meta-health).