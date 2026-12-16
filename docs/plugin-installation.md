# Installing dev-flow in Codex

If you use `dev-flow@aew`, follow the [0.6.0 migration](migration-0.6.0.md) first. The commands below target `df`.

See the [quick start](../README.md#quick-start) or [Claude Code guide](claude-code.md). Check `codex --version` and `codex plugin add --help`. Use a client with plugin support and read access to the repository. For a private source, use existing Git authentication.

The `dev-flow@df` plugin includes only [skills](../README.md#skills). It has no MCP server, connectors or hooks. The `ON_INSTALL` field is catalog metadata. There is no separate service account to set up.

## Installing from GitHub

Check `codex plugin marketplace list --json` first. If `df` already exists, see [switching sources](#switching-sources). In a fresh profile replace `FULL_SHA` with the full SHA of a reviewed commit from **this** repository. Each language edition has its own Git history.

```sh
codex plugin marketplace add Grzejszczyk/dev-flow-en --ref FULL_SHA --json
codex plugin list --marketplace df --available --json
codex plugin add dev-flow@df --json
codex plugin list --marketplace df --json
```

For a pinned revision, check that the package is listed before installing. After installation compare the version with the [manifest](../plugin.json) and verify `installed: true` and `enabled: true`. In a new session check for eight names prefixed with `dev-flow:`. If fetching fails, check Git access. Keep tokens out of URLs and the repository.

## Switching sources

Both languages use the same ID. Use separate profiles for side-by-side testing. For an authorized switch, record the old source, SHA and plugin ID. Confirm that `df` contains only this plugin. For an older installation use only the verified ID. Check access to `plugin.json` and `.agents/plugins/marketplace.json` at the new commit.

```sh
codex plugin marketplace list --json
codex plugin list --marketplace df --json
```

To remove only this installation and its dedicated source, run the following commands. For a language change or a new pinned SHA, continue with [installation from GitHub](#installing-from-github).

```sh
codex plugin remove dev-flow@df --json
codex plugin marketplace remove df --json
```

Stop on any error and inspect both lists. Add the source if absent. If it points to the right commit, complete only the missing installation. If the previous source remains, check plugin state before any further removal. To roll back, use the saved URL and SHA. Preserve other plugins, sources and cache entries.

The command `codex plugin marketplace upgrade df --json` refreshes the catalog. A pinned SHA still selects that commit. Check the installed plugin version separately.

## Updating in PowerShell

The following procedure reinstalls the plugin and can move a pinned
installation to `main`. Check the installed plugin and source first.

```powershell
codex plugin marketplace list --json
codex plugin list --marketplace df --json
```

Confirm that `df` points to this English repository and contains only this
plugin. Record the previous URL and full SHA for recovery. Check access to
the new revision and both manifests before removing the old source.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    function Invoke-CodexStep {
        codex @args
        if ($LASTEXITCODE -ne 0) {
            throw "Command 'codex $args' returned exit code $LASTEXITCODE."
        }
    }

    Invoke-CodexStep plugin remove dev-flow@df
    Invoke-CodexStep plugin marketplace remove df
    Invoke-CodexStep plugin marketplace add Grzejszczyk/dev-flow-en --ref main
    Invoke-CodexStep plugin add dev-flow@df
    Invoke-CodexStep plugin list --marketplace df --json
}
```

The block stops on error. Inspect both lists again before resuming.
Verify the version against the [manifest](../plugin.json), along with
`installed: true` and `enabled: true`. Start a new chat. If you still
see outdated skills, restart the app. For pinned updates and recovery,
see the [source switch procedure](#switching-sources).

## PowerShell cannot find Codex

The app may have access to the CLI even when your terminal cannot find it
on `PATH`. This example looks in common installation directories, picks the
most recently modified copy and sets an alias for the current session.

```powershell
$codexPaths = @(
    "$env:LOCALAPPDATA\Programs\OpenAI\Codex\bin\codex.exe"
    "$env:LOCALAPPDATA\OpenAI\Codex\bin\*\codex.exe"
)

$codexExe = Get-ChildItem -Path $codexPaths -File -ErrorAction SilentlyContinue |
    Sort-Object LastWriteTime -Descending |
    Select-Object -First 1

if ($null -eq $codexExe) {
    throw 'Cannot find codex.exe. Install the CLI or specify its full path.'
}

Set-Alias -Name codex -Value $codexExe.FullName
codex --version
```

If your copy lives elsewhere, substitute its actual path in this example.

```powershell
Set-Alias -Name codex -Value 'C:\path\to\codex.exe'
```

The alias expires when you close the terminal and leaves `PATH` unchanged.
If you need to install the CLI, follow the
[official CLI instructions](https://learn.chatgpt.com/docs/cli)
and open a new PowerShell window.

## Local testing and scope

In a separate profile, inspect the files and add a local directory with `codex plugin marketplace add . --json`. Installation uses a cached copy. Editing a source file does not establish that the client copy changed. Use a full SHA for a repeatable trial.

Installation and updates change client configuration. Perform them only within the requested scope. Project rules stay local. [Adoption](adoption.md), publication, tagging and visibility changes each require authorization. See the [installation results](installation-checks.md) and [historical 0.1.0 trial](plugin-verification.md).

[Codex CLI](https://learn.chatgpt.com/docs/developer-commands?surface=cli) · [Packages](https://developers.openai.com/plugins/build/plugins) · [Supported clients](https://learn.chatgpt.com/docs/plugins)
