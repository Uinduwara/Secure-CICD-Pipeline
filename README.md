# Secure CI/CD Pipeline & Automated Security Scanning Using GitHub Actions

## Project Overview

This cybersecurity portfolio project demonstrates the development of a secure CI/CD pipeline using GitHub Actions and automated security testing.

The project uses KillerPh as a demonstration Python application within a separate repository, without modifying the original KillerPh project.
- [01 - Initial Repository Setup](screenshots/01-initial-repository-setup.png)

## Objectives

- Implement an automated CI/CD pipeline.
- Perform automated Python unit testing.
- Identify potential source code security issues.
- Detect potential exposed secrets.
- Enforce code quality standards.
- Implement security and release quality gates.

## Technologies and Tools

| Technology | Purpose |
|---|---|
| GitHub Actions | CI/CD automation |
| YAML | Workflow configuration |
| Python | Demonstration application |
| unittest | Automated unit testing |
| Bandit | Static application security testing |
| Gitleaks | Secret scanning |
| Ruff | Code quality analysis |
| Git and GitHub | Version control |

## Security Scope

This project focuses on automated security testing and secure software development practices in a controlled demonstration environment.

Automated security scanning does not guarantee that an application is free from vulnerabilities or exposed secrets.

## Project Status

Under development.

## Project Category

Cybersecurity | DevSecOps | CI/CD Security | Security Automation

## Demonstration Application

This project uses [KillerPh v1.0.0](https://github.com/Uinduwara/KillerPH/tree/v1.0.0), a Python-based phishing email analysis tool, as the demonstration application for implementing a secure CI/CD pipeline.

The application is integrated into this independent repository without modifying the original KillerPh repository. The original MIT License and copyright notice are preserved.

## Local Baseline Testing

Before implementing the automated CI/CD pipeline, the existing application was validated locally using Python's `unittest` framework on Windows 11.

| Metric | Result |
|---|---|
| Total tests | 34 |
| Passed tests | 34 |
| Failed tests | 0 |
| Test pass rate | 100% |
| Execution time | 0.021 seconds |
| Overall result | Passed |
- [04 - Application Integration Completed](screenshots/04-application-integration-completed.png)

### Post-Upgrade Environment Verification

The development environment was updated and the automated test suite was executed again to verify compatibility.

| Component | Verified Version |
|---|---|
| Operating System | Windows 11 |
| Python | 3.14.10 |
| Git | 2.56.1.windows.1 |
| Tests Passed | 34/34 |
| Tests Failed | 0 |
| Execution Time | 0.022 seconds |
| Overall Result | Passed |

All existing automated tests passed after the environment upgrade.

![Post-Upgrade Automated Testing](screenshots/03-post-python-upgrade-tests.png)
### Test Execution

```bash
python -m unittest discover -s tests -v
```

### Evidence

![Local Baseline Automated Testing](screenshots/02-local-baseline-tests.png)

### Security Considerations

- Synthetic sample emails use reserved example domains.
- A preliminary keyword-based sensitive data review was performed.
- The original software license is preserved.
- Automated secret detection and static application security testing are planned for subsequent pipeline implementation.

Passing functional tests does not guarantee that the application is free from security vulnerabilities.

## Continuous Integration (CI)

GitHub Actions was configured to automatically execute Python unit tests on pushes to the main branch, pull requests targeting the main branch, and manual workflow dispatches.

### Initial CI Execution Results

| Metric | Result |
|---|---|
| Workflow | Continuous Integration |
| Workflow Run | #1 |
| Runner | GitHub-hosted Ubuntu |
| Python Configuration | 3.14 |
| Commit | 224b55e |
| Total Tests | 34 |
| Passed Tests | 34 |
| Failed Tests | 0 |
| Test Execution Time | 0.007 seconds |
| Total Workflow Duration | 19 seconds |
| Overall Status | Passed |

### Security Controls

- Read-only repository permissions.
- Disabled persistent checkout credentials.
- Job execution timeout of 10 minutes.
- Automated functional regression testing.

### Evidence

![CI Workflow Configuration](screenshots/05-ci-workflow-configuration.png)

![Successful CI Execution](screenshots/06-first-successful-ci-execution.png)

![Cloud Runner Unit Test Results](screenshots/07-cloud-runner-unit-test-results.png)

The initial CI workflow successfully executed all existing automated tests. Dedicated security scanning and additional pipeline hardening will be implemented in subsequent phases.

## Automated Code Quality Scanning — Ruff

Ruff is integrated into the GitHub Actions CI pipeline to automatically detect code quality issues, potential bugs, import organisation issues and unnecessary code complexity.

### Configuration

- Ruff version: `0.17.6`
- Python target version: `3.14`
- Configuration file: `ruff.toml`
- Dependency management: `requirements-dev.txt`
- Scan scope: `killerph/` and `tests/`
- Automatic fixes disabled during CI execution.

### Remediation Results

| Metric | Result |
|---|---|
| Initial lint findings | 11 |
| Automatically resolved findings | 10 |
| Manually resolved findings | 1 |
| Remaining lint findings | 0 |
| Local regression tests | 34/34 passed |
| Cloud Ruff scan | Passed |
| Cloud CI jobs | 2/2 passed |
| Total workflow duration | 22 seconds |

The initial findings consisted of import organisation issues and an unnecessary nested conditional statement. All identified findings were remediated, with no regressions detected by the existing unit tests.

An explicit project-level Ruff configuration and pinned dependency version were introduced to provide consistent local and cloud scanning.

### Local Execution

```bash
python -m pip install -r requirements-dev.txt
python -m ruff check killerph/ tests/ --config ruff.toml
```

### Evidence

**Initial Ruff Scan**

![Initial Ruff Scan](screenshots/08-ruff-initial-code-quality-scan.png)

**Post-Remediation Scan**

![Post-Remediation Scan](screenshots/09-ruff-post-remediation-scan.png)

**Successful CI Integration**

![Successful CI Integration](screenshots/10-ci-ruff-integration-success.png)

**Cloud Ruff Scan Results**

![Cloud Ruff Scan Results](screenshots/11-cloud-ruff-scan-results.png)

### Limitations

Ruff provides static code quality analysis under the configured rules. A successful scan does not guarantee that the application is free from security vulnerabilities. Dedicated security scanning will be implemented using Bandit and Gitleaks.

## Automated Security Scanning — Bandit SAST

Bandit is integrated into the GitHub Actions CI pipeline to identify potential security weaknesses in Python source code through Static Application Security Testing (SAST).

### Configuration

- Bandit version: `1.9.4`
- Python version: `3.14.10` during verified execution
- Configuration file: `bandit.yaml`
- Dependency management: `requirements-dev.txt`
- Scan scope: `killerph/`
- No security checks explicitly disabled.

### Security Scan Results

| Metric | Local Scan | Cloud Scan |
|---|---:|---:|
| Lines of code scanned | 402 | 402 |
| High severity findings | 0 | 0 |
| Medium severity findings | 0 | 0 |
| Low severity findings | 0 | 0 |
| Suppressed lines | 0 | 0 |
| Skipped files | 0 | 0 |
| Scan result | Passed | Passed |

### CI Execution Results

| Automated Job | Status | Duration |
|---|---|---:|
| Python Unit Tests | Passed | 8s |
| Ruff Code Quality Scan | Passed | 11s |
| Bandit Security Scan | Passed | 13s |
| Overall CI Workflow | Passed | 16s |

The local and cloud security scan results were consistent. No security findings were identified within the scanned application source code, and no remediation was required.

### Local Execution

```bash
python -m pip install -r requirements-dev.txt
python -m bandit -r killerph/ -c bandit.yaml
```

### Evidence

**Initial Bandit Security Scan**

![Initial Bandit Security Scan](screenshots/12-bandit-initial-security-scan.png)

**Successful Bandit CI Integration**

![Successful Bandit CI Integration](screenshots/13-ci-bandit-integration-success.png)

**Cloud Bandit Security Scan Results**

![Cloud Bandit Security Scan Results](screenshots/14-cloud-bandit-scan-results.png)

### Limitations

Bandit performs static security analysis using supported Python security checks. Zero findings do not guarantee that the application is free from vulnerabilities. Dependency vulnerabilities, runtime behaviour and secrets require additional security assessment.

## Secret Scanning with Gitleaks

Gitleaks is integrated into the CI pipeline to automatically detect potentially exposed credentials, API keys, access tokens, private keys, and other sensitive secrets within Git history.

### Tool Configuration

| Component | Configuration |
|---|---|
| Tool | Gitleaks |
| Version | 8.30.1 |
| Configuration File | `.gitleaks.toml` |
| Detection Rules | Built-in default rules |
| CI Environment | Ubuntu GitHub-hosted runner |
| Git Checkout | Full history (`fetch-depth: 0`) |
| Secret Redaction | Enabled |
| Job Timeout | 10 minutes |

### Local Secret Scanning

Git history scan:

```bash
gitleaks git . --config .gitleaks.toml --log-opts="--all" --redact --verbose
```

Application directory scan:

```bash
gitleaks dir killerph/ --redact --verbose
```

Additional directory scans were performed against `tests/`, `samples/`, and `.github/`. No leaks were reported.

### Scan Results

| Metric | Local Git History | GitHub Actions |
|---|---|---|
| Gitleaks Version | 8.30.1 | 8.30.1 |
| Commits Scanned | 9 | 10 |
| Data Scanned | 39.55 KB | 40.40 KB |
| Scan Duration | 440 ms | 130 ms |
| Detected Secrets | 0 | 0 |
| Status | Passed | Passed |

### CI Pipeline Integration

Gitleaks runs as an independent job alongside Python unit tests, Ruff code quality scanning, and Bandit static security analysis.

The secret scanning job is triggered by pushes to the main branch, pull requests targeting the main branch, and manual workflow execution.

A detected secret causes the Gitleaks job to fail.

### Cloud Execution Results

| CI Job | Status | Duration |
|---|---|---|
| Python Unit Tests | Passed | 4 seconds |
| Ruff Code Quality Scan | Passed | 11 seconds |
| Bandit Security Scan | Passed | 10 seconds |
| Gitleaks Secret Scan | Passed | 9 seconds |

- Workflow Run: #8
- Commit: `0a9b09b`
- Total Workflow Duration: 14 seconds
- Overall Status: Success

### Evidence

- [Initial Git History Scan](screenshots/15-gitleaks-initial-git-history-scan.png)
- [Application Directory Scan](screenshots/16-gitleaks-working-directory-scan.png)
- [Configuration Validation](screenshots/17-gitleaks-configuration-validation.png)
- [Successful Gitleaks CI Integration](screenshots/18-ci-gitleaks-integration-success.png)
- [Cloud Gitleaks Scan Results](screenshots/19-cloud-gitleaks-scan-results.png)

### Security Limitations

- Zero detected secrets does not guarantee that the repository is completely free of sensitive information.
- Detection depends on the configured rules and supported credential patterns.
- Gitleaks does not perform OCR-based sensitive information detection within screenshots.
- CI secret scanning does not automatically revoke or remove exposed credentials.
- Controlled secret detection failure simulation, recovery validation and mandatory merge protection have been successfully verified.
- Binary checksum verification and GitHub Actions commit SHA pinning are planned for the pipeline hardening phase.

## Security Failure Simulation and Recovery

Controlled failure simulations were performed using isolated branches and pull requests to validate the detection and recovery capabilities of the CI pipeline.

No intentional failure simulation was merged into the main branch.

### Validation Results

| Security Control | Simulated Issue | Failure Run | Recovery Run | Result |
|---|---|---|---|---|
| Python Unit Tests | Intentional assertion failure | #10 | #11 | Verified |
| Ruff | F401 unused import | #12 | #13 | Verified |
| Bandit | B105 hardcoded password | #14 | #15 | Verified |
| Gitleaks | Synthetic GitHub token | #16 | #17 | Verified |

### Unit Test Failure Simulation

- An intentional failing test was introduced.
- The CI pipeline detected the assertion failure.
- The temporary test was removed.
- All 34 baseline tests passed after recovery.

### Ruff Failure Simulation

- An unused import was introduced.
- Ruff detected the F401 violation.
- The temporary simulation file was removed.
- Code quality checks passed after recovery.

### Bandit Failure Simulation

- A synthetic hardcoded password was introduced.
- Bandit detected a B105 finding with Low severity and Medium confidence.
- The security scan failed with exit code 1.
- After remediation, 402 lines of code were scanned with zero findings.

### Gitleaks Failure Simulation

- A synthetic GitHub token was used for controlled testing.
- Local directory and staged-change scans detected the synthetic credential.
- The cloud Git history scan detected the github-pat pattern.
- The affected simulation branch references were removed from the active scanning scope.
- Local and cloud recovery scans reported zero detected leaks.
- Recovery workflow #17 successfully completed all four CI jobs.

No real credentials were intentionally used during the simulation.

### Evidence

- [20 - Local Unit Test Failure](screenshots/20-local-unit-test-failure-simulation.png)
- [21 - CI Unit Test Failure](screenshots/21-ci-unit-test-failure-simulation.png)
- [22 - Cloud Unit Test Failure Details](screenshots/22-cloud-unit-test-failure-details.png)
- [23 - CI Unit Test Recovery](screenshots/23-ci-unit-test-recovery-success.png)
- [24 - Cloud Unit Test Recovery Results](screenshots/24-cloud-unit-test-recovery-results.png)
- [25 - Local Ruff Failure](screenshots/25-local-ruff-failure-simulation.png)
- [26 - CI Ruff Failure](screenshots/26-ci-ruff-failure-simulation.png)
- [27 - Cloud Ruff Failure Details](screenshots/27-cloud-ruff-failure-details.png)
- [28 - CI Ruff Recovery](screenshots/28-ci-ruff-recovery-success.png)
- [29 - Cloud Ruff Recovery Results](screenshots/29-cloud-ruff-recovery-results.png)
- [30 - Local Bandit Failure](screenshots/30-local-bandit-failure-simulation.png)
- [31 - CI Bandit Failure](screenshots/31-ci-bandit-failure-simulation.png)
- [32 - Cloud Bandit Failure Details](screenshots/32-cloud-bandit-failure-details.png)
- [33 - CI Bandit Recovery](screenshots/33-ci-bandit-recovery-success.png)
- [34 - Cloud Bandit Recovery Results](screenshots/34-cloud-bandit-recovery-results.png)
- [35 - Local Gitleaks Failure](screenshots/35-local-gitleaks-failure-simulation.png)
- [36 - CI Gitleaks Failure](screenshots/36-ci-gitleaks-failure-simulation.png)
- [37 - Cloud Gitleaks Failure Details](screenshots/37-cloud-gitleaks-failure-details.png)
- [38 - CI Gitleaks Recovery](screenshots/38-ci-gitleaks-recovery-success.png)
- [39 - Cloud Gitleaks Recovery Results](screenshots/39-cloud-gitleaks-recovery-results.png)

## Mandatory CI Security Gate Enforcement

An active GitHub repository ruleset named Main Branch Security Protection was configured to enforce mandatory CI validation before merging changes into the default branch.

### Required Status Checks

- Python Unit Tests
- Ruff Code Quality Scan
- Bandit Security Scan
- Gitleaks Secret Scan

### Branch Protection Controls

- Pull requests required before merging.
- All four CI status checks required to pass.
- Force pushes blocked.
- Branch deletion restricted.
- No bypass actors configured.

### Enforcement Verification

| Verification | Failure Run #18 | Recovery Run #19 |
|---|---|---|
| Python Unit Tests | Passed | Passed |
| Ruff Code Quality Scan | Failed | Passed |
| Bandit Security Scan | Passed | Passed |
| Gitleaks Secret Scan | Passed | Passed |
| Required Checks | 3/4 | 4/4 |
| Merge Eligibility | Blocked | Eligible |
| Overall CI Status | Failure | Success |

The controlled Ruff violation demonstrated that a failed required status check prevents merging into the protected main branch.

After removing the intentional violation, all required checks passed and the pull request became eligible for merging.

### Evidence

- [40 - Main Branch Security Ruleset](screenshots/40-main-branch-security-ruleset.png)
- [41 - Required CI Check Failure](screenshots/41-required-ci-check-failure.png)
- [42 - Branch Protection Merge Blocked](screenshots/42-branch-protection-merge-blocked.png)
- [43 - Security Gate Recovery](screenshots/43-security-gate-recovery-success.png)
- [44 - Branch Protection Merge Eligible](screenshots/44-branch-protection-merge-eligible.png)

### Limitations

- Controlled simulations validate selected detection rules and enforcement behaviour, not complete application security.
- Zero findings do not guarantee the absence of vulnerabilities or exposed credentials.
- Gitleaks recovery confirms the scanned reachable Git history is clean under the configured rules.
- Removal of branch references does not guarantee permanent deletion of historical commits, pull request references or workflow logs.
- Merge eligibility was verified without merging the simulation pull request.
- GitHub Actions commit SHA pinning and Gitleaks archive integrity verification were implemented and validated during Phase 08.

## Pipeline Security Hardening

Phase 08 introduces additional software supply chain security controls to reduce risks associated with mutable GitHub Actions references and unverified external tool downloads.

### GitHub Actions SHA Pinning

All GitHub Actions references were pinned to full 40-character commit SHAs instead of mutable version tags.

| Action | Version | Pinned Commit SHA |
|---|---|---|
| actions/checkout | v5 | `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09` |
| actions/setup-python | v6 | `ece7cb06caefa5fff74198d8649806c4678c61a1` |

- Total action references: 7
- SHA-pinned references: 7
- Unpinned references: 0

### Gitleaks Archive Integrity Verification

The Gitleaks v8.30.1 Linux release archive is verified using a pinned SHA-256 checksum before extraction and installation.

The expected checksum was cross-verified against the official GitHub release API digest and the published checksum file.

**Verified SHA-256:**

`551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`

### Pipeline Security Controls

- Read-only repository permissions.
- Checkout credential persistence disabled.
- Ten-minute timeout configured for each CI job.
- Full Git history checkout for secret scanning.
- Full commit SHA pinning for GitHub Actions.
- Strict Bash error handling using `set -euo pipefail`.
- SHA-256 verification before archive extraction.
- Unique temporary directory creation.
- Automatic temporary file cleanup.
- Mandatory CI status checks for the protected main branch.

### Local Validation Results

| Validation | Result |
|---|---|
| Action SHA pinning | 7/7 references pinned |
| Official checksum comparison | Passed |
| Positive archive integrity test | Passed |
| Negative checksum test | Passed |
| Static security configuration review | 7/7 passed |
| Python unit tests | 34/34 passed |
| Ruff code quality scan | All checks passed |
| Bandit SAST | Zero findings across 402 lines |
| Gitleaks Git history scan | No leaks detected |
| Staged secret scan | Passed |

### Controlled Cloud Integrity Failure Simulation

A controlled failure simulation was performed using the isolated `simulation/checksum-failure` branch.

The expected SHA-256 checksum was temporarily replaced with an intentionally incorrect value while preserving the original Gitleaks release archive.

The hardened workflow detected the checksum mismatch and terminated the installation step with exit code 1.

Consequently:

- Archive extraction and binary installation were prevented.
- Gitleaks version verification was skipped.
- Secret scanning was skipped.
- The required Gitleaks CI check failed.
- Merging into the protected main branch was blocked.

This demonstrates fail-closed behaviour for the tested archive integrity control.

### Cloud Recovery Validation

The verified official SHA-256 checksum was restored, and the workflow was executed again.

All four required CI checks passed successfully, and the simulation pull request became eligible for merging.

| Verification | Baseline #22 | Failure #23 | Recovery #24 |
|---|---|---|---|
| Python Unit Tests | Passed | Passed | Passed |
| Ruff Code Quality Scan | Passed | Passed | Passed |
| Bandit Security Scan | Passed | Passed | Passed |
| Gitleaks Secret Scan | Passed | Failed | Passed |
| Archive integrity | Verified | Rejected | Verified |
| Required checks | 4/4 | 3/4 | 4/4 |
| Merge eligibility | Eligible | Blocked | Eligible |
| Overall CI status | Success | Failure | Success |
| Total duration | 15s | 24s | 24s |

### Evidence

- [45 - GitHub Actions SHA Pinning Verification](screenshots/45-github-actions-sha-pinning-verification.png)
- [46 - Gitleaks Official Checksum Verification](screenshots/46-gitleaks-official-checksum-verification.png)
- [47 - Gitleaks Archive Integrity Verification](screenshots/47-gitleaks-archive-integrity-verification.png)
- [48 - Gitleaks Negative Integrity Test](screenshots/48-gitleaks-negative-integrity-test.png)
- [49 - Pipeline Security Configuration Review](screenshots/49-pipeline-security-configuration-review.png)
- [50 - Hardened CI Pipeline Success](screenshots/50-hardened-ci-pipeline-success.png)
- [51 - Cloud Gitleaks Checksum Verification](screenshots/51-cloud-gitleaks-checksum-verification.png)
- [52 - Cloud Checksum Failure Simulation](screenshots/52-cloud-checksum-failure-simulation.png)
- [53 - Cloud Checksum Mismatch Details](screenshots/53-cloud-checksum-mismatch-details.png)
- [54 - Checksum Failure Merge Blocked](screenshots/54-checksum-failure-merge-blocked.png)
- [55 - Cloud Checksum Recovery Success](screenshots/55-cloud-checksum-recovery-success.png)
- [56 - Cloud Checksum Recovery Details](screenshots/56-cloud-checksum-recovery-details.png)

### Security Limitations

- SHA pinning reduces mutable-reference risks but does not guarantee vulnerability-free actions.
- Checksum verification confirms that the downloaded archive matches the expected digest but does not independently establish publisher authenticity.
- Python package versions are pinned for direct development dependencies, but complete dependency hash verification is outside the current scope.
- The hosted runner image and Python patch version are not fully pinned.
- Static configuration checks do not constitute a comprehensive runtime security audit.
- Controlled simulations validate selected security controls rather than all possible software supply chain attacks.
- Zero scanner findings do not guarantee the absence of vulnerabilities or exposed credentials.
- Pinned actions, tool versions and checksums require periodic review and maintenance.
