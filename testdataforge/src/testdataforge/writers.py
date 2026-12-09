import csv
import json

def write_records(records: list[dict], output_format: str, output_path: str) -> None:
    if output_format == "json":
        with open(output_path, "w", encoding="utf-8") as handle:
            json.dump(records, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
        return
    if output_format == "csv":
        if not records:
            raise ValueError("Cannot infer CSV columns from zero records.")
        with open(output_path, "w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(records[0].keys()))
            writer.writeheader()
            writer.writerows(records)
        return
    raise ValueError("Format must be 'csv' or 'json'.")
