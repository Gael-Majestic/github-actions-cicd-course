# GitHub Actions CI/CD: a Hands-On Course

[![00 · Lint workflows](https://github.com/Gael-Majestic/github-actions-cicd-course/actions/workflows/00-lint-workflows.yml/badge.svg)](https://github.com/Gael-Majestic/github-actions-cicd-course/actions/workflows/00-lint-workflows.yml)
[![02 · Python CI](https://github.com/Gael-Majestic/github-actions-cicd-course/actions/workflows/02-python-ci.yml/badge.svg)](https://github.com/Gael-Majestic/github-actions-cicd-course/actions/workflows/02-python-ci.yml)
[![08 · Delivery](https://github.com/Gael-Majestic/github-actions-cicd-course/actions/workflows/08-delivery.yml/badge.svg)](https://github.com/Gael-Majestic/github-actions-cicd-course/actions/workflows/08-delivery.yml)

A course in nine lessons on building CI/CD pipelines with GitHub Actions, from the first workflow to
releases, deployments and supply-chain security. **The repository is the course:** every lesson is a
real workflow in [`.github/workflows/`](.github/workflows) that runs on every push, and **every line of
every workflow is commented** to explain what it does and why. A guide in [`lessons/`](lessons) walks
through building each one step by step.

| # | Lesson | Workflow | You learn |
|---|---|---|---|
| 01 | [First workflow](lessons/01-first-workflow.md) | [`01-first-workflow.yml`](.github/workflows/01-first-workflow.yml) | events, jobs, runners, steps, actions, contexts, job summaries, YAML traps |
| 02 | [Python CI](lessons/02-python-ci.md) | [`02-python-ci.yml`](.github/workflows/02-python-ci.yml) | setup-python with caching, lint, tests, coverage gate, artifacts |
| 03 | [Matrix builds](lessons/03-matrix.md) | [`03-matrix.yml`](.github/workflows/03-matrix.yml) | 3 operating systems × 3 Python versions, include/exclude, fail-fast, experimental jobs |
| 04 | [Cache, artifacts, needs](lessons/04-cache-artifacts-needs.md) | [`04-cache-artifacts-needs.yml`](.github/workflows/04-cache-artifacts-needs.yml) | cache keys and restore keys, passing files and outputs between jobs |
| 05 | [Conditions and expressions](lessons/05-conditions-expressions.md) | [`05-conditions-expressions.yml`](.github/workflows/05-conditions-expressions.yml) | `if`, status functions, `GITHUB_ENV`/`GITHUB_OUTPUT`, manual inputs, concurrency |
| 06 | [Reuse](lessons/06-reuse.md) | [`06-reuse.yml`](.github/workflows/06-reuse.yml), [`_reusable-test.yml`](.github/workflows/_reusable-test.yml), [`setup-app`](.github/actions/setup-app/action.yml) | composite actions and reusable workflows |
| 07 | [Security](lessons/07-security.md) | [`07-security.yml`](.github/workflows/07-security.yml) | least-privilege tokens, pinned actions, secrets and masking, script injection, OIDC |
| 08 | [Delivery and releases](lessons/08-delivery.md) | [`08-delivery.yml`](.github/workflows/08-delivery.yml), [`08-release.yml`](.github/workflows/08-release.yml) | building, testing and publishing images to GHCR, environments, GitHub Pages, tag-driven releases |
| 09 | [Scheduled and manual](lessons/09-scheduled-and-manual.md) | [`09-scheduled-and-manual.yml`](.github/workflows/09-scheduled-and-manual.yml) | cron schedules, `workflow_dispatch` choices, running workflows from the CLI |

The workflows build and ship a small sample project, [`app/`](app): `textstats`, a Python package and
container that counts words and estimates reading time.

## How to follow the course

1. **Fork or clone** the repository, and open the **Actions** tab of your copy.
2. Read a lesson's guide, then its workflow file **top to bottom**: the comments are the explanation.
3. Push a change, or click **Run workflow**, and watch the run: open each job, expand each step, and
   read the summary page.
4. Do the "Try it yourself" exercises at the end of each guide on a branch, and open a pull request to
   see how checks appear there.

Locally, [actionlint](https://github.com/rhysd/actionlint) checks workflow files before you push:

```bash
actionlint          # run in the repository root
```

## Conventions used in every workflow

- **Actions are pinned to full commit SHAs** with the version in a comment, and Dependabot updates them.
- **Permissions are explicit and minimal** in every workflow and job.
- **Every job has a timeout**, so a hung step cannot hold a runner for six hours.
- **Untrusted text reaches the shell only through environment variables**, never by pasting
  `${{ ... }}` into a script.

## References

- [GitHub Actions documentation](https://docs.github.com/en/actions)
- [Workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

Each lesson links the official pages for its topics.

## How this was built

Written with the help of Claude Code (Anthropic's AI coding assistant). I reviewed the workflows and
lessons, watched every workflow run, and can explain each line.

## Licence

[MIT](LICENSE) © 2026 Kalala Gaël Kapia
