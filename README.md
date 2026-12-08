# System-One RSI: Building Muscle Memory for Real-Time Agents through Reasoning-Guided Few-Shot Practice

Qingxu Fu · Xuanfa Jin · Ziqian Chen · Zhaoyang Liu · Bolin Ding  
Alibaba Token Foundry - Infra & Model RSI - EconML

[Paper](https://arxiv.org/pdf/2611.26007v2) · [arXiv](https://arxiv.org/abs/2611.26007v2) · [Project page](https://binary-husky.github.io/SystemOne-RSI/?lang=en) · [中文介绍](https://binary-husky.github.io/SystemOne-RSI/?lang=zh) · [Demonstrations](#demonstrations) · [Citation](#citation)

<p align="center">
  <strong>中文演示 / Chinese demo</strong><br>
  <img src="assets/systemone-rsi-demo-zh-5fddb03979e4.gif" alt="System-One RSI 在《绝区零》与《黑神话·悟空》中的实时决策演示" width="900">
</p>

<p align="center">
  <strong>English demo</strong><br>
  <img src="assets/systemone-rsi-demo-en-205b8d51adcd.gif" alt="System-One RSI real-time decisions in Zenless Zone Zero and Black Myth: Wukong" width="900">
</p>

System-One Recursive Self-Improvement (System-One RSI) connects real-time visual decisions with reasoning-guided practice. An online Observe, Orient, Decide, Act (OODA) loop uses a 27B decision model to extract task-relevant features and a rule-based controller to select actions. Offline, reasoning agents analyze interaction trajectories, construct supervision, and refine the decision model or the control rules. Practice consolidates task knowledge and interaction experience into parameters that support rapid decisions without generating a reasoning trace at each step. Unlike online reinforcement learning, it requires no sandbox or game-engine code modifications. Unlike vision-language-action (VLA) methods, it requires no expert action demonstrations and can improve further through RSI.

This repository hosts the research presentation, figures, supporting result summaries, and figure-generation tools. Model weights and a complete training and evaluation implementation are not included.

## Method

[![Online OODA control and offline recursive improvement](assets/framework-paper-1ba8ec750d62.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#method)

The online loop converts observations into structured features and actions. The offline loop uses the resulting trajectories to identify errors, prepare training examples, and deploy an updated model. When errors arise from action rules, the reasoning agents can instead revise the controller and its questions.

Training uses sequential environment interactions without expert action demonstrations. Human descriptions and public material provide prior task knowledge. [The project page](https://binary-husky.github.io/SystemOne-RSI/?lang=en#method) illustrates the practice analogy and multi-agent workflow.

## Results

| Environment and evaluation | Reference | Adapted version | Evaluation size |
| --- | --- | --- | --- |
| Snake · mean score | 1.30 | 7.35 | 20 episodes per version |
| Zenless Zone Zero · completed episodes | 2/5 | 5/5 for both adapted versions | 5 episodes per version |
| Zenless Zone Zero · median successful completion time | 261.2 s | 239.3 s (`zzz-rsi-v2`) | Successful episodes from the same evaluation |
| Black Myth: Wukong · mean recorded survival duration | 160.9 s (`wk-rsi-v3`) | 260.5 s (`wk-rsi-v4`) | 5 episodes per version, later configuration |
| Black Myth: Wukong · offensive win rate | 0/10 (`wk-rsi-base`) | 10/15, 66.7% (`wk-rsi-v4`) | Different evaluation batches |

The evaluations use small samples. The Wukong survival comparison above uses the later configuration; the offensive endpoints come from batches with different controller settings. The full offensive sequence is therefore not a controlled model-only comparison.

### Snake

Under the same time-limited protocol, mean score increases from 1.30 to 7.35, and the proportion of episodes scoring at least five rises from 10% to 75%. Each version is evaluated over 20 episodes. Absolute scores are specific to this protocol.

| Version | Mean | Median | Maximum | Episodes with score ≥ 5 | Mean length (steps) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `snake-rsi-base` | 1.30 | 0.5 | 5 | 2/20 | N/A |
| `snake-rsi-v1` | 4.65 | 3.5 | 12 | 7/20 | 230 |
| `snake-rsi-v2` | 3.95 | 3.0 | 15 | 6/20 | 185 |
| `snake-rsi-v3` | 7.35 | 7.5 | 13 | 15/20 | N/A |

`snake-rsi-v1` and `snake-rsi-v2` are reevaluations; N/A indicates an unreported value.

### Zenless Zone Zero

The P2 configuration consists of Nekomata and Zhao, both at level 60. Each decision model is evaluated over five episodes. Both adapted versions complete all five episodes, with median decision-round latency near 230 ms.

| Model | Wins / episodes | Median successful completion (s) | Median time to 50% imbalance (s) | Decision-round p50 / p95 (ms) |
| --- | ---: | ---: | ---: | ---: |
| `zzz-rsi-base` | 2/5 | 261.2 | 167.0 | 231.4 / 244.2 |
| `zzz-rsi-v1` | 5/5 | 236.2 | 26.0 | 229.1 / 249.4 |
| `zzz-rsi-v2` | 5/5 | 239.3 | 29.7 | 230.2 / 255.0 |

For `zzz-rsi-v2`, median successful completion time is 8.4% lower than the reference. Five unpaired episodes per version do not establish an ordering between `zzz-rsi-v1` and `zzz-rsi-v2`.

<details>
<summary>Visual feature prediction and episode trajectories</summary>

On the common 260-frame validation set, task adaptation improves attack-warning prediction:

| Model | Top-1 accuracy | Balanced accuracy | Negative log-likelihood |
| --- | ---: | ---: | ---: |
| `zzz-rsi-base` | 63.85% | 44.52% | 0.6799 |
| `zzz-rsi-v1` | 79.23% | 74.87% | 0.4565 |
| `zzz-rsi-v2` | 81.15% | 77.98% | 0.4966 |

Training and validation share source episodes, and the validation set was also used to select `zzz-rsi-v2`. These figures describe validation performance, not generalization to independent episodes.

The trajectories show combat progress and the three unfinished reference-model episodes.

![Opponent-health trajectories across fifteen ZZZ episodes](assets/opponent15-en-11b47ffbd286.svg)

</details>

### Black Myth: Wukong

The survival strategy uses evasion without attacking. Under the later configuration, mean recorded duration increases by 99.6 seconds, approximately 62%.

| Model | Episodes | Mean recorded duration (s) | Median recorded duration (s) |
| --- | ---: | ---: | ---: |
| `wk-rsi-v3` | 5 | 160.9 | 166.7 |
| `wk-rsi-v4` | 5 | 260.5 | 212.2 |

The offensive strategy combines evasion, attacks, and healing. `wk-rsi-v4` completes ten of fifteen episodes, with a mean winning-episode duration of 131 seconds.

<details>
<summary>Survival figure and offensive results by evaluation batch</summary>

The survival figure also includes earlier versions evaluated under a different configuration. The stationary reference is separate from the model baseline.

![Recorded duration under survival policies](assets/survival-en-ac1c1d2c964d.svg)

| Batch | Model | Wins / episodes | Win rate | Mean winning-episode time (s) |
| --- | --- | ---: | ---: | ---: |
| 10-episode evaluation | `wk-rsi-base` | 0/10 | 0.0% | — |
| 10-episode evaluation | `wk-rsi-v1` | 2/10 | 20.0% | 139.7 |
| 10-episode evaluation | `wk-rsi-v2` | 3/10 | 30.0% | 122.4 |
| Earlier 15-episode evaluation | `wk-rsi-v3` | 9/15 | 60.0% | 154 |
| Earlier 15-episode evaluation | `wk-rsi-v4` | 10/15 | 66.7% | 131 |

Controller settings differ between batches, and winning-episode means summarize different subsets of successful episodes.

</details>

## Transfer OODA policy across ZZZ opponents

Section 4.4 and Figure 12 of the paper evaluate the ZZZ controller used for YeShiyuan on nine additional opponents under the P2 team configuration. Controller rules remain fixed across levels and decision-model versions; `zzz-rsi-v2` and `zzz-rsi-v3` identify the decision-model versions used by the shared controller. The evaluation comprises 39 attempts, 26 of which complete the task. These results are not part of the five-episode model-adaptation statistics in Section 4.3.

| Decision-model version | Amalgam | Butcher | Pompey | Priest | Sweeper | Girtab |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| `zzz-rsi-v2` | 207.2 | 214.0 | 245.0 | 309.0 | 278.0 | Failed |
| `zzz-rsi-v3` | 190.8 | 163.0 | 194.0 | 293.0 | 242.0 | 243.0 |

Values are mean completion times in seconds, calculated only from completed episodes. Sample sizes differ by opponent. Amalgam has five completions per configuration, with overlapping time ranges. Priest has one completion and one unfinished attempt per configuration. Girtab changes from two unfinished attempts to two completions in 257 and 229 seconds. Hunter, Twins, and Bringer have no completed episodes in this evaluation.

A separate YeShiyuan comparison, outside the nine-opponent count, gives **242.7 s** over five `zzz-rsi-v2` completions and **159.3 s** over three `zzz-rsi-v3` completions.

[![Mean completion times under two decision-model versions](assets/mean-en-2ce6df33ee81.svg)](https://binary-husky.github.io/SystemOne-RSI/?lang=en#evidence)

## Latency control

Frame capture, inference, policy decisions, and action execution run independently. Staggered inference workers read fresh frames at their own start times; bounded queues limit accumulated work, and execution receipts record when actions finish.

![Staggered inference and independent action execution](assets/latency-swimlanes-en-ae1f78ba5664.svg)

With sufficient serving capacity and similarly timed replicas, three workers can ideally return results about L/3 apart while each inference still takes about L. The diagram illustrates scheduling; it does not report a measured threefold reduction in response latency.

## Rule-based controller optimization

Reasoning models can also perform fast, training-free optimization of the rule-based decision tree, both before and after decision-model optimization. Starting from `zzz-rsi-v2`, the GPT-6.2-Astra reasoning model revises the rule-based controller and is then evaluated on teams of varying complexity without additional training. [Watch the demonstration](https://public.agent-matrix.com/publish/auto/systemone-rsi-videos/rule-based-controller-optimization.mp4).

## Demonstrations

| Environment | Videos |
| --- | --- |
| Zenless Zone Zero | [Base model](https://public.agent-matrix.com/publish/auto/jev-v2/ooda-base-ep4-310-425-20261101.mp4) · [Adapted model](https://public.agent-matrix.com/publish/auto/jev-v2/ooda-v1-ep3-2m-20261101.mp4) |
| Black Myth: Wukong | [Survival strategy](https://public.agent-matrix.com/publish/auto/wukong-videos/wukong-v2-best-ep.mp4) · [Offensive strategy](https://public.agent-matrix.com/publish/auto/wukong-videos/win2case-trim-small.mp4) |

The recordings illustrate behavior; the offensive recording is not assigned to a specific evaluated model. The [interactive project page](https://binary-husky.github.io/SystemOne-RSI/?lang=en#demo) provides video context and playback controls.

## Research materials

The current manuscript is available as an [arXiv preprint (v2, 27 November 2026)](https://arxiv.org/abs/2611.26007v2). It studies a 27B decision model in Snake, Zenless Zone Zero, and Black Myth: Wukong. The main model-adaptation studies keep the controller fixed within their comparison settings; the cross-opponent transfer study appears in Section 4.4 and Figure 12.

| Resource | Location |
| --- | --- |
| Current paper | [arXiv preprint v2](https://arxiv.org/abs/2611.26007v2) · [PDF](https://arxiv.org/pdf/2611.26007v2) |
| Bilingual research presentation | [Project page](https://binary-husky.github.io/SystemOne-RSI/) |
| Editable figure generators | [scripts/figures/](scripts/figures/) |
| Supporting result summaries | [evidence/](evidence/) |
| Editorial notes | [docs/](docs/) |
| Earlier public paper draft | [paper.pdf](paper.pdf), archived; use arXiv for the current paper |

### Repository guide

| Path | Contents |
| --- | --- |
| `index.html` | Project-page content, translations, and interactions |
| `assets/` | Figures, video posters, and asset manifest |
| `scripts/figures/` | Figure-generation scripts |
| `evidence/` | Supporting result summaries |
| `paper.pdf` | Earlier paper draft, maintained separately from the page |
| `idea.pub.md` | Historical Markdown editing snapshot |
| `scripts/sync_markdown.py` | Guarded synchronization of Markdown blocks into HTML |

<details>
<summary>Preview, edit, and publish the project page</summary>

#### Preview locally

```bash
git clone https://github.com/binary-husky/SystemOne-RSI.git
cd SystemOne-RSI
python3 -m http.server 8000
```

Open <http://localhost:8000>. Use `?lang=en` or `?lang=zh` to select a language. Images and videos require network access.

#### Edit the page

Treat `index.html` as the current publication source. Update Chinese prose and the corresponding English translation entries together. When changing a bilingual figure, regenerate both language assets and update the image and full-size links used by the language switch.

The Markdown snapshot and synchronization baseline predate later direct HTML edits. Reconcile those edits before using the block synchronization workflow; do not regenerate the current page from an older snapshot.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/sync_markdown.py          # preview changes
python3 scripts/sync_markdown.py --apply  # apply reviewed changes
```

Preserve the `<!-- block:... -->` markers. Adding or rearranging blocks also requires updating their HTML placement and baseline mapping. The synchronization tool refuses to overwrite independently changed HTML blocks.

Before publication, check both languages, image loading, mobile layout, and video loading after Play.

#### Regenerate figures

Generators live under `scripts/figures/`. The bilingual latency swimlane diagram can be regenerated with:

```bash
python3 scripts/figures/latency_control/draw_swimlanes.py
```

This writes Chinese and English SVG files alongside the generator. Copy the selected exports to `assets/` and update their references in `index.html`. Other generators have their own dependencies; the trajectory generator requires the archived HUD data and accepts `--hud-dir PATH --out PATH`.

Model display names are `wk-rsi-base`, `wk-rsi-v1` through `wk-rsi-v4`, and `zzz-rsi-base`, `zzz-rsi-v1` through `zzz-rsi-v3`. Controller configuration labels do not establish identical model weights. Preserve raw adapter identifiers and evidence paths. The stationary reference is separate from the model baseline.

#### Publish

GitHub Pages deploys from **`gh-pages` → `/ (root)`**. Keep `index.html`, its referenced assets, and `.nojekyll` at their current locations. The public site is:

<https://binary-husky.github.io/SystemOne-RSI/>

Publish a new `paper.pdf` only when the paper itself is updated; page edits do not rebuild the PDF. Game imagery belongs to its respective owners. This is a research project page, not an official page of the games shown.

</details>

## Citation

```bibtex
@misc{fu2026systemone,
  title = {System-One RSI: Building Muscle Memory for Real-Time Agents through Reasoning-Guided Few-Shot Practice},
  author = {Fu, Qingxu and Jin, Xuanfa and Chen, Ziqian and Liu, Zhaoyang and Ding, Bolin},
  year = {2026},
  eprint = {2611.26007},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/2611.26007}
}
```
