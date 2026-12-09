import argparse
import sys
from . import __version__
from .generator import generate_records
from .schema import load_schema
from .writers import write_records

def build_parser():
    parser = argparse.ArgumentParser(prog="testdataforge", description="Generate deterministic synthetic test data.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="Validate a JSON schema.")
    validate.add_argument("--schema", required=True)
    generate = sub.add_parser("generate", help="Generate synthetic records.")
    generate.add_argument("--schema", required=True)
    generate.add_argument("--count", type=int, required=True)
    generate.add_argument("--seed", type=int, default=None)
    generate.add_argument("--format", choices=["csv", "json"], default="csv")
    generate.add_argument("--out", required=True)
    return parser

def main():
    args = build_parser().parse_args()
    try:
        schema = load_schema(args.schema)
        if args.command == "validate":
            print("Schema is valid.")
            return 0
        records = generate_records(schema, args.count, args.seed)
        write_records(records, args.format, args.out)
        print(f"Wrote {len(records)} synthetic records to {args.out}")
        return 0
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
