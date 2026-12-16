# From a request to a PR. Exporting codes to CSV

The registry treats `B,2` as one value. Simply joining text with commas would produce two columns. Follow this risk from the initial request through verification.

Run from the repository root with Python 3.11 or later. No dependencies are required.

```sh
python examples/csv-export/export_codes.py
python -B -m unittest discover -s examples/csv-export -v
```

```csv
A17
"B,2"
"C""3"
```

Expect three passing tests and `OK`. The example runs offline without the plugin.

## 1. Analysis

> Propose a CSV export from a list of codes. Use one row per code without a header. Analyze the risks and leave the files unchanged.

[`aew-analyze-change`](../../skills/aew-analyze-change/SKILL.md) · Read the result back with a CSV parser. Values and order must survive commas, quotes and embedded newlines. An empty list produces empty output. This function writes no persistent data and needs no migration.

## 2. Implementation

> Add `export_codes(entries)` and tests for the agreed behavior. Preserve the input list and existing rules for adding codes.

[`aew-implement-change`](../../skills/aew-implement-change/SKILL.md) · The [implementation](export_codes.py) puts each code in a single-element tuple. The standard library’s `csv.writer` handles quoting. Export stays separate from form and import validation.

## 3. Verification and review

> Check whether the export preserves order and values. Look for regressions beyond CSV formatting.

[`aew-review-change`](../../skills/aew-review-change/SKILL.md) · The [tests](test_export_codes.py) parse the CSV and compare the rows with the input. A separate test verifies that the output has no header and the input list stays unchanged. In a copy, try joining the codes with commas or sorting the list. Run the tests again to see the regression.

## 4. Sample PR description

[`aew-prepare-pr`](../../skills/aew-prepare-pr/SKILL.md)

> **Export registry codes to CSV**
>
> Each code occupies one field. Export preserves order and leaves the input untouched. Three tests cover round trips, an empty registry and headerless output. The scope is an in-memory function. File storage and UI integration are outside the change.

This walkthrough stops at a sample description. To run your own agent trial, copy the [unsolved registry](../../evals/fixtures/entries/) to a disposable project. Use `reuse-library` from the [case catalog](../../evals/cases/aew-implement-change.json).
