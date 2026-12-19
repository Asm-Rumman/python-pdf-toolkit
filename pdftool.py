#!/usr/bin/env python3
"""Small command-line toolkit for PDF files (merge, split, rotate).

Usage:
    python pdftool.py merge a.pdf b.pdf -o merged.pdf
    python pdftool.py split big.pdf --pages 1-3 -o first_three.pdf
    python pdftool.py rotate scan.pdf --degrees 90 -o rotated.pdf
"""
import argparse

from pypdf import PdfReader, PdfWriter


def parse_pages(spec, total):
    """Turn '1-3,5' into a list of zero-based page indexes, checked against 'total' pages."""
    indexes = []
    for part in spec.split(","):
        part = part.strip()
        start, _, end = part.partition("-")
        first, last = int(start), int(end or start)
        if first < 1 or last > total or first > last:
            raise SystemExit(f"Page range '{part}' is outside 1-{total}.")
        indexes.extend(range(first - 1, last))
    return indexes


def merge(inputs, output):
    writer = PdfWriter()
    for path in inputs:
        for page in PdfReader(path).pages:
            writer.add_page(page)
    with open(output, "wb") as handle:
        writer.write(handle)


def split(path, spec, output):
    reader = PdfReader(path)
    writer = PdfWriter()
    for index in parse_pages(spec, len(reader.pages)):
        writer.add_page(reader.pages[index])
    with open(output, "wb") as handle:
        writer.write(handle)


def rotate(path, degrees, output):
    reader = PdfReader(path)
    writer = PdfWriter()
    for page in reader.pages:
        writer.add_page(page.rotate(degrees))
    with open(output, "wb") as handle:
        writer.write(handle)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p_merge = sub.add_parser("merge", help="join several PDFs into one")
    p_merge.add_argument("inputs", nargs="+")
    p_merge.add_argument("-o", "--output", required=True)

    p_split = sub.add_parser("split", help="extract pages, e.g. --pages 1-3,5")
    p_split.add_argument("input")
    p_split.add_argument("--pages", required=True)
    p_split.add_argument("-o", "--output", required=True)

    p_rotate = sub.add_parser("rotate", help="rotate every page clockwise")
    p_rotate.add_argument("input")
    p_rotate.add_argument("--degrees", type=int, choices=[90, 180, 270], default=90)
    p_rotate.add_argument("-o", "--output", required=True)

    args = parser.parse_args()
    if args.command == "merge":
        merge(args.inputs, args.output)
    elif args.command == "split":
        split(args.input, args.pages, args.output)
    else:
        rotate(args.input, args.degrees, args.output)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
