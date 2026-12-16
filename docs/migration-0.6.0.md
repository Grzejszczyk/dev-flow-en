# Migrating from dev-flow 0.5.1 to 0.6.0

The marketplace changes from `aew` to `df`. The new ID is `dev-flow@df`. All eight skills now use `df-`. Refreshing the old source alone will not migrate the ID. For a first installation, follow the [quick start](../README.md#quick-start).

## Before switching

1. Choose your client below. List its marketplaces and plugins. Record the current source, full commit SHA, installation scope and version. The examples cover a user installation with a dedicated `aew` marketplace.
2. Confirm that `aew` belongs to this installation and contains only dev-flow. If you see another scope, other plugins or an existing `df` marketplace, check their origins. Keep shared sources intact. Use a separate profile for an independent trial.
3. Replace `FULL_SHA` with the full SHA of a reviewed 0.6.0 commit from `Grzejszczyk/dev-flow-en`. Before removing the previous installation, check access to the new revision, its `plugin.json` and both marketplace catalogs. Run one command at a time. If a command fails, stop and inspect the lists again.

## Codex

```sh
codex plugin marketplace list --json
codex plugin list --marketplace aew --json
```

After verifying the source and scope, run the migration.

```sh
codex plugin remove dev-flow@aew --json
codex plugin marketplace remove aew --json
codex plugin marketplace add Grzejszczyk/dev-flow-en --ref FULL_SHA --json
codex plugin add dev-flow@df --json
codex plugin list --marketplace df --json
```

Verify version `0.6.0`, `installed: true` and `enabled: true`. The [Codex guide](plugin-installation.md) also covers tracking a branch.

## Claude Code

```sh
claude plugin marketplace list
claude plugin list
```

For a user installation, limit the change to the `user` scope and keep plugin data.

```sh
claude plugin uninstall dev-flow@aew --scope user --keep-data
claude plugin marketplace remove aew --scope user
claude plugin marketplace add Grzejszczyk/dev-flow-en#FULL_SHA
claude plugin install dev-flow@df --scope user
claude plugin list
claude plugin details dev-flow
```

Check that version `0.6.0` is enabled. The [Claude Code guide](claude-code.md) also covers refreshing the plugin.

## Verify the migration

Start a fresh session. Check the [eight names](../README.md#skills) under `dev-flow:df-`. Update saved prompts and project instructions. For instance, replace `$dev-flow:aew-analyze-change` with `$dev-flow:df-analyze-change` in Codex or `/dev-flow:aew-analyze-change` with `/dev-flow:df-analyze-change` in Claude Code. Old names have no aliases. Update standalone skill copies and path references separately. Avoid duplicating skills installed by the plugin.

## Roll back to 0.5.1

Inspect the current state first. If only the original marketplace remains, reinstall the missing `dev-flow@aew` from the correct revision. To reverse a completed migration, remove only `dev-flow@df` and its dedicated `df` marketplace using the removal commands above with the new names. Then add the saved source at the old SHA and install `dev-flow@aew`. The verified EN revision for 0.5.1 is `b8caaf3e6e016e9c917a9b51ddc27fd81ce62ac2`. Restore the old prompts and check for `dev-flow:aew-` in a new session.
