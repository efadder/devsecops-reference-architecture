# Software Supply Chain Security

**Would you promote a release if the signed artifact and manifest disagree?**

![Sample outcomes](preview.svg)

Compare a CycloneDX 1.6 component list with approved versions. Separately run python signing.py to create an ephemeral Ed25519 key, sign a manifest binding both artifact and SBOM digests, verify the untouched release and reject modified content.

## Try it offline

Download or clone this repository. From the repository root, run the following with Python 3.11+ using only the standard library. The sample is fictional. No credentials or cloud account are needed.

```sh
python run.py
python -m unittest discover -v
python run.py --benchmark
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

The component check expects flat Python package names and canonical package URLs without qualifiers. It does not validate the full schema, dependency reachability or vulnerability status. The signature exercise uses a temporary trust root and has no release authority.

Pass a local JSON file as the first argument to substitute a snapshot. Keep private inputs outside Git. Output files are overwritten in `local/` unless you specify `--out DIR`. The SHA-256 identifies input bytes, without authenticating their origin. Treat exported HTML and JSON as sensitive whenever the source is sensitive. Only consume fresh results from a completed run.

`--require-clear` returns 1 if any decision needs review or a hold. Invalid input exits nonzero. A clear decision applies only to the named check. This repository ships no scheduled jobs.

## Reproduction notes

The submitted fixture produced 4 decisions. The local run passed 8 Python tests on Python 3.12.16. The benchmark measured median 0.0071 ms | p95 0.0099 ms across 51 warm evaluations of this small fixture on one shared Linux worker. Timing excludes I/O, rendering and setup. This is a reproducibility check, not a throughput or production claim.

[Signature exercise](signing.md) · [Manual pipeline](.github/workflows/security.yml) · [CycloneDX](https://cyclonedx.org/specification/overview/)

[Earlier exercises and documentation](FOUNDATIONS.md) · [All ten projects](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
