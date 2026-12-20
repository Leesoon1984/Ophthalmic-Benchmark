# Taxonomy and record rules

The registry has one canonical record per benchmark. This page defines the
controlled vocabulary used by the `focus` field and explains the other fields.
Add a new focus area only when the existing tags cannot describe a benchmark;
open an issue or discuss it in a pull request first.

## Focus areas

| Tag | Meaning |
| --- | --- |
| `anomaly-detection` | Detecting retinal anomalies, including seen/unseen and open-set anomaly evaluation. |
| `clinical-reasoning` | Multi-stage or cross-modal reasoning across the clinical workflow. |
| `cross-modal-learning` | Training or evaluation across eye-imaging modalities, including missing-modality and knowledge-transfer settings. |
| `dataset` | A benchmark release organised around a new dataset, instruction corpus, or annotation resource. |
| `fine-grained-understanding` | Anatomy, lesion, modality, or image-quality perception at fine granularity. |
| `general-medical` | Not eye-specific, but includes ophthalmic subsets or ophthalmic-relevant tasks. |
| `hallucination` | Factual or visual hallucination evaluation, not only diagnostic accuracy. |
| `image-quality` | Image-quality assessment, including pixel-level or explainable evaluation. |
| `knowledge` | Clinical knowledge and reasoning assessed through exams, multiple-choice questions, or structured text. |
| `model-generalization` | Distribution shift, cross-dataset transfer, calibration, subgroup fairness, or robustness. |
| `multimodal-vqa` | Visual question answering over ophthalmic images and text. |
| `ophthalmic-diagnosis` | End-to-end ophthalmic disease recognition or diagnosis. |
| `retinal-screening` | Screening-oriented retinal classification, including referable-disease settings. |

## Field rules

- **`id`** is lowercase kebab-case and equals the filename stem.
- **`name`** is the short display name used in the README table.
- **`full_name`** is the full title of the benchmark paper.
- **`year`** is the formal publication year when a peer-reviewed venue exists;
  otherwise it is the year of the first preprint.
- **`status`** is `peer_reviewed` for a journal, conference, or findings-track
  paper and `preprint` when no peer-reviewed publication was found.
- **`venue`** is the journal, conference, findings venue, or `arXiv preprint`.
- **`focus`** is a non-empty array of tags from the table above.
- **`modalities`** is a non-empty array of imaging modalities or text. Write
  the modality, not a dataset name.
- **`evaluation`** is a non-empty array of the benchmark's evaluation tasks or
  capability dimensions. Keep each item short.
- **`scope`** is a one- or two-sentence factual summary of coverage.
- **`why_it_matters`** explains the gap the benchmark addresses. Avoid rankings
  and claims about current state-of-the-art performance.
- **`links`** is an object whose values are `https://` URLs. Include at least
  `paper` or `arxiv`. Allowed keys are `paper`, `arxiv`, `doi`, `code`,
  `dataset`, `leaderboard`, `project`, `proceedings`, and `video`. Link to
  official sources only.
- **`last_verified`** is the ISO date on which the record was last checked.

Focus tags describe the benchmark, not the model. A benchmark can have several
tags. Use the narrowest tags that are accurate; do not add tags just because a
related task is discussed in the paper. Records must not contain leaderboard
scores or claims that a method is state of the art.
