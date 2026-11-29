---
name: workflow-router
description: >-
  Route coding-agent tasks to the correct on-demand workflow skill. Read this first
  when the user asks for a branch audit, post-implementation verification, PR
  review-comment triage, an issue fix, or a docs-only change. Prevents loading unrelated skills and wasting tokens.
---

# Workflow router

Pick **one** primary path. Do not read unrelated workflow skills in full.

| User intent | Read | Do not read |
|-------------|------|-------------|
| `/thermos PR N` or full branch audit | `thermo-nuclear-review`, when available | `pr-review-response` |
| Post-implementation verification before opening or updating a PR | The repository audit skill, when available; otherwise its verification instructions | `pr-review-response` |
| Address comments on an existing PR | `pr-review-response` | `issue-to-pr` |
| Fix a GitHub issue and open a PR | `issue-to-pr` | `pr-review-response` |
| Docs or agent-configuration-only change | `cloud-github` plus the repository's own verification instructions | Full implementation skills |
| Implementation in a specific product area | The repository's area skill or `AGENTS.md` section for that area | All other area skills |

## Routing rules

- If a repository provides a more specific local skill or overlay, follow it after the generic workflow skill.
- If the user names a PR, fetch and checkout the PR branch before exploring production code.
- If the user only asks to push, comment, or link an already verified branch, do not rerun audits or tests.
- Do not start a second agent session merely to obtain a "fresh look" when the active workflow already defines a closure or verification pass.

## Fetch once

| Need | Preferred fetch |
|------|-----------------|
| PR branch metadata | Built-in PR tool when available, otherwise `gh pr view N --json headRefName,baseRefName,title` |
| Review threads | One GraphQL query from `pr-review-response`; paginate only when `pageInfo` requires it |
| Diff after checkout | `git diff origin/<base>...HEAD` |
| Issue details | `gh issue view N` once |
