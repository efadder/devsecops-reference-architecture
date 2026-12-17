"""Review top-level Python components in a CycloneDX inventory against a release manifest."""
import re
from report import decision


def coordinate(name, version):
    if (not isinstance(name, str) or
            not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?", name)):
        raise ValueError("Invalid Python package name")
    if not isinstance(version, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._!-]*", version):
        raise ValueError("Expected a simple version without URL delimiters")
    return re.sub(r"[-_.]+", "-", name).lower()


def evaluate(data):
    bom = data["bom"]
    if bom["bomFormat"] != "CycloneDX" or bom["specVersion"] != "1.6":
        raise ValueError("Expected CycloneDX JSON 1.6")
    components, allowed = {}, {}
    for raw, version in data["approved"].items():
        key = coordinate(raw, version)
        if key in allowed:
            raise ValueError("Ambiguous approved name or version")
        allowed[key] = version
    if not allowed or not bom["components"]:
        raise ValueError("Empty inventory or manifest")
    references = set()
    for component in bom["components"]:
        if "bom-ref" in component:
            ref = component["bom-ref"]
            if not isinstance(ref, str) or not ref.strip() or ref in references:
                raise ValueError("Ambiguous component reference")
            references.add(ref)
        if component.get("type") != "library":
            raise ValueError("Supply a flat inventory of Python libraries")
        version = component["version"]
        key = coordinate(component["name"], version)
        if (key in components or component.get("components")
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
