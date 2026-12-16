# <img src="assets/mark.svg" width="38" height="38" alt=""> dev-flow

**From an idea to a verified PR.** Eight skills for Codex and Claude Code help you define a change, write the code and check the result before merging.

[Pilot · 0.5.1](CHANGELOG.md) · [CSV walkthrough](examples/csv-export/) · [Trial results](docs/pilot.md#completed-trials) · [MIT](LICENSE)

## Why dev-flow?

You ask an agent to fix a bug. How do you know the fix works? The debugging skill guides the agent through reproducing the failure, finding the cause and rerunning the same check after the fix. If you ask for a diagnosis only, the agent should leave the code untouched.

```mermaid
flowchart LR
    A[Goal] --> B[Analysis] --> C[Code] --> D[Tests] --> E[Review] --> F[PR]
    E -->|Fixes| C
```

Start with any one skill. For a larger change, add a plan. After deployment, verify the running version. [Your approvals and project rules](docs/authorization.md) determine which actions are in scope.

## Quick start

### Without installation

Clone the repository and run these two commands from its root with Python 3.11 or later.

```sh
python examples/csv-export/export_codes.py
python -B -m unittest discover -s examples/csv-export -v
```

Check that `"B,2"` stays in one field and all three tests pass. The [walkthrough from request to PR](examples/csv-export/) includes prompts, acceptance criteria and a review of the solution.

### With an agent

Choose a client. Installation from GitHub requires Git and read access to the repository. Both editions use `dev-flow@aew`. If you already have an `aew` marketplace, check its origin before installing. Use separate profiles for the two editions.

**Codex CLI** · [Installation, updates and PowerShell](docs/plugin-installation.md)

```sh
codex plugin marketplace add Grzejszczyk/dev-flow-en --ref main
codex plugin add dev-flow@aew
codex plugin list --marketplace aew --json
```

**Claude Code** · [Installation and project rules](docs/claude-code.md)

```sh
claude plugin marketplace add Grzejszczyk/dev-flow-en
claude plugin install dev-flow@aew
claude plugin details dev-flow
```

Start a new session in the [sample registry](evals/fixtures/entries/) and try a prompt without naming a skill.

> Analyze adding CSV export. Give acceptance criteria for commas and quotes. Leave all files untouched for now.

Look for analysis and an unchanged working tree. To select the skill explicitly, prefix the request with `$dev-flow:aew-analyze-change` in Codex or `/dev-flow:aew-analyze-change` in Claude Code.

## Skills

| Task | Skill |
| --- | --- |
| Build and run a new app | [aew-create-application](skills/aew-create-application/SKILL.md) |
| Adapt the workflow to a project | [aew-setup-project](skills/aew-setup-project/SKILL.md) |
| Define scope, risks and acceptance criteria | [aew-analyze-change](skills/aew-analyze-change/SKILL.md) |
| Plan the work in the repository or in chat | [aew-plan-change](skills/aew-plan-change/SKILL.md) |
| Implement a feature, fix a bug or refactor | [aew-implement-change](skills/aew-implement-change/SKILL.md) |
| Reproduce a problem and isolate its cause | [aew-debug-change](skills/aew-debug-change/SKILL.md) |
| Review a specific change for regressions | [aew-review-change](skills/aew-review-change/SKILL.md) |
| Verify the change and prepare a pull request | [aew-prepare-pr](skills/aew-prepare-pr/SKILL.md) |

## What did the trials show?

In the [Polish migration pilot](docs/pilot-2026-12-15.md), every solution passed its own tests. A separate data comparison uncovered precision loss. **3 of 6** solutions preserved full precision before the instructions changed, **6 of 6** afterward. The sample was too small to attribute the difference solely to the instruction.

In the [PL and EN comparison](docs/pilot-pl-en-0.5.1.md), both editions met the criteria for analysis, review and implementation with explicitly selected skills. [Installation tests](docs/installation-checks.md) and the [30 evaluation cases](evals/README.md) cover separate checks.

## Roadmap

We plan to evaluate automatic skill selection on more prompts, compare both editions on migrations and collect experiences from other projects. [Report a case or suggest an improvement](CONTRIBUTING.md).

## Repository checks

```sh
python scripts/validate.py
python scripts/validate_evals.py
python -m unittest discover -s tests -v
git diff --check
```

Run these checks locally to validate structure, plugin catalogs and validator behavior. [Agent behavior](docs/pilot.md) requires separate trials.

[Workflow](docs/workflow.md) · [Adoption](docs/adoption.md) · [Verification](docs/verification.md) · [Model guidance](docs/model-guidance.md) · [Templates](templates/) · [Language editions](docs/translation.md)
