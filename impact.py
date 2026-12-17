"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    return {
        "Approved packages missing": sum(r["metrics"]["observed"] is None for r in rows),
        "Version mismatches": sum(r["evidence"] == "Version differs" for r in rows),
        "Unlisted components": sum(r["metrics"]["approved"] is None for r in rows),
    }


GUIDANCE = (
    "Review every unlisted library before promotion. Verify the rebuilt artifact and its "
    "inventory together using a separately trusted key."
)


def validate_pair(before, after):
    def scope(data):
        return data["approved"]

    if scope(before) != scope(after):
        raise ValueError("Keep the approved release manifest fixed for this comparison")
