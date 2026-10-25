# Lesson 05 · Conditions, expressions, outputs and concurrency

**Workflow:** [`.github/workflows/05-conditions-expressions.yml`](../.github/workflows/05-conditions-expressions.yml)

## Expressions

`${{ ... }}` is evaluated by GitHub, before a step runs. Expressions can read **contexts** (`github`,
`env`, `vars`, `secrets`, `inputs`, `steps`, `needs`, `matrix`, `job`, `runner`), compare values
(`==`, `!=`, `<`, `&&`, `||`, `!`), and call functions such as `contains()`, `startsWith()`,
`format()`, `hashFiles()` and `toJSON()`.

`||` is often used for defaults: `inputs.greeting || 'world'` is the input on a manual run and `world`
on a push, where `inputs` is empty.

## Build it, step by step

1. **Add inputs to the manual trigger.** Under `workflow_dispatch`, `inputs` define a small form shown
   next to the "Run workflow" button (string, boolean, choice, number, environment).
2. **Add concurrency:**
   ```yaml
   concurrency:
     group: lesson-05-${{ github.ref }}
     cancel-in-progress: true
   ```
   Runs in the same group never overlap; a new push to a branch cancels the outdated run of that branch.
3. **Compute decisions in a first job** (`decide`) and expose them as job outputs:
   - "did `app/` change?" with `git diff` (the checkout fetches two commits with `fetch-depth: 2`);
   - "are we on main?" with an expression.
4. **Pass values between steps** with `$GITHUB_ENV` (an environment variable for all later steps) and
   `$GITHUB_OUTPUT` (a named output of the step).
5. **Run steps conditionally** with `if:` on the step, for example
   `if: github.event_name == 'pull_request'`.
6. **Skip whole jobs** with `if:` on the job: `app-checks` runs only when `app/` changed. A skipped job
   is not a failure. Job outputs are strings, so compare with `'true'`.
7. **React to failures** with the status functions:

| Function | The step runs when |
|---|---|
| `success()` (default) | every previous step succeeded |
| `failure()` | a previous step failed |
| `cancelled()` | the run was cancelled |
| `always()` | in every case (use for cleanup and uploading logs) |

   `continue-on-error: true` lets a job continue after a step fails. The step's `outcome` is `failure`,
   but its `conclusion` is `success`. Start the workflow by hand with **simulate-failure** ticked to see
   the difference.

## Path filters as an alternative

For whole workflows, `on.push.paths: ['app/**']` starts the workflow only when those files change. The
job-level check used here works inside one workflow, and still shows the skipped job in the run.

## Official documentation

- [Expressions](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/evaluate-expressions-in-workflows-and-actions)
- [Using conditions to control job execution](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/using-conditions-to-control-job-execution)
- [Control the concurrency of workflows and jobs](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/control-the-concurrency-of-workflows-and-jobs)
- [Workflow commands (GITHUB_ENV, GITHUB_OUTPUT)](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/workflow-commands-for-github-actions)
