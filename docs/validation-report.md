# Security Validation Report

## 1. Executive Summary

This report documents the controlled security validation performed on the Secure CI/CD Pipeline project using GitHub Actions.

The validation evaluates automated functional testing, code quality analysis, static application security testing, secret detection, mandatory merge protection and software supply chain integrity verification.

All five controlled failure scenarios produced the expected failure behaviour. Successful recovery was subsequently verified.

Mandatory merge protection was also independently validated through controlled pull request testing.

## 2. Testing Environment

| Component | Configuration |
|---|---|
| Local operating system | Windows 11 |
| Cloud runner | Ubuntu (ubuntu-latest) |
| Python | 3.14.10 (local) |
| Git | 2.56.1.windows.1 |
| Ruff | 0.17.6 |
| Bandit | 1.9.4 |
| Gitleaks | 8.30.1 |
| CI platform | GitHub Actions |
| Demonstration application | KillerPh v1.0.0 |

## 3. Validation Objectives

- Verify successful baseline CI execution.
- Validate detection of controlled functional failures.
- Validate code quality violation detection.
- Validate static security issue detection.
- Validate synthetic secret detection.
- Verify mandatory merge protection.
- Verify downloaded artifact integrity enforcement.
- Confirm successful recovery following remediation.
- Preserve technical evidence for reproducibility.

## 4. Baseline Validation Results

| Validation Area | Observed Result | Status |
|---|---|---|
| Python unit tests | 34/34 passed | PASS |
| Ruff code quality | All checks passed | PASS |
| Bandit SAST | Zero findings across 402 lines | PASS |
| Gitleaks | No leaks in scanned baseline history | PASS |
| CI jobs | Four successful jobs | PASS |
| Action SHA pinning | 7/7 references pinned | PASS |
| Gitleaks archive integrity | SHA-256 verified | PASS |

These results represent the tested project baseline and configured scanning scope.

## 5. Controlled Failure Simulation Summary

| Test ID | Scenario | Expected Behaviour | Observed Result |
|---|---|---|---|
| VT-01 | Unit test failure | Unit test job fails | PASS |
| VT-02 | Ruff violation | Code quality job fails | PASS |
| VT-03 | Bandit security issue | SAST job fails | PASS |
| VT-04 | Synthetic secret exposure | Secret scanning job fails | PASS |
| VT-05 | Required status check failure | Pull request merge blocked | PASS |
| VT-06 | Gitleaks checksum mismatch | Installation terminated and merge blocked | PASS |

PASS indicates that the security control produced the expected behaviour, including intentionally failed CI executions.

VT-05 is a dedicated merge enforcement test rather than an additional scanner failure category.

## 6. Functional Failure Validation

### Test ID: VT-01

A temporary failing unit test was introduced on an isolated simulation branch.

Observed results:

- Total tests executed: 35
- Failed tests: 1
- Unit test exit code: 1
- Remaining three CI jobs: Passed

Cloud validation:

- Failure workflow: #10
- Recovery workflow: #11
- Recovery result: 34/34 tests passed

The temporary failing test was removed before recovery validation.

Result: PASS

## 7. Ruff Code Quality Validation

### Test ID: VT-02

A temporary Python module containing an unused import was introduced.

Observed results:

- Detection rule: F401
- Findings: 1
- Ruff exit code: 1
- Remaining three CI jobs: Passed

Cloud validation:

- Failure workflow: #12
- Recovery workflow: #13

The temporary module was removed, and Ruff subsequently reported that all checks passed.

Result: PASS

## 8. Bandit Security Validation

### Test ID: VT-03

A temporary Python module containing a synthetic hardcoded password was introduced.

Observed results:

- Detection rule: B105
- Finding type: Hardcoded password string
- Severity: Low
- Confidence: Medium
- Findings: 1
- Bandit exit code: 1

Cloud validation:

- Failure workflow: #14
- Recovery workflow: #15

After removal of the simulated issue, Bandit reported zero findings across 402 lines of application code.

Result: PASS

## 9. Gitleaks Secret Detection Validation

### Test ID: VT-04

A synthetic credential pattern was introduced to validate secret detection.

No genuine credential was intentionally used.

Observed results:

- Detection rule: github-pat
- Findings: 1
- Gitleaks exit code: 1
- Redacted scanner output
- Remaining three CI jobs: Passed

Cloud validation:

- Failure workflow: #16
- Recovery workflow: #17

The simulation pull request was not merged into main.

Affected branch references were removed, and successful scanning of the available Git history was subsequently verified.

Recovery results:

- Git commits scanned: 14
- Data scanned: Approximately 43.81 KB
- Leaks detected: 0

Removing branch references does not guarantee permanent deletion of historical commits, pull request references, workflow logs or external copies.

Result: PASS

## 10. Mandatory Merge Protection Validation

### Test ID: VT-05

A dedicated pull request introduced a controlled Ruff violation to validate mandatory status check enforcement.

Failure validation:

- Workflow: #18
- Required Ruff check: Failed
- Remaining three required checks: Passed
- Merge eligibility: Blocked

Recovery validation:

- Workflow: #19
- Required checks passed: 4/4
- Merge eligibility: Restored

The simulation pull request was not merged.

The protected main branch remained unchanged during this test.

Result: PASS

## 11. Artifact Integrity Validation

### Test ID: VT-06

The expected Gitleaks archive checksum was temporarily replaced with an intentionally incorrect SHA-256 value on an isolated simulation branch.

### Hardened Baseline

- Workflow: #22
- Required checks passed: 4/4
- Archive checksum: Verified
- Gitleaks installation: Successful
- Secret scanning: Successful

### Controlled Failure

- Workflow: #23
- Required checks passed: 3/4
- Archive checksum: Mismatch detected
- Gitleaks job exit code: 1
- Archive extraction and installation: Prevented
- Subsequent Gitleaks steps: Skipped
- Pull request merge eligibility: Blocked

### Recovery

- Workflow: #24
- Original verified checksum: Restored
- Required checks passed: 4/4
- Gitleaks installation: Successful
- Secret scanning: Successful

The simulation changes were not merged into main.

Result: PASS

## 12. Cloud CI Execution Summary

| Validation Scenario | Failure Workflow | Recovery Workflow |
|---|---|---|
| Unit test failure | #10 | #11 |
| Ruff violation | #12 | #13 |
| Bandit security issue | #14 | #15 |
| Synthetic secret detection | #16 | #17 |
| Mandatory merge enforcement | #18 | #19 |
| Archive checksum mismatch | #23 | #24 |

All listed failure workflows produced the intended failure behaviour.

All listed recovery workflows completed successfully.

## 13. Final Hardened Main Branch Validation

| Component | Result |
|---|---|
| Hardened implementation pull request | #7 |
| Main branch merge commit | `02d183a` |
| Post-merge CI workflow | #26 |
| Python Unit Tests | Passed |
| Ruff Code Quality Scan | Passed |
| Bandit Security Scan | Passed |
| Gitleaks Secret Scan | Passed |
| Overall workflow status | Success |

This result represents the hardened implementation baseline before final documentation changes.

## 14. Technical Evidence

### Mandatory Merge Protection

- [Required CI Check Failure](../screenshots/41-required-ci-check-failure.png)
- [Branch Protection Merge Blocked](../screenshots/42-branch-protection-merge-blocked.png)
- [Security Gate Recovery](../screenshots/43-security-gate-recovery-success.png)
- [Branch Protection Merge Eligible](../screenshots/44-branch-protection-merge-eligible.png)

### Software Supply Chain Integrity

- [Hardened CI Pipeline Success](../screenshots/50-hardened-ci-pipeline-success.png)
- [Cloud Checksum Verification](../screenshots/51-cloud-gitleaks-checksum-verification.png)
- [Cloud Checksum Failure](../screenshots/52-cloud-checksum-failure-simulation.png)
- [Checksum Mismatch Details](../screenshots/53-cloud-checksum-mismatch-details.png)
- [Checksum Failure Merge Blocked](../screenshots/54-checksum-failure-merge-blocked.png)
- [Checksum Recovery Success](../screenshots/55-cloud-checksum-recovery-success.png)
- [Checksum Recovery Details](../screenshots/56-cloud-checksum-recovery-details.png)

Additional evidence for the individual scanner simulations is available in the project README.

## 15. Validation Limitations

- Controlled simulations validate selected detection rules and security behaviours.
- Zero findings do not guarantee the absence of vulnerabilities or secrets.
- Scanner effectiveness depends on configuration, detection rules and scanning scope.
- Direct push, force push and branch deletion restrictions were not independently tested.
- Temporary directory cleanup was not independently runtime-tested.
- Historical secret removal from every external reference was not established.
- Production deployment and runtime security testing are outside the project scope.
- Comprehensive dependency vulnerability assessment was not performed.

## 16. Conclusion

The controlled validation demonstrated successful automated failure detection, mandatory merge protection, artifact integrity enforcement and recovery.

The hardened CI pipeline successfully completed all four automated checks following integration into the protected main branch.

The results demonstrate practical implementation and validation of selected DevSecOps security controls within a controlled portfolio project environment.

They do not constitute a comprehensive security audit or formal compliance certification.

[Return to Project README](../README.md)
