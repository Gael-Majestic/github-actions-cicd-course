# Lesson 02 · Continuous integration for a Python project

**Workflow:** [`.github/workflows/02-python-ci.yml`](../.github/workflows/02-python-ci.yml) ·
**Project:** [`app/`](../app)

## What CI is for

Continuous integration means every change is merged often and **checked automatically** before it is
trusted. A CI workflow answers, for every push and pull request: does it install, does it follow the
rules, do the tests pass, and is enough of the code tested? A red mark on a pull request stops a
mistake before it reaches `main`.

## Build it, step by step

1. **Trigger on pushes to main and on pull requests**, so changes are checked before and after merge.
2. **Set a default working directory** (`defaults: run: working-directory: app`) because the project
   lives in a sub-folder. It applies to `run:` steps only, not to actions.
3. **Check out** the code.
4. **Install Python** with `actions/setup-python`, and turn on its pip cache:
   ```yaml
   with:
     python-version: "3.12"
     cache: pip
     cache-dependency-path: app/pyproject.toml
   ```
   The cache key is a hash of `pyproject.toml`, so downloads are reused until the dependencies change.
5. **Install the project** with its development extras: `pip install -e ".[dev]"`.
6. **Lint first** (`ruff check`, `ruff format --check`). Linting takes seconds; failing early saves the
   time of a full test run.
7. **Test** with `pytest`, writing a JUnit XML report and a coverage report, and **fail below 90%
   coverage** (`--cov-fail-under=90`). A quality gate is only real if it can fail the build.
8. **Smoke-test the program** the way a user runs it.
9. **Upload the reports as an artifact** with `if: always()`, so they are kept even when tests fail,
   which is when you need them most. Download them from the run's page.
10. **Write the coverage total to the job summary.**

`>-` in step 7 is YAML's "folded" block: the lines are joined with spaces into one command, which keeps
long commands readable.

## The gate in action

The first time this workflow ran, it **failed**: total coverage was 55%. The library functions were
tested, but the command-line entry point (`python -m textstats`) had no tests at all. The fix was to add
[`app/tests/test_cli.py`](../app/tests/test_cli.py), not to lower the threshold, which brought coverage
to 97%. That is the point of a gate: it turns "we should test that" into a red check that someone has to
deal with.

## What makes a good CI job

- **Deterministic:** pinned tool versions (`ruff==0.17.2` in `pyproject.toml`) mean the job behaves the
  same tomorrow as today.
- **Fast feedback:** the cheapest checks first.
- **Visible results:** artifacts and summaries, so nobody has to read raw logs.
- **Bounded:** `timeout-minutes` stops a hung test from blocking a runner for six hours.

## Try it yourself

1. Break a test on a branch, open a pull request, and see the check fail on the pull request page.
2. Make the branch protection rule for `main` require this check (Settings > Branches).
3. Lower the coverage of the app by adding an untested function and watch the gate fail.

## Official documentation

- [Building and testing Python](https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python)
- [actions/setup-python](https://github.com/actions/setup-python) (caching options in its README)
- [Storing workflow data as artifacts](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow)
- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
