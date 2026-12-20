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
