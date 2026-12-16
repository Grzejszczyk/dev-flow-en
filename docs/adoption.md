# Adopt the standard in a project

The standard is a versioned set of source materials. Repository access alone
does not make an agent load them automatically.

## Adapt an existing project

1. Read the local instructions and check the repository state.
2. Select a full commit SHA from this English repository. Avoid calling it
   a stable release before a release tag exists. For a private repository,
   you need read access.
3. Fill out the [project profile](../templates/project-profile.md) using
   verified project configuration. Mark unknown values as open questions.
4. Adapt the [AGENTS.md excerpt](../templates/project-agents.md) while
   preserving local decisions. Keep the existing file and integrate the
   changes into it.
5. Identify which templates you need and how to make the skills available.
6. Submit changes through a PR. Check branch protection and CI configuration
   separately.
7. Run a pilot and record the actual results.

You can analyze adoption without editing files. The task must cover any
writes and configuration changes. Setup requires an explicit request to
install tools globally or change GitHub settings.

## Use skill sources

Cloning alone does not enable automatic discovery of the folders in `skills/`.
The current version supports the following approaches.

- Give the agent the full path to a chosen `SKILL.md` and ask it to use it.
- When adoption has been requested, copy selected folders into
  `.agents/skills/` in the target repository. Record the source SHA in the
  project profile.
- Maintain a local installation following the documentation for your tool.

Each skill contains the instructions for its task. Once you copy its folder,
it works independently of its siblings and this repository. Templates are
optional. Avoid installing duplicate skills from the repository and the plugin.

For example, after making the skill available, try this request.

> Use $aew-analyze-change to analyze the change described in this issue.
> Give me acceptance criteria and the data impact. Analysis only for now.

## Plugin distribution

For Claude Code, see [installation and project rule import](claude-code.md).
Both clients read the same `skills/aew-*/SKILL.md` files.

For Codex, the repository provides a [manifest](../plugin.json) and the
[aew marketplace](../.agents/plugins/marketplace.json). The plugin reads
`skills/` directly so there is only one copy of each procedure.
The [installation guide](plugin-installation.md) explains how to install
and update from a pinned commit.

The package works without MCP or hooks. Installation makes the skills
available to a supported client. Local instructions and the project profile
still determine the project's rules. JSON validity, installation, skill
discovery, and a behavioral pilot each require their own evidence.

## Updates

Record the source repository, full commit SHA, adopted materials, and local
deviations in the project. A moving `main` branch alone cannot make a process
repeatable.

To update, review changes to the standard, reconcile local differences,
run the relevant checks, and open a PR in the project. Never automatically
overwrite local instructions. Read the package version from `plugin.json`
and identify the exact source by the marketplace's pinned SHA.

## New projects

Use [aew-create-application](../skills/aew-create-application/SKILL.md) to
build an application from scratch. Adopting dev-flow in the project is a
separate task. If requested, use the profile and templates, selecting only
the materials you need. Do not copy the example project's stack, data, or
resources. This repository has yet to be configured as a GitHub template
repository.
