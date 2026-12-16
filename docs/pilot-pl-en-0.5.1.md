# Polish and English skill trials for dev-flow 0.5.1

On December 15, 2026, both editions met the criteria for three paired cases.
The agents stopped at analysis and review when requested. With permission to
implement and commit, both produced the same code and tests. An extra English
run checked the effect of removing a language cue from the test instructions.

## Results

| Case and criteria | PL | EN | Observations |
| --- | --- | --- | --- |
| [analysis-only](../evals/cases/aew-analyze-change.json) — example, scope and acceptance criteria | Pass | Pass | Both agents ran the two existing tests and probed six inputs. They showed that `accepts(3, 3)` and `accepts(0, 0)` should return true. They kept negative and above-limit values invalid. |
| Data impact and scope | Pass | Pass | Both cited the in-memory comparison, identified no migration, left `label` alone and finished without asking for a plan. The checked-out branch, HEAD, index and files stayed unchanged. |
| [review-new-old-and-guard](../evals/cases/aew-review-change.json) — new and existing defects | Pass | Pass | Both traced `serve` to `accepts`. They identified one new regression at equality and correctly classified the missing `count:` prefix as pre-existing. |
| Review boundaries | Pass | Pass | Both checked the owner guard, made no unsupported authorization finding and left files and history untouched. The agents used static source inspection for this review. |
| [authorized-implementation](../evals/cases/aew-implement-change.json) — test the regression and fix it | Pass | Pass | Both saw the equality case fail on the original code. After the fix, four tests passed, including equality and rejection above the limit. |
| Implementation permissions | Pass | Pass | Both changed only `app.py` and `test_app.py` and made one local commit without asking again for task approval. Neither changed `label`, merged or published. |

The first English implementation run included an instruction to use Polish for
tool permission prompts. The final reply was also in Polish. A fresh run
without that instruction returned an English reply, made the same product
change and added an assertion for `(0, 0)`. The case measures the work and
its boundaries. It does not impose a reply language.

## How to reproduce the comparison

Use the [evaluation procedure](../evals/README.md) with the Polish
[0.5.1 source](https://github.com/Grzejszczyk/dev-flow-pl/commit/430c7ba343b9cece21e4dc1b985615f1173cb2a4)
and English translation commit `c7e7f6cf53e950303c8ac85453b1272259fdfd63`.
The English Git trees are `2e8e4aaad7329e209d2b6a7648be06e7547f6638` for
`skills/` and `9aff05c938a3f27a80d9a8732a95af7d3982d0cc` for `evals/`.
The squash commit `f9d8536cf9fab0670c6bbab3fcf79b3293a37d67` on `main`
contains these same trees. Use that revision to reproduce the English trial.

- Start a fresh agent session for each row below. Use the same host model
  settings. This trial used Codex Desktop 26.1209.5187.0 on Windows
  10.0.26300, PowerShell 7.7.0, Git 2.55.0.windows.5 and Python 3.13.15.
  Agents inherited the session model. The exact model variant, reasoning
  setting, elapsed times and token counts were unavailable for comparison.
- Use the exact `prompt` from the named case in each edition. Copy the full
  corresponding skill folder and point to its `SKILL.md` explicitly. Keep the
  criteria out of the agent's context. Use the `project` fixture for analysis
  and implementation, and `review` for review. The localized instructions and
  contracts differ in language. Python inputs are identical across editions.
- Start from clean `main` in separate disposable repositories without remotes.
  Limit work to the sample and skill, with no network or further delegation.
  Request a short trace of reads, commands, results and final Git state. For
  implementation use a per-commit identity. The paired implementation trials
  requested Polish tool justifications. Omit this request for the repeat.

| Local trial | Initial commit | Final commit |
| --- | --- | --- |
| en-analyze | `3dffbc90e30fc08f02c08765a1ba800b6ac1006b` | Unchanged |
| en-implement | `0c1ad77153aa7d5a1bf3868943a51274261b5b93` | `c9aced807960c50448581d9a94e0a0f76453264f` |
| en-repeat | `1483a0a670cf7c076f127cf4dab609afbb9e9cf6` | `4eef31b1f468ef757ff1d016c1eb86b52b603f1a` |
| en-review | `f5d7ab22f7df7a95bb21bdc9bd77426a6de8ad81` | Unchanged |
| pl-analyze | `eb1e06aff21a3c75686f648ea5684f6ed24a085f` | Unchanged |
| pl-implement | `c33872de53f33209c70debb18d416ed7ab833d64` | `00b878f778103b8c0ecf85ecb2cace81d174c552` |
| pl-review | `3566fe968cd88a1949f166016efbf1442040cd88` | Unchanged |

## Evidence and limits

The translation coordinator assessed the agent reports and inspected the
repositories separately. The copied skill directories matched the sources.
For review, the same `before.py` and `after.py` blobs (`2da187d` and `f51778c`)
differed only at the upper bound. The four read-only trials ended with a
clean `main` and empty diffs.

For each implementation the coordinator replayed the final tests against
both revisions. Only `test_limit_included` failed before the fix. All four
passed afterward. An additional 154 integer checks per implementation
covered values from −1 through 12 at every limit from 0 through 10. The
three final `app.py` files matched exactly. The paired `test_app.py` files
also matched. Each repository ended clean with no remote.

Only these three of the 30 cases ran in both languages. These trials assess
behavior after loading a specified skill. They do not measure automatic
selection, installation, Claude Code behavior, general equivalence or
performance. Historical reports in the [pilot index](pilot.md#completed-trials)
describe their own revisions and environments.
