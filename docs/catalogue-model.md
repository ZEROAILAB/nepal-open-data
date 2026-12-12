# Dataset catalogue model

`nepal_open_data.catalogue` loads JSON records, validates metadata, and performs case-insensitive text filtering. It is a discovery index, not a data host, quality certification, or license decision service.

```mermaid
flowchart LR
  J[JSON catalogue] --> S[Schema version]
  S --> R[Required metadata]
  R --> U[Source and access URLs]
  U --> L[License status consistency]
  L --> D[ISO last-verified date]
  D --> V[Validated catalogue]
  V --> Q[Query / topic / publisher filters]
```

Each dataset record is expected to identify an ID, title, description, publisher, source and access URLs, topics, geographic coverage, formats, license metadata, and a verification date. Optional temporal coverage is descriptive. Search is substring matching over selected metadata fields, not semantic retrieval.

## License fields are evidence labels

Statuses such as `publisher-stated`, `not-stated`, `restricted`, `custom`, and `public-domain` record the catalogue's understanding of license evidence. The validator prevents a `not-stated` or `restricted` record from claiming open reuse. Passing validation does not verify the publisher's statement, resolve conflicting rights, or grant reuse rights. Preserve the upstream license URL and interpretation notes.

## Future contributor guidance

Keep source URL, access URL, and license URL distinct. Record when a person last checked the source and what they checked. Avoid copying source datasets into this repository unless redistribution rights are explicit. The current schema validates metadata shape and selected consistency rules; it does not validate the quality, accessibility, or continued availability of external data.
