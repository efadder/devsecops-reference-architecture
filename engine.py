"""Review top-level Python components in a CycloneDX inventory against a release manifest."""
import re
from report import decision


def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def evaluate(data):
    bom = data["bom"]
    if bom["bomFormat"] != "CycloneDX" or bom["specVersion"] != "1.6":
        raise ValueError("Expected CycloneDX JSON 1.6")
    components, allowed = {}, {}
    for raw, version in data["approved"].items():
        key = normalize(raw)
        if key in allowed or not version:
            raise ValueError("Ambiguous approved name or version")
        allowed[key] = version
    if not allowed or not bom["components"]:
        raise ValueError("Empty inventory or manifest")
    for component in bom["components"]:
        key = normalize(component["name"])
        version = component["version"]
        if (not key or key in components or not version or component.get("components")
                or component["purl"] != f"pkg:pypi/{key}@{version}"):
            raise ValueError("Expected unique, flat, canonical Python components")
        components[key] = version
    rows = []
    for key in sorted(set(components) | set(allowed)):
        observed, expected = components.get(key), allowed.get(key)
        if observed == expected:
            status, why = "clear", "Exact version match"
        elif not observed:
            status, why = "hold", "Missing from SBOM"
        elif not expected:
            status, why = "review", "Additional component"
        else:
            status, why = "hold", "Version differs"
        rows.append(decision(status, key, why, "Reconcile build inputs and verify signed release.",
                             "Release engineering", observed=observed, approved=expected))
    return rows
