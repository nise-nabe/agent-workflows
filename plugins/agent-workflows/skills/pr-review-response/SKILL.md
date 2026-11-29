---
name: pr-review-response
description: >-
  Efficient workflow for triaging, fixing, verifying, and resolving GitHub pull-request
  review comments from Copilot, automated reviewers, or humans.
---

# PR review response

Use this when asked to address comments on an existing PR. Do not use it for a full independent branch audit when the repository has a separate audit workflow.

## 1. Fetch branch and threads once

Prefer harness-native PR tools for ordinary PR operations. Inline review-thread metadata commonly requires GitHub GraphQL through `gh`.

Before using `gh`, run `command -v gh` and `gh auth status`. If unavailable, use harness-native tools for what they support and report that thread enumeration is unavailable.

Do not use `gh api repos/.../pulls/{n}/comments` for routine triage: the REST response includes `diff_hunk` for every comment and can cost tens of kilobytes of context. Use GraphQL and paginate instead.

Replace `OWNER`, `REPO`, and `N`:

```bash
gh api graphql -f query='
{
  repository(owner: "OWNER", name: "REPO") {
    pullRequest(number: N) {
      title
      headRefName
      baseRefName
      reviewThreads(first: 100) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          isResolved
          comments(first: 5) {
            pageInfo { hasNextPage endCursor }
            nodes {
              databaseId
              body
              path
              line
              originalLine
              startLine
              originalStartLine
              author { login }
            }
          }
        }
      }
    }
  }
}'
```

Use `line` for current placement; fall back to `originalLine` for outdated threads. Use `startLine` / `originalStartLine` for multi-line comments. Paginate `reviewThreads` and per-thread `comments` only when `pageInfo.hasNextPage` is true; do not raise `first` blindly because token cost grows with every extra node.

`gh pr view N --json headRefName,baseRefName,title` is useful for branch metadata, but it does not return inline review-thread bodies; keep that query separate from the GraphQL thread query.

Checkout the PR branch before reading code. Never reset an existing local branch with `checkout -B`: it can drop unpushed review-fix commits. Fast-forward only when the branch already exists; stop and inspect divergence manually if `--ff-only` fails.

```bash
git fetch origin <headRefName>
if git show-ref --verify --quiet refs/heads/<headRefName>; then
  git checkout <headRefName> &&
    git merge --ff-only origin/<headRefName>
else
  git checkout -B <headRefName> origin/<headRefName>
fi
```

## 2. Triage before editing

For each unresolved thread decide:

| Decision | Action |
|----------|--------|
| Valid bug/regression | Fix in the branch |
| Valid but out of scope | Reply with rationale; optionally file a follow-up if the repository workflow does that |
| Invalid or speculative | Reply briefly; do not implement |
| Already fixed or obsolete | Resolve after confirming the current diff |

Prioritize correctness, crashes, security, data loss, and broken common paths before style or speculative refactors.

## 3. Read targeted code

- Use the path and line from each thread.
- Search for symbols instead of reading whole files.
- Batch comments by file or subsystem.
- Read repository-local implementation guidance for the affected area only.

## 4. Fix in batches

Apply all accepted fixes for a file before verification. Keep changes minimal and avoid unrelated cleanup. Add regression coverage when a real bug was fixed or the reviewer identified missing coverage.

Follow the repository's formatting and pre-commit rules. When formatting tools rewrite files, restage only intended paths.

## 5. Verify once

Use the repository's own targeted verification command for the affected area. Do not rerun broad suites by default. If a failure occurs, inspect the current run's logs before retrying.

For docs-only or agent-config-only changes, run the repository's lightweight validation instead of product builds when that is the documented gate.

## 6. Push, reply, and resolve

```bash
git push origin <headRefName>
```

Resolve only threads whose fixes are present in the pushed revision. Prefer the harness-native resolve/comment tools. For skipped or invalid comments, leave a concise reply explaining why.

Update the PR body only when behavior materially changed. Fold changes into the existing `Changes` section; do not append a "review fixes" section.

## 7. Final response

Report the verdict briefly: what was fixed, what was intentionally not fixed, verification run, and PR link. Do not restate every thread unless the user asked for per-comment details.
