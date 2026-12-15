# Installing dev-flow in Claude Code

You need Git, read access to this repository and a version of Claude Code
with plugin support. Check `claude --version` and `claude plugin --help`
in your terminal. For a private repository, confirm that Git can read it
with your existing credentials.

## Installing from GitHub

If you already have a marketplace named `aew`, check its origin with
`claude plugin marketplace list` before proceeding. The English and Polish
editions use the same marketplace and plugin names. To keep an existing
Polish installation, use a separate test configuration for English.

From your home directory or project directory, run the following commands
once the catalog is on `main`.

```powershell
claude plugin marketplace add Grzejszczyk/dev-flow-en
claude plugin install dev-flow@aew
claude plugin list
claude plugin details dev-flow
```

The default user scope makes the plugin available across projects.
To reproduce an installation at a specific revision with Claude Code
2.1.324 or later, use `Grzejszczyk/dev-flow-en#FULL_SHA` as the source in
the first command. Substitute the full English commit SHA containing
the Claude catalog, including when testing a PR.

Open a new Claude Code session in your project or run `/reload-plugins`
in the current session. Type `/dev-flow:` and check the suggestions against
the [complete skill list](../README.md#skills). Try a prompt such as this one.

```text
/dev-flow:aew-analyze-change Analyze the change described in this issue. Analysis only for now.
```

To pick up changes from a tracked branch, run
`claude plugin marketplace update aew` followed by
`claude plugin update dev-flow@aew`. Then start a new session.
See [managing plugins](https://code.claude.com/docs/en/plugins/install).

## Shared project instructions

The [Claude marketplace](../.claude-plugin/marketplace.json) points to the
package root. Claude discovers the same `skills/` directory as Codex.
Update each procedure once in its own `SKILL.md`.

Keep project rules in the project's own `AGENTS.md`. To load them in
Claude Code, put this import in the adjacent `CLAUDE.md`. If the file
already exists, append the import and preserve the other instructions.

```text
@AGENTS.md
```

See [this repository's import](../CLAUDE.md). Under the default configuration
described in the source edition, Claude Code 2.1.277 and later can also read
`AGENTS.md` directly when the working directory and its parents contain
no Claude project instruction files. Check the loaded files with `/memory`
in a new session. See [loading project instructions](https://code.claude.com/docs/en/memory).

Installing the skills makes the procedures available. Select the workflow
documents, templates and project profile separately using the
[adoption guide](adoption.md).

## Checking the package before a GitHub installation

Run `claude plugin validate .` from the cloned repository. To test distribution
as well, add the local directory using `claude plugin marketplace add ./` in
an isolated test configuration, install `dev-flow@aew` and check the full
skill list in a fresh session.

Evaluate skill selection and execution separately using the
[evaluation cases](../evals/README.md). For example, compare an explicit
request for the analysis skill with an analysis prompt that omits its name.
Record the chosen skill, the outcome and any file changes.
See [creating and testing a marketplace](https://code.claude.com/docs/en/plugins/create-marketplace).
