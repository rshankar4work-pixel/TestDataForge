# TestDataForge

A lightweight, deterministic synthetic test-data generator for QA, development, demos, and local testing.

TestDataForge creates realistic-shaped **synthetic** records from a small JSON schema. It does not connect to production systems, ingest customer records, or claim to anonymize real data.

## Why it exists

Teams often need repeatable datasets to test application behavior without copying production data into lower environments. TestDataForge provides a small, transparent CLI for generating repeatable CSV or JSON fixtures.

## Features

- Deterministic output with a seed (same schema + seed = same records).
- CSV and JSON output.
- Built-in field types: `name`, `email`, `integer`, `decimal`, `date`, `boolean`, `choice`, and `uuid`.
- Required fields and simple value constraints.
- Schema validation with actionable errors.
- No external runtime dependencies.
- Safe-by-default: generated values are synthetic and should not be treated as real identities.

## Requirements

- Python 3.10+

## Quick start

```bash
git clone https://github.com/YOUR-USERNAME/testdataforge.git
cd testdataforge
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
```

Generate 100 CSV records:

```bash
testdataforge generate --schema examples/customer.schema.json --count 100 --seed 42 --format csv --out customers.csv
```

Generate JSON:

```bash
testdataforge generate --schema examples/customer.schema.json --count 25 --seed 42 --format json --out customers.json
```

Validate a schema:

```bash
testdataforge validate --schema examples/customer.schema.json
```

## Schema format

```json
{
  "fields": {
    "customer_id": {"type": "uuid"},
    "full_name": {"type": "name"},
    "email": {"type": "email"},
    "age": {"type": "integer", "min": 18, "max": 90},
    "is_active": {"type": "boolean"},
    "segment": {"type": "choice", "choices": ["retail", "business", "premium"]}
  }
}
```

Supported field definitions:

| Type | Options |
|---|---|
| `name` | none |
| `email` | optional `domain` |
| `integer` | `min`, `max` |
| `decimal` | `min`, `max`, `precision` |
| `date` | `start`, `end` (ISO dates) |
| `boolean` | none |
| `choice` | `choices` (non-empty list) |
| `uuid` | none |

Any field can include `"required": false` to allow a generated `null` value occasionally. Fields are required by default.

## Python API

```python
from testdataforge import generate_records, load_schema

schema = load_schema("examples/customer.schema.json")
records = generate_records(schema, count=10, seed=7)
print(records[0])
```

## Responsible use

- Do not use generated records to impersonate real people.
- Do not interpret synthetic output as anonymized production data.
- Review generated fixtures before using them in regulated or safety-critical testing.
- This tool does not guarantee compliance with any law or standard.

## Development

```bash
pip install -e ".[dev]"
pytest
```

## Roadmap

- [ ] Additional formats (Parquet, SQL inserts)
- [ ] Cross-field constraints and relationships
- [ ] Schema import from JSON Schema
- [ ] More locale-aware synthetic values
- [ ] Performance benchmarks for large datasets

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports and focused pull requests are welcome.

## License

MIT. See [LICENSE](LICENSE).
