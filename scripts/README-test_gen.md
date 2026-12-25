# Batch-generating chapter content

Each chapter is a domain: `public/domains/<id>/input/graph.yaml`. Generating it writes one
page per concept plus a book page for the chapter's capstone. The web backend does not need
to be running.

Run everything from the repo root, in the `spl123` environment:

```bash
conda activate spl123
BOOK=jinqishen_jing_food_ch01-jinqishen_jing_food_ch06    # a range of chapters
```

## Steps

**1. Check the graphs** (no LLM calls)

```bash
python scripts/check_chapters.py
```

**2. Render `graph.html`**, which the app needs to show a chapter. Repeat after editing a graph.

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
python scripts/batch_generate.py --domain $BOOK --level college --language zh
python scripts/batch_generate.py --domain $BOOK --level college --language en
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

| `--llm` | Output folder |
|---|---|
| `claude_cli:claude-sonnet-5-5` | `sonnet` |
| `claude_cli:claude-haiku-5-5` | `haiku` |
| `claude_cli:claude-opus-5-5` | `opus` |
| `ollama:gemma3`, `ollama:gemma4` | `gemma3`, `gemma4` |

Any other id gets a folder named after the full id, which the app's model menu does not list.
Do not use `openrouter:` ids yet: the `/` in their names puts the output in the wrong folder.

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
