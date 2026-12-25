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

```bash
npm run deploy      # vite build && gh-pages -d dist --no-history --dotfiles
```

The backend API is a local tool and is not deployed; static graph navigators and any
pre-generated concept books are baked into the build.

---

## Acknowledgments

This three-micro-book architecture (*Jing / Food*, *Qi / Form & Breath*, *Shen / Stillness & Chant*), East–West alchemy metaphor were developed in collaboration with Gemini, building on [cb-meta-health](https://github.com/digital-duck/cb-meta-health).