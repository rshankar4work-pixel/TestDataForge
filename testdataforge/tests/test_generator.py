import pytest
from testdataforge import generate_records, validate_schema

SCHEMA = {"fields": {
    "name": {"type": "name"},
    "age": {"type": "integer", "min": 18, "max": 65},
    "active": {"type": "boolean"},
    "segment": {"type": "choice", "choices": ["a", "b"]}
}}

def test_generation_count_and_shape():
    records = generate_records(SCHEMA, 12, seed=3)
    assert len(records) == 12
    assert set(records[0]) == {"name", "age", "active", "segment"}

def test_generation_is_deterministic():
    assert generate_records(SCHEMA, 10, seed=42) == generate_records(SCHEMA, 10, seed=42)

def test_numeric_constraints_are_respected():
    records = generate_records(SCHEMA, 100, seed=4)
    assert all(18 <= row["age"] <= 65 for row in records)

def test_negative_count_rejected():
    with pytest.raises(ValueError):
        generate_records(SCHEMA, -1)

def test_invalid_choice_schema_rejected():
    with pytest.raises(ValueError):
        validate_schema({"fields": {"status": {"type": "choice", "choices": []}}})
