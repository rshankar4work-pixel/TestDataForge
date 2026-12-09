import random
import uuid
from datetime import date, timedelta
from decimal import Decimal
from .schema import validate_schema

_FIRST = ["Avery", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Cameron", "Jamie", "Drew", "Quinn"]
_LAST = ["Shah", "Patel", "Morgan", "Kim", "Garcia", "Brown", "Singh", "Chen", "Taylor", "Reed"]

def _value(spec: dict, rng: random.Random):
    kind = spec["type"]
    if spec.get("required", True) is False and rng.random() < 0.1:
        return None
    if kind == "name":
        return f"{rng.choice(_FIRST)} {rng.choice(_LAST)}"
    if kind == "email":
        domain = spec.get("domain", "example.test")
        local = f"user{rng.randint(1000, 999999)}"
        return f"{local}@{domain}"
    if kind == "integer":
        return rng.randint(int(spec.get("min", 0)), int(spec.get("max", 100)))
    if kind == "decimal":
        precision = int(spec.get("precision", 2))
        if not 0 <= precision <= 8:
            raise ValueError("Decimal precision must be between 0 and 8.")
        value = rng.uniform(float(spec.get("min", 0)), float(spec.get("max", 100)))
        return str(Decimal(str(value)).quantize(Decimal("1." + "0" * precision)))
    if kind == "date":
        start = date.fromisoformat(spec.get("start", "2020-01-01"))
        end = date.fromisoformat(spec.get("end", "2025-12-31"))
        span = (end - start).days
        return (start + timedelta(days=rng.randint(0, span))).isoformat()
    if kind == "boolean":
        return rng.choice([True, False])
    if kind == "choice":
        return rng.choice(spec["choices"])
    if kind == "uuid":
        return str(uuid.UUID(int=rng.getrandbits(128), version=4))
    raise ValueError(f"Unsupported type: {kind}")

def generate_records(schema: dict, count: int, seed: int | None = None) -> list[dict]:
    validate_schema(schema)
    if not isinstance(count, int) or count < 0:
        raise ValueError("count must be a non-negative integer.")
    rng = random.Random(seed)
    return [
        {name: _value(spec, rng) for name, spec in schema["fields"].items()}
        for _ in range(count)
    ]
