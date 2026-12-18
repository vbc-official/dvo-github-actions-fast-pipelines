# Fast, Secure GitHub Actions CI/CD with Caching and OIDC (Tối ưu CI/CD GitHub Actions nhanh, bảo mật với Cache và OIDC)

> **Category / Danh mục:** Cloud, DevOps & Platform | **Repository:** `vbc-official/dvo-github-actions-fast-pipelines` | **License:** MIT

- **EN:** Builds high-speed, hardened GitHub Actions workflows using pinned action SHAs, least-privilege permissions, OIDC cloud auth, dependency caching, and concurrency controls.
- **VI:** **Tối ưu CI/CD GitHub Actions nhanh, bảo mật với Cache và OIDC** - Xây dựng workflow GitHub Actions tốc độ cao và an toàn bằng cách ghim SHA của action, phân quyền tối thiểu, xác thực cloud qua OIDC, cache phụ thuộc và kiểm soát đồng thời.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Fast, Secure GitHub Actions CI/CD with Caching and OIDC** (**Tối ưu CI/CD GitHub Actions nhanh, bảo mật với Cache và OIDC**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- CI/CD workflows take 15+ minutes due to redundant dependency downloads, sequential jobs, or cold Docker builds.
- Workflows rely on long-lived static cloud keys in repository secrets or overly broad GITHUB_TOKEN permissions.
- Stale PR commits waste runner minutes because old workflow runs are not cancelled.

**Sample Prompts (EN / VI):**
- *"Use `dvo-github-actions-fast-pipelines` to execute Fast, Secure GitHub Actions CI/CD with Caching and OIDC for my current project."*
- *"Áp dụng skill `dvo-github-actions-fast-pipelines` (Tối ưu CI/CD GitHub Actions nhanh, bảo mật với Cache và OIDC) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Fast, Secure GitHub Actions CI/CD with Caching and OIDC."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Minimize GITHUB_TOKEN permissions at workflow level (permissions: read-all or contents: read) and elevate only per-job.
- Pin third-party actions to full 40-character commit SHAs rather than mutable branch or major-version tags.
- Eliminate static cloud credentials by exchanging GitHub OIDC tokens for short-lived cloud IAM roles.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Repository Language & Tooling** | Package managers, test suites, linters, and build artifacts. |
| **Cloud Deployment Targets** | AWS/GCP/Azure roles or container registries requiring OIDC trust. |
| **Trigger & Branch Rules** | Events (pull_request, push, release), path filters, and environment protection rules. |
| **Performance Bottlenecks** | Slowest jobs, Docker layer rebuilds, or test suites needing sharding. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Repository Language & Tooling": "<Package managers, test suites, linters, and buil>",
  "Cloud Deployment Targets": "<AWS/GCP/Azure roles or container registries requ>",
  "Trigger & Branch Rules": "<Events (pull_request, push, release), path filte>",
  "Performance Bottlenecks": "<Slowest jobs, Docker layer rebuilds, or test sui>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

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

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Never use cancel-in-progress: true on production deployment jobs to avoid mid-deploy interruptions.
- Prevent shell injection: always map ${{ github.event.pull_request.title }} to an ENV var before referencing in bash.
- Target PR feedback time < 5 minutes for lint/unit stages via caching and parallelism.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using pull_request_target with checkout of untrusted PR head code, exposing repository secrets to fork PRs.
- [!] Interpolating ${{ github.head_ref }} directly in run: scripts, enabling arbitrary command execution.
- [!] Caching node_modules or virtualenvs with overly broad keys that miss lockfile changes.

### Verification Checklist
- [ ] Hardened .github/workflows/*.yml with least-privilege permissions and SHA-pinned actions
- [ ] OIDC cloud authentication replacing long-lived IAM keys
- [ ] Dependency and Docker BuildKit GHA caching enabled
- [ ] Concurrency cancellation on PRs and environment protection on production deploys

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/dvo-github-actions-fast-pipelines.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\dvo-github-actions-fast-pipelines` (Windows) or `~/.gemini/config/plugins/dvo-github-actions-fast-pipelines` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/dvo-github-actions-fast-pipelines/` into `.agents/skills/dvo-github-actions-fast-pipelines` or `.claude/skills/dvo-github-actions-fast-pipelines`.

### Repository Layout / Cấu trúc tệp
```text
dvo-github-actions-fast-pipelines/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/dvo-github-actions-fast-pipelines/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
