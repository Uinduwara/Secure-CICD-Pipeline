# Secure CI/CD Pipeline & Automated Security Scanning Using GitHub Actions

## Project Overview

This cybersecurity portfolio project demonstrates the development of a secure CI/CD pipeline using GitHub Actions and automated security testing.

The project uses KillerPh as a demonstration Python application within a separate repository, without modifying the original KillerPh project.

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

## Automated Code Quality Scanning — Ruff

Ruff is integrated into the GitHub Actions CI pipeline to automatically detect code quality issues, potential bugs, import organisation issues and unnecessary code complexity.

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
- Secret detection failure simulation and enforced merge protection remain pending.
- Binary checksum verification and GitHub Actions commit SHA pinning are planned for the pipeline hardening phase.


### Limitations

Bandit performs static security analysis using supported Python security checks. Zero findings do not guarantee that the application is free from vulnerabilities. Dependency vulnerabilities, runtime behaviour and secrets require additional security assessment.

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