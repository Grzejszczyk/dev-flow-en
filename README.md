# dev-flow-en

A shared workflow for working with AI coding agents, from agreeing on the
goal to checking a change after deployment. The package provides eight
skills for Codex and Claude Code. You can try a single skill before adopting
the workflow in a project.

**Pilot status.** This is the English edition of
[dev-flow-pl](https://github.com/Grzejszczyk/dev-flow-pl).
See the [source revision and translation procedure](docs/translation.md)
and [package version](plugin.json). In a [pilot comparing both editions](docs/pilot-pl-en-0.5.1.md),
agents met the criteria in three paired cases. Choose a reviewed English
commit when installing. Access to the private repository requires Git
authentication.

## Start here

1. Install for [Codex](#install-and-update-in-powershell) or
   [Claude Code](#install-in-claude-code). Both use the same [skills](#skills).
2. Try a task with a clear boundary, such as a request to analyze a change
   without editing files. Use the [pilot scenarios](docs/pilot.md) to compare
   a small fix, a feature with tests and a change involving a migration.
   Judge the results against the [verification guide](docs/verification.md).
3. To [adopt the workflow](docs/adoption.md), record the full English
   commit SHA and your repository rules in a
   [project profile](templates/project-profile.md). Check the
   [workflow](docs/workflow.md) and [permissions](docs/authorization.md).
   Adoption is optional.

Both language editions use `dev-flow@aew` and the `aew-` skill prefix.
If you already use `aew`, check its origin before making changes.
Use [the source switch procedure](docs/plugin-installation.md#switching-marketplace-sources)
for Codex. Use one language per marketplace configuration.

## Skills

| Skill | When to use it |
| --- | --- |
| [aew-create-application](skills/aew-create-application/SKILL.md) | Build and run a new app, including one in an existing repository. |
| [aew-setup-project](skills/aew-setup-project/SKILL.md) | Prepare or carry out an approved adaptation of the workflow. |
| [aew-analyze-change](skills/aew-analyze-change/SKILL.md) | Analyze a proposed change before implementation. |
| [aew-plan-change](skills/aew-plan-change/SKILL.md) | Turn decisions from the conversation into a plan in the repository or in chat. |
| [aew-implement-change](skills/aew-implement-change/SKILL.md) | Implement a feature, fix a bug or refactor with behavior checks. |
| [aew-debug-change](skills/aew-debug-change/SKILL.md) | Diagnose a problem and fix it only if requested. |
| [aew-review-change](skills/aew-review-change/SKILL.md) | Review a specific diff against the requirements. |
| [aew-prepare-pr](skills/aew-prepare-pr/SKILL.md) | Verify a change for review and open a PR within the authorized scope. |

For example, use `aew-create-application` to start a notes app and
`aew-implement-change` to add an export feature to an existing one.
A request for analysis or planning alone gives no permission to build the app.

## Install in Claude Code

In a Claude Code session (2.1.275 or later), enter the following command
once the English package is on `main`.

```text
/plugin install dev-flow --marketplace Grzejszczyk/dev-flow-en
```

The [Claude Code guide](docs/claude-code.md) covers GitHub installation,
pinning a revision, discovering the skills and using project rules from
`AGENTS.md`.

## Install and update in PowerShell

For Codex, you need Git, access to this repository and a Codex CLI with
plugin support. Check the commands in your terminal.

```powershell
codex --version
codex plugin add --help
```

If PowerShell cannot find `codex`, see [troubleshooting](#powershell-cannot-find-codex).

### First installation

Use these commands once `main` contains the plugin. For a PR build or a
repeatable installation, [pin the full English commit SHA](docs/plugin-installation.md#installing-from-github)
instead. The `main` branch changes as PRs merge. A pinned installation
stays on its selected revision.

```powershell
codex plugin marketplace add Grzejszczyk/dev-flow-en --ref main
codex plugin add dev-flow@aew
codex plugin list --marketplace aew --json
```

Start a fresh session and try this prompt in a project you can inspect.

> Use $dev-flow:aew-analyze-change to analyze the proposed change.
> Describe what would change and how to verify it. Leave all files untouched.

### Update an existing English installation

The following procedure reinstalls the plugin and can move a pinned
installation to `main`. Check the installed plugin and source first.

```powershell
codex plugin marketplace list --json
codex plugin list --marketplace aew --json
```

Confirm that `aew` points to this English repository and contains only this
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

    Invoke-CodexStep plugin remove dev-flow@aew
    Invoke-CodexStep plugin marketplace remove aew
    Invoke-CodexStep plugin marketplace add Grzejszczyk/dev-flow-en --ref main
    Invoke-CodexStep plugin add dev-flow@aew
    Invoke-CodexStep plugin list --marketplace aew --json
}
```

The block stops on error. Inspect both lists again before resuming.
Verify the version against the [manifest](plugin.json), along with
`installed: true` and `enabled: true`. Start a new chat. If you still
see outdated skills, restart the app. For pinned updates and recovery,
see the [installation guide](docs/plugin-installation.md).

### PowerShell cannot find Codex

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

## Repository layout

| Path | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Rules for contributing to this repository. |
| [docs/](docs/) | Workflow, authorization, adoption, verification and pilot reports. |
| [templates/](templates/) | Starting points for project and task documents. |
| [skills/](skills/) | Self-contained agent instructions with Codex UI metadata. |
| [plugin.json](plugin.json) | Package identity, version and description. |
| [Codex marketplace](.agents/plugins/marketplace.json) and [Claude marketplace](.claude-plugin/marketplace.json) | Catalogs pointing to this package. |
| [scripts/validate.py](scripts/validate.py) | Local checks for files, skills, package metadata and links. |

Cloning the repository leaves your installed skills unchanged. Both clients
use the procedures in `skills/`. The [historical installation report](docs/plugin-verification.md)
covers an earlier package and repository.

## Design principles

- Define completion through acceptance criteria and verification evidence.
- Match the process to risk. A typo needs neither a full plan nor an ADR.
- Keep decisions, proposals, unknowns and observations distinct.
- Maintain each piece of information in one place and link to it elsewhere.
- Use CI and repository settings to enforce selected technical requirements.
- The workflow grants no access to production or third-party systems.

## Repository checks

Use Python 3.11 or later. The validators and tests use the standard library.

```text
python scripts/validate.py
python scripts/validate_evals.py
python -m unittest discover -s tests -v
git diff --check
```

This repository has no GitHub Actions workflows. Run these checks locally.
After committing, run `git diff --check origin/main...HEAD` against the
current base. Include all results in the PR.

Assess agent behavior separately using the [evaluation guide](evals/README.md).
The [pilot reports](docs/pilot.md#completed-trials) identify what was tested.
The [original pilot](docs/pilot-2026-11-02.md) used disposable repositories.
In [three delegation trials](docs/pilot-2026-11-26.md), a single agent
achieved the same outcomes with fewer tokens. The maintainers chose to
leave the skills unchanged. See also the [model guidance](docs/model-guidance.md)
and [comparison of Astra, Sol and Terra](docs/pilot-2026-12-15.md).

## Technical references

The Polish maintainers checked these references on 2026-10-29. They describe
the Codex mechanisms used to distribute the proposed workflow.

- [AGENTS.md instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Creating and discovering skills](https://learn.chatgpt.com/docs/build-skills)
- [Packaging a plugin](https://developers.openai.com/plugins/build/plugins)

## License

The materials are available under the [MIT license](LICENSE).
