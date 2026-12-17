"""Does fixing a version mismatch finish the review?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    components = data["bom"]["components"]
    core = components[1] | {"version": "2.0.0", "purl": "pkg:pypi/lab-core@2.0.0"}
    tools = {"type": "library", "name": "lab-tools", "version": "1.0.0",
             "purl": "pkg:pypi/lab-tools@1.0.0"}
    for label, inventory in [
        ("As supplied", components),
        ("Core version aligned", [components[0], core, components[2]]),
        ("Rebuilt from approved list", [components[0], core, tools]),
    ]:
        rows = evaluate(data | {"bom": data["bom"] | {"components": inventory}})
        results = [r["status"] for r in rows]
        yield label, results.count("hold"), results.count("review"), results.count("clear")


def table():
    lines = ["| Inventory | Hold | Review | Clear |", "|---|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())
