---
name: aew-implement-change
description: "Implement a feature, fix a bug, refactor code, or edit documentation within the agreed scope. Select appropriate tests and review your own changes."
---

# Implement an agreed change

Complete the authorized work and produce a verifiable result.

## Before editing

1. Read the local instructions, acceptance criteria, and scope of approval.
   Check the branch and file status. Preserve unrelated changes.
2. Prepare a branch according to project rules. For new work, start from an
   up-to-date base. When continuing an existing PR, check its branch and
   use it for the work.
3. For code changes, find a similar feature and its tests if available.
   Trace relevant calls from the entry point to the result or stored data.
   Find where the project defines the rule, who uses it, and what must
   stay the same. Consult the project profile if it describes module
   boundaries or patterns. For a larger change, test a risky assumption
   early. If API usage is uncertain, identify the dependency version in
   the project and check the corresponding official documentation. Flag
   anything you cannot confirm. Simple, version-independent operations
   require no lookup.
4. Match your preparation to the impact. For a small edit with no effect on
   behavior, identifying the expected outcome and a suitable check suffices.
   Before editing C#, read the [formatting rules](references/csharp-formatting.md).
   Apply them where the project has no rule of its own.
   - **Feature.** Determine how users will recognize success and what should
     happen in a meaningful failure case. Account for the state of the data
     after both operations.
   - **Bug fix.** If a test could repeat a write, first check the effects of
     the previous operation. Use isolation when needed and preserve others'
     changes. Before editing product code, confirm that the regression
     scenario fails on the affected version. Distinguish product defects
     from tool or service failures. If you cannot reproduce the problem,
     describe the evidence, hypothesis, and limitation.
   - **Refactor.** Before editing, check the results, errors, and side effects
     that matter to callers. Add tests where coverage is missing. Keep
     requested behavior changes separate from code cleanup. Report any
     incidental defect outside scope without fixing it.

## Implementation

5. Make the smallest coherent change to code, tests, and documentation.
   Break larger tasks into working increments and verify them in turn.
   Do not impose a line limit or require a commit after each step.
   - Choose a simple solution that respects module boundaries. Reuse
     suitable project code. Avoid duplicating rules or creating parallel
     mechanisms. Add a layer or abstraction only for a concrete need.
   - Before adding a library, check whether existing tools or the standard
     library suffice. Assess version compatibility, maintenance, and
     configuration. Use project tools and inspect dependency and lockfile
     changes. Get agreement on significant costs and commitments beyond
     the existing agreement.
   - Use clear names and readable code that follows project conventions.
   - Keep one source for each decision. Add an architecture decision record
     (ADR) for a significant, lasting choice. Refer significant new
     requirement conflicts or scope increases to the owner. Continue
     independent work without asking for prior approvals again.

## Verification and completion

6. Run the relevant project checks. After a fix, confirm the same regression
   scenario now passes if you can run it. After a refactor, compare the same
   cases with the baseline. For a feature, verify the expected result and
   error handling. Where tests miss part of the path, check behavior through
   the affected entry points. For example, when a form and an import share
   a rule, check both write paths and what happens when data is rejected.
   Distinguish build, test, database and migration results, and UI acceptance
   checks. Verify that the running version is current and that writes persist
   when relevant to the acceptance criteria.

   For a migration, use an isolated copy to verify that only the intended
   data changed. Compare out-of-scope fields and records too, including values
   sensitive to conversion, such as high-precision numbers. Check the state
   after a failure and the effects of a retry when relevant.

   For UI acceptance, confirm the version is current. After a significant
   change, inspect the running screen and compare it with project patterns.
   Choose screen sizes, themes, keyboard checks, long content, empty states,
   loading states, and errors according to risk. For saves, check validation
   and the result after refresh. Test resubmission only in isolation with
   synthetic data after establishing the effects of the previous attempt.
   Report any inability to perform UI acceptance checks.
7. Review your diff against the base. Check completeness, regressions,
   readability, formatting, documentation, unintended files, and secrets.
   For a refactor, assess what improves maintainability. Remove your own
   unnecessary changes and test artifacts. Assess removed assertions,
   skipped tests, disabled rules, and lowered thresholds. Never weaken a
   check just to make it pass. Explain justified changes to checks and
   show evidence that the required contract still holds. Recheck affected
   areas after corrections.
8. When pausing or handing off real work, record the scope, sources of
   decisions and approvals, branch or PR, state of changes, verification
   evidence with revision, next step, and open issues in the existing task
   or a short note. Check these details when resuming. Preserve prior
   approvals and avoid using old results as evidence for new code.
9. Commit, push, and open a PR if the request or a standing project rule
   authorizes these actions. Merging and releasing each require their own
   scope of approval.

## Output

Deliver a working change or explain the precise gap. Include verification
evidence, self-review findings, and limitations. Identify skipped tests and the
effect of skipping them. A PR or passing CI alone cannot establish deployment.
Explicit user instructions take precedence over this skill's guidance within
the rules of the environment.
