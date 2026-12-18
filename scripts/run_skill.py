#!/usr/bin/env python3
"""Python runner and input validator for dvo-github-actions-fast-pipelines."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "131",
  "slug": "dvo-github-actions-fast-pipelines",
  "title": "Fast, Secure GitHub Actions CI/CD with Caching and OIDC",
  "description": "Builds high-speed, hardened GitHub Actions workflows using pinned action SHAs, least-privilege permissions, OIDC cloud auth, dependency caching, and concurrency controls.",
  "category": "Cloud, DevOps & Platform",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Repository Language & Tooling",
      "detail": "Package managers, test suites, linters, and build artifacts."
    },
    {
      "field": "Cloud Deployment Targets",
      "detail": "AWS/GCP/Azure roles or container registries requiring OIDC trust."
    },
    {
      "field": "Trigger & Branch Rules",
      "detail": "Events (pull_request, push, release), path filters, and environment protection rules."
    },
    {
      "field": "Performance Bottlenecks",
      "detail": "Slowest jobs, Docker layer rebuilds, or test suites needing sharding."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Harden Workflow Permissions and Triggers",
      "actions": [
        "Set top-level permissions: {} or contents: read and grant id-token: write only on jobs that assume OIDC roles.",
        "Configure concurrency groups with cancel-in-progress: true on pull_request workflows (never on main/deploy)."
      ]
    },
    {
      "stepTitle": "Configure Dependency and Docker Build Caching",
      "actions": [
        "Enable built-in caching on setup-node, setup-python, setup-go, or actions/cache keyed by lockfile hash.",
        "Use docker/build-push-action with type=gha,mode=max cache-from/cache-to for multi-stage Docker builds."
      ]
    },
    {
      "stepTitle": "Replace Static Secrets with OIDC",
      "actions": [
        "Configure cloud IAM trust policies scoped strictly to repo, branch, or GitHub Environment.",
        "Use aws-actions/configure-aws-credentials or google-github-actions/auth with OIDC."
      ]
    },
    {
      "stepTitle": "Parallelize and Shard Slow Stages",
      "actions": [
        "Split lint, typecheck, unit tests, and security scans into parallel jobs with needs: dependencies only where required.",
        "Add matrix sharding for large integration test suites and upload coverage/test reports."
      ]
    },
    {
      "stepTitle": "Audit Action Pinning and Script Injection",
      "actions": [
        "Pin all third-party actions to full commit SHAs with version comments.",
        "Pass untrusted inputs (PR titles, branch names) via env: variables instead of direct ${{ ... }} interpolation inside run: blocks."
      ]
    }
  ],
  "rules": [
    "Never use cancel-in-progress: true on production deployment jobs to avoid mid-deploy interruptions.",
    "Prevent shell injection: always map ${{ github.event.pull_request.title }} to an ENV var before referencing in bash.",
    "Target PR feedback time < 5 minutes for lint/unit stages via caching and parallelism."
  ],
  "pitfalls": [
    "Using pull_request_target with checkout of untrusted PR head code, exposing repository secrets to fork PRs.",
    "Interpolating ${{ github.head_ref }} directly in run: scripts, enabling arbitrary command execution.",
    "Caching node_modules or virtualenvs with overly broad keys that miss lockfile changes."
  ],
  "checklist": [
    "Hardened .github/workflows/*.yml with least-privilege permissions and SHA-pinned actions",
    "OIDC cloud authentication replacing long-lived IAM keys",
    "Dependency and Docker BuildKit GHA caching enabled",
    "Concurrency cancellation on PRs and environment protection on production deploys"
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
