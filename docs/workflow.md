# Workflow

The proposed standard (v0.2) is in pilot testing. See the
[authorization rules](authorization.md) and
[verification requirements](verification.md).

## Scope

- **Small change.** Briefly describe the expected behavior, run an
  appropriate check, and prepare a PR.
- **Feature.** Define acceptance criteria, analyze the impact, implement,
  test, and review.
- **Refactor.** Establish and compare behavior before and after the change.
  Separate functional changes according to the agreed scope.
- **Higher-risk change.** Also cover contracts, data and migrations,
  permissions, failures, and recovery.

Assess risk by impact. Even a one-line change can affect payments,
authorization, or data. Avoid requiring a separate document for every
stage. Break larger changes into working, testable increments and test a
risky assumption early. Do not impose a universal line limit or require a
commit after every step. For significant, uncertain API usage, identify
the dependency version in the project and check the corresponding official
source. Report missing confirmation as a limitation.

## Stages and conditions for moving forward

| Stage | What you need to proceed |
| --- | --- |
| Goal and scope | The problem, expected result, boundaries, and observable acceptance criteria. |
| Analysis and agreement | Key decisions settled. Dependencies and impact on data and migrations understood. |
| Implementation plan (optional) | Steps, dependencies, and checks based on agreements. Use a Markdown file in the repository by default or keep it in chat only on request. |
| Record decisions | Agreements documented in the right place. Reserve architecture decision records (ADRs) for lasting decisions. |
| Implementation | Authorization to implement. A coherent set of changes to code, tests, and current documentation, free of unintended edits. |
| Verification and self-review | Checks proportionate to the change, with results and gaps mapped to acceptance criteria. |
| PR and review | A specific revision reviewed, with feedback addressed or explicitly resolved. |
| Merge | Owner approval for the current change, required checks, and a squash merge according to the profile. |
| Release | Separate authorization covering the revision, environment, migrations, and recovery procedure. |
| Operational checks | Confirmation of the active revision and scenarios required for this deployment. |

The process is iterative. Review can lead back to implementation, and a
problem with the requirements can lead back to analysis. Documentation
should reflect the final decision and behavior. Revisit settled decisions
only when significant new information warrants it.

## Understanding the change before implementation

For a significant change, give a before-and-after example, acceptance
criteria, data impact, and unknowns blocking the work. Use an existing
issue, the conversation, or the [analysis template](../templates/change-analysis.md)
as appropriate.

When the request and previous agreements already establish the outcome
and permission to proceed, skip any separate request for confirmation
of understanding. Take new scope, conflicting requirements, or a significant
product decision back to the owner.

## New applications

Identify the audience, first useful action, data requirements, and limits
of the request. Choose technologies and structure to suit the user's needs.
Run one complete feature early, then implement the rest of the agreed scope.
Check the local startup instructions and the user-visible result. For a
prototype-only request, describe the prototype's limitations.

## Selecting dependencies

Before adding a package, check what the project and standard library already
provide. Consider compatibility with the versions in use, configuration,
and maintenance cost. Follow dependency management conventions. Ask the
owner to decide on a significant new expense or lasting commitment beyond
the existing agreement. Complete authorized routine steps independently.

## Working with existing code

Find how the project implements a similar feature and where it defines
its rules. When changing shared code, trace its relevant uses. Preserve
contracts outside the agreed change. Reuse suitable project mechanisms
and choose the simplest readable solution that respects module boundaries.
You can reference examples from code and tests in the
[project profile](../templates/project-profile.md).

## Documentation

- **Accepted decision.** Record the source, status, and consequences,
  for example in an [ADR](../templates/adr.md).
- **Proposal.** Label it as a proposal and identify the question to resolve.
- **Finding.** Record the observation, evidence, and date when relevant.
- **Operational instructions.** Explain how to perform and verify a specific
  action.

Avoid documenting every consideration in ADRs. Assign each piece of
information a single authoritative home. Avoid maintaining the same business
rules in a README, a skill, and multiple plans.

## Resuming work and handing it off

When pausing or handing off work, keep only the state needed to continue.
Record the scope and sources of decisions and approvals, branch or PR, SHA,
uncommitted changes, check results with revision, open issues, and next step.
Use the existing task or a [short note](../templates/handoff.md). A note
after every action is unnecessary. When resuming, verify the actual state
and whether the evidence is current. Earlier approvals remain valid within
their scope. Clarify material uncertainty before taking the dependent action.

## Review and fixes

Authors must review their own changes as part of preparing them. Add an AI
review when the profile requires one or the risk warrants it. When possible,
provide the requirements and diff in a separate context without suggesting
a verdict. The environment must permit delegation.

Report the base and head SHAs, scope, and limitations in the review. For a
new commit that changes behavior, review the affected part and run the
appropriate checks. Evaluate feedback against the evidence. Do not apply
all AI suggestions automatically. Conduct a separate security review when
the scope calls for it.

## CI and completion

By default, new projects run automated checks on PRs before merging.
The project profile can describe an agreed alternative and its consequences.
A passing check on an earlier revision cannot verify a new change.

Writing “require CI” leaves branch protection unchanged. Check separately
whether the repository settings enforce the requirements.

Distinguish completed implementation, PR readiness, merge, and a verified
deployment. An implementation task may end with a review-ready PR and
no release. Finish by reporting the result, checks performed, limitations,
and any decision needed from the owner.
