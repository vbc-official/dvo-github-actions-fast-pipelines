#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
