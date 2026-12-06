"""Portable dataset catalogue validation and search."""

import json
import re
from datetime import date
from urllib.parse import urlparse


SCHEMA_VERSION = "1.0"
VALID_LICENSE_STATUSES = {
    "publisher-stated",
    "not-stated",
    "restricted",
    "custom",
    "public-domain",
}


def _is_http_url(value):
    if not isinstance(value, str):
        return False

    parsed = urlparse(value)
    return (
        parsed.scheme in ("http", "https")
        and bool(parsed.netloc)
        and "." in parsed.netloc
    )


def _is_date(value):
    if not isinstance(value, str):
        return False
    try:
        date.fromisoformat(value)
        return True
    except ValueError:
        return False


def load_catalogue(path):
    """Load a UTF-8 JSON catalogue."""
    with open(path, "r", encoding="utf-8") as stream:
        return json.load(stream)


def validate_catalogue(catalogue):
    """Return a list of catalogue validation errors.

    An empty list means the catalogue passed this project's
    metadata validation rules. It does not certify data quality
    or grant redistribution rights.
    """
    errors = []

    if not isinstance(catalogue, dict):
        return ["Catalogue must be a JSON object"]

    if catalogue.get("schema_version") != SCHEMA_VERSION:
        errors.append(
            "schema_version must be {}".format(SCHEMA_VERSION)
        )

    datasets = catalogue.get("datasets")

    if not isinstance(datasets, list):
        errors.append("datasets must be an array")
        return errors

    seen_ids = set()

    for index, dataset in enumerate(datasets):
        prefix = "datasets[{}]".format(index)

        if not isinstance(dataset, dict):
            errors.append("{} must be an object".format(prefix))
            continue

        required_text = (
            "id",
            "title",
            "description",
            "publisher",
        )

        for field in required_text:
            value = dataset.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(
                    "{}.{} must be a non-empty string".format(prefix, field)
                )

        dataset_id = dataset.get("id")

        if isinstance(dataset_id, str) and dataset_id:
            if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", dataset_id):
                errors.append(
                    "{}.id must use lowercase kebab-case".format(prefix)
                )

            if dataset_id in seen_ids:
                errors.append(
                    "{}.id is duplicated: {}".format(prefix, dataset_id)
                )
            seen_ids.add(dataset_id)

        for field in ("source_url", "access_url"):
            value = dataset.get(field)
            if not _is_http_url(value):
                errors.append(
                    "{}.{} must be a valid HTTP(S) URL".format(prefix, field)
                )

        for field in ("topics", "geographic_coverage", "formats"):
            values = dataset.get(field)

            if (
                not isinstance(values, list)
                or not values
                or any(
                    not isinstance(item, str) or not item.strip()
                    for item in values
                )
            ):
                errors.append(
                    "{}.{} must be a non-empty array of strings".format(
                        prefix, field
                    )
                )

        license_info = dataset.get("license")

        if not isinstance(license_info, dict):
            errors.append("{}.license must be an object".format(prefix))
        else:
            status = license_info.get("status")

            if status not in VALID_LICENSE_STATUSES:
                errors.append(
                    "{}.license.status is not supported".format(prefix)
                )

            name = license_info.get("name")
            if not isinstance(name, str) or not name.strip():
                errors.append(
                    "{}.license.name must be a non-empty string".format(prefix)
                )

            license_url = license_info.get("url")
            if license_url is not None and not _is_http_url(license_url):
                errors.append(
                    "{}.license.url must be a valid HTTP(S) URL or null".format(prefix)
                )

            # Never allow an unstated or restricted licence to be
            # silently represented as an open licence.
            if status in ("not-stated", "restricted") and license_info.get("open") is True:
                errors.append(
                    "{}.license cannot claim open reuse when status is {}".format(
                        prefix, status
                    )
                )

        verified = dataset.get("last_verified")
        if not _is_date(verified):
            errors.append(
                "{}.last_verified must use YYYY-MM-DD".format(prefix)
            )

        temporal = dataset.get("temporal_coverage")
        if temporal is not None:
            if not isinstance(temporal, dict):
                errors.append(
                    "{}.temporal_coverage must be an object or null".format(prefix)
                )
            else:
                for bound in ("start", "end"):
                    value = temporal.get(bound)
                    if value is not None and not isinstance(value, (str, int)):
                        errors.append(
                            "{}.temporal_coverage.{} must be text, integer or null".format(
                                prefix, bound
                            )
                        )

    return errors


def search_datasets(
    catalogue,
    query=None,
    topic=None,
    publisher=None,
):
    """Find catalogue records using case-insensitive metadata search."""
    datasets = catalogue.get("datasets", [])

    if not isinstance(datasets, list):
        return []

    results = []

    for dataset in datasets:
        if not isinstance(dataset, dict):
            continue

        if topic:
            topics = dataset.get("topics", [])
            if not any(topic.lower() == item.lower() for item in topics):
                continue

        if publisher:
            name = dataset.get("publisher", "")
            if publisher.lower() not in name.lower():
                continue

        if query:
            searchable = [
                dataset.get("id", ""),
                dataset.get("title", ""),
                dataset.get("description", ""),
                dataset.get("publisher", ""),
            ]
            searchable.extend(dataset.get("topics", []))
            searchable.extend(dataset.get("geographic_coverage", []))

            combined = " ".join(
                item for item in searchable if isinstance(item, str)
            )

            if query.lower() not in combined.lower():
                continue

        results.append(dataset)

    return results
