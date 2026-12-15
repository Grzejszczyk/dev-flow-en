---
name: aew-setup-project
description: "Prepare to adapt the dev-flow standard to a new or existing project. Use when adopting the standard or reviewing its local configuration."
---

# Adapt the standard to a project

Prepare a consistent way to apply the standard in the target repository.
For an analysis-only request, work without editing files.

## Steps

1. Identify the target repository, applicable instructions, branch, and
   user changes. Avoid editing the source repository by mistake.
2. Identify existing rules, sources of requirements, verification commands,
   required services, and how changes are delivered. Read only the
   materials you need.
3. Identify the source revision of the standard by full SHA, list available
   skills, and note local deviations. Reading files alone cannot establish
   that the plugin is installed.
4. Propose a profile covering the goal, sources of decisions, environment,
   build, tests, UI, data and migrations, Git, PRs, review, merge, release,
   and who can approve each action. If helpful, identify module boundaries,
   where rules belong, and an existing feature with its tests. Cite sources
   and distinguish existing practices from recommended patterns. Include
   dependency selection, the first scenario after startup, and UI acceptance
   requirements where relevant. Identify existing quality thresholds and
   the rationale for exceptions. Avoid imposing universal coverage or
   performance thresholds. Mark gaps as open questions without inventing
   commands or permissions.
5. If asked to adapt the project, make the smallest change that preserves
   existing instructions and the user's work. Do not replace the entire
   AGENTS.md. Install tools globally, change GitHub settings, or modify
   other projects only if the request includes those actions.
6. Check the instructions for consistency and confirm that referenced files
   are available. Distinguish writing a procedure, the host discovering it,
   and running a pilot.

## Output

Deliver a profile or adoption proposal, selected materials, source SHA,
deviations, check results, and remaining decisions. Explicit user instructions
take precedence over this skill's guidance within the rules of the environment.
Honor prior approvals.
