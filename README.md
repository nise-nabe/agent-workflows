# agent-workflows

Shared agent workflow skills and plugin packaging for Cursor, GitHub Copilot, Codex, and Devin.

The repository provides the `agent-workflows` skill package/plugin with generic, token-efficient workflows for:

- `workflow-router` — choose the correct workflow before loading detailed skills
- `cloud-github` — use harness-native PR tools and `gh` fallbacks safely
- `issue-to-pr` — implement one GitHub issue and open a PR
- `pr-review-response` — triage, fix, verify, and resolve PR review comments
- `github-release` — publish versioned artifacts as GitHub Release assets and update downstream registries
- `intellij-ui-guidelines` — design or audit IntelliJ Platform plugin UI against the official JetBrains UI Guidelines

These skills are intentionally repository-neutral. Keep product-specific implementation rules, build commands, review checklists, and audit requirements in the consuming repository or in a small repository-specific overlay skill.

## Repository layout

```text
plugins/agent-workflows/
  .cursor-plugin/plugin.json     # Cursor plugin metadata
  .devin-plugin/plugin.json      # Devin plugin metadata
  .github/plugin/plugin.json     # GitHub Copilot plugin metadata
  .codex-plugin/plugin.json      # Codex plugin metadata
  skills/<name>/SKILL.md         # shared workflow skills
```

Marketplace metadata is provided in `.cursor-plugin/marketplace.json`, `.github/plugin/marketplace.json`, and `.agents/plugins/marketplace.json`.

## Consume with Microsoft APM

In a consuming repository, declare the plugin in `apm.yml`:

```yaml
dependencies:
  apm:
    - git: nise-nabe/agent-workflows
      path: plugins/agent-workflows
      ref: main
```

Then run:

```bash
apm install
```

For reproducible consumer setups, commit the consumer's `apm.yml` and `apm.lock.yaml`, generate harness-specific outputs during bootstrap, and validate with `apm install --frozen` plus `apm audit --ci`.

## Compatibility notes

- APM deploys the shared skills to `.agents/skills/` for Copilot- and Cursor-targeted consumer setups.
- Cursor and Devin can also consume the upstream plugin packaging directly through their plugin integrations.
- GitHub Copilot plugin metadata is included for native plugin flows, but APM consumers do not need a native plugin deployment for these skills.
- This plugin does not include MCP servers, hooks, or executable scripts.

## Versioning

Bump the plugin and marketplace versions together when making user-visible workflow changes. Consumers should pin a tag or commit instead of tracking `main` once stable releases are published. The current plugin version is 0.1.4.

## License

MIT
