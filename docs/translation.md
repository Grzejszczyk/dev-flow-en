# Maintaining the language editions

We develop the shared workflow in the [Polish edition](https://github.com/Grzejszczyk/dev-flow-pl). Both editions have the same capabilities, file layout and package version. Each repository works independently and has its own Git history.

Both repositories use the `df` marketplace and `df-*` skill names in `0.6.0`. The [migration](migration-0.6.0.md) starts from the `0.5.1` commits on `main` after merging the publication changes.

- PL · `e6503b75b735a22c5ef9a77ad0d2ec8dfa6ad152`
- EN · `b8caaf3e6e016e9c917a9b51ddc27fd81ce62ac2`

The [installation report](installation-checks.md) lists the verified `0.6.0` commits on both `main` branches and separately identifies the revisions used for migration trials before merge.

## Baseline for the 0.5.1 trials

| Item | Value |
| --- | --- |
| Source version | `0.5.1` |
| PL skill source | [430c7ba343b9cece21e4dc1b985615f1173cb2a4](https://github.com/Grzejszczyk/dev-flow-pl/commit/430c7ba343b9cece21e4dc1b985615f1173cb2a4) |
| Matching EN skill revision | `f9d8536cf9fab0670c6bbab3fcf79b3293a37d67` |

These revisions identify the paired baseline before publication preparation. The [changelog](../CHANGELOG.md) covers subsequent documentation and packaging work. Always pin installations and project profiles to a SHA from the chosen language repository.

## Next update

1. Choose a reviewed Polish commit and verify the version in `plugin.json`. In the Polish checkout run `git diff --name-status --find-renames OLD_SHA NEW_SHA` against the last synchronized revision. Include deletions and renames.
2. Translate only the changes. Preserve paths, skill names, contracts, cases, tests and license. Localize text, heading anchors and installation URLs. Keep evidence linked to the revisions actually tested. Exclude local directories.
3. Update both catalogs and version numbers together. Run the [checks](../README.md#repository-checks) in each checkout. With the two repositories side by side, run the following command from either one.

```sh
python scripts/check_mirror.py ../dev-flow-pl ../dev-flow-en
```

4. Review the meaning of approvals, exceptions, sample data and verification criteria. The structure check cannot judge translation quality. When behavior changes, run the [relevant cases](../evals/README.md) in fresh sessions and record limitations.
5. Record the source version, matching changes and check results in the PRs. After merge record both target SHAs in the release notes. Synchronize on request. Leave visibility and user installations unchanged.
