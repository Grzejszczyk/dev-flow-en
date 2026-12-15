# Contributing to dev-flow-en

This repository distributes the English edition of the instructions, skills
and templates maintained in [dev-flow-pl](https://github.com/Grzejszczyk/dev-flow-pl).
See the [workflow](docs/workflow.md) for the shared standard and
[authorization](docs/authorization.md) for the scope of permissions.
Read other documents as needed for the task.
This repository has no GitHub Actions workflows. Run the required checks
locally before preparing a PR and report the results.

## Scope and sources

- Follow the user's request within the agreed scope. A request for analysis
  alone does not authorize implementation.
- Honor prior approvals. Avoid asking again for routine steps.
- Distinguish accepted decisions, proposals and unverified assumptions.
  Written instructions alone provide no evidence that a procedure works.
- Keep the shared standard independent of the domain, operating system,
  cloud provider and application stack. Label examples as examples.
- Keep customer history, business rules and configuration out of the shared
  instructions. Project settings belong in the project profile.
- Files in `templates/` are examples for adaptation. They do not govern this
  repository.
- Keep skills self-contained. Each copied skill directory must work without
  files outside it. Avoid duplicating the entire standard in each skill.

## Translation

- Develop changes to the standard in the Polish repository. Follow the
  [translation procedure](docs/translation.md) when updating this edition.
  Preserve the meaning of permissions, exceptions and verification criteria.
- Write instructions and descriptions in English. Keep the existing English
  file names and skill identifiers. Keep historical evidence tied to the
  edition and revision that were actually tested.

## Git and publication

- The default branch is `main`. Never delete it locally or remotely.
- Check the branch and file status before editing. Preserve unrelated changes.
- After initialization, work on `codex/<name>` from the latest `origin/main`.
- For each Codex commit, set both author and committer to `Codex <codex@local>`.
  Leave persistent Git identity settings unchanged.
- After proportionate verification, commit, push and open a PR against `main`
  ready for review. Use a draft only when the user requests one.
- Review your own diff against the current PR base. Report results and gaps.
- Merge only with user approval, using a squash merge.
- Merge approval covers deleting only the verified feature branch after
  confirming the merge on GitHub. Preserve unrelated local changes.
- A release, plugin publication, installation, adoption in another project
  or a GitHub settings change must be in scope. Opening a PR grants no
  permission for those actions.

## Quality

- Change only the rules needed. Check for contradictions, redundant approval
  requests and scope expansion, even for instruction-only changes.
- Give each new skill a clear purpose, triggers, inputs, output and limits.
  Prefix both its directory name and frontmatter name with `aew-`.
- Use the frontmatter format supported by the validator. Write `name` as
  a plain identifier and `description` as a single-line JSON string.
- Run `python scripts/validate.py`, `python scripts/validate_evals.py`,
  `python -m unittest discover -s tests -v` and `git diff --check`. After
  committing, run `git diff --check origin/main...HEAD` against the current
  base for the entire PR. Cover validator changes with appropriate tests.
- When a change affects the meaning of a procedure, check the relevant
  scenarios in [the pilot guide](docs/pilot.md). Distinguish static review
  from an actual agent run in the report.
- Never commit secrets, local logs, traces with customer data or settings
  containing credentials.
