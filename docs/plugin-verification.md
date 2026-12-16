# Verifying the plugin 0.1.0 installation

This historical report covers the original Polish package before the creation
of `dev-flow-pl`. The commit below is outside this repository's history.
These results do not establish that installation from the English source works.
Verify the selected `dev-flow-en` SHA separately.

The checks ran on October 29, 2026 on Windows with Codex CLI 0.165.0-alpha.1.2.
The package included instructions and five skills, with no MCP or hooks.
The first package commit checked was
`c8e734162bd219b1df2a516f3c13d3b3759b3d84`.

## Checks performed

| Check | Observed result |
| --- | --- |
| Package file and link validation | 20 Markdown files and 5 skills. The manifest and catalog met the repository contracts before this report was added. |
| Validator tests | All 13 passed, including cases with incorrect identities, paths, JSON and an unexpected MCP component. |
| Adding the source from GitHub | The client fetched the `aew` marketplace from the full SHA above. |
| Package discovery before installation | `ai-engineering-workflow`, version 0.1.0, `installed=false`. |
| Installation with `codex plugin add` | `installed=true`, `enabled=true`, version 0.1.0. |
| Reading the list in a new Codex process | After `initialize`/`initialized`, `skills/list` returned all 5 enabled skills from the plugin cache. |
| Independence from the project directory | All 5 skills were available in the source repository and in another existing project without editing that project's files. |
| Matching the installation to the source | SHA-256 checksums matched for all 10 files, including 5 `SKILL.md` files and 5 UI metadata files. |

The client discovered these names.

- `ai-engineering-workflow:aew-setup-project`
- `ai-engineering-workflow:aew-analyze-change`
- `ai-engineering-workflow:aew-implement-change`
- `ai-engineering-workflow:aew-review-change`
- `ai-engineering-workflow:aew-prepare-pr`

## Scope and limitations of the evidence

The checks covered actual installation and skill discovery in a new client
process. They did not call `thread/start` or `turn/start`. Listing the skills
used no model calls and provided no independent AI review.

This verified that the distribution mechanism worked for that revision.
The [agent behavior pilot](pilot.md) evaluates a separate question. The checks
omitted desktop UI acceptance and restarting the running application. No one
published the plugin in a public catalog, created a release tag or changed
the local instructions in other projects.

The report identifies the exact commit checked. Later documentation changes
do not establish that a different package version passed the same checks.
Run local checks and verify the final version separately. This repository
does not run GitHub Actions.

## Repeating the checks

This trial covered the historical name `ai-engineering-workflow`. Verify each subsequent revision using its own SHA. Skill identifiers began with `dev-flow:aew-` in dev-flow 0.5.1. From 0.6.0 onward expect `dev-flow:df-`.

Follow the [installation instructions](plugin-installation.md) for the selected
SHA and check `installed` and `enabled`. In a new session, confirm that the skill
picker lists every name expected for the version in the manifest.

For automated verification, you can read `skills/list` in a fresh `app-server`
process following the [protocol](https://learn.chatgpt.com/docs/app-server).
Check cache paths and `enabled`. Avoid adding extra skill directories just to
get the expected result.
