"""CLI: run, run --doc <id>, run --dry-run, validate."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(prog="fieldserve-ingest")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="Run the ingestion pipeline")
    run.add_argument("--doc", help="Ingest a single document by id")
    run.add_argument("--dry-run", action="store_true", help="Do not write anything")

    sub.add_parser("validate", help="Validate against contracts/")

    args = parser.parse_args()
    raise NotImplementedError(args.command)


if __name__ == "__main__":
    main()
