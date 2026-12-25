Since SPL makes models easy to swap, the cleanest approach for **`cb-jinqishen`** is to pair a fast general-purpose model for compiling the three `graph.yaml` micro-books with specialized models for diagrams and guided audio:

### Text & Bilingual (EN/ZH) Generation

* **Best everyday compiler — `gemini-helium`** ($1.50 / $7.50 per 1M tokens): Google’s current default general-purpose model with a 1M token context window and fast output, hitting the sweet spot for generating clean bilingual chapters, structured YAML-driven prose, and daily practice cards.
* **Deepest synthesis & editorial polish — `gemini-4-neon`** ($3.00 / $15.00) **or `gemini-4-carbon`** ($4.00 / $20.00): Worth using for a final pass on the nuanced cross-cultural nodes—like the *Grain → Fermentation → Spirit* alchemy bridge or keeping `气` balanced as both physical and informational.
* **Fastest / lowest-cost iteration — `gemini-3.5-flash-lite`** ($0.30 / $2.50 per 1M tokens): Ideal for rapid dry runs of your SPL templates, extra language variants, or audience-level rewrites before locking a final build.

### Multimodal Assets (Inline in SPL)

* **Inline diagrams — `gemini-nano-banana-3`** (or **`gemini-3-pro-image`** for high-resolution 4K layouts): Great for the *Grain → Spirit* distillation diagram, *Ba Duan Jin* pull-inhale/stretch-exhale arcs, and the 6s/6s breath waveform.
* **Guided audio pacing — `gemini-3.8-flash-tts`**: Useful for generating the calm 6s/6s counting tracks (`数息观`) or chant/prayer pacing cues in `books/shen-mind`.

### Quick Heads-Up on Legacy IDs

If any of your SPL configs still reference older strings, note that `gemini-2.5-pro` now auto-routes to `gemini-3.8-flash`, `gemini-2.5-flash` routes to `gemini-3.5-flash-lite`, and `gemini-4-argon` routes to `gemini-4-carbon`.

**Practical starting recipe:** compile all three micro-books with **`gemini-helium`**, render the inline illustrations with **`gemini-nano-banana-3`**, and only bump to **`gemini-4-neon`** for any essay section where you want extra nuance.