#!/usr/bin/env python3
"""
cut - cut out selected portions of each line of a file.
A Python implementation of the Unix cut command.

Supports:
  -f FIELDS   Select fields (comma or space separated list, e.g. -f1,2 or -f "1 2")
  -d DELIM    Use DELIM as the field delimiter (default: tab)
  FILE        File(s) to process; use '-' or omit for stdin

Usage examples:
  cut -f2 sample.tsv
  cut -f1 -d, fourchords.csv
  cut -f1,2 sample.tsv
  cut -d, -f"1 2" fourchords.csv
  tail -n5 fourchords.csv | cut -d, -f"1 2"
  tail -n5 fourchords.csv | cut -d, -f"1 2" -
"""

import sys
import argparse


def parse_fields(fields_str: str) -> list[int]:
    """
    Parse a field specification string into a sorted list of 0-based field indices.
    Accepts comma-separated or space-separated field numbers (1-based).

    e.g. "1,2" -> [0, 1]
         "1 2" -> [0, 1]
         "2"   -> [1]
    """
    # Replace commas with spaces and split on whitespace
    parts = fields_str.replace(",", " ").split()
    indices = []
    for part in parts:
        try:
            n = int(part)
            if n < 1:
                print(f"cut: fields are numbered from 1", file=sys.stderr)
                sys.exit(1)
            indices.append(n - 1)  # convert to 0-based
        except ValueError:
            print(f"cut: invalid field value '{part}'", file=sys.stderr)
            sys.exit(1)
    return sorted(indices)


def process_lines(lines, delimiter: str, fields: list[int]):
    """
    Process an iterable of lines, printing the selected fields joined by the delimiter.
    Lines that don't contain the delimiter are printed as-is (matching real cut behaviour).
    """
    for line in lines:
        line = line.rstrip("\n").rstrip("\r")
        parts = line.split(delimiter)

        if len(parts) == 1:
            # Line has no delimiter — print the whole line unchanged (unix cut behaviour)
            print(line)
        else:
            selected = []
            for idx in fields:
                if idx < len(parts):
                    selected.append(parts[idx])
                # Fields beyond the end of the line are silently omitted
            print(delimiter.join(selected))


def process_file(filepath: str, delimiter: str, fields: list[int]):
    """Open a file (or stdin if '-') and process its lines."""
    if filepath == "-":
        process_lines(sys.stdin, delimiter, fields)
    else:
        try:
            with open(filepath, "r", encoding="utf-8", errors="replace") as fh:
                process_lines(fh, delimiter, fields)
        except FileNotFoundError:
            print(f"cut: {filepath}: No such file or directory", file=sys.stderr)
            sys.exit(1)
        except PermissionError:
            print(f"cut: {filepath}: Permission denied", file=sys.stderr)
            sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        prog="cut",
        description="Cut out selected portions of each line of a file.",
        add_help=True,
    )
    parser.add_argument(
        "-f",
        dest="fields",
        required=True,
        metavar="LIST",
        help="Select fields (comma or space separated, 1-based). E.g. -f1,2 or -f '1 2'",
    )
    parser.add_argument(
        "-d",
        dest="delimiter",
        default="\t",
        metavar="DELIM",
        help="Use DELIM as the field delimiter (default: tab)",
    )
    parser.add_argument(
        "files",
        nargs="*",
        metavar="FILE",
        help="Files to process. Use '-' for stdin. Defaults to stdin if omitted.",
    )

    args = parser.parse_args()

    # Parse the field list
    fields = parse_fields(args.fields)
    if not fields:
        print("cut: you must specify a list of fields", file=sys.stderr)
        sys.exit(1)

    delimiter = args.delimiter

    # If no files specified, read from stdin
    sources = args.files if args.files else ["-"]

    for source in sources:
        process_file(source, delimiter, fields)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        # Happens when piped to head/tail etc. which close early — exit silently.
        sys.stderr.close()
        sys.exit(0)