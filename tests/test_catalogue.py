import json
import os
import tempfile
import unittest

from nepal_open_data import (
    load_catalogue,
    validate_catalogue,
    search_datasets,
)


def valid_record():
    return {
        "id": "nepal-population",
        "title": "Nepal population",
        "description": "Population dataset for Nepal.",
        "publisher": "Example Publisher",
        "source_url": "https://example.org/source",
        "access_url": "https://example.org/data.json",
        "license": {
            "name": "CC BY 4.0",
            "id": "CC-BY-4.0",
            "url": "https://creativecommons.org/licenses/by/4.0/",
            "status": "publisher-stated",
            "open": True,
        },
        "topics": ["population"],
        "geographic_coverage": ["Nepal"],
        "temporal_coverage": {"start": "2020", "end": "2025"},
        "formats": ["JSON"],
        "last_verified": "2026-12-06",
    }


def valid_catalogue():
    return {
        "schema_version": "1.0",
        "catalogue_name": "Test catalogue",
        "datasets": [valid_record()],
    }


class TestValidation(unittest.TestCase):

    def test_valid_catalogue(self):
        self.assertEqual(validate_catalogue(valid_catalogue()), [])

    def test_rejects_non_object(self):
        self.assertTrue(validate_catalogue([]))

    def test_rejects_wrong_schema_version(self):
        data = valid_catalogue()
        data["schema_version"] = "9.0"
        self.assertTrue(validate_catalogue(data))

    def test_rejects_missing_datasets_array(self):
        self.assertTrue(validate_catalogue({"schema_version": "1.0"}))

    def test_rejects_missing_required_field(self):
        data = valid_catalogue()
        del data["datasets"][0]["publisher"]
        self.assertTrue(validate_catalogue(data))

    def test_rejects_bad_id(self):
        data = valid_catalogue()
        data["datasets"][0]["id"] = "Nepal Population"
        self.assertTrue(validate_catalogue(data))

    def test_rejects_duplicate_ids(self):
        data = valid_catalogue()
        data["datasets"].append(valid_record())
        self.assertTrue(validate_catalogue(data))

    def test_rejects_invalid_source_url(self):
        data = valid_catalogue()
        data["datasets"][0]["source_url"] = "not-a-url"
        self.assertTrue(validate_catalogue(data))

    def test_rejects_invalid_license_status(self):
        data = valid_catalogue()
        data["datasets"][0]["license"]["status"] = "unknown"
        self.assertTrue(validate_catalogue(data))

    def test_rejects_unstated_license_claimed_open(self):
        data = valid_catalogue()
        data["datasets"][0]["license"]["status"] = "not-stated"
        self.assertTrue(validate_catalogue(data))

    def test_rejects_bad_verification_date(self):
        data = valid_catalogue()
        data["datasets"][0]["last_verified"] = "06/12/2026"
        self.assertTrue(validate_catalogue(data))

    def test_rejects_empty_topics(self):
        data = valid_catalogue()
        data["datasets"][0]["topics"] = []
        self.assertTrue(validate_catalogue(data))


class TestSearch(unittest.TestCase):

    def test_search_title(self):
        results = search_datasets(valid_catalogue(), query="population")
        self.assertEqual(len(results), 1)

    def test_search_publisher(self):
        results = search_datasets(
            valid_catalogue(), publisher="example"
        )
        self.assertEqual(len(results), 1)

    def test_search_topic(self):
        results = search_datasets(
            valid_catalogue(), topic="population"
        )
        self.assertEqual(len(results), 1)

    def test_search_no_match(self):
        results = search_datasets(valid_catalogue(), query="health")
        self.assertEqual(results, [])

    def test_combined_filters(self):
        results = search_datasets(
            valid_catalogue(),
            query="Nepal",
            topic="population",
            publisher="Example",
        )
        self.assertEqual(len(results), 1)


class TestFileLoading(unittest.TestCase):

    def test_load_catalogue(self):
        data = valid_catalogue()

        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".json", delete=False
        ) as stream:
            json.dump(data, stream)
            path = stream.name

        try:
            self.assertEqual(load_catalogue(path), data)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
