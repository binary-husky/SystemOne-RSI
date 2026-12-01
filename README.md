# SystemOne-RSI

### External Muscle Memory for Language Model Agents

**Qingxu Fu · Xuanfa Jin · Ziqian Chen · Zhaoyang Liu · Bolin Ding**  
Alibaba Token Foundry - Infra & Model RSI - EconML

[**Project page**](https://binary-husky.github.io/SystemOne-RSI/) · [**Earlier paper draft (PDF)**](https://binary-husky.github.io/SystemOne-RSI/paper.pdf) · [English](https://binary-husky.github.io/SystemOne-RSI/?lang=en) · [中文](https://binary-husky.github.io/SystemOne-RSI/?lang=zh) · [Demos](https://binary-husky.github.io/SystemOne-RSI/?lang=en#demo)

SystemOne-RSI turns task knowledge and experience from real environments into fast visual judgments. A reasoning model guides targeted practice, writes control rules, and supplies training supervision. A task-adapted JEV model stores the learned distinctions in its parameters and returns structured judgments without generating a reasoning trace at each step. An Observe, Orient, Decide, Act (OODA) controller translates these judgments into actions.

The experiments study environments where interaction is costly and parallel simulation is impractical. Training uses collected interactions without expert operational demonstrations; task knowledge still comes from human descriptions and public material.

## Core results

[Explore the bilingual results overview](https://binary-husky.github.io/SystemOne-RSI/?lang=en#core-results) · [Paper materials on the project page](https://binary-husky.github.io/SystemOne-RSI/?lang=en#paper-materials)

| Study | Observed result |
| --- | --- |
| **Snake model adaptation** | Mean score increases from **1.30 to 7.35**; episodes scoring at least five increase from **10% to 75%**, with **20 episodes per version** under the same time-limited protocol. |
| **Zenless Zone Zero model adaptation** | Wins increase from **2/5** for `zzz-rsi-base` to **5/5** for both adapted versions, with median decision-round latency near **230 ms**. |
| **Black Myth: Wukong survival strategy** | Mean recorded duration increases from **160.9 s** for `wk-rsi-v3` to **260.5 s** for `wk-rsi-v4`, approximately **62%**, with five episodes per version under the later configuration. |
| **Black Myth: Wukong offensive strategy** | `wk-rsi-v4` wins **10/15 episodes (66.7%)**, with mean winning-episode duration of **131 s**. |
| **Zenless Zone Zero controller revision (showcase study)** | Across nine additional opponents, the two configurations produce **26 completions in 39 attempts**. On Amalgam, completed-episode mean time changes from **207.2 s to 190.8 s**; on Girtab, the revised controller completes both attempts after the earlier configuration completes neither. |

These are small-sample evaluations. Tables below distinguish model adaptation from controller revision and keep the Wukong experimental batches separate.

## How it works

[![Guided practice for humans and language models](assets/concept-en-e8befe5664e4.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#method)

A reasoning model uses task knowledge to choose what the fast model should recognize and how the controller should respond. Interaction records supply examples for labeling and training. The updated model returns to the environment for another round of practice. When errors come from action rules, the controller and its questions can be revised; when visual judgments are insufficient, the JEV model can be trained on additional examples.

[![System-One RSI framework](assets/framework-5ef048de6f2d.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#method)

The online loop connects visual judgments to explicit action rules. The offline loop uses experience to improve those judgments and rules. [Read the method and multi-agent workflow →](https://binary-husky.github.io/SystemOne-RSI/?lang=en#method)

## Snake

Under a fixed time-limited evaluation, the best adapted version raises mean score from **1.30 to 7.35**. The fraction of episodes scoring at least five rises from **10% to 75%**. Each version is evaluated over 20 episodes. These scores depend on this evaluation protocol and are not comparisons against other Snake benchmarks.

## Zenless Zone Zero

### Visual feature prediction

Task adaptation improves attack-warning prediction on the shared 260-frame validation set:

| Metric | Base | `zzz-rsi-v2` |
| --- | ---: | ---: |
| Top-1 accuracy | 63.85% | 81.15% |
| Balanced accuracy | 44.52% | 77.98% |
| Negative log-likelihood | 0.6799 | 0.4966 |

Training and validation share source episodes, and this validation set was also used to select `zzz-rsi-v2`. These figures describe validation performance, not generalization to independent episodes.

### Model adaptation and real-time control

The P2 configuration uses Nekomata and Zhao, both at level 60. Each model is evaluated over five episodes. Completion-time medians include successful episodes only.

| Model | Wins / episodes | Median completion time (s) | Decision latency p50 / p95 (ms) |
| --- | ---: | ---: | ---: |
| `zzz-rsi-base` | 2/5 | 261.2 | 231.4 / 244.2 |
| `zzz-rsi-v1` | 5/5 | 236.2 | 229.1 / 249.4 |
| `zzz-rsi-v2` | 5/5 | 239.3 | 230.2 / 255.0 |

Both adapted versions complete all five episodes while retaining a similar median decision latency. The median successful completion time changes from 261.2 s to 239.3 s for `zzz-rsi-v2`, a reduction of approximately 8.4%. Five unpaired episodes per configuration do not establish a difference between the two adapted versions. The trajectories show how each episode progresses, including the three unfinished baseline episodes.

[![Opponent-health trajectories across fifteen ZZZ episodes](assets/opponent15-en-11b47ffbd286.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#evidence)

### Showcase study: controller revision across opponents

This separate showcase study is not included in the current manuscript’s model-adaptation statistics. The revised controller changes the questions used to describe game state and the rule-based controller that select actions. In this comparison, `zzz-rsi-v2` and `zzz-rsi-v3` denote controller configurations; the comparison does not isolate a fixed-weight intervention.

| Configuration | Amalgam | Butcher | Pompey | Priest | Sweeper | Girtab |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `zzz-rsi-v2` | 207.2 | 214.0 | 245.0 | 309.0 | 278.0 | Failed |
| `zzz-rsi-v3` | 190.8 | 163.0 | 194.0 | 293.0 | 242.0 | 243.0 |

Values are mean completion times in seconds, calculated only from completed episodes. Sample sizes differ by opponent. Amalgam has five completions per configuration, with overlapping time ranges. Priest has one completion and one unfinished attempt per configuration. Girtab changes from two unfinished attempts to two completions in 257 and 229 seconds.

A separate YeShiyuan comparison, outside the nine-opponent count, gives **242.7 s** over five earlier-configuration completions and **159.3 s** over three revised-configuration completions.

[![Mean completion times under two controller configurations](assets/mean-en-f11becdda053.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#evidence)

## Black Myth: Wukong

### Survival strategy

This strategy focuses on evasion without attacking. The later evaluation compares `wk-rsi-v3` and `wk-rsi-v4` under the same configuration.

| Model | Episodes | Mean recorded duration (s) | Median recorded duration (s) |
| --- | ---: | ---: | ---: |
| `wk-rsi-v3` | 5 | 160.9 | 166.7 |
| `wk-rsi-v4` | 5 | 260.5 | 212.2 |

The mean increases by **99.6 seconds**, approximately **62%**. The figure also includes earlier versions under a different configuration. The gray stationary reference is separate from the model baseline.

[![Recorded duration under survival policies](assets/survival-en-ac1c1d2c964d.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#wukong)

### Offensive strategy

The offensive policy combines evasion, attacks, and healing. Results come from two batches with different controller settings.

| Batch | Model | Wins / episodes | Win rate | Mean winning-episode time (s) |
| --- | --- | ---: | ---: | ---: |
| 10-episode evaluation | `wk-rsi-base` | 0/10 | 0.0% | — |
| 10-episode evaluation | `wk-rsi-v1` | 2/10 | 20.0% | 139.7 |
| 10-episode evaluation | `wk-rsi-v2` | 3/10 | 30.0% | 122.4 |
| Earlier 15-episode evaluation | `wk-rsi-v3` | 9/15 | 60.0% | 154 |
| Earlier 15-episode evaluation | `wk-rsi-v4` | 10/15 | 66.7% | 131 |

`wk-rsi-v4` completes ten of fifteen episodes. Different batch settings and different subsets of successful episodes prevent interpreting the full table as a controlled model-only comparison.

## Watch the agents

| Environment | Demonstration |
| --- | --- |
| Zenless Zone Zero | [Base-model control](https://public.agent-matrix.com/publish/auto/jev-v2/ooda-base-ep4-310-425-20261101.mp4) · [Adapted-model control](https://public.agent-matrix.com/publish/auto/jev-v2/ooda-v1-ep3-2m-20261101.mp4) |
| Black Myth: Wukong | [Survival strategy](https://public.agent-matrix.com/publish/auto/wukong-videos/wukong-v2-best-ep.mp4) · [Offensive strategy](https://public.agent-matrix.com/publish/auto/wukong-videos/win2case-trim-small.mp4) |

The recordings illustrate behavior; the offensive recording is not assigned to a specific evaluated model. The [interactive project page](https://binary-husky.github.io/SystemOne-RSI/?lang=en#demo) provides context and loads videos only after Play.

## Latency control

Independent capture, inference, decision, and action workers keep the control loop running while model requests are pending. Inference workers start at staggered times and read fresh frames at their own start time. Bounded queues limit accumulated work; execution receipts measure when actions actually finish.

[![Swimlane diagram for staggered inference and independent execution](assets/latency-swimlanes-en-ae1f78ba5664.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#latency-control)

For similarly timed replicas, three workers can ideally deliver results about **L/3** apart while each inference still takes about **L**. This is a scheduling illustration, not a measured threefold reduction in response latency. Available inference capacity determines whether concurrency improves update frequency.

## Paper and research materials

**System-One RSI: Building Muscle Memory for Real-Time Agents through Reasoning-Guided Few-Shot Practice**  
Qingxu Fu, Xuanfa Jin, Ziqian Chen, Zhaoyang Liu, Bolin Ding  
*Preprint in preparation (2026).*

The current manuscript studies a 27B decision model in Snake, Zenless Zone Zero, and Black Myth: Wukong. It develops the online OODA and offline improvement loops, describes task-relevant feature states as the interface to a rule-based controller, and evaluates learning from sequential interactions without expert action demonstrations. The main model-adaptation studies keep the controller fixed within their comparison settings; the cross-opponent controller study on the showcase page is separate material and is not merged into these manuscript statistics.

The manuscript is still being revised and has no arXiv identifier. The [PDF currently in this repository](paper.pdf) is an **earlier public draft**, with figures and wording superseded by the current manuscript. It predates the latest title, Snake results, and manuscript revisions summarized here. The current manuscript PDF and LaTeX source are not yet available through a public release.

| Material | Link |
| --- | --- |
| Bilingual research presentation | [Project page](https://binary-husky.github.io/SystemOne-RSI/) |
| Earlier public paper draft | [Read PDF](https://binary-husky.github.io/SystemOne-RSI/paper.pdf) · [Repository file](paper.pdf) |
| Model-adaptation demonstrations | [Base model](https://public.agent-matrix.com/publish/auto/jev-v2/ooda-base-ep4-310-425-20261101.mp4) · [Fine-tuned model](https://public.agent-matrix.com/publish/auto/jev-v2/ooda-v1-ep3-2m-20261101.mp4) |
| Editable figure generators | [scripts/figures/](scripts/figures/) |
| Supporting result summaries | [evidence/](evidence/) |
| Editorial notes | [docs/](docs/) |

For a reference to the current work before an arXiv release:

```bibtex
@misc{fu2026systemone,
  title = {System-One RSI: Building Muscle Memory for Real-Time Agents through Reasoning-Guided Few-Shot Practice},
  author = {Fu, Qingxu and Jin, Xuanfa and Chen, Ziqian and Liu, Zhaoyang and Ding, Bolin},
  year = {2026},
  note = {Preprint in preparation},
  url = {https://github.com/binary-husky/SystemOne-RSI}
}
```

## Repository guide

This repository contains the research presentation, an earlier paper draft, figures, and editing tools. It does not contain model weights or a complete training and evaluation package.

| Path | Purpose |
| --- | --- |
| `index.html` | Current project-page source, translations, layout, and interactions |
| `assets/` | Figures, video posters, and asset manifest |
| `scripts/figures/` | Editable figure generators |
| `paper.pdf` | Earlier public paper draft, updated separately from the page |
| `evidence/` | Supporting result summaries |
| `idea.pub.md` | Earlier block-based Markdown editing snapshot |
| `scripts/sync_markdown.py` | Guarded synchronization of Markdown blocks into HTML |

<details>
<summary>Preview, edit, and publish the project page</summary>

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

</details>
