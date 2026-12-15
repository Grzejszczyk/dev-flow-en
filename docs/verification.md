# Verification and evidence

Choose checks based on risk and acceptance criteria. The
[verification report](../templates/verification-report.md) can be part
of a PR. Use a separate file when it has lasting value.

## Types of evidence

| Check | What it establishes | What it cannot establish on its own |
| --- | --- | --- |
| Diff review | Scope, contracts, and problems observed in the code. | Execution of the code. |
| Build, lint, or type check | Results of specific static checks and compilation. | Correctness of business rules and UI. |
| Automated tests | Behavior observed in scenarios that ran. | Outcomes for scenarios skipped or never run. |
| Database and migration checks | Schema application, constraints, and persistence in the tested environment. | Production behavior when tested on a disposable database. |
| UI acceptance | Scenarios observed on the specified version, device, and data. | Behavior at every resolution or persistence without checking it. |
| CI | Workflow result for a specific commit. | A successful deployment or the impact of skipped tests. |
| Post-release checks | The active revision and scenarios run in a given environment. | The absence of all regressions. |

For each significant check, give the code revision, environment, command or
scenario, result, and limitations. Distinguish “passed,” “failed,” “skipped,”
“not run,” and “not applicable,” with reasons.

## In practice

- A behavior change requires a relevant regression scenario. For a
  reproducible defect, confirm failure on the affected version and success
  after the fix. An environment failure cannot establish reproduction.
  Report any scenario you could not run.
- When multiple paths share a rule, check it through the relevant entry
  points, including what happens after data is rejected. Make sure test
  doubles match the real contract.
- For a refactor, compare results, errors, and side effects for the same
  cases before and after the change. Add missing tests before editing code.
- Never weaken checks just to get a passing result. Removing an assertion,
  skipping a test, disabling a rule, or lowering a threshold requires a
  rationale grounded in the contract and assessment during review. Evaluate
  each change on its merits.
- Prefer tests that verify outcomes, contracts, or side effects. Avoid
  tests that merely mirror the implementation's structure.
- For a data change or migration, test constraints using isolated synthetic
  data. Compare the state before and after, including records and fields
  that should remain unchanged. When the representation of a value changes,
  use a check that detects precision loss. For example, reading both
  versions with the same rounding may hide a difference. Account for the
  state after failure and the conditions for a safe retry.
- When a change affects writes, test persistence and a relevant failure
  scenario if those are among the risks. A success message alone cannot
  establish that data was saved.
- Stabilize tests by waiting for a condition. Avoid hiding race conditions
  with fixed delays.
- After corrections, rerun checks affected by the change. Repeat the full
  suite if the change, failure, or uncertainty justifies the cost.
- Never use production as a test environment without appropriate approval.

## First run and user interface

For a new application, follow the project's startup instructions. Check
that the listed tools, configuration, and files suffice. Run the main
scenario through a real entry point, such as a command, API request, or
screen.

Verify the running application version for every UI acceptance check.
Inspect the result after a significant visual change. Select checks that
fit the changes and supported devices.

- Compare the screen with the project design and adjacent views. Check
  narrow and wide layouts, supported themes, long text, and larger lists.
- Complete the main action with the keyboard. Check focus order and
  visibility, labels, messages, and whether users can correct data after
  an error.
- Where relevant, check empty states, loading, service errors, validation,
  and the result after refresh. Test repeated submissions in isolation
  with synthetic data. Establish the effects of the previous attempt
  before retrying.

Report the scenarios, screen sizes, and observations. If the UI is
inaccessible, mark UI acceptance as “not run.” Report code review and
tests separately.

## Deployment and recovery

Before release, identify the revision, environment, migrations, and required
approvals. Define how to verify the result and respond to failures. After a
data migration, rolling back the application alone may be insufficient.
Recovery may require a forward fix, data restoration, or resuming an
interrupted step.

Before retrying a partially successful operation, establish what actually
ran. A later failure may leave earlier successful steps intact. Check
the current state and project rules before retrying a migration or release.

## Checks for this repository

`python scripts/validate.py` checks text files, a restricted skill
frontmatter format, UI metadata, and local Markdown file links. Local
references inside a skill must stay within its folder. The validator also
checks supporting resources and symbolic links. Link and path checks alone
cannot establish that arbitrary prose instructions are self-contained.
The validator skips external URLs, anchors, full YAML or Codex schema
validation, and links in code block examples. Skill frontmatter names and
descriptions intentionally use the restricted format described in AGENTS.md.

`python -m unittest discover -s tests -v` checks whether the validator
detects real defects and rejects paths that escape the repository.
The validator also checks the manifest and local marketplace catalog for
consistent names, version, required metadata, a safe package path, and the
exclusion of MCP and hooks. This verifies the repository's own contracts.
Full plugin schema validation is outside its scope. Tests also cover
malformed JSON, incorrect package references, and paths that escape the
directory.

`python scripts/validate_evals.py` checks the
[evaluation catalog](../evals/README.md) contract, IDs, case files for
each skill, and data paths. It neither runs an agent nor judges outcomes.

The [README](../README.md#repository-checks) lists local commands and the
diff range for a review-ready PR.

Structural checks and static scenario reviews cannot replace an agent
pilot. The [pilot guide](pilot.md) explains how to assess behavior.
