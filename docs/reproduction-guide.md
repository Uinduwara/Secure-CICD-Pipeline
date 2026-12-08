# Pipeline Reproduction Guide

## 1. Introduction

This guide describes how to reproduce the Secure CI/CD Pipeline project in a local development environment and an independent GitHub repository.

The reproduction process includes application setup, automated security testing, GitHub Actions execution and mandatory merge protection.

## 2. Prerequisites

| Requirement | Recommended Configuration |
|---|---|
| Operating system | Windows 11 or Linux |
| Python | 3.14 |
| Git | Installed and configured |
| Gitleaks | 8.30.1 |
| Code editor | Visual Studio Code or equivalent |
| GitHub account | Required for cloud CI |
| Internet connection | Required for dependency installation and cloud execution |

The local implementation was validated on Windows 11. Cloud execution was validated using GitHub-hosted Ubuntu runners.

## 3. Clone the Repository

```bash
git clone https://github.com/Uinduwara/Secure-CICD-Pipeline.git
cd Secure-CICD-Pipeline
```

Verify the installed tools:

```bash
python --version
git --version
```

## 4. Configure the Python Environment

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Linux Bash

Ensure Python 3.14 and virtual environment support are installed.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
```

Install the pinned direct development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Verify the installed versions:

```bash
python -m ruff --version
python -m bandit --version
```

Expected versions:

- Ruff 0.17.6
- Bandit 1.9.4

## 5. Install Gitleaks

Download Gitleaks 8.30.1 from the official release repository:

https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1

Select the appropriate archive for the operating system and processor architecture.

Verify the downloaded archive against the corresponding official SHA-256 checksum before installation.

Add the Gitleaks executable to the system PATH if necessary.

Verify installation:

```bash
gitleaks version
```

Expected version: 8.30.1.

## 6. Run the Demonstration Application

```bash
python -m killerph.cli
```

The demonstration application supports raw email input and `.eml` file analysis.

Synthetic email samples are available in the `samples/` directory.

Do not use confidential or personally identifiable email data when reproducing public demonstrations.

## 7. Execute Local Validation

### Python Unit Tests

```bash
python -m unittest discover -s tests -v
```

Expected baseline: 34 successful tests.

### Ruff Code Quality Analysis

```bash
python -m ruff check killerph/ tests/ --config ruff.toml
```

Expected baseline: All checks passed.

### Bandit Static Security Analysis

```bash
python -m bandit -r killerph/ -c bandit.yaml
```

Expected baseline: No security findings.

### Gitleaks Git History Scan

```bash
gitleaks git . --config .gitleaks.toml --log-opts="--all" --redact --verbose
```

Expected baseline: No leaks detected in the scanned Git references.

Results may differ depending on repository modifications, tool versions and available Git history.

## 8. Reproduce GitHub Actions

Create an independent GitHub repository or fork this project.

Ensure the following workflow file is available:

`.github/workflows/ci.yml`

Preserve the associated configuration files:

- `requirements-dev.txt`
- `ruff.toml`
- `bandit.yaml`
- `.gitleaks.toml`

Enable GitHub Actions in the destination repository if necessary.

Navigate to:

Actions > Continuous Integration > Run workflow

Select the main branch and manually dispatch the workflow.

Alternatively, create a pull request targeting main.

Verify that the following four jobs complete successfully:

1. Python Unit Tests
2. Ruff Code Quality Scan
3. Bandit Security Scan
4. Gitleaks Secret Scan

## 9. Configure Mandatory Merge Protection

Repository protection settings are not automatically transferred by cloning or forking.

Navigate to:

Settings > Rules > Rulesets

Create a new branch ruleset with the following recommended configuration.

| Setting | Configuration |
|---|---|
| Ruleset name | Main Branch Security Protection |
| Enforcement status | Active |
| Target branch | main |
| Bypass list | Empty |
| Require pull request before merging | Enabled |
| Require status checks to pass | Enabled |
| Block force pushes | Enabled |
| Restrict deletions | Enabled |
| Restrict creations | Enabled |
| Required approvals | 0 for this solo demonstration |

Configure the following required status checks:

- Python Unit Tests
- Ruff Code Quality Scan
- Bandit Security Scan
- Gitleaks Secret Scan

Select GitHub Actions as the expected check source where available.

Run the workflow at least once before configuring required checks if they are not available for selection.

Additional recommendations:

- Require branches to be up to date before merging.
- Require conversation resolution before merging.
- Use appropriate reviewer approval requirements for collaborative repositories.

GitHub interface options and ruleset availability may vary according to repository visibility and account plan.

## 10. Verify Mandatory Merge Protection

Perform controlled testing only in a repository that you own or are authorised to modify.

Create an isolated simulation branch:

```bash
git switch main
git pull --ff-only origin main
git switch -c simulation/reproduction-check
```

Create a temporary file named:

`killerph/reproduction_simulation.py`

Add the following Python content:

```python
"""Temporary code quality validation simulation."""

import math
```

Run Ruff locally:

```bash
python -m ruff check killerph/ tests/ --config ruff.toml
```

Expected result: F401 unused import violation.

Commit and push the simulation branch:

```bash
git add killerph/reproduction_simulation.py
git commit -m "Simulate controlled Ruff failure"
git push -u origin simulation/reproduction-check
```

Create a pull request targeting main.

Verify that:

- Ruff reports a failed status check.
- The required status check prevents merging.
- Other independent CI jobs complete successfully, provided no unrelated failures occur.

## 11. Verify Recovery

Remove the temporary simulation file:

```bash
git rm killerph/reproduction_simulation.py
git commit -m "Restore clean validation baseline"
git push
```

Verify that all four CI jobs pass.

Confirm that the pull request becomes eligible for merging, subject to other configured protection requirements.

Close the simulation pull request without merging.

Return to the main branch:

```bash
git switch main
```

Do not introduce intentional failures directly into the protected main branch.

## 12. Artifact Integrity Verification

The CI workflow downloads the pinned Gitleaks v8.30.1 Linux x64 release archive.

The expected SHA-256 digest is:

`551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`

The workflow verifies the downloaded archive before extraction and installation.

Review the following workflow step:

`Install Gitleaks with SHA-256 verification`

Expected successful log messages include:

- Verifying Gitleaks archive SHA-256...
- Checksum verification result: OK
- Gitleaks archive integrity verified.

A checksum mismatch must terminate the installation step and fail the required Gitleaks status check.

Refer to the [Security Validation Report](validation-report.md) for the completed controlled checksum failure and recovery experiment.


## 13. Troubleshooting

| Issue | Recommended Action |
|---|---|
| Python command unavailable | Verify Python installation and PATH |
| Virtual environment activation fails | Review PowerShell execution policy or invoke the virtual environment Python executable directly |
| Ruff or Bandit unavailable | Install requirements-dev.txt inside the virtual environment |
| Gitleaks unavailable | Verify installation and PATH |
| Secret scanning fails | Review redacted findings and affected Git references |
| Checksum verification fails | Verify the official artifact and expected checksum |
| Required checks unavailable | Execute the CI workflow before configuring the ruleset |
| Merge blocked | Review failed or pending required checks and other branch rules |

Do not disable security checks or weaken checksum verification simply to obtain a successful workflow result.

## 14. Security and Privacy Considerations

- Never commit genuine credentials or private keys.
- Use synthetic data for controlled demonstrations.
- Review screenshots before publishing.
- Use redacted secret scanning output.
- Use isolated branches for failure simulations.
- Do not bypass mandatory merge protection.
- Review dependency updates before modifying pinned versions.
- Remember that deleting a secret-containing file does not remove it from Git history.

## 15. Reproduction Limitations

- Linux local setup instructions have not been independently validated.
- GitHub-hosted runner images may change over time.
- Python patch versions may differ between environments.
- GitHub rulesets must be configured separately.
- Available Git references may affect secret scanning results.
- The guide does not implement production deployment.
- Successful reproduction does not establish complete application security.

## 16. Related Documentation

- [Pipeline Architecture](architecture.md)
- [Security Controls](security-controls.md)
- [Security Validation Report](validation-report.md)
- [Project README](../README.md)
