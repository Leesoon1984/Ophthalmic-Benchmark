# Ophthalmic-Benchmark

[![CI](https://github.com/Leesoon1984/Ophthalmic-Benchmark/actions/workflows/ci.yml/badge.svg)](https://github.com/Leesoon1984/Ophthalmic-Benchmark/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**A structured, source-linked atlas of benchmarks for evaluating AI in ophthalmology.**

Ophthalmic AI is evaluated on fundus photographs, OCT scans, multimodal clinical
questions, images of varying quality, rare diseases, and more. Benchmarks for
these tasks are spread across venues and are hard to compare. This repository
turns them into one machine-readable registry: one JSON record per benchmark,
with a canonical title, verified publication metadata, the modalities it covers,
what it actually measures, and links to the paper and any public resources.

It is a map of the evaluation landscape, not a leaderboard. Results move
quickly; read the linked papers before choosing a benchmark.

Complementing the registry, [Model-level evaluation: OphBench-X](#model-level-evaluation-ophbench-x)
describes the model cohort and the dimensions on which ophthalmic models are
evaluated, so as to build a fuller picture of the field's models and to delineate
each model's capability boundaries.

> **Project status: work in progress.** This project is still under development
> and will be further improved in subsequent updates.

<!-- STATS:START -->
**14 benchmarks** · **12 peer-reviewed** · **2 preprints** · publication years **2024–2026**
<!-- STATS:END -->

## At a glance

<!-- BENCHMARKS:START -->
| Benchmark | Year | Venue | Focus | Modalities | Scope |
| --- | ---: | --- | --- | --- | --- |
| [BELO](benchmarks/belo.json) | 2026 | Ophthalmology Science | Knowledge · Clinical reasoning | Text only | 900 expert-curated multiple-choice questions on ophthalmic knowledge and reasoning, with accuracy and text-generation evaluation and a hold-out leaderboard. |
| [EH-Benchmark](benchmarks/eh-benchmark.json) | 2026 | Information Fusion | Hallucination · Clinical reasoning | Ophthalmic imaging (mixed) | Evaluates visual-understanding and logical-composition hallucinations in ophthalmic multimodal models, with a three-stage traceable reasoning workflow. |
| [FOCUS](benchmarks/focus.json) | 2026 | NeurIPS 2026 (Evaluations & Datasets Track) | Model generalization · Retinal screening | Color fundus photography (CFP) | Cross-dataset retinal screening on 10 public datasets, measuring robustness, calibration, subgroup disparities, and image-quality robustness across vision encoders and multimodal LLMs. |
| [FunPiQ](benchmarks/funpiq.json) | 2026 | MICCAI 2026 | Image quality | Color fundus photography (CFP) | A pixel-level fundus image quality assessment benchmark with pixel-level annotations, plus EFIQA-CP, an explainable-by-design quality-assessment approach. |
| [OCT-Bench](benchmarks/oct-bench.json) | 2026 | arXiv preprint | Fine-grained understanding · Multimodal VQA · Clinical reasoning | Optical coherence tomography (OCT) | A 10,076-question multiple-choice benchmark from 4,137 OCT images across seven datasets, covering 20 tasks in perception, cognition and reasoning. |
| [OphthalWeChat](benchmarks/ophthalwechat.json) | 2026 | Advances in Ophthalmology Practice and Research | Multimodal VQA · Dataset · Ophthalmic diagnosis | Ophthalmic imaging (29 modalities) | Bilingual ophthalmic VQA benchmark built from WeChat posts: 3,469 images and 30,120 QA pairs across 29 imaging modalities and 548 conditions. |
| [X-PCR](benchmarks/x-pcr.json) | 2026 | CVPR 2026 | Clinical reasoning · Multimodal VQA | Ophthalmic imaging (six modalities) | Two reasoning tasks spanning a six-stage clinical workflow and six imaging modalities, with 26,415 images and 177,868 expert-verified VQA pairs across 52 ophthalmic diseases. |
| [BenchReAD](benchmarks/benchread.json) | 2025 | MICCAI 2025 | Anomaly detection · Retinal screening | Color fundus photography (CFP); Optical coherence tomography (OCT) | A systematic retinal anomaly detection benchmark covering fundus and OCT images, multiple supervision settings, and generalization to unseen anomaly types. |
| [EyecareGPT](benchmarks/eyecaregpt.json) | 2025 | ACM Multimedia 2025 | Multimodal VQA · Dataset · Ophthalmic diagnosis | Ophthalmic imaging (mixed) | Eyecare Kit combines Eyecare-100K visual instruction data, Eyecare-Bench for evaluating LVLMs on ophthalmic diagnosis, and the EyecareGPT model. |
| [FunBench](benchmarks/funbench.json) | 2025 | MICCAI 2025 | Fine-grained understanding · Multimodal VQA | Color fundus photography (CFP) | A hierarchical fundus-reading VQA benchmark spanning four task levels from modality perception to disease diagnosis, with three evaluation modes. |
| [LMOD](benchmarks/lmod.json) | 2025 | Findings of NAACL 2025 | Multimodal VQA · Dataset · Ophthalmic diagnosis | Optical coherence tomography (OCT); Color fundus photography (CFP); Scanning laser ophthalmoscopy (SLO); Lens photography; Surgical scenes | A 21,993-instance multimodal ophthalmology benchmark covering five imaging modalities, free-text and demographic data, and disease biomarkers. |
| [MultiEYE](benchmarks/multieye.json) | 2025 | IEEE Transactions on Medical Imaging | Cross-modal learning · Retinal screening · Dataset | Color fundus photography (CFP); Optical coherence tomography (OCT) | A multi-modal, multi-class retinal disease dataset and benchmark for using unpaired OCT data during training while testing on fundus photographs. |
| [OphthBench](benchmarks/ophthbench.json) | 2025 | arXiv preprint | Knowledge · Clinical reasoning | Text only | A Chinese ophthalmology benchmark covering education, triage, diagnosis, treatment and prognosis: 9 tasks and 591 questions, evaluated on 39 LLMs. |
| [GMAI-MMBench](benchmarks/gmai-mmbench.json) | 2024 | NeurIPS 2024 | General medical · Multimodal VQA | General medical imaging (includes ophthalmic subsets) | A general medical multimodal VQA benchmark built from 284 datasets and 38 modalities, with ophthalmic subsets but not eye-specific coverage. |
<!-- BENCHMARKS:END -->

Each benchmark name links to its record in [`benchmarks/`](benchmarks/). The
record holds the full title and the paper, code, dataset, and project links.

## Choose a benchmark by goal

- **Multimodal ophthalmic diagnosis** — [X-PCR](benchmarks/x-pcr.json), [EyecareGPT](benchmarks/eyecaregpt.json), [LMOD](benchmarks/lmod.json), [OphthalWeChat](benchmarks/ophthalwechat.json)
- **Fundus reading and vision-language VQA** — [FunBench](benchmarks/funbench.json), [OphthBench](benchmarks/ophthbench.json), [BELO](benchmarks/belo.json)
- **OCT understanding** — [OCT-Bench](benchmarks/oct-bench.json)
- **Hallucination and clinical reasoning** — [EH-Benchmark](benchmarks/eh-benchmark.json), [X-PCR](benchmarks/x-pcr.json)
- **Image quality** — [FunPiQ](benchmarks/funpiq.json)
- **Retinal anomaly detection** — [BenchReAD](benchmarks/benchread.json)
- **Cross-dataset generalization** — [FOCUS](benchmarks/focus.json)
- **Cross-modality learning** — [MultiEYE](benchmarks/multieye.json)
- **General medical context** — [GMAI-MMBench](benchmarks/gmai-mmbench.json) (not eye-specific)

## Model-level evaluation: OphBench-X

The registry above maps *what to evaluate with*. OphBench-X complements it by
evaluating the models themselves on a common footing, across several dimensions,
so that the field gains a fuller picture of ophthalmic models and a clearer view
of where each model's capability ends.

| Dimension | What it covers | Status |
| --- | --- | --- |
| **Model class (2×2)** | Generalist vs. ophthalmic-specific × vision-only vs. vision–language: GVM · GVLM · Oph-VM · Oph-VLM | Vision models (GVM, Oph-VM) have results; GVLM and Oph-VLM pending |
| **Adaptation paradigm** | Linear probing (LP) and full fine-tuning (FT); zero-shot and few-shot (8-shot) planned | LP 416 configs · FT 400 cells reported |
| **Input resolution** | 224 / 384 / 512 / 1024 (RETFound-Green also evaluated at 392 / 448) | Multi-resolution results reported |
| **Capacity and cost** | 21.6M–1.14B parameters; FLOPs, peak memory, single-image latency and energy → iso-FLOPs / iso-latency | Parameter counts registered; efficiency pending |
| **Robustness and failure modes** | Cross-dataset generalisation, collapse (`uniq_pred=1`), LP-vs-FT gap, best–worst dataset spread | Partially reported (LP Collapse, LP vs FT Gap) |
| **Fairness** | Subgroup gaps by age, sex, ethnicity, device/camera, image quality, field eccentricity | Planned |
| **Language and reasoning** | Report generation, VQA, grounding, traceability | Pending (no VLM results yet) |

*Status* refers to the v15 site snapshot and the v16 workbook; *planned* and
*pending* items have no results yet and should not be cited as findings.

### Model cohort: four classes (2×2)

Model class is the 2×2 design of the OphBench-X comparison: whether ophthalmic-domain
pre-training is needed (generalist vs. ophthalmic-specific) × whether the
vision–language paradigm is used (vision-only vs. vision–language). Lightweight
design — parameters, data and compute — is a cross-cutting axis across all four
classes. Each row gives the **source** (paper; venue/year/DOI or arXiv) and a
**download** link (public repository or weights page); where no public weights
exist, this is said explicitly rather than linking the paper as if it were a download.

**Evaluation status (v16 workbook).** Models with numeric results are still the
vision encoders: `LP Model Summary` has 16 rows — 14 generalist vision variants
plus 2 ophthalmic vision models (RETFound-DINOv2, RETFound-Green) — and
`Architecture Scaling` covers 18 models — the 14 generalist variants plus 4
ophthalmic vision models (adding Med-DINOv3 and DERETFound). **No results yet for
GVLM (3) or Oph-VLM (7), and only 4 of the 13 Oph-VM variants have been
evaluated**; iBOT is registered but not evaluated.

**Counting.** The companion cohort file `model_cohort.csv` registers 22 models by study (GVM 3 · GVLM 3 ·
Oph-VM 9 · Oph-VLM 7); the tables below expand model variants (GVM 16 · GVLM 3 ·
Oph-VM 13 · Oph-VLM 7 = 36 evaluable entries). Parameters are taken from the v16
`Architecture Scaling` Params(M) column; "—" means not registered. Links were
checked on 2026-12-22 (GitHub / Hugging Face returned HTTP 200).

#### GVM — Generalist vision models (16)

| Model / variant | Params | Source | Download |
| --- | --- | --- | --- |
| DINOv2 ViT-S/14 · B/14 · L/14 · g/14 | 23.6M · 89.7M · 304.3M · 1.14B | Oquab et al., *DINOv2: Learning Robust Visual Features without Supervision*, arXiv:2304.07193 (2023); TMLR | [facebookresearch/dinov2](https://github.com/facebookresearch/dinov2) · HF `facebook/dinov2-*` (e.g. [dinov2-base](https://huggingface.co/facebook/dinov2-base)) |
| DINOv3 ViT-S/16 · S/16+ · B/16 · L/16 · L/14 · H/16+ | 21.6M · 28.7M · 85.7M · 303.2M · 303.2M · 840.7M | Siméoni et al., *DINOv3*, arXiv:2508.10104 (2025) | [facebookresearch/dinov3](https://github.com/facebookresearch/dinov3) · HF `facebook/dinov3-*` (e.g. [dinov3-vits16-pretrain-lvd1689m](https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m)) |
| DINOv3 ConvNeXt-Tiny · Small · Base · Large | 27.9M · 49.5M · 87.6M · 196.3M | same as above (ConvNeXt distillation variants of DINOv3) | same as above |
| DINOv3 ViT-L/16 (SAT493M; satellite-domain pre-training, a "wrong-domain initialisation" negative control) | 303.2M | same as above | HF [facebook/dinov3-vitl16-pretrain-sat493m](https://huggingface.co/facebook/dinov3-vitl16-pretrain-sat493m) |
| iBOT (ViT) | — | Zhou et al., *iBOT: Image BERT Pre-Training with Online Tokenizer*, ICLR 2022, arXiv:2111.07832 | [bytedance/ibot](https://github.com/bytedance/ibot) |

#### GVLM — Generalist vision–language models (3)

| Model | Scale | Source | Get |
| --- | --- | --- | --- |
| GPT-4V | closed | OpenAI, *GPT-4V(ision) System Card* (2023) | [System Card](https://openai.com/index/gpt-4v-system-card/); API only, no open weights |
| Qwen-VL | open (Qwen family) | Bai et al., *Qwen-VL: A Versatile Vision-Language Model for Understanding, Localization, Text Reading, and Beyond*, arXiv:2308.12966 (2023) | [QwenLM/Qwen-VL](https://github.com/QwenLM/Qwen-VL) · [Qwen/Qwen-VL](https://huggingface.co/Qwen/Qwen-VL) |
| LLaVA-1.5-13B | 13B | Liu et al., *Visual Instruction Tuning*, NeurIPS 2023, arXiv:2304.08485 | [haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA) · [liuhaotian/llava-v1.5-13b](https://huggingface.co/liuhaotian/llava-v1.5-13b) |

#### Oph-VM — Ophthalmic-specific vision models (13)

| Model | Params | Source | Download |
| --- | --- | --- | --- |
| RETFound-MAE (natureCFP / natureOCT / meh / shanghai) | ~300M | Zhou et al., *A foundation model for generalizable disease detection from retinal images*, Nature 622:156–163 (2023), DOI 10.1038/s41586-023-06555-x | [rmaphoh/RETFound](https://github.com/rmaphoh/RETFound) · [RETFound_mae_natureCFP](https://huggingface.co/YukunZhou/RETFound_mae_natureCFP) (also natureOCT / meh / shanghai weights) |
| RETFound-DINOv2 (meh / shanghai) | 304.3M (ViT-L/14) | Zhou et al., *Understanding pre-training data effects in retinal foundation models using two large fundus cohorts*, Nat Commun 17:3309 (2026), DOI 10.1038/s41467-026-70077-z | [RETFound_dinov2_meh](https://huggingface.co/YukunZhou/RETFound_dinov2_meh) · [RETFound_dinov2_shanghai](https://huggingface.co/YukunZhou/RETFound_dinov2_shanghai) · code [rmaphoh/RETFound](https://github.com/rmaphoh/RETFound) |
| RETFound-Green | ~21.6M (ViT-S/14 + 4 register tokens) | Engelmann & Bernabeu, *Training a high-performance retinal foundation model with half-the-data and 400 times less compute*, Nat Commun 16:6862 (2025), DOI 10.1038/s41467-025-62123-z | [justinengelmann/retfound_green](https://github.com/justinengelmann/retfound_green) |
| Med-DINOv3 (ViT-L/14) | 303.2M | Zhou et al., *Generalist versus Specialist Vision Foundation Models for Ocular Disease and Oculomics*, arXiv:2509.03421 (2025) | [HORIZONHealthcare/Med_DINOv3](https://github.com/HORIZONHealthcare/Med_DINOv3) · [YukunZhou/retfound_dinov3](https://huggingface.co/YukunZhou/retfound_dinov3) (access request required) |
| DERETFound | ~300M | *A data-efficient strategy for building high-performing medical foundation models*, Nat Biomed Eng 9:539–551 (2025), DOI 10.1038/s41551-025-01365-0 | [Jonlysun/DERETFound](https://github.com/Jonlysun/DERETFound) |
| OCTCube-M | — | *A 3D multimodal optical coherence tomography foundation model*, Nat Biomed Eng (2026), DOI 10.1038/s41551-026-01662-2; arXiv:2408.11227 | [ZucksLiu/OCTCubeM](https://github.com/ZucksLiu/OCTCubeM) · [zucksliu/OCTCubeM](https://huggingface.co/zucksliu/OCTCubeM) |
| RetExpert | — | *A test-time clinically adaptive framework for detecting multiple fundus diseases harnessing ophthalmic foundation models*, npj Digit Med (2026), DOI 10.1038/s41746-026-02480-1 | [OVS-AILab/RetExpert](https://github.com/OVS-AILab/RetExpert) |
| HRVRL | — | *An Efficient and Interpretable Foundation Model for Retinal Image Analysis in Disease Diagnosis*, medRxiv (2025), DOI 10.1101/2025.02.19.25322447 | no public code/weights found (authors state they will be released after publication) |
| G-PROG | — | *Prediction of structural glaucoma progression from baseline fundus photographs using deep learning*, Lancet Digit Health (2026), DOI 10.1016/j.landig.2026.101032 | [rubenhx/G-PROG](https://github.com/rubenhx/G-PROG) |
| FOCUS | — | *Full end-to-end diagnostic workflow automation of 3D OCT via foundation model-driven AI for retinal diseases*, npj Digit Med (2026), DOI 10.1038/s41746-026-03151-x; arXiv:2602.03302 | no public code/weights found |
| Native Intelligence (ReVision) | — | *Native Intelligence Emerges from Large-Scale Clinical Practice: A Retinal Foundation Model with Deployment Efficiency*, arXiv:2512.14499 (2025) | no public weights yet (authors state release after publication) |
| V-JEPA (slices → volumes) | — | *Shifting the retinal foundation models paradigm from slices to volumes for optical coherence tomography*, npj Digit Med 9:314 (2026), DOI 10.1038/s41746-026-02496-7 | [aim-lab/oct-fm-slices-to-volumes](https://github.com/aim-lab/oct-fm-slices-to-volumes) |
| OphMAE | — | *OphMAE: Bridging Volumetric and Planar Imaging with a Foundation Model for Adaptive Ophthalmological Diagnosis*, arXiv:2605.02714 (2026) | [OphMAE/OphMAE_ckpt](https://huggingface.co/OphMAE/OphMAE_ckpt) |

#### Oph-VLM — Ophthalmic-specific vision–language models (7)

| Model | Source | Download |
| --- | --- | --- |
| EyeCLIP | *A multimodal visual–language foundation model for computational ophthalmology*, npj Digit Med 8:381 (2025), DOI 10.1038/s41746-025-01772-2 | [Michi-3000/EyeCLIP](https://github.com/Michi-3000/EyeCLIP) (weights via Google Drive link in the repo) |
| RetiZero | *Enhancing diagnostic accuracy in rare and common fundus diseases with a knowledge-rich vision-language model*, Nat Commun 16:5528 (2025), DOI 10.1038/s41467-025-60577-9 | [LooKing9218/RetiZero](https://github.com/LooKing9218/RetiZero) |
| EyeFM | *An eyecare foundation model for clinical assistance: a randomized controlled trial*, Nat Med 31:3404–3413 (2025), DOI 10.1038/s41591-025-03900-7 | [eyefm/EyeFM](https://github.com/eyefm/EyeFM) |
| ConceptVLM | *Key concept learning for medical vision language model with reasoning capabilities*, npj Digit Med 9:512 (2026), DOI 10.1038/s41746-026-02676-5 | [Lewislou/conceptVLM](https://github.com/Lewislou/conceptVLM) |
| Clin-FFA-VLM | *A clinician aligned vision language framework for stepwise interpretation in fundus fluorescein angiography*, npj Digit Med (2026), DOI 10.1038/s41746-026-02932-8 | [suziccc/Clin-FFA-VLM](https://github.com/suziccc/Clin-FFA-VLM) |
| DeepDR-LLM | *Integrated image-based deep learning and language models for primary diabetes care*, Nat Med 30:2886–2896 (2024), DOI 10.1038/s41591-024-03139-8 | [DeepPros/DeepDR-LLM](https://github.com/DeepPros/DeepDR-LLM) |
| EyeRAG | *EyeRAG: graph retrieval-augmented generation for safe and accurate clinical dialogue in ophthalmology*, npj Digit Med (2026), DOI 10.1038/s41746-026-02860-7 | [OpenMedAILab/EyeRAG](https://github.com/OpenMedAILab/EyeRAG) |

## Record format

Every file in `benchmarks/` follows [`schema/benchmark.schema.json`](schema/benchmark.schema.json):

| Field | Meaning |
| --- | --- |
| `id`, `name`, `full_name` | Stable slug, short display name, and full paper title. |
| `year`, `status`, `venue` | Formal publication year, `peer_reviewed` or `preprint`, and venue. |
| `focus`, `evaluation`, `modalities` | What the benchmark targets, the evaluation dimensions it covers, and the eye modalities it uses. |
| `scope`, `why_it_matters` | A short factual summary and why the benchmark is useful. |
| `links`, `last_verified` | Official paper/arXiv/code/data/project URLs and the date they were checked. |

Focus tags are defined in [`docs/taxonomy.md`](docs/taxonomy.md). Each record
includes the paper or arXiv link when available; `last_verified` records when
the registry entry was last checked, not when the benchmark was published.

## Quick start

```bash
# validate records and the generated README
python -m ophbench validate
python -m ophbench render --check

# list benchmarks, optionally filtered by focus area
python -m ophbench list
python -m ophbench list --focus clinical-reasoning

# run the test suite
python -m unittest discover -s tests -v
```

Load the registry from Python:

```python
import json
from pathlib import Path

records = [
    json.loads(path.read_text(encoding="utf-8"))
    for path in sorted(Path("benchmarks").glob("*.json"))
]
peer_reviewed = [r for r in records if r["status"] == "peer_reviewed"]
```

No third-party packages are required.

## Scope and inclusion

- **Included:** papers that introduce an evaluation benchmark, dataset-plus-benchmark, or systematic evaluation protocol for ophthalmic AI. General medical benchmarks are included only when they contain an ophthalmic subset, and are marked `general-medical`.
- **Excluded:** papers that report a new model or dataset without an evaluation protocol; leaderboards of current results; unverified links.
- **Status labels:** `peer_reviewed` means the paper has appeared at a peer-reviewed venue (journal, conference, or findings track). `preprint` means no peer-reviewed publication was found when the record was last verified. `year` is the formal publication year when known; otherwise it is the year of the first preprint.
- **Limits:** metadata is a snapshot. A benchmark may change, and a correct paper link does not imply that the authors endorse this registry.

## Contributing

Add or update a record by following [`CONTRIBUTING.md`](CONTRIBUTING.md). The
full focus taxonomy and field rules are in [`docs/taxonomy.md`](docs/taxonomy.md).

## Citation

If you use this registry in academic work, cite it using
[`CITATION.cff`](CITATION.cff), and cite the original benchmark paper(s) you use.

## License

The repository's original metadata, schema, and tooling are released under the
[MIT License](LICENSE). Benchmark papers, datasets, and code remain under their
own licenses.
