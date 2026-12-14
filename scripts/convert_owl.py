#!/usr/bin/env python3
"""Convert OWL files to alternative RDF serialisations.

Usage:
    python scripts/convert_owl.py dist/pizza-06.owl nt
    python scripts/convert_owl.py dist/pro.owl ttl
    python scripts/convert_owl.py dist/pizza-06.owl nt ttl   # multiple formats

Supported output formats: nt, ttl, jsonld, xml
"""

import argparse
import os
import sys

FORMAT_EXT = {
    "nt":     "nt",
    "ttl":    "ttl",
    "turtle": "ttl",
    "jsonld": "jsonld",
    "xml":    "owl",
    "rdfxml": "owl",
}

FORMAT_NAME = {
    "nt":     "nt",
    "ttl":    "turtle",
    "turtle": "turtle",
    "jsonld": "json-ld",
    "xml":    "xml",
    "rdfxml": "xml",
}


def convert(src: str, fmt: str) -> None:
    try:
        from rdflib import Graph
    except ImportError:
        sys.exit("rdflib not installed — run: pip install rdflib")

    ext = FORMAT_EXT.get(fmt)
    ser = FORMAT_NAME.get(fmt)
    if ext is None:
        sys.exit(f"Unknown format '{fmt}'. Choose from: {', '.join(FORMAT_EXT)}")

    base = os.path.splitext(src)[0]
    dest = f"{base}.{ext}"

    g = Graph()
    g.parse(src)
    g.serialize(dest, format=ser)
    print(f"{src} → {dest}  ({len(g)} triples, {os.path.getsize(dest)} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("src", help="Source OWL/RDF file")
    parser.add_argument("formats", nargs="+", help="Output format(s): nt, ttl, jsonld, xml")
    args = parser.parse_args()

    if not os.path.isfile(args.src):
        sys.exit(f"File not found: {args.src}")

    for fmt in args.formats:
        convert(args.src, fmt)


if __name__ == "__main__":
    main()
