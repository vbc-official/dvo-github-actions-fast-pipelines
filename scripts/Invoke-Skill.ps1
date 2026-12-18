<#
.SYNOPSIS
PowerShell runner for standalone skill repository dvo-github-actions-fast-pipelines.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dvo-github-actions-fast-pipelines'
)

$ErrorActionPreference = 'Stop'
$SkillId = '131'
$SkillSlug = 'dvo-github-actions-fast-pipelines'
$RepoUrl = 'https://github.com/vbc-official/dvo-github-actions-fast-pipelines.git'

$RequiredInputs = @(
    @{ Field = 'Repository Language & Tooling'; Detail = 'Package managers, test suites, linters, and build artifacts.' },
    @{ Field = 'Cloud Deployment Targets'; Detail = 'AWS/GCP/Azure roles or container registries requiring OIDC trust.' },
    @{ Field = 'Trigger & Branch Rules'; Detail = 'Events (pull_request, push, release), path filters, and environment protection rules.' },
    @{ Field = 'Performance Bottlenecks'; Detail = 'Slowest jobs, Docker layer rebuilds, or test suites needing sharding.' }
)
$Checklist = @(
    'Hardened .github/workflows/*.yml with least-privilege permissions and SHA-pinned actions',
    'OIDC cloud authentication replacing long-lived IAM keys',
    'Dependency and Docker BuildKit GHA caching enabled',
    'Concurrency cancellation on PRs and environment protection on production deploys'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Fast, Secure GitHub Actions CI/CD with Caching and OIDC'
            Category = 'Cloud, DevOps & Platform'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
