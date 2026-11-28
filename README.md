# SystemOne-RSI

System-One RSI: External Muscle Memory for Language Model Agents

SystemOne-RSI explores how reasoning-guided learning converts limited interactions with real environments into fast task judgments. A reasoning model guides training and controller refinement; a task-adapted JEV model supplies judgments to an online observation, decision, and action loop.

**Authors:** Qingxu Fu, Xuanfa Jin, Ziqian Chen, Zhaoyang Liu, Bolin Ding  
**Organization:** Alibaba Token Foundry - Infra & Model RSI - EconML

[Project page](https://binary-husky.github.io/SystemOne-RSI/) · [English page](https://binary-husky.github.io/SystemOne-RSI/?lang=en) · [中文页面](https://binary-husky.github.io/SystemOne-RSI/?lang=zh) · [Paper PDF](https://binary-husky.github.io/SystemOne-RSI/paper.pdf)

## Project contents

The bilingual page presents the method, demonstrations in Zenless Zone Zero and Black Myth: Wukong, model and controller iteration results, and latency control. The latency section uses a swimlane diagram to explain staggered inference, independent decision and action workers, and execution receipts.

| Path | Purpose |
| --- | --- |
| `index.html` | Current publication source, including layout, text, translations, and interactions |
| `paper.pdf` | Latest uploaded paper; maintained separately from the page |
| `assets/` | Figures, video posters, and the asset manifest |
| `scripts/figures/` | Editable figure generators |
| `evidence/` | Supporting result summaries |
| `docs/` | Editorial and revision notes |
| `idea.pub.md` | Earlier block-based Markdown editing snapshot |
| `scripts/sync_markdown.py` | Guarded synchronization of Markdown blocks into HTML |

Figures and posters are served from this repository through GitHub Pages. Videos remain externally hosted and load only after the reader presses Play. The repository contains the research presentation and editing tools, not model weights or training code.

## Preview locally

```bash
git clone https://github.com/binary-husky/SystemOne-RSI.git
cd SystemOne-RSI
python3 -m http.server 8000
```

Open <http://localhost:8000>. Use `?lang=en` or `?lang=zh` to select a language. Images and videos require network access.

## Edit the page

Treat `index.html` as the current publication source. Update Chinese prose and the corresponding English translation entries together. When changing a bilingual figure, regenerate both language assets and update the image and full-size links used by the language switch.

The Markdown snapshot and synchronization baseline predate later direct HTML edits. Reconcile those edits before using the block synchronization workflow; do not regenerate the current page from an older snapshot.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/sync_markdown.py          # preview changes
python3 scripts/sync_markdown.py --apply  # apply reviewed changes
```

Preserve the `<!-- block:... -->` markers. Adding or rearranging blocks also requires updating their HTML placement and baseline mapping. The synchronization tool refuses to overwrite independently changed HTML blocks.

Before publication, check both languages, image loading, mobile layout, and video loading after Play.

## Regenerate figures

Generators live under `scripts/figures/`. The bilingual latency swimlane diagram can be regenerated with:

```bash
python3 scripts/figures/latency_control/draw_swimlanes.py
```

This writes Chinese and English SVG files alongside the generator. Copy the selected exports to `assets/` and update their references in `index.html`. Other generators have their own dependencies; the trajectory generator requires the archived HUD data and accepts `--hud-dir PATH --out PATH`.

Model display names are `wk-rsi-base`, `wk-rsi-v1` through `wk-rsi-v4`, and `zzz-rsi-base`, `zzz-rsi-v1` through `zzz-rsi-v3`. Controller configuration labels do not establish identical model weights. Preserve raw adapter identifiers and evidence paths. The stationary reference is separate from the model baseline.

## Publish

GitHub Pages deploys from **`gh-pages` → `/ (root)`**. Keep `index.html`, its referenced assets, and `.nojekyll` at their current locations. The public site is:

<https://binary-husky.github.io/SystemOne-RSI/>

Publish a new `paper.pdf` only when the paper itself is updated; page edits do not rebuild the PDF. Game imagery belongs to its respective owners. This is a research project page, not an official page of the games shown.
