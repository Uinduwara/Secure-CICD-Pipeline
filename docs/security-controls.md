# Security Controls

## 1. Overview

This document describes the security controls implemented within the Secure CI/CD Pipeline project.

The controls focus on automated security testing, mandatory merge protection, credential exposure detection and software supply chain risk reduction.

## 2. Security Control Summary

| ID | Security Control | Implementation |
|---|---|---|
| SC-01 | Automated functional testing | Python unittest |
| SC-02 | Code quality enforcement | Ruff |
| SC-03 | Static application security testing | Bandit |
| SC-04 | Secret detection | Gitleaks |
| SC-05 | Mandatory CI status checks | GitHub Rulesets |
| SC-06 | Least privilege | Read-only repository permissions |
| SC-07 | Credential persistence prevention | Checkout credentials disabled |
| SC-08 | Action dependency pinning | Full commit SHA references |
| SC-09 | Artifact integrity verification | SHA-256 checksum |
| SC-10 | Fail-closed installation | Strict Bash error handling |
| SC-11 | Execution time limits | Ten-minute job timeouts |
| SC-12 | Temporary file management | Temporary directory and cleanup trap |
| SC-13 | Direct development dependency pinning | requirements-dev.txt |
| SC-14 | Sensitive file exclusion | .gitignore |

## 3. Automated Functional Testing

Python unittest validates the functionality of the demonstration application.

- Total baseline tests: 34
- Passed tests: 34
- Failed tests: 0
- Controlled failure detection: Verified
- Recovery validation: Passed

Functional testing helps identify application regressions but does not guarantee complete application security.

## 4. Code Quality Enforcement

Ruff 0.17.6 performs automated code quality analysis.

Configuration file: `ruff.toml`

Enabled rule groups:

- E4, E7 and E9
- F
- I
- B
- SIM

Automatic fixes and unsafe fixes are disabled.

A controlled unused-import violation was introduced to verify that Ruff detects the issue and returns a non-zero exit code.

The violation was removed, and successful recovery was verified.

## 5. Static Application Security Testing

Bandit 1.9.4 performs static security analysis of the Python application.

Configuration file: `bandit.yaml`

Baseline results:

- Lines of code scanned: 402
- Security findings: 0
- Suppressed findings: 0
- Skipped findings: 0

A controlled hardcoded-password simulation triggered the B105 detection rule.

The simulated issue was removed, and successful recovery was verified.

## 6. Secret Detection

Gitleaks 8.30.1 scans available Git history for potential credential and secret exposure.

Configuration file: `.gitleaks.toml`

Implemented controls:

- Default Gitleaks detection rules.
- Full Git history checkout.
- Scanning of available Git references.
- Redacted scan output.
- Local staged secret scanning before selected commits.
- Automated cloud secret scanning.

A synthetic credential pattern was used to validate secret detection.

No genuine credential was intentionally exposed during the simulation.

Removal of affected branch references restored successful scanning of the available Git history. This does not guarantee permanent removal from historical pull request references, caches or external copies.

## 7. Mandatory Merge Protection

The main branch is protected using the GitHub ruleset named `Main Branch Security Protection`.

Required CI status checks:

1. Python Unit Tests
2. Ruff Code Quality Scan
3. Bandit Security Scan
4. Gitleaks Secret Scan

Controlled testing demonstrated that a failed required status check blocks merging.

After remediation and successful revalidation, the pull request became eligible for merging.

Other configured branch protection requirements may also affect merge eligibility.

## 8. Least Privilege and Credential Protection

The GitHub Actions workflow restricts repository token permissions:

```yaml
permissions:
  contents: read
```

Checkout credential persistence is disabled for all four jobs:

```yaml
persist-credentials: false
```

These controls reduce unnecessary repository permissions and persistent credential exposure within the runner environment.

## 9. GitHub Actions SHA Pinning

All seven action references are pinned to full commit SHAs.

| Action | Version | Commit SHA |
|---|---|---|
| actions/checkout | v5 | `fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09` |
| actions/setup-python | v6 | `ece7cb06caefa5fff74198d8649806c4678c61a1` |

SHA pinning reduces risks associated with mutable action references.

Pinned action revisions require periodic security review and maintenance.

## 10. Gitleaks Artifact Integrity Verification

The Gitleaks v8.30.1 Linux x64 release archive is verified using a pinned SHA-256 digest.

Expected SHA-256:

`551f6fc83ea457d62a0d98237cbad105af8d557003051f41f3e7ca7b3f2470eb`

The expected digest was cross-verified against the official GitHub release API and published checksum file.

The archive is verified before extraction and binary installation.

A controlled checksum mismatch demonstrated that:

- Integrity verification fails.
- Archive extraction is prevented.
- Binary installation is prevented.
- Subsequent Gitleaks steps are skipped.
- The required CI status check fails.
- Merging into main is blocked.

Restoring the verified checksum resulted in successful CI recovery.

## 11. Execution and Temporary File Controls

The workflow configures:

- Ten-minute timeouts for each CI job.
- Strict Bash error handling using `set -euo pipefail`.
- Unique temporary directory creation.
- A shell exit trap for temporary file cleanup.

These controls reduce uncontrolled execution and support predictable failure handling.

Temporary file cleanup is configured but was not independently verified through a dedicated runtime test.

## 12. Dependency and Sensitive File Management

Direct development dependencies are pinned in `requirements-dev.txt`.

- Ruff 0.17.6
- Bandit 1.9.4

The `.gitignore` file excludes selected local environments, caches, credential files, private keys and temporary files.

Git ignore rules do not protect files that have already been tracked or committed.

## 13. Security Limitations

- Zero scanner findings do not establish the absence of vulnerabilities.
- Static analysis does not replace manual security review.
- Secret scanning depends on configured detection rules and available Git history.
- SHA pinning does not guarantee vulnerability-free action code.
- Checksum verification does not independently establish publisher authenticity.
- Complete transitive dependency hash verification is outside the current scope.
- Production deployment and runtime application protection are not implemented.
- Controlled simulations validate selected security behaviours rather than every possible attack scenario.

## 14. Supporting Evidence

- [SHA Pinning Verification](../screenshots/45-github-actions-sha-pinning-verification.png)
- [Official Checksum Verification](../screenshots/46-gitleaks-official-checksum-verification.png)
- [Archive Integrity Verification](../screenshots/47-gitleaks-archive-integrity-verification.png)
- [Negative Integrity Test](../screenshots/48-gitleaks-negative-integrity-test.png)
- [Security Configuration Review](../screenshots/49-pipeline-security-configuration-review.png)
- [Cloud Checksum Verification](../screenshots/51-cloud-gitleaks-checksum-verification.png)
- [Checksum Mismatch Details](../screenshots/53-cloud-checksum-mismatch-details.png)
- [Merge Protection Verification](../screenshots/54-checksum-failure-merge-blocked.png)
- [Successful Recovery](../screenshots/56-cloud-checksum-recovery-details.png)

[Return to Project README](../README.md)
