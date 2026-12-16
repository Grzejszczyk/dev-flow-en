# Publication guide

These materials are for maintainers. Visibility, release publication and submission to an external directory are separate decisions.

## GitHub profile

- **Description** — Eight skills for Codex and Claude Code. Analyze a change, test it, review the code and prepare a pull request.
- **Topics** — `ai-agents`, `agent-skills`, `claude-code`, `codex`, `code-review`, `developer-tools`, `software-engineering`
- **Social preview** — [PNG 1280 × 640](../assets/social-preview.png) · [SVG](../assets/social-preview.svg)

## Before publishing

1. Review history, metadata, attachments and any logs or customer information. Confirm the intended audience has access. A visibility change needs owner approval.
2. Compare [both editions](translation.md), run the [checks](../README.md#repository-checks), CSV example and [installation trials](installation-checks.md). Verify the version in both `plugin.json` and `.claude-plugin/marketplace.json`.
3. After an approved squash merge verify the SHA on `main` in each repository. Pin a download check to that SHA. Investigate any difference from PR results before release.
4. Use the notes below for `v0.6.0` with **Pre-release** selected. Target the verified commit for the chosen edition. To roll back, restore the previous source and SHA using the installation guide.

## dev-flow v0.6.0 · pilot release

All eight skills for Codex and Claude Code now use the `df-` prefix. The marketplace is `df` and the plugin ID is `dev-flow@df`. Procedures and permission boundaries remain unchanged.

**Upgrading from 0.5.1 requires migration.** Save the source and SHA before removing `dev-flow@aew`. Follow the [migration guide](migration-0.6.0.md) and update saved prompts. In a new session, try `$dev-flow:df-analyze-change` in Codex or `/dev-flow:df-analyze-change` in Claude Code. Use separate profiles for the two editions.

[Quick start](../README.md) · [Walkthrough](../examples/csv-export/) · [Changes](../CHANGELOG.md) · [Feedback](../CONTRIBUTING.md)

## Suggested LinkedIn post

> Can a coding agent pass its own tests and still change data it was supposed to preserve? In a dev-flow migration trial, three out of six solutions lost numeric precision. A separate comparison caught the problem.
>
> After we clarified the instructions, all six follow-up solutions preserved precision. It’s a small sample, so I’m sharing the method and limitations too.
>
> I put together eight dev-flow skills for Codex and Claude Code. Start with the CSV example. Which case from your own work would you add to the next trial?

Before sharing, include the repository URL accessible to your audience and the [trial report](pilot-2026-12-15.md).
