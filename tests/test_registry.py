import copy
import json
import unittest

from ophbench.registry import (
    DATA_DIR,
    FOCUS_AREAS,
    LINK_KEYS,
    README_PATH,
    REQUIRED_FIELDS,
    load_benchmarks,
    render_readme,
    validate_record,
    validate_registry,
)


class _FakeFile:
    def __init__(self, name, text):
        self.name = name
        self._text = text

    def read_text(self, encoding="utf-8"):
        return self._text

    def __lt__(self, other):
        return self.name < other.name


class _FakeDirectory:
    def __init__(self, files):
        self._files = files

    def is_dir(self):
        return True

    def glob(self, pattern):
        return list(self._files)


class RegistryIntegrityTests(unittest.TestCase):
    def test_registry_is_valid(self):
        self.assertEqual(validate_registry(), [])

    def test_ids_match_filenames(self):
        paths = sorted(DATA_DIR.glob("*.json"))
        ids = {path.stem for path in paths}
        self.assertEqual(ids, {record["id"] for record in load_benchmarks()})
        self.assertEqual(len(paths), len(ids))

    def test_registry_covers_core_ophthalmic_benchmarks(self):
        ids = {record["id"] for record in load_benchmarks()}
        self.assertGreaterEqual(len(ids), 14)
        for expected in (
            "eh-benchmark",
            "focus",
            "funpiq",
            "benchread",
            "x-pcr",
            "oct-bench",
        ):
            self.assertIn(expected, ids)

    def test_taxonomy_documents_every_focus_area(self):
        taxonomy = (README_PATH.parent / "docs" / "taxonomy.md").read_text(encoding="utf-8")
        for area in FOCUS_AREAS:
            self.assertIn(f"`{area}`", taxonomy)

    def test_readme_is_in_sync_with_records(self):
        current = README_PATH.read_text(encoding="utf-8")
        self.assertEqual(render_readme(current, load_benchmarks()), current)

    def test_json_schema_matches_validator_vocabularies(self):
        schema = json.loads(
            (README_PATH.parent / "schema" / "benchmark.schema.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(set(schema["required"]), set(REQUIRED_FIELDS))
        self.assertEqual(
            tuple(schema["properties"]["focus"]["items"]["enum"]), FOCUS_AREAS
        )
        self.assertEqual(
            set(schema["properties"]["links"]["properties"]), set(LINK_KEYS)
        )


class RecordValidationTests(unittest.TestCase):
    def setUp(self):
        self.record = copy.deepcopy(load_benchmarks()[0])

    def test_valid_record_has_no_errors(self):
        errors = validate_record(self.record, f"{self.record['id']}.json")
        self.assertEqual(errors, [])

    def test_rejects_unknown_focus_tag(self):
        self.record["focus"] = ["not-a-tag"]
        errors = validate_record(self.record)
        self.assertTrue(any("unknown focus tag" in error for error in errors))

    def test_rejects_non_https_link(self):
        self.record["links"]["paper"] = "http://example.org/paper"
        errors = validate_record(self.record)
        self.assertTrue(any("https://" in error for error in errors))

    def test_rejects_filename_mismatch(self):
        errors = validate_record(self.record, "different-name.json")
        self.assertTrue(any("must match the filename" in error for error in errors))

    def test_rejects_non_integer_year(self):
        self.record["year"] = "2025"
        errors = validate_record(self.record)
        self.assertTrue(any("'year' must be an integer" in error for error in errors))

    def test_registry_reports_invalid_json(self):
        directory = _FakeDirectory([_FakeFile("broken.json", "{not json")])
        errors = validate_registry(directory)
        self.assertTrue(any("could not parse JSON" in error for error in errors))

    def test_registry_reports_duplicate_ids(self):
        payload = json.dumps(self.record)
        directory = _FakeDirectory(
            [_FakeFile("one.json", payload), _FakeFile("two.json", payload)]
        )
        errors = validate_registry(directory)
        self.assertTrue(any("duplicate id" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
