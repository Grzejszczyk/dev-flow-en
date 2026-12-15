# Installing the plugin in Codex

For Claude Code, use the [Claude Code guide](claude-code.md).

The `aew` marketplace lists the `dev-flow` plugin. The
[package manifest](../plugin.json) specifies its version. The package
provides [skills](../README.md#skills) without an MCP server, connectors
or hooks.

Use a client with plugin support and Git access to this repository.
Check `codex --version` and `codex plugin add --help` first. The documentation
reviewed for the Polish edition on 2026-10-29 listed the IDE extension as
unsupported for plugins. Verify support in your own client.

The [PowerShell quick start](../README.md#install-and-update-in-powershell)
covers installation and updates from `main` and troubleshooting when the
shell cannot find Codex. The procedure below pins an exact revision.

## Installing from GitHub

Choose a reviewed commit that contains the plugin manifest and the marketplace.
Before merge, you can use the PR head. After merge, choose a commit on `main`.
Replace `FULL_SHA` with the full commit SHA from **this English repository**.
The [Polish source SHA](translation.md) belongs to a separate Git history.

Check `codex plugin marketplace list --json` first. If `aew` already exists,
inspect its origin and follow [the switching procedure](#switching-marketplace-sources)
as appropriate. For a new installation, run the commands below in order.

```text
codex plugin marketplace add Grzejszczyk/dev-flow-en --ref FULL_SHA --json
codex plugin list --marketplace aew --available --json
codex plugin add dev-flow@aew --json
codex plugin list --marketplace aew --json
```

The first command registers the source and fetches the selected marketplace
revision. The second checks package availability. The third installs and
enables it for the user. Verify `installed: true` and `enabled: true` in the
last list. The plugin needs no separate service login. The catalog requires
the `ON_INSTALL` metadata field.

Keep tokens out of URLs and repository configuration files. If Git cannot
fetch the source, check repository access and Git configuration. Private
repository access is required even with a full commit SHA.

## Using and checking the installation

Start a fresh Codex session. Select the plugin in the catalog or look for its
skills in the skill picker. The client may prefix each name with the plugin
name. Try this first task.

> Use $dev-flow:aew-analyze-change to analyze this change.
> For now, only analyze it. Leave all files untouched.

The [first verification report](plugin-verification.md) covers a previous
plugin name and the specific commit listed there. Check this edition
separately at three levels.

1. Check installation in the plugin list.
2. Check discovery in the skill list in a new session.
3. Run [pilot scenarios](pilot.md) to assess agent behavior.

Installation leaves project instructions alone. To set up `AGENTS.md` and
adapt project rules, follow the [adoption guide](adoption.md).

## Local development

From the checkout containing the manifest, you can add a local source.

```text
codex plugin marketplace add . --json
```

Inspect the files before installing. The local directory may include
uncommitted material. Prefer Git with a full SHA for repeatable checks.
A local installation uses a cached copy. Editing the sources gives no
evidence that the installed copy has changed.

## Switching marketplace sources

The English and Polish editions have separate histories. Both use the name
`dev-flow@aew`. This procedure uses a single source named `aew` at a time.
To try the English version while keeping a Polish installation intact,
use a separate configuration.

For an authorized switch, inspect `codex plugin list --marketplace aew --json`
and `codex plugin marketplace list --json`. Record the current source, full SHA
and plugin ID for recovery. Confirm that `aew` provides only this plugin.
Before removing the previous installation, check access to the selected
English commit on GitHub and confirm the presence of `plugin.json` and
`.agents/plugins/marketplace.json`.

For an existing `dev-flow@aew` installation, substitute that verified English
commit for `NEW_FULL_SHA` and run each step in order.

```text
codex plugin remove dev-flow@aew --json
codex plugin marketplace remove aew --json
codex plugin marketplace add Grzejszczyk/dev-flow-en --ref NEW_FULL_SHA --json
codex plugin list --marketplace aew --available --json
codex plugin add dev-flow@aew --json
codex plugin list --marketplace aew --json
```

For an older plugin ID, remove only the confirmed ID. Leave other plugins
and sources untouched. Stop on any error and inspect the state before
continuing. Verify `installed: true`, `enabled: true` and the version from
the manifest. Start a new session and check all
[listed skills](../README.md#skills) under `dev-flow:`. Adapting instructions
in another project requires authorization for that project.

### Recovering an interrupted switch

Inspect both lists again. If `aew` is gone, resume at the step that adds
the verified source. If it already points at the selected English commit,
check package availability and complete any missing installation. If it
still points to the previous source, check the plugin state before completing
removal. To restore the earlier version, use the recorded source and commit
instead. Verify installation and discovery after recovery.

## Updating and removing the plugin

Review changes and select another commit. For a pinned installation, confirm
that `aew` points to the intended repository and contains only this package.
Then follow the [switching procedure](#switching-marketplace-sources) with the
new SHA to reinstall the plugin and its source. Compare the actual ref and
package contents. Leave other sources and the rest of the Codex cache intact.

`codex plugin marketplace upgrade aew --json` refreshes the selected source.
A source pinned by SHA stays on that revision even as `main` advances.
Start a new session after an update. Project instructions stay in place.

To remove only this plugin and its dedicated source, run these two commands.

```text
codex plugin remove dev-flow@aew --json
codex plugin marketplace remove aew --json
```

These commands change user settings. Run them only for a requested
installation, update or removal. Publishing in a public catalog, changing
repository visibility and tagging a release are separate actions.

## References and compatibility

- [Package, marketplace and paths](https://developers.openai.com/plugins/build/plugins)
- [CLI plugin and marketplace commands](https://learn.chatgpt.com/docs/cli/reference)
- [Plugin availability](https://learn.chatgpt.com/docs/plugins)

Documentation and the installed CLI can differ. Check the commands in your
own version and record both the client version and the tested commit SHA.
