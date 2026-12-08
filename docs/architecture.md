# Pipeline Architecture

## 1. Overview

The Secure CI/CD Pipeline project implements an automated security-focused continuous integration workflow using GitHub Actions.

The architecture integrates functional testing, code quality analysis, static application security testing, secret scanning and mandatory merge protection.

KillerPh v1.0.0 serves as the demonstration application.

## 2. Workflow Configuration

| Component | Configuration |
|---|---|
| Workflow file | `.github/workflows/ci.yml` |
| Workflow name | Continuous Integration |
| Runner | ubuntu-latest |
| Python version | 3.14 |
| Repository permissions | contents: read |
| Job timeout | 10 minutes per job |
| Execution model | Independent parallel jobs |
| Checkout credential persistence | Disabled |

## 3. Workflow Triggers

The workflow executes under the following conditions:

- Pull requests targeting the main branch.
- Push events on the main branch.
- Manual workflow dispatch.

## 4. Pipeline Architecture

```mermaid
flowchart TD
    A["Developer"] --> B["Feature Branch"]
    B --> C["Pull Request"]
    C --> D["GitHub Actions"]

    D --> E["Python Unit Tests"]
    D --> F["Ruff Code Quality Scan"]
    D --> G["Bandit Security Scan"]
    D --> H["Gitleaks Secret Scan"]

    E --> I{"Required Checks Passed?"}
    F --> I
    G --> I
    H --> I

    I -->|No| J["Merge Blocked"]
    J --> K["Remediation"]
    K --> B

    I -->|Yes| L["Merge Eligible"]
    L --> M["Manual Merge"]
    M --> N["Protected Main Branch"]
    N --> O["Post-Merge CI Validation"]
```

## 5. CI Job Responsibilities

| Job | Responsibility |
|---|---|
| Python Unit Tests | Validate application functionality |
| Ruff Code Quality Scan | Detect selected code quality issues |
| Bandit Security Scan | Identify potential Python source code security issues |
| Gitleaks Secret Scan | Detect potential secrets in scanned Git history |

Each job contributes a required status check to the protected main branch.

## 6. Gitleaks Integrity Verification

The Gitleaks job implements an additional software supply chain security control.

```mermaid
flowchart TD
    A["Download Pinned Gitleaks Archive"] --> B["Verify SHA-256 Checksum"]
    B --> C{"Checksum Matches?"}
    C -->|Yes| D["Extract Archive"]
    D --> E["Install Gitleaks"]
    E --> F["Verify Tool Version"]
    F --> G["Execute Secret Scan"]
    C -->|No| H["Terminate Installation"]
    H --> I["Required CI Check Fails"]
    I --> J["Merge Blocked"]
```

The checksum is verified before archive extraction and binary installation.

Strict Bash error handling ensures that a checksum verification failure terminates the installation step.

## 7. Trust Boundaries

The architecture includes the following trust boundaries:

- Local development environment.
- GitHub repository and pull requests.
- GitHub-hosted CI runners.
- External GitHub Actions dependencies.
- External Gitleaks release artifacts.
- Protected main branch.

Full commit SHA pinning and archive checksum verification reduce selected risks associated with external dependencies.

## 8. Architecture Limitations

- Production deployment is outside the project scope.
- Successful CI checks do not guarantee complete application security.
- GitHub-hosted runner images are not fully pinned.
- Full transitive dependency hash verification is not implemented.
- Merge eligibility remains subject to configured branch protection requirements.
- Checksum verification does not independently establish publisher authenticity.

## 9. Supporting Evidence

- [Initial CI Execution](../screenshots/06-first-successful-ci-execution.png)
- [SHA Pinning Verification](../screenshots/45-github-actions-sha-pinning-verification.png)
- [Pipeline Security Configuration Review](../screenshots/49-pipeline-security-configuration-review.png)
- [Hardened Pipeline Success](../screenshots/50-hardened-ci-pipeline-success.png)
- [Checksum Failure Merge Protection](../screenshots/54-checksum-failure-merge-blocked.png)
- [Checksum Recovery Details](../screenshots/56-cloud-checksum-recovery-details.png)

[Return to Project README](../README.md)
