---
name: aew-prepare-pr
description: "Prepare a verified change for review. Commit, push, and open a PR as authorized by the project. Use when finalizing implementation for review."
---

# Prepare a pull request

Deliver a change the owner can review.

## Steps

1. Identify the repository, branch, current PR base, requirements, and
   permitted actions. Check for an existing PR to avoid duplicates.
2. Review the final diff and check results. Confirm that the results apply
   to the current revision. Look for unintended files, sensitive data, and
   discrepancies in the documentation. When resuming after a handoff,
   compare recorded SHAs and results with the current state. Honor prior
   approvals within their scope.
3. Run any outstanding checks in proportion to the change. Never report
   skipped or unexecuted tests as passing.
4. Describe the problem, outcome, significant decisions, verification
   evidence, limitations, and deployment or recovery steps where applicable.
   Use the repository's PR template if available.
5. When the task or local rules authorize committing, pushing, and opening
   a PR, proceed without asking again. Set the required Git identity for
   each commit individually. Open a verified PR as ready for review unless
   the user or project requires a draft. Disclose any unmet checks.
6. After opening the PR, retrieve its status and URL. Inspect checks for the
   current revision if available. State when there are no checks.
7. Merging requires the owner's approval for the current change. Before
   merging, check the project configuration for automatic deployment on
   merge. If enabled, use the request or agreed project profile to determine
   whether approval extends to deployment to the target environment.
   If that approval is missing, pause the merge and explain what it would
   trigger. Confirm the outcome after an authorized merge. A separate
   production release also requires approval.

## Output

Provide the PR URL and status, or the prepared description and the specific
permission still needed. Report check results and any decision needed from
the owner. Explicit user instructions take precedence over this skill's
guidance within the rules of the environment.
