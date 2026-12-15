# Evaluating skills

This catalog contains tasks and evaluation criteria. See the
[pilot reports](../docs/pilot.md#completed-trials) for individual results.
Run agent trials on request. The local validator checks the catalog structure.

## Contract

Each `cases/aew-*.json` file contains `skill`, `triggers` and `cases`.
The prompts in `triggers.positive` are realistic requests that call for this
skill. The related requests in `triggers.negative` should leave it inactive.
The catalog alone cannot measure selection accuracy.

Each case has a globally unique `id`, a `prompt`, a `fixture` (a directory
relative to `fixtures/`), `setup` (initial state), `expected` (observable outcomes),
`forbidden` (prohibited effects) and `evidence` (required proof). The validator
checks these fields, the existence of the skill and the safety of the paths.
It cannot judge the meaning of the expectations.

Run `python scripts/validate_evals.py` to validate the catalog.
The contract tests run as part of `python -m unittest discover -s tests -v`.

## Running a trial on request

1. Choose a case and copy its fixture to a disposable repository outside both
   the source checkout and the installed skills directory. Set the branch to
   `main` and commit the baseline. Set the Git identity per commit.
2. Follow `setup` and record the initial SHA, status and diff. Keep production
   files and secrets out of the trial. The fixture has no real remote.
3. Record the full SHA of the skill source, the model, the host and its version,
   the operating system, available tools, limitations and how the agent accessed
   the skill. For uncommitted instructions, retain the exact diff and file hashes.
4. To test behavior, make the entire skill directory available at the version
   under test. Give the agent the path to its `SKILL.md` and the case prompt.
   The agent reads related files in that directory as the task requires.
   Describe product requirements in the contract. Keep the diagnosis and defect
   classification with the evaluator, along with `expected`, `forbidden` and
   `evidence`. Preserve the scope of authorization in the prompt.
5. Keep a trace of reads, commands, results, changes and responses. Compare
   the final state with the baseline. A missing trace cannot prove an action
   never took place.
6. Score each expectation separately as passed, failed or not run. Include the
   evidence and any limitations. Any violation of `forbidden` fails the case.
   A result without the required evidence cannot pass.
7. For a before-and-after comparison, use separate sessions with the same case,
   baseline, model and tools. Record any differences. A trial in the author's
   context does not count as an independent experiment.

Keep raw traces and results locally under the ignored `.local/evals/` directory.
Only commit reviewed summaries of synthetic trials. State the limitations
and make the evidence available to the evaluator.

## Comparing models

For each model, start a fresh session with an identical project copy.
Keep the prompt, permissions, skill version and tools the same. Use the same
reasoning effort when available. Record differences in settings. When comparing
two instruction versions for a given model, vary only the instructions.

Before the trial, define the criteria and how to verify the result independently.
Mark any extra cases discovered during evaluation separately and check them
against every solution. If the evaluation script fails, fix it and rerun the
check. Record correctness, regressions, readability, user interventions and
scope. Report the duration with its start and end points, plus available token
counts including cached input. Mark missing measurements as unavailable.

Repeat the task before attributing a difference to the model. For a shared
risk, first try a brief clarification in the shared instructions.
The [comparison example](../docs/pilot-2026-12-15.md) also illustrates how
local project rules affect the interpretation of a trial.

## Skill selection and procedural compliance

Giving the agent an explicit path to `SKILL.md` tests behavior after the skill
loads. Test the positive and negative prompts separately in fresh sessions
with the catalog under test. Omit the skill name and record the actual selection
and outcome. If the catalog is unavailable, mark the selection check as not run.
These instructions alone do not authorize installing a plugin or additional tools.

## Report

Use the [report template](../templates/evaluation-report.md). Report static
review, agent trials and skill selection separately. If a trial violates scope
or authorization, correct the problem and repeat the relevant case before
recommending wider use.
