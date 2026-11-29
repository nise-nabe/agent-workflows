---
name: cloud-github
description: >-
  GitHub and pull-request operations for cloud coding agents. Prefer harness-native
  pull-request tools when available; use GitHub CLI only for operations those tools
  do not cover.
---

# Cloud GitHub operations

Use the harness's built-in pull-request tools when they exist. Use `gh` only for gaps such as review-thread GraphQL queries, run logs, releases, or repository metadata.

## Pull-request operations

| Task | Preferred operation |
|------|---------------------|
| Create or update a PR | Harness PR tool (`create_pr` / `update_pr` or equivalent) |
| Comment on a PR | Harness PR comment tool |
| Reply to a review thread | Harness PR comment tool with the thread/comment id |
| Resolve a review thread | Harness PR resolve tool with the thread/comment id |
| Read CI status | Harness PR CI/status tool |
| Edit labels | Harness label tool |

Fall back to `gh pr ...` only when the corresponding built-in operation is unavailable or fails and `gh auth status` succeeds.

## Operations that commonly require `gh`

| Task | Command pattern |
|------|-----------------|
| Fetch inline review threads | `gh api graphql` using the query in `pr-review-response` |
| Fetch PR branch metadata | `gh pr view N --json headRefName,baseRefName,title` |
| Fetch failing workflow logs | `gh run view <run-id> --log-failed` or `gh run view --job <job-id> --log-failed` |
| Create a release with assets | `gh release create` |

Before using `gh`:

1. Resolve it with `command -v gh`.
2. Verify authentication with `gh auth status`.
3. If either fails, use harness-native tools where possible and report the missing capability instead of repeatedly retrying `gh`.

Do not install `gh` inside an agent session unless the repository's bootstrap already defines that as part of environment setup.

## PR body format

Write PR bodies as normal feature PRs:

1. `Summary`
2. `Changes`
3. Optional `Depends on`
4. `Test plan`

Do not frame the body as a response to review. Avoid sections such as "review fixes", "latest feedback", or per-finding verdicts. Fold review-driven edits into `Changes`; put replies in PR comments.

## Branch and verification discipline

- Follow the repository's branch naming and commit rules when defined; otherwise use a short task branch such as `agent/<issue-or-topic>-<date-or-suffix>`.
- Commit implementation before running workflows that inspect committed diff history.
- Use the repository's own verification gate. Do not substitute a generic full build for a cheaper targeted check unless the change affects build logic or CI parity requires it.
- For PR-attached checks, prefer harness CI status. Use `gh pr checks` only as a fallback.
