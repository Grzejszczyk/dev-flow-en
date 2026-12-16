# Installing dev-flow in Claude Code

If you use `dev-flow@aew`, follow the [0.6.0 migration](migration-0.6.0.md) first. The commands below target `df`.

Check `claude --version` and `claude plugin --help` in your terminal. You need plugin support, Git and read access to the repository. For a private source, confirm Git can fetch the files with your existing credentials.

## Installing from GitHub

Both editions use `dev-flow@df`. Check the origin of any existing source with `claude plugin marketplace list`. Use separate profiles for side-by-side testing. The [quick start](../README.md#quick-start) covers shell installation. By default the plugin is available across projects for that user.

In a Claude Code session, version 2.1.275 or later, you can also install with one command.

```text
/plugin install dev-flow --marketplace Grzejszczyk/dev-flow-en
```

To pin a revision on a client that supports full SHAs, run `claude plugin marketplace add Grzejszczyk/dev-flow-en#FULL_SHA` in your shell with the full SHA from this repository. Then run `claude plugin install dev-flow@df`.

## Verification and updates

```sh
claude plugin list
claude plugin details dev-flow
```

Check the version and eight [skills](../README.md#skills). Start a new session or run `/reload-plugins`. Type `/dev-flow:` and check the suggestions. Try this command in the sample registry.

```text
/dev-flow:df-analyze-change Analyze CSV export without editing files.
```

To fetch changes from a tracked branch, run the commands below. Start a new session afterward and repeat the check.

```sh
claude plugin marketplace update df
claude plugin update dev-flow@df
```

## Project instructions

The [Claude marketplace](../.claude-plugin/marketplace.json) points at the package root. Both clients read the same `skills/` files. Keep project rules in the project’s `AGENTS.md`. Append this import to the adjacent `CLAUDE.md` and preserve existing instructions.

```text
@AGENTS.md
```

See [the import in this repository](../CLAUDE.md). Check the loaded files with `/memory` in a new session. See [adoption](adoption.md) for template selection and project setup.

## Local testing

Run `claude plugin validate .` at the repository root. In an isolated profile you can add the directory with `claude plugin marketplace add ./` and install the plugin. The [installation results](installation-checks.md) and [skill selection cases](../evals/README.md) address different questions.

[Managing plugins](https://code.claude.com/docs/en/plugins/install) · [Project instructions](https://code.claude.com/docs/en/memory) · [Marketplace](https://code.claude.com/docs/en/plugins/create-marketplace)
