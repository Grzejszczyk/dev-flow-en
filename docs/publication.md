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

Eight dev-flow skills for Codex and Claude Code help you define requirements, plan the work, implement a change and prepare it for review. You can also pick a single skill to diagnose a bug or review an existing PR.

### Try the CSV export

How do you export the code `B,2` without splitting it into two columns? The [walkthrough](../examples/csv-export/) takes you from that question to tests and a sample PR description. Clone the repository and run these two commands from its root with Python 3.11 or later.

```sh
python examples/csv-export/export_codes.py
python -B -m unittest discover -s examples/csv-export -v
```

Look for `"B,2"` in a single field. All three tests should pass with `OK`.

### Get started with an agent

Follow the [quick start](../README.md#quick-start) to install `dev-flow@df`. Start a new session in the [sample registry](../evals/fixtures/entries/) and try this prompt.

> Analyze adding CSV export. Give acceptance criteria for commas and quotes. Leave all files untouched for now.

To select the skill explicitly, prefix the prompt with `$dev-flow:df-analyze-change` in Codex or `/dev-flow:df-analyze-change` in Claude Code. Use separate profiles for the two editions.

### Upgrading from 0.5.1

The marketplace has moved from `aew` to `df` and skills now use the `df-` prefix. Save your source and SHA before removing `dev-flow@aew`. The [migration and rollback guide](migration-0.6.0.md) covers the installation and updates to saved prompts.

### Verified plugin revisions

- PL · `a73bd06b8a45290d9e8a36281fd78b503b765c56`
- EN · `80a1be76f8a7bf6990e6420b2689435b7b2d56e1`

[Installation results](installation-checks.md) · [Changelog](../CHANGELOG.md) · [Report a problem or suggest an improvement](../CONTRIBUTING.md)

## Suggested LinkedIn post

> Can a coding agent pass its own tests and still change data it was supposed to preserve? In a dev-flow migration trial, three out of six solutions lost numeric precision. A separate comparison caught the problem.
>
> After we clarified the instructions, all six follow-up solutions preserved precision. It’s a small sample, so I’m sharing the method and limitations too.
>
> I put together eight dev-flow skills for Codex and Claude Code. Start with the CSV example. Which case from your own work would you add to the next trial?

Before sharing, include the repository URL accessible to your audience and the [trial report](pilot-2026-12-15.md).
