#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="131"
SKILL_SLUG="dvo-github-actions-fast-pipelines"
REPO_URL="https://github.com/vbc-official/dvo-github-actions-fast-pipelines.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Repository Language & Tooling" "Package managers, test suites, linters, and build artifacts."
  printf '  - %s: %s\n' "Cloud Deployment Targets" "AWS/GCP/Azure roles or container registries requiring OIDC trust."
  printf '  - %s: %s\n' "Trigger & Branch Rules" "Events (pull_request, push, release), path filters, and environment protection rules."
  printf '  - %s: %s\n' "Performance Bottlenecks" "Slowest jobs, Docker layer rebuilds, or test suites needing sharding."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Hardened .github/workflows/*.yml with least-privilege permissions and SHA-pinned actions"
  printf '%s\n' "2. [ ] OIDC cloud authentication replacing long-lived IAM keys"
  printf '%s\n' "3. [ ] Dependency and Docker BuildKit GHA caching enabled"
  printf '%s\n' "4. [ ] Concurrency cancellation on PRs and environment protection on production deploys"
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
