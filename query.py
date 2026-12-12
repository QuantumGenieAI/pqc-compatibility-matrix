"""Filter the bundled directory locally. No dependencies."""
import argparse
import json
from pathlib import Path


def read():
    return json.loads(Path(__file__).with_name("capabilities.json").read_text(encoding="utf8"))


def select(rows, terms):
    for term in terms:
        key, sep, value = term.partition("=")
        if not sep or key not in ["id","product","version","scope","mechanism","evidence","source"] or not value:
            raise ValueError("Expected field=value with a known field")
        rows = [row for row in rows if row[key].casefold() == value.casefold()]
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filters", nargs="*", metavar="field=value")
    try:
        print(json.dumps(select(read(), parser.parse_args().filters), indent=2))
    except ValueError as exc:
        parser.error(str(exc))
