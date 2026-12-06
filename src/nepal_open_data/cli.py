"""Command-line catalogue validation and discovery."""

import argparse
import json
import sys

from .catalogue import (
    load_catalogue,
    validate_catalogue,
    search_datasets,
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate and search Nepal open-data catalogues."
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser(
        "validate", help="Validate a catalogue JSON file"
    )
    validate_parser.add_argument("file")

    search_parser = subparsers.add_parser(
        "search", help="Search dataset metadata"
    )
    search_parser.add_argument("file")
    search_parser.add_argument("--query")
    search_parser.add_argument("--topic")
    search_parser.add_argument("--publisher")

    args = parser.parse_args(argv)

    try:
        catalogue = load_catalogue(args.file)
    except (OSError, json.JSONDecodeError) as exc:
        print("Error: {}".format(exc), file=sys.stderr)
        return 2

    if args.command == "validate":
        errors = validate_catalogue(catalogue)

        report = {
            "valid": not errors,
            "datasets": len(catalogue.get("datasets", []))
                if isinstance(catalogue, dict)
                and isinstance(catalogue.get("datasets"), list)
                else 0,
            "errors": errors,
        }

        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if not errors else 1

    errors = validate_catalogue(catalogue)

    if errors:
        print(
            json.dumps({"valid": False, "errors": errors},
                       ensure_ascii=False, indent=2),
            file=sys.stderr,
        )
        return 1

    results = search_datasets(
        catalogue,
        query=args.query,
        topic=args.topic,
        publisher=args.publisher,
    )

    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
