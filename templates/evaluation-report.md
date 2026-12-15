# Evaluation — [case and variant]

- **Type** — static review / agent run / skill selection check
- Case ID and catalog SHA
- Skill sources — full SHA or base SHA, diff, and checksums for changed files
- Model, reasoning effort, host and version, operating system, tools, and restrictions
- Variant and run number where applicable
- How the skill was loaded — explicit request / selection from the available catalog
- Fixture base SHA, setup, and initial status and diff
- Exact prompt and source of authorization
- Execution trace and final status and diff

| Expectation or prohibited effect | Result | Evidence | Limitation |
| --- | --- | --- | --- |
| [from case] | passed / failed / not run | [observation and trace] | [gap] |

- Overall outcome and unresolved violations
- Before-and-after comparison and differences in conditions

For model comparisons, include these details as well.

- Independent outcome verification, regressions, and code quality
- User interventions and any work outside scope
- Additional trials beyond the initial criteria
- Elapsed time, measurement boundaries, input tokens (including cached tokens),
  and output tokens. Indicate where measurements are unavailable.

Identify the evaluator and their independence. List checks that did not run,
including skill selection where applicable.
