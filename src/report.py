"""Render a small report from a local JSON array."""
import json
import sys
from collections import Counter


def summarize(rows):
    return dict(Counter(row["severity"] for row in rows))


if __name__ == "__main__":
    print(json.dumps(summarize(json.load(sys.stdin)), sort_keys=True))
