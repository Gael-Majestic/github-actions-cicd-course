# Lesson 01 · Your first workflow

**Workflow:** [`.github/workflows/01-first-workflow.yml`](../.github/workflows/01-first-workflow.yml)

## The vocabulary

| Term | Meaning |
|---|---|
| **Workflow** | A YAML file in `.github/workflows/`. A repository can have many. |
| **Event** | Something that happens in the repository: a push, a pull request, a schedule, a click on "Run workflow". The `on:` key lists the events that start the workflow. |
| **Job** | A set of steps that run on one machine. Jobs in a workflow run in parallel unless one `needs` another. |
| **Runner** | The machine a job runs on. `runs-on: ubuntu-latest` asks for a fresh GitHub-hosted Ubuntu virtual machine, deleted after the job. |
| **Step** | One unit of work in a job: either `run:` (shell commands) or `uses:` (an action). Steps run in order and share the job's files. |
| **Action** | A reusable piece of automation, such as `actions/checkout`, referenced as `owner/repo@version`. |

```text
workflow ── on: push, pull_request, workflow_dispatch
   └── job "hello" (runs-on: ubuntu-latest)
         ├── step: run  echo "Hello"
         ├── step: uses actions/checkout
         ├── step: run  ls -la
         └── ...
```

## Build it, step by step

1. **Create the folder and file:** `.github/workflows/01-first-workflow.yml`. The folder name is fixed;
   GitHub only looks there.
2. **Name it and choose the triggers:**
   ```yaml
   name: "01 · First workflow"
   on:
     push:
       branches: [main]
     pull_request:
     workflow_dispatch:
   ```
   `workflow_dispatch` adds a **Run workflow** button in the Actions tab.
3. **Limit the token** with `permissions: contents: read` (lesson 07 explains why).
4. **Add a job** with an ID (`hello`), a runner and a timeout.
5. **Add steps.** Start with `run: echo "Hello"`, then `uses: actions/checkout@...`: the runner starts
   **empty**, and your code is only there after checkout.
6. **Read the context.** `${{ github.event_name }}`, `${{ github.sha }}` and similar expressions are
   filled in by GitHub before the step runs. The same information is in environment variables such as
   `$GITHUB_SHA` and `$RUNNER_OS`, read by the shell at run time.
7. **Write a summary:** anything appended to `$GITHUB_STEP_SUMMARY` appears on the run's page as
   Markdown.
8. **Commit and push.** Open the **Actions** tab, click the run, then the job, and expand each step.

## YAML traps that bite everyone

- **Indentation is meaning.** Use spaces, never tabs; `steps:` belongs under the job, each step starts
  with `- `.
- **` #` starts a comment, even in the middle of a value.** `run: echo "PR #5"` is cut off at `"PR`
  and the shell fails on the unterminated quote. Use a block (`run: |` on its own line, the command
  below), as the course does. This exact bug was caught while building lesson 05.
- **`: ` inside an unquoted value is an error** (`run: echo "status: ok"`). Again, use `run: |`.
- **`on:`, `yes`, `no`, `true`** have special meanings in YAML; quote version numbers too
  (`"3.10"`, otherwise YAML reads the number 3.1).

The course's own workflow `00-lint-workflows.yml` runs [actionlint](https://github.com/rhysd/actionlint)
on every push, which catches most of these.

## Try it yourself

1. Click **Run workflow** in the Actions tab and compare the summary with a push run.
2. Add a second job and watch both run in parallel.
3. Add `runs-on: windows-latest` to a copy of the job: which commands still work?

## Official documentation

- [Understanding GitHub Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [Workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
- [Events that trigger workflows](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows)
- [Contexts](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/accessing-contextual-information-about-workflow-runs)
  and [default environment variables](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/store-information-in-variables#default-environment-variables)
- [Job summaries](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/workflow-commands-for-github-actions#adding-a-job-summary)
