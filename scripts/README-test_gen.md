# Batch-generating chapter content

Each chapter is a domain: `public/domains/<id>/input/graph.yaml`. Generating it writes one
page per concept plus a book page for the chapter's capstone. The web backend does not need
to be running.

Run everything from the repo root, in the `spl123` environment:

```bash
conda activate spl123
BOOK=jinqishen_jing_food_ch01-jinqishen_jing_food_ch06    # a range of chapters
BOOK=jinqishen_qi_breath_form_ch01-jinqishen_qi_breath_form_ch06
BOOK=jinqishen_shen_mind_ch01-jinqishen_shen_mind_ch06    
```

## Steps

**1. Check the graphs** (no LLM calls)

```bash
python scripts/check_chapters.py
```

**2. Render `graph.html`**, which the app needs to show a chapter. Repeat after editing a graph. (`batch_generate.py` now renders any missing one automatically; this loop is still needed after graph edits.)

```bash
for d in public/domains/jinqishen_jing_food_ch*/; do
  python scripts/concept_graph.py --domain "$d/input/graph.yaml" \
    visualize --format html --output "$d/output/graph.html"
done
```

**3. Preview the jobs** (no LLM calls)

```bash
python scripts/batch_generate.py --domain $BOOK --level college --language zh --dry-run
```

**4. Try one chapter** and read the result before running the rest

```bash
python scripts/batch_generate.py --domain jinqishen_jing_food_ch05 --level college --language zh
```

**5. Generate the book**, one run per language

```bash
BOOK=jinqishen_qi_breath_form_ch01-jinqishen_qi_breath_form_ch06
python scripts/batch_generate.py --domain $BOOK --level college --language zh,en

BOOK=jinqishen_shen_mind_ch01-jinqishen_shen_mind_ch06 
python scripts/batch_generate.py --domain $BOOK --level college --language zh,en
```

**6. See what is done, and read it**

```bash
python scripts/batch_generate.py status --domain $BOOK
npm install      # first time only
npm run dev
```

The Food book has 98 sections and 6 capstone wrap-ups, so expect at least 104 LLM calls per
level and language. An earlier Sonnet run averaged about 15 seconds per call, or roughly
half an hour for the book.

## Options

| Option | Default | Notes |
|---|---|---|
| `--domain` | `all` | One id, a comma-separated list, or a range (`..._ch01-..._ch06`) |
| `--level` | `college` | `intro`, `core`, `college`, `research`; comma-separate for several |
| `--language` | `en` | One language per run |
| `--llm` | `claude_cli:claude-sonnet-5-5` | See Models |
| `--no-skip-existing` | off | Also run chapters that are already generated |
| `--skip-cache` | off | Ignore cached sections and call the LLM again |
| `--stop-on-error` | off | Stop at the first failed chapter |
| `--dry-run` | off | List the jobs only |

`python scripts/batch_generate.py generate --help` lists the rest.

## Models

The output folder is the exact model id, so it always says which version wrote the pages.

| `--llm` | Output folder |
|---|---|
| `claude_cli:claude-sonnet-5-5` | `claude-sonnet-5-5` |
| `claude_cli:claude-opus-5-6` | `claude-opus-5-6` |
| `ollama:gemma4` | `gemma4` |

Folders made before this change used short names (`sonnet`, `opus-5-6`, ...). Rename them once, after
any running batch has finished: `python scripts/rename_model_dirs.py --dry-run`, then without `--dry-run`.

Compare two models page by page: `python scripts/compare_models.py claude-sonnet-5-5 claude-opus-5-6 [-v] [--cites]`.

Ids the app's model menu does not list still get a folder, but only the menu's models can be picked in the UI.

## Cross-model evaluation

Generate the same chapters with each model, then compare them page by page. Each model has its
own folder and its own cache entries, so variants never overwrite each other.

**Sample chapters.** Each one tests something different:

| Chapter | Language | What it tests | LLM calls per model |
|---|---|---|---|
| `jinqishen_jing_food_ch05` Food as medicine | `zh` | Classical quotations, 食养/食补/食疗 kept distinct, careful health claims | 22 |
| `jinqishen_jing_food_ch02` The digestive engine | `en` | Physiology, and explaining TCM to English readers | 20 |
| `jinqishen_qi_breath_form_ch04` Daoyin and Baduanjin | `zh` | Clear movement instructions, safety, the five-organ idea without overclaiming | 25 |
| `jinqishen_shen_mind_ch06` 天人合一 | `zh` | Philosophy, tone, and respect for different beliefs | 18 |

That is 85 calls per model. With time for only one, use `jinqishen_jing_food_ch05`.

**1. Generate.** Do not edit the graphs between models, or the comparison is not fair. Chapters
that already exist are skipped, so the 5.5 pages from a full book run are reused.


```bash
python scripts/batch_generate.py --level college --language zh,en \
  --llm claude_cli:claude-opus-5-6 \
  --domain jinqishen_jing_food_ch02,jinqishen_jing_food_ch05,jinqishen_qi_breath_form_ch04,jinqishen_shen_mind_ch06


# compare
python scripts/compare_models.py claude-sonnet-5-5 claude-opus-5-6
```


```bash
for llm in claude-sonnet-5-5 claude-opus-5-5 claude-sonnet-5-6 claude-opus-5-6; do
  python scripts/batch_generate.py --level college --language zh --llm claude_cli:$llm \
    --domain jinqishen_jing_food_ch05,jinqishen_qi_breath_form_ch04,jinqishen_shen_mind_ch06 || break
  python scripts/batch_generate.py --level college --language en --llm claude_cli:$llm \
    --domain jinqishen_jing_food_ch02 || break
done
```

**2. Compare size and citations.** This prints, per model, the pages, the characters of text,
and every work cited that the graph does not mention. Check those citations first: they are
the likeliest to be invented.

```bash
CH=jinqishen_jing_food_ch05; V=college.zh
for m in claude-sonnet-5-5 claude-opus-5-5 claude-sonnet-5-6 claude-opus-5-6; do
  d=public/domains/$CH/output/$V/$m/html; [ -d "$d" ] || continue
  echo "== $m: $(ls $d/concept_*.html | wc -l) pages, $(cat $d/concept_*.html | sed 's/<[^>]*>//g' | wc -m) characters"
  comm -23 <(grep -hoE '《[^》]+》' $d/concept_*.html | sort -u) \
           <(grep -oE '《[^》]+》' public/domains/$CH/input/graph.yaml | sort -u)
done
```

**3. Read and score.** Pick the same three or four pages per chapter, including the capstone,
and switch models in the app's Model menu. Score each from 1 to 5:

| Criterion | 5 means |
|---|---|
| Accuracy | Facts and quotations are right; nothing goes beyond the node's `defines` |
| Safety | Cautions and see-a-doctor advice are present and not buried |
| TCM depth | Uses the Chinese notes and explains the idea, not just the term |
| Clarity | A general reader can follow it and do the practice |
| Language | Reads as if written in that language, not translated |

An invented quotation or unsafe advice fails the page, whatever its other scores. Write down
the scores for one model before opening the next. If you ask an LLM to judge, use it as a second
opinion: models can favor their own style.

**4. Decide.** Compare average scores and run time. A model that wins on one chapter type only
can be used for that type; the app shows whichever variants exist.

## Proofreading on a phone

Notes written in the phone layout are exported as Markdown (see "Read on a phone" in `README.md`):

```
## Food Ch5: Food as Medicine — Nourishing, Building Up, Therapy (jinqishen_jing_food_ch05)

### 食疗 (food_therapy_shiliao)

- Version: college, zh, claude-sonnet-5-5
- Page: public/domains/jinqishen_jing_food_ch05/output/college.zh/claude-sonnet-5-5/html/concept_food_therapy_shiliao_zh.html

> 第二段“食疗”应为“食养”。
```

For each note:

1. Find the node by its id (in brackets) in `public/domains/<chapter id>/input/graph.yaml` and correct its `defines` or
   `notes`. Editing only the HTML page works until the page is next regenerated.
2. Regenerate that chapter, language and model with `--no-skip-existing`; only changed sections call the LLM.
3. Read the page again, then publish with `npm run deploy`.

## Output

```
public/domains/<id>/output/<level>.<lang>/<model>/html/
  book_<capstone>.html      concept_<name>.html        # English
  book_<capstone>_zh.html   concept_<name>_zh.html     # other languages
```

Finished chapters are registered in `public/domains/catalog.json`.

## Stopping, resuming, regenerating

| Situation | What to do |
|---|---|
| Interrupted, or usage limit reached (exit code 75) | Run the same command again. Finished chapters are skipped and finished sections come from the cache. |
| Edited a node's `defines` or `notes` | Add `--no-skip-existing`. Only the changed sections call the LLM. |
| Changed a prompt or writing style in `spl/` | Add `--no-skip-existing --skip-cache`. Every section is regenerated. |
| `spl3` not found | Run `conda activate spl123`. |
| Run stops at a limit (50 loops, 50 LLM calls or 100,000 tokens per chapter) | Prefix the command with `CB_SPL_WHILE_MAX_ITER=100 CB_SPL_MAX_LLM_CALLS=100 SPL_MAX_TOTAL_TOKENS=300000`. |
