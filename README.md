# DevSecOps Reference Architecture

A manual GitHub Actions quality gate for Python and Terraform with SAST, dependency and IaC checks.

**Decision** · Can a reviewer promote this revision to the next environment? The pipeline returns evidence for that decision and has no deployment credentials.

```mermaid
flowchart TD
 M[Manual dispatch on reviewed revision] --> S[Bandit • Python source]
 M --> D[pip-audit • pinned packages]
 M --> I[Checkov • Terraform]
 S --> G{All jobs passed?}
 D --> G
 I --> G
 G -->|No| R[Review finding or tool failure]
 G -->|Yes| H[Human release review]
```

## Run

Use **Actions → Security review → Run workflow** on a trusted revision. No cron, push or PR triggers. Each matrix job checks out the selected revision with read access, installs its own tool in a temporary environment and calls [gate.sh](gate.sh). Network access to package indexes and advisory services is required. Run the same commands locally with Python 3.11 or 3.12 and Bash, from the repository root.

```bash
python -m unittest discover -s tests -v
bash gate.sh sast
bash gate.sh sca
bash gate.sh iac
```

| Job | Boundary | How to interpret |
|---|---|---|
| SAST | [Bandit](https://bandit.readthedocs.io/) on src | Inspect source context and add a regression test. |
| SCA | [pip-audit](https://github.com/pypa/pip-audit) on the supplied pin set | Check reachable use and upgrade advice. No dependency resolution. Include transitive pins in a real lock. |
| IaC | [Checkov](https://www.checkov.io/) on Terraform | One focused exercise on storage TLS, CKV_AZURE_44. Confirm at least one check ran. |

**Try a negative test locally** · In a disposable copy, remove the TLS field from the fixture. Confirm the policy ran and inspect the result. Do not apply the fixture. No Azure subscription is required.

A failed download or missing check is inconclusive. Do not promote until investigated. Record revision, job URL, rule, decision, owner and retest date. Exceptions need a compensating control, business owner and expiry. For a production gate, lock tool dependencies with hashes, review upgrades, protect workflow edits and require passing checks on the exact release commit. The example pins direct scanner versions only.

---
[João Melo](https://github.com/efadder) · [Security portfolio](https://github.com/efadder/security-architecture-library/blob/main/PORTFOLIO.md)
