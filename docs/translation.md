# Maintaining the English edition

The Polish edition defines the workflow. This repository has its own Git
history so English readers can use the package without a Polish checkout.

## Source revision

| Item | Value |
| --- | --- |
| Source | [Grzejszczyk/dev-flow-pl](https://github.com/Grzejszczyk/dev-flow-pl) |
| Source package version | `0.5.1` |
| Source commit | [430c7ba343b9cece21e4dc1b985615f1173cb2a4](https://github.com/Grzejszczyk/dev-flow-pl/commit/430c7ba343b9cece21e4dc1b985615f1173cb2a4) |

Use the **English commit** when pinning a plugin installation or a project
profile. The source commit above identifies the material translated.

## Updating the translation

1. Choose a reviewed Polish commit. Verify the source repository and its
   `plugin.json` version. In the Polish checkout, compare the two complete
   snapshots with `git diff --name-status --find-renames OLD_SHA NEW_SHA`.
   Use the source commit above as `OLD_SHA`. Inspect the corresponding diff,
   including removed and renamed files.
2. On a branch in this repository, update the affected English files and
   their references. Keep English installation URLs, local translation notes
   and trial results. Check heading anchors, case IDs, examples, fixture
   literals and assertions together. Keep the MIT license and attribution.
3. Preserve skill names, metadata formats, package identity and test coverage.
   Match the source package version and update the table above. If a
   translation exposes an issue in the standard, raise it for the Polish
   edition before changing shared behavior.
4. Run the [repository checks](../README.md#repository-checks). Compare the
   meaning of scope, approvals, exceptions and required evidence. For affected
   scenarios, use the [evaluation guide](../evals/README.md) to compare the
   editions in fresh sessions. Record gaps separately from passing checks.
5. Open an English PR with the previous and new Polish revisions, local
   adaptations, checks and limitations. Merge and release are separate
   decisions. Updating this repository leaves existing PL installations alone.

This is a maintainer procedure. Synchronization runs on request and does not
require repository automation or access to anyone's installed plugin.
