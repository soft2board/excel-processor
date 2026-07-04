#!/usr/bin/env python3
import argparse
import logging
import sys
from pathlib import Path

import yaml

from processor.cleaner import DataCleaner
from processor.merger import DataMerger
from processor.transformer import DataTransformer
from processor.reporter import DataReporter

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("main")


def load_config(path: str = "config.yaml") -> dict:
    config_path = Path(path)
    if config_path.exists():
        with open(config_path) as f:
            return yaml.safe_load(f) or {}
    return {}


def list_files(input_dir: str, pattern: str = "*"):
    base = Path(input_dir)
    if not base.exists():
        logger.warning("Input directory not found: %s", input_dir)
        return []
    return [str(f) for f in base.glob(pattern) if f.is_file()]


def main():
    parser = argparse.ArgumentParser(description="Excel/CSV Data Processor")
    subparsers = parser.add_subparsers(dest="command", required=True)

    clean_parser = subparsers.add_parser("clean", help="Clean data file")
    clean_parser.add_argument("input", help="Input file path")
    clean_parser.add_argument("--output", "-o", help="Output file path")

    merge_parser = subparsers.add_parser("merge", help="Merge multiple files")
    merge_parser.add_argument("inputs", nargs="+", help="Input files to merge")
    merge_parser.add_argument("--output", "-o", default="merged.xlsx")

    transform_parser = subparsers.add_parser("transform", help="Transform data")
    transform_parser.add_argument("input", help="Input file")
    transform_parser.add_argument("--output", "-o", help="Output file")

    report_parser = subparsers.add_parser("report", help="Generate data report")
    report_parser.add_argument("input", help="Input file")
    report_parser.add_argument("--title", default="Data Report")

    list_parser = subparsers.add_parser("list", help="List files in input directory")
    list_parser.add_argument("--dir", default="input")

    args = parser.parse_args()
    config = load_config()

    if args.command == "list":
        files = list_files(args.dir)
        if files:
            logger.info("Files in %s:", args.dir)
            for f in files:
                logger.info("  %s", f)
        else:
            logger.info("No files found in %s", args.dir)
        return

    if args.command == "clean":
        processor = DataCleaner(config)
        output = args.output or f"output/cleaned_{Path(args.input).name}"
        processor.clean_and_save(args.input, output)

    elif args.command == "merge":
        processor = DataMerger(config)
        files = args.inputs if args.inputs else list_files(config.get("input_dir", "input"))
        processor.merge_and_save(files, args.output)

    elif args.command == "transform":
        processor = DataTransformer(config)
        output = args.output or f"output/transformed_{Path(args.input).name}"
        processor.transform_and_save(args.input, output)

    elif args.command == "report":
        processor = DataReporter(config)
        df = processor.load_file(args.input)
        processor.generate_report(df, title=args.title)


if __name__ == "__main__":
    main()
