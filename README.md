<div align="center">

  <img src="https://raw.githubusercontent.com/ZEROAILAB/ZEROAILAB/main/zero-ai-lab.svg" alt="ZERO AI Lab" width="320"/>

  <h1>Nepal Open Data</h1>
  <p><strong>A portable dataset catalogue, validation engine and discovery CLI for data relevant to Nepal.</strong></p>
  <p>
    <a href="https://github.com/ZEROAILAB"><img src="https://img.shields.io/badge/ZERO%20AI%20LAB-RESEARCH-0E7490?style=for-the-badge" alt="ZERO AI Lab"/></a>
    <img src="https://img.shields.io/badge/category-Open%20Data-334155?style=for-the-badge" alt="Open Data"/>
    <img src="https://img.shields.io/badge/status-early%20development-64748B?style=for-the-badge" alt="early development"/>
  </p>
  <p><a href="https://github.com/ZEROAILAB">Organization</a> · <a href="https://github.com/ZEROAILAB/nepal-open-data">Repository</a></p>

</div>

---

A portable dataset catalogue format, validation engine and discovery CLI for data relevant to Nepal.

**Version:** 0.1.0  
**Status:** Early development  
**Maintained by:** ZERO AI Lab

## Why this project?

Nepal-related datasets are published by many organizations and catalogues. This repository focuses on interoperable metadata, source attribution, licence clarity and validation rather than claiming ownership of source data or duplicating existing portals.

It is designed to reference original publishers and work alongside other Nepal data directories.

## First release

- Structured JSON catalogue
- Dataset metadata validation
- Source, access and publisher fields
- Explicit licence status
- Topic and geographic coverage metadata
- Search by title, publisher and topic
- Python API and command-line interface

## Installation

    git clone https://github.com/ZEROAILAB/nepal-open-data.git
    cd nepal-open-data
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e .

## Validate the catalogue

    nepal-open-data validate catalogue.json

## Search

    nepal-open-data search catalogue.json --query GDP

    nepal-open-data search catalogue.json --topic economy

    nepal-open-data search catalogue.json --publisher "World Bank"

## Metadata principles

Every record should include:

- Stable dataset ID and title
- Description and original publisher
- Source page and access URL
- Licence name, identifier, URL and status
- Geographic coverage and topics
- Available formats
- Last verification date
- Temporal coverage where known

Licence status must be explicit:

- `publisher-stated`
- `not-stated`
- `restricted`
- `custom`
- `public-domain`

A missing licence is not permission to redistribute data. Catalogue validation checks metadata structure; it does not certify legal rights or the correctness of a dataset.

## Seed record

The initial catalogue contains the World Bank's GDP (current US$) indicator for Nepal:

- Indicator: `NY.GDP.MKTP.CD`
- Publisher: World Bank
- Source page: https://data.worldbank.org/indicator/NY.GDP.MKTP.CD?locations=NP
- API: https://api.worldbank.org/v2/country/NPL/indicator/NY.GDP.MKTP.CD?format=json
- Source page displays CC BY-4.0.

Always review the publisher's current licence and attribution terms before reuse.

## Existing Nepal data resources

This project aims to interoperate with, not replace, existing resources such as:

- DataNepal: https://datanepal.org/
- Nepal Open Data Directory: https://data.nikunjapanthi.com.np/

## Important limitations

See the [catalogue model note](docs/catalogue-model.md) for implemented validation rules, license-status semantics, and search behavior.

- The catalogue is an index, not a mirror of source datasets.
- The initial release contains one verified seed record.
- No dataset is automatically downloaded or redistributed.
- Source metadata can change; verification dates must be refreshed.
- Catalogue validation does not guarantee dataset accuracy, completeness, or licensing rights.

## Tests

    python -m unittest discover -s tests -v

## Contributing

Contributions are welcome. Include original publisher links, licence evidence, retrieval dates and accurate metadata. Never infer an open licence merely because a file can be downloaded.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License applies to the software in this repository. Each catalogued dataset retains its own source licence.
