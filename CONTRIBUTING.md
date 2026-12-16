# Contributing to dev-flow

Start with one problem. If the agent edited files after an analysis-only request, share a sanitized prompt, the expected scope and the observed effect. For installation issues include the client version, package language, operating system and last successful command.

- [Report a bug](https://github.com/Grzejszczyk/dev-flow-en/issues/new?template=bug_report.md)
- [Suggest a change](https://github.com/Grzejszczyk/dev-flow-en/issues/new?template=feature_request.md)

Use synthetic data. Omit tokens, private URLs, customer information and raw logs. A description is enough to open an issue.

## Preparing a PR

1. Read the [project rules](AGENTS.md). Start shared workflow changes in PL. Submit wording corrections in the affected language. Keep [both editions aligned](docs/translation.md).
2. Branch from the current `main`. Keep skill folders self-contained. Include a test with validator changes.
3. Run the [local checks](README.md#repository-checks) and example tests. This repository has no GitHub Actions workflows.

```sh
python -B -m unittest discover -s examples/csv-export -v
git diff --check origin/main...HEAD
```

4. Describe behavior before and after the change, tested revision and limitations. Distinguish [static review, execution and skill selection](evals/README.md). Include an example of a prompt the skill should leave alone.
5. After review the owner decides whether to squash merge. [Preparing a release](docs/publication.md) is a separate step.
