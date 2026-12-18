---
name: dvo-github-actions-fast-pipelines
description: >-
  Use when: CI/CD workflows take 15+ minutes due to redundant dependency downloads, sequential jobs, or cold Docker builds. Builds high-speed, hardened GitHub Actions workflows using pinned action SHAs, least-privilege permissions, OIDC cloud auth, dependency caching, and concurrency controls. Produces: Hardened .github/workflows/*.yml with least-privilege permissions and SHA-pinned actions. | Kích hoạt khi cần: Tối ưu CI/CD GitHub Actions nhanh, bảo mật với Cache và OIDC - Xây dựng workflow GitHub Actions tốc độ cao và an toàn bằng cách ghim SHA của action, phân quyền tối thiểu, xác thực cloud qua OIDC, cache phụ thuộc và kiểm soát đồng thời..
---

# Fast, Secure GitHub Actions CI/CD with Caching and OIDC (Tối ưu CI/CD GitHub Actions nhanh, bảo mật với Cache và OIDC)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Cloud, DevOps & Platform | **Repository:** `vbc-official/dvo-github-actions-fast-pipelines`
> **VI Summary:** Xây dựng workflow GitHub Actions tốc độ cao và an toàn bằng cách ghim SHA của action, phân quyền tối thiểu, xác thực cloud qua OIDC, cache phụ thuộc và kiểm soát đồng thời.

## 1. When to Use / Khi nào kích hoạt
- CI/CD workflows take 15+ minutes due to redundant dependency downloads, sequential jobs, or cold Docker builds.
- Workflows rely on long-lived static cloud keys in repository secrets or overly broad GITHUB_TOKEN permissions.
- Stale PR commits waste runner minutes because old workflow runs are not cancelled.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Minimize GITHUB_TOKEN permissions at workflow level (permissions: read-all or contents: read) and elevate only per-job.
- Pin third-party actions to full 40-character commit SHAs rather than mutable branch or major-version tags.
- Eliminate static cloud credentials by exchanging GitHub OIDC tokens for short-lived cloud IAM roles.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Repository Language & Tooling** | Package managers, test suites, linters, and build artifacts. |
| **Cloud Deployment Targets** | AWS/GCP/Azure roles or container registries requiring OIDC trust. |
| **Trigger & Branch Rules** | Events (pull_request, push, release), path filters, and environment protection rules. |
| **Performance Bottlenecks** | Slowest jobs, Docker layer rebuilds, or test suites needing sharding. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
### Step 1: Harden Workflow Permissions and Triggers
  - Set top-level permissions: {} or contents: read and grant id-token: write only on jobs that assume OIDC roles.
  - Configure concurrency groups with cancel-in-progress: true on pull_request workflows (never on main/deploy).

### Step 2: Configure Dependency and Docker Build Caching
  - Enable built-in caching on setup-node, setup-python, setup-go, or actions/cache keyed by lockfile hash.
  - Use docker/build-push-action with type=gha,mode=max cache-from/cache-to for multi-stage Docker builds.

### Step 3: Replace Static Secrets with OIDC
  - Configure cloud IAM trust policies scoped strictly to repo, branch, or GitHub Environment.
  - Use aws-actions/configure-aws-credentials or google-github-actions/auth with OIDC.

### Step 4: Parallelize and Shard Slow Stages
  - Split lint, typecheck, unit tests, and security scans into parallel jobs with needs: dependencies only where required.
  - Add matrix sharding for large integration test suites and upload coverage/test reports.

### Step 5: Audit Action Pinning and Script Injection
  - Pin all third-party actions to full commit SHAs with version comments.
  - Pass untrusted inputs (PR titles, branch names) via env: variables instead of direct ${{ ... }} interpolation inside run: blocks.

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Never use cancel-in-progress: true on production deployment jobs to avoid mid-deploy interruptions.
- Prevent shell injection: always map ${{ github.event.pull_request.title }} to an ENV var before referencing in bash.
- Target PR feedback time < 5 minutes for lint/unit stages via caching and parallelism.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using pull_request_target with checkout of untrusted PR head code, exposing repository secrets to fork PRs.
- [!] Interpolating ${{ github.head_ref }} directly in run: scripts, enabling arbitrary command execution.
- [!] Caching node_modules or virtualenvs with overly broad keys that miss lockfile changes.

### Verification Checklist
- [ ] Hardened .github/workflows/*.yml with least-privilege permissions and SHA-pinned actions
- [ ] OIDC cloud authentication replacing long-lived IAM keys
- [ ] Dependency and Docker BuildKit GHA caching enabled
- [ ] Concurrency cancellation on PRs and environment protection on production deploys
