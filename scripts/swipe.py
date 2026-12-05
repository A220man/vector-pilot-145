#!/usr/bin/env python3
"""
swipe.py - Convert Instagram reel TSV data to markdown.

Usage:
    python3 scripts/swipe.py captured.tsv --out swipe.md
    python3 scripts/swipe.py captured.tsv
"""

import argparse
import os
import sys


def main(argv=None):
    """Convert TSV to markdown."""
    import csv

    if argv is None:
        argv = sys.argv

    parser = argparse.ArgumentParser(
        description="Convert Instagram reel TSV data to markdown"
    )
    parser.add_argument("input", help="Path to input TSV file")
    parser.add_argument(
        "--out", default="swipe.md", help="Path to output markdown file (default: swipe.md)"
    )
    args = parser.parse_args(argv[1:])

    # Read input TSV
    with open(args.input, newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    # Generate markdown content
    lines = ["# Instagram Reel Analysis", ""]
    for row in rows:
        lines.append(f"| {' | '.join(row)} |")
    lines.append("")

    text = "\n".join(lines)

    # Write output - handle bare filenames safely
    out_path = args.out if args.out else "swipe.md"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(text)

    print(f"Written {out_path}")


if __name__ == "__main__":
    main()
