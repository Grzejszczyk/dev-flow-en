# Installation and skill discovery

## Verifying 0.6.0

### Installation from `main` after merge

On December 16, 2026, we installed `dev-flow@df` from GitHub in four fresh Windows profiles. We tested each edition with Codex CLI 0.178.0-alpha.5 and Claude Code 2.1.349. The table shows how many skills each client discovered under the expected names both after installation and after refresh.

| Language | Verified commit on `main` | Codex | Claude Code |
| --- | --- | --- | --- |
| PL | `a73bd06b8a45290d9e8a36281fd78b503b765c56` | 8/8 | 8/8 |
| EN | `80a1be76f8a7bf6990e6420b2689435b7b2d56e1` | 8/8 | 8/8 |

In each profile we confirmed that `0.6.0` was enabled, verified the commit and matched the SHA-256 hashes of all 19 skill files after normalizing line endings. A fresh Codex process returned the `dev-flow:df-*` names through `skills/list`. We checked `plugin list` and `plugin details dev-flow` in Claude Code. We fetched EN with an account that had access to the private repository.

### Installation and migration before merge

On December 16, 2026, we tested Codex CLI 0.178.0-alpha.5 and Claude Code 2.1.349 on Windows. We used eight separate profiles, one per combination of language, client and installation path. We fetched 0.5.1 from `main` and pinned 0.6.0 to the full GitHub commit SHA before merge.

| Language | Starting revision for 0.5.1 | Tested revision for 0.6.0 |
| --- | --- | --- |
| PL | `e6503b75b735a22c5ef9a77ad0d2ec8dfa6ad152` | `f615a09ac9accd606033621290cdd24581d0598d` |
| EN | `b8caaf3e6e016e9c917a9b51ddc27fd81ce62ac2` | `ebb34cae1750131043cabded7263cc04dd2e6174` |

| Trial | Codex PL | Codex EN | Claude Code PL | Claude Code EN |
| --- | --- | --- | --- | --- |
| Fresh installation of `dev-flow@df` | 8/8 | 8/8 | 8/8 | 8/8 |
| [Migration from 0.5.1](migration-0.6.0.md) | 8/8 | 8/8 | 8/8 | 8/8 |
| Rollback to `dev-flow@aew` after migration | 8/8 | 8/8 | 8/8 | 8/8 |

The counts show skills discovered under the expected names. We called `skills/list` with `forceReload` in a new Codex process. In Claude Code we checked `plugin list` and `plugin details dev-flow`. In each profile we verified the active version, source and SHA-256 hashes of all 19 skill files after normalizing line endings.

After refreshing all eight installations, the version remained `0.6.0` and names still matched `dev-flow:df-*`. Migrated profiles had no active `aew` marketplace. We then restored the earlier SHA in those four profiles and confirmed `0.5.1`, eight `dev-flow:aew-*` names and all files.

Comparison to the starting revision confirmed that the identifiers changed while the procedures and 30 cases stayed intact. The installation trial does not measure model selection of a skill.

## Historical results for 0.5.1

The report below covers `dev-flow@aew` and the instructions at the tested revision. Current installation commands use different names.

On December 16, 2026, we fetched both editions from GitHub in four isolated profiles on Windows. Each client installed `dev-flow@aew` and discovered eight skills.

| Client | PL | EN | Evidence |
| --- | --- | --- | --- |
| Codex CLI 0.178.0-alpha.5 | 8/8 | 8/8 | `installed: true`, `enabled: true`, `skills/list` |
| Claude Code 2.1.349 | 8/8 | 8/8 | `plugin validate`, `plugin list`, `plugin details dev-flow` |

### Procedure

1. We fetched each edition from `main` at the [baseline revisions](translation.md). We set new `CODEX_HOME` directories for Codex and separate `CLAUDE_CONFIG_DIR` directories for Claude Code. The private edition required Git access.
2. We ran the [quick start](../README.md#quick-start) commands. In a separate directory we started a fresh Codex App Server process, sent `initialize` and `initialized` and called `skills/list` with `forceReload`. For Claude we inspected the component inventory in a fresh process.
3. We refreshed the Codex source with `codex plugin marketplace upgrade aew --json`. For Claude Code we ran `claude plugin marketplace update aew` and `claude plugin update dev-flow@aew`. After the update we checked the active installation paths and SHA-256 hashes of all 19 skill files after normalizing CRLF to LF. All four installations matched their sources.

### Version after updating

On the baseline revisions Claude Code displayed `0.5.1` after installation and a short commit SHA after refresh. The skill content stayed the same. We added the version to the Claude marketplace entry and a check against `plugin.json`.

### Retest with the updated catalog

Both clients fetched the review revisions from GitHub by full commit SHA.
After refresh Claude Code still displayed `0.5.1` in both languages.
All four trials discovered eight skills. All 19 files matched the corresponding
language edition. These SHAs identify the trials before squash merge. To
repeat them, choose an available commit with the same manifests and `skills/`
directory.

| Language | Tested commit | Codex trial |
| --- | --- | --- |
| PL | `20eed8269b595ac0a8c766b366131c3b5fa2e9e4` | Upgraded from `0.5.0` by removing the test source and reinstalling |
| EN | `9924f84e2c9cb97480f0dc3e9fc527d024b073df` | Fresh profile, installation and refresh |

The Polish upgrade started at commit `d2bf455c0d3bec842af9bb5e4e374587e9f3612f`.
The English edition starts at `0.5.1`, so there was no upgrade from `0.5.0` to test.
In Claude Code we tested refreshing the current version in both languages.

### Limits

Static review covered 17 positive and 19 negative selection prompts per edition. Client discovery does not establish which skill a model selects for a free-form prompt. This check did not assess model selection, other operating systems or installation from a public directory. The [behavior trials](pilot-pl-en-0.5.1.md) supplied the skill explicitly. The [evaluation catalog](../evals/README.md) describes a separate selection procedure.

[Codex](plugin-installation.md) · [Claude Code](claude-code.md) · [Historical 0.1.0 trial](plugin-verification.md)
