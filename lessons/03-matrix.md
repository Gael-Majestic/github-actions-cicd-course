# Lesson 03 · Matrix builds

**Workflow:** [`.github/workflows/03-matrix.yml`](../.github/workflows/03-matrix.yml)

## Why a matrix

Users run your code on different operating systems and Python versions. A **matrix** runs the same job
once per combination of values, each on its own runner, in parallel. This workflow tests the app on
Ubuntu, Windows and macOS with Python 3.12, 3.13 and 3.14, which is nine combinations from one job
definition.

## Build it, step by step

1. **Declare the matrix** under `strategy`:
   ```yaml
   strategy:
     matrix:
       os: [ubuntu-latest, windows-latest, macos-latest]
       python: ["3.12", "3.13", "3.14"]
   ```
   Quote versions: unquoted, YAML would read `3.10` as the number 3.1.
2. **Use the values** with `${{ matrix.os }}` and `${{ matrix.python }}`: in `runs-on`, in the job
   `name` (so each job is easy to find), and in `setup-python`.
3. **Shape the matrix.** `exclude` removes combinations you do not need (here macOS with 3.12);
   `include` adds combinations or extra variables (here an *experimental* job on Python 3.15, the
   next release). `allow-prereleases: true` on `setup-python` lets that job use an alpha, beta or
   release candidate while no final release exists.
4. **Let the experiment fail safely** with `continue-on-error: ${{ matrix.experimental == true }}`: a
   failure in that one job does not fail the workflow.
5. **Control the run:** `fail-fast: false` lets every combination finish so you see exactly which ones
   break; `max-parallel: 4` limits how many run at once.
6. **Write portable steps.** `shell: bash` makes the same commands run on Windows (Git Bash is installed
   on GitHub's Windows runners); otherwise Windows steps use PowerShell.

| Setting | Default | Here |
|---|---|---|
| `fail-fast` | `true`: the first failure cancels the rest | `false` |
| `max-parallel` | as many as possible | 4 |

## Things to know

- Each combination counts as a separate job toward usage limits. Windows and macOS minutes cost more
  than Linux minutes on private repositories, so keep those combinations to what you support.
- A matrix can have up to 256 jobs per workflow run.

## Try it yourself

1. Add `"3.10"` to the Python list (with quotes) and remove the quotes: what happens?
2. Use `include` to give one combination an extra environment variable, and print it.

## Official documentation

- [Running variations of jobs in a workflow](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/running-variations-of-jobs-in-a-workflow)
- [GitHub-hosted runners](https://docs.github.com/en/actions/using-github-hosted-runners/using-github-hosted-runners/about-github-hosted-runners)
- [About billing for GitHub Actions](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions)
