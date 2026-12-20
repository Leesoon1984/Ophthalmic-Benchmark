# Contributing

Thanks for helping keep the registry accurate. It is a community-maintained
index of ophthalmic AI evaluation benchmarks, and every record is backed by a
paper and, where available, official code or data links.

## Add or update a benchmark

1. Check whether a record already exists in `benchmarks/`. Update it instead
   of creating a duplicate.
2. Read `docs/taxonomy.md` and the closest existing record.
3. Create `benchmarks/<id>.json` following
   `schema/benchmark.schema.json`. The `id` must be lowercase kebab-case and
   must equal the filename stem.
4. Verify `full_name`, `year`, `status`, `venue`, and every URL against the
   paper or its official project page. Use the publication year, not the arXiv
   submission year, when a peer-reviewed version exists. When there is no
   peer-reviewed venue, use `status: "preprint"` and set `year` to the first
   preprint year.
5. Set `last_verified` to the ISO date on which you checked the record.
6. Regenerate the README and validate everything:

   ```bash
   python -m ophbench render
   python -m ophbench validate
   python -m ophbench render --check
   python -m unittest discover -s tests -v
   ```

7. Commit both the record and any generated README changes. Use a
   Conventional Commit message such as `feat(registry): add OCT-Bench` or
   `fix(registry): correct LMOD venue`.

## Editorial rules

- One benchmark per record file. Do not create a record for a paper that only
  reports a new model or dataset without an evaluation protocol.
- Use official links only: the paper landing page, arXiv, DOI, code repository,
  dataset page, project page, or leaderboard. Do not link third-party mirrors.
- Do not include leaderboard scores, rankings, or state-of-the-art claims.
  Those change quickly and belong on the linked leaderboard or in the paper.
- General medical benchmarks belong here only when they contain ophthalmic
  subsets or ophthalmic-relevant tasks, and they must carry the
  `general-medical` focus tag. Explain the ophthalmic part in `scope`.
- `why_it_matters` explains the evaluation gap addressed by the benchmark. It
  is not a personal endorsement or a review of result quality.
- Keep `modalities` to the modality categories. Use consistent wording, for
  example `Color fundus photography (CFP)` and `Optical coherence tomography (OCT)`.
- If you cannot verify a field, leave out the record rather than guessing.

## Reporting problems

If you find a wrong venue, year, or broken link, open an issue with the record
filename and the corrected source. Please do not include sensitive patient data
or unpublished manuscripts in an issue.
