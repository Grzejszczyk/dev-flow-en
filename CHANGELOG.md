# Changelog

Numbers refer to dev-flow package versions. Check [GitHub releases](https://github.com/Grzejszczyk/dev-flow-en/releases) for publication status. Each language edition has its own commit history.

## 0.6.0

- **Breaking change.** The marketplace has moved from `aew` to `df`. Install `dev-flow@df` using the [migration and rollback guide](docs/migration-0.6.0.md).
- All eight skills, their directories and evaluation files now use `df-` in place of `aew-`. Update saved prompts and paths. Procedures and permission boundaries stay the same.
- Validators check the new prefix and both marketplace names. [Installation checks](docs/installation-checks.md) cover Codex and Claude Code.

## 0.5.1

- For migrations the [implementation skill](skills/df-implement-change/SKILL.md) asks for checks of untouched fields and records, including values at risk of losing precision.
- Added a [model comparison](docs/pilot-2026-12-15.md), [prompting guidance](docs/model-guidance.md) and [PL and EN trial results](docs/pilot-pl-en-0.5.1.md).
- Prepared matching installation guides, a [working CSV example](examples/csv-export/), issue templates and a check for structural differences between the repositories. The Claude catalog declares the package version.
- The `dev-flow@aew` ID and all eight skill names remain unchanged. Use separate profiles to test the two languages side by side.

## 0.5.0

The Polish source introduced [application creation](skills/df-create-application/SKILL.md), live UI checks and dependency selection guidance. See the [original change](https://github.com/Grzejszczyk/dev-flow-pl/pull/10) for that version.
