---
name: issue-to-pr
description: >-
  Token-efficient workflow to select one GitHub issue, implement a minimal fix,
  verify it with the repository's own checks, and open a pull request.
---

# Issue to PR

Read `workflow-router` first only if the task has not already been routed here.

## 1. Select one issue

Oldest open issue:

```bash
gh issue list --state open --limit 100 --json number,title,createdAt \
  | jq 'sort_by(.createdAt) | .[0]'
```

Small or starter issue:

```bash
gh issue list --state open --label "good first issue" --limit 5 --json number,title
```

Then fetch details once:

```bash
gh issue view N
```

## 2. Create a branch

```bash
git checkout main
git pull origin main
git checkout -b agent/issue-<N>-<short-slug>
```

If the repository defines a different branch convention, use that instead.

## 3. Implement narrowly

- Keep the diff scoped to the issue.
- Search before reading; read only the relevant ranges.
- Add regression tests only when behavior changes or the issue exposes missing coverage.
- Follow repository-local implementation and lint rules before generic advice.

## 4. Commit before diff-based verification

```bash
git add <paths>
git commit -m "fix: <summary>

Fixes #N"
```

Commit before any workflow that inspects `origin/<base>...HEAD`.

## 5. Verify once

Use the repository's canonical verification command or agent-specific build tooling.

| Change type | Default verification |
|-------------|----------------------|
| Focused code fix | Targeted test or compile task for affected module |
| Build logic or CI | Relevant CI-equivalent build/check |
| Docs or agent configuration only | Repository docs/config validation; skip expensive product builds when safe |

Do not run a full build for a one-file fix when a targeted check is available. If verification fails, diagnose the same run's output before retrying.

## 6. Optional repository audit

If the repository provides a self-review/audit workflow such as `thermo-nuclear-review`, follow that repository workflow before the final push. Do not invent a second audit process when the repository does not define one.

## 7. Push and open the PR

```bash
git push -u origin <branch>
```

Create the PR with the harness-native PR tool when available. The body must use `Summary`, `Changes`, and `Test plan`; link the issue with `Fixes #N`.

## Token budget

- At most one issue-list call and one issue-view call.
- One focused exploration pass for simple issues.
- One targeted verification run before pushing unless the first run exposes a real failure.
