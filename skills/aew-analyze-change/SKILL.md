---
name: aew-analyze-change
description: "Analyze a proposed software change before implementation. Cover scope, behavior examples, acceptance criteria, data impact, and key decisions."
---

# Analyze a change

Give the owner enough information to decide whether to proceed.
This skill alone grants no permission to edit files.

## Steps

1. Identify the problem, target repository, local instructions, and current
   state. Read the sources of requirements and relevant code. If a shared
   rule will change, locate it in the project and identify the affected
   entry points.
2. Describe the goal and boundaries. Give an example of current and expected
   behavior. Do not add requirements the task does not support.
3. Define observable acceptance criteria and a meaningful failure scenario.
4. Assess contracts, compatibility, data, migrations, permissions, and
   deployment in proportion to the actual impact. If you say no migration
   is needed, cite evidence. Otherwise, flag the uncertainty.
5. Distinguish accepted decisions, proposals, assumptions, and blocking
   questions. Revisit settled decisions only when new information warrants it.
6. Recommend an appropriate scope for implementation, documentation, and
   checks. Break larger changes into working, testable increments and
   identify a risky assumption to test early. Do not impose a line limit
   or require a commit after each step. A small fix can proceed without
   a separate plan or architecture decision record (ADR).
7. When a significant choice depends on a library or service version,
   identify it in configuration, the lockfile, or CI. Check uncertain API
   usage against an official source for that version. Record the source
   and what it confirms. If unavailable, report the limitation and leave
   the claim unverified.
8. For an analysis-only request, do not edit files or create branches,
   commits, or pull requests (PRs). When the user has already clearly
   requested implementation, completing an analysis is no reason to ask
   for approval again.
9. If the user already requested a plan, say where it will go and proceed
   without asking again. Honor a preference for chat. A separate plan
   remains optional when the user has requested implementation.
   For an analysis-only task, once you have addressed the key questions,
   offer a plan if it will help sequence the work, clarify dependencies,
   or manage risk. Skip this offer for a simple fix. When offering a plan,
   suggest a specific Markdown file path that suits the topic and the
   repository's conventions. For example, “Would you like an implementation
   plan? If so, I'll save it in `docs/plans/import-validation.md`. I can
   also keep it in chat only.” A “yes” includes permission to write the
   file at the proposed path.

## Output

Provide a short analysis with acceptance criteria, data impact, a recommended
approach and its rationale, and questions for the owner. Identify your sources
and the limits of your investigation. Explicit user instructions take precedence
over this skill's guidance within the rules of the environment.
