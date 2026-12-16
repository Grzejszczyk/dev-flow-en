# Installation and skill discovery in dev-flow 0.5.1

On December 16, 2026, we fetched both editions from GitHub in four isolated profiles on Windows. Each client installed `dev-flow@aew` and discovered eight skills.

| Client | PL | EN | Evidence |
| --- | --- | --- | --- |
| Codex CLI 0.178.0-alpha.5 | 8/8 | 8/8 | `installed: true`, `enabled: true`, `skills/list` |
| Claude Code 2.1.349 | 8/8 | 8/8 | `plugin validate`, `plugin list`, `plugin details dev-flow` |

## Procedure

1. We fetched each edition from `main` at the [baseline revisions](translation.md). We set new `CODEX_HOME` directories for Codex and separate `CLAUDE_CONFIG_DIR` directories for Claude Code. The private edition required Git access.
2. We ran the [quick start](../README.md#quick-start) commands. In a separate directory we started a fresh Codex App Server process, sent `initialize` and `initialized` and called `skills/list` with `forceReload`. For Claude we inspected the component inventory in a fresh process.
3. We refreshed the Codex source with `codex plugin marketplace upgrade aew --json`. For Claude Code we ran `claude plugin marketplace update aew` and `claude plugin update dev-flow@aew`. After the update we checked the active installation paths and SHA-256 hashes of all 19 skill files after normalizing CRLF to LF. All four installations matched their sources.

## Version after updating

On the baseline revisions Claude Code displayed `0.5.1` after installation and a short commit SHA after refresh. The skill content stayed the same. We added the version to the Claude marketplace entry and a check against `plugin.json`.

## Limits

Client discovery does not establish which skill a model selects for a free-form prompt. This check did not assess model selection, other operating systems or installation from a public directory. The [behavior trials](pilot-pl-en-0.5.1.md) supplied the skill explicitly. The [evaluation catalog](../evals/README.md) describes a separate selection procedure.

[Codex](plugin-installation.md) · [Claude Code](claude-code.md) · [Historical 0.1.0 trial](plugin-verification.md)
