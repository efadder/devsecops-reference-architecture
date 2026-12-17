# Software Supply Chain Security

**Would you promote a release if the signed artifact and manifest disagree?**

![Sample outcomes](preview.svg)

Compare a CycloneDX 1.6 component list with approved versions. Separately run `python signing.py` to create an ephemeral Ed25519 key, sign a manifest binding both artifact and SBOM digests, verify the untouched release and reject modified content.

[Guia em português](GUIA.md) · [Before](examples/input.json) · [Retest](examples/retest.json) · [Measurement code](impact.py)

## Impact and retest

The second build restores the missing library and corrects the version of lab-core. An unlisted library remains. Two holds disappear while release review stays open.

| Measure | Before | Retest |
|---|---|---|
| Approved packages missing | 1 | 0 |
| Version mismatches | 1 | 0 |
| Unlisted components | 1 | 1 |

**Decision rule.** Review every unlisted library before promotion. Verify the rebuilt artifact and its inventory together using a separately trusted key.

Run the following from the repository root with Python 3.11 or later. The core demo uses the standard library and synthetic inputs. No sign-in or package installation is needed.

```sh
python run.py --check
python retest.py
python -m unittest discover -v
```

Open `local/retest/index.html` to inspect the differences, owners and next actions. The accompanying `comparison.json` contains both input hashes, the measures, the changed records and the complete second evaluation. Hold and review outcomes can be expected in a successful test.

### Repeat with your own scenario

Supply top-level CycloneDX 1.6 library components under `bom.components`. Give each an exact version and a canonical PyPI package URL. Optional `bom-ref` values must be unique.

Copy both samples to a private working directory. Retain the same identifiers and scope, change one assumption and run the command below from this repository. The paths are examples for files in the ignored `local/` directory.

```sh
python retest.py --before local/before.json --after local/after.json --out local/review
```

Keep the manifest unchanged. Rows match by exact decision subject. A renamed or missing subject requires reconciliation. A changed status alone cannot establish remediation. The command exits 0 after generating a comparison or 2 on an input or execution error. Only consume output from a successful run. Files are replaced individually, so an interrupted run may leave different generations in the folder.

## Decision experiment

**Does fixing a version mismatch finish the review?** Correcting one version leaves an additional component and a missing one. The final row models a new build matching the approved list. Verify its origin and signature separately.

| Inventory | Hold | Review | Clear |
|---|---|---|---|
| As supplied | 2 | 1 | 1 |
| Core version aligned | 1 | 1 | 2 |
| Rebuilt from approved list | 0 | 0 | 3 |

Run [experiment.py](experiment.py) to reproduce the table using only the included sample. The [contract tests](test_contract.py) compare its output with this page.

## Inspect a single run

```sh
python experiment.py
python run.py
```

Open `local/index.html` in a browser. Filter by outcome, search the evidence and expand a decision to see its owner and next action. For the signature verification demo, install the optional dependency in [signing.md](signing.md).

[Example input](examples/input.json) · [Machine-readable output](examples/result.json) · [Decision logic](engine.py) · [Edge cases](test_engine.py)

## What the sample shows

| Subject | Decision | Evidence |
|---|---|---|
| lab-adaptor | CLEAR | Exact version match |
| lab-core | HOLD | Version differs |
| lab-extra | REVIEW | Additional component |
| lab-tools | HOLD | Missing from SBOM |

**Change one assumption.** Align lab-core with the approved version in both the version and package URL. Observe how missing and extra packages still prevent a clean release.

## Review boundaries

The exercise accepts a restricted version alphabet and rejects URL qualifiers, encoded delimiters and non-string versions. It compares exact strings without resolving dependencies.

The component check expects flat Python package names and canonical package URLs without qualifiers. It does not validate the full schema, dependency reachability or vulnerability status. The signature exercise uses a temporary trust root and has no release authority.

The input limit is 16 MiB per JSON file. Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input, a reference mismatch or an I/O error returns 2. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

`python run.py --check` compares the input digest, ordered decisions, owners, evidence, actions and metrics with [the saved report](examples/result.json) and checks [expected statuses](examples/expected.json). It writes no report. A match means the example was reproduced, including any holds. The loader rejects duplicate JSON keys and non-finite numbers.

Use `python run.py --benchmark` to time 51 local evaluations. The timing excludes file access and rendering.

[Signature exercise](signing.md) · [Manual pipeline](.github/workflows/security.yml) · [CycloneDX](https://cyclonedx.org/specification/overview/)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
