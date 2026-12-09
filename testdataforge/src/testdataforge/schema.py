import json
from pathlib import Path

SUPPORTED_TYPES = {"name", "email", "integer", "decimal", "date", "boolean", "choice", "uuid"}

def validate_schema(schema: dict) -> None:
    if not isinstance(schema, dict) or not isinstance(schema.get("fields"), dict) or not schema["fields"]:
        raise ValueError("Schema must contain a non-empty 'fields' object.")
    for field_name, spec in schema["fields"].items():
        if not isinstance(field_name, str) or not field_name:
            raise ValueError("Field names must be non-empty strings.")
        if not isinstance(spec, dict):
            raise ValueError(f"Definition for '{field_name}' must be an object.")
        kind = spec.get("type")
        if kind not in SUPPORTED_TYPES:
            raise ValueError(f"Unsupported type for '{field_name}': {kind!r}.")
        if kind == "choice" and (not isinstance(spec.get("choices"), list) or not spec["choices"]):
            raise ValueError(f"'{field_name}' requires a non-empty 'choices' list.")
        if kind in {"integer", "decimal"}:
            low, high = spec.get("min", 0), spec.get("max", 100)
            if low > high:
                raise ValueError(f"'{field_name}' has min greater than max.")
        if kind == "date":
            from datetime import date
            try:
                start = date.fromisoformat(spec.get("start", "2020-01-01"))
                end = date.fromisoformat(spec.get("end", "2025-12-31"))
            except ValueError as exc:
                raise ValueError(f"'{field_name}' has an invalid ISO date.") from exc
            if start > end:
                raise ValueError(f"'{field_name}' has start after end.")

def load_schema(path: str | Path) -> dict:
    try:
        schema = json.loads(Path(path).read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON schema: {exc}") from exc
    validate_schema(schema)
    return schema
