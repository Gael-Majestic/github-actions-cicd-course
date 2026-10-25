# Lesson 09 · Scheduled and manual workflows

**Workflow:** [`.github/workflows/09-scheduled-and-manual.yml`](../.github/workflows/09-scheduled-and-manual.yml)

## Not everything is triggered by code

Some jobs should run on a timetable (nightly tests against the latest dependencies, link checks,
clean-up) or only when a person asks (a database migration, a manual release). GitHub Actions has
triggers for both.

## Schedules

```yaml
on:
  schedule:
    - cron: "0 6 * * 1"   # minute hour day-of-month month day-of-week: Mondays 06:00 UTC
```

| Field | Range | `*` means |
|---|---|---|
| minute | 0–59 | every minute |
| hour | 0–23 (UTC) | every hour |
| day of month | 1–31 | every day |
| month | 1–12 | every month |
| day of week | 0–6 (Sunday = 0) | every day |

Things to know:

- Schedules always use **UTC** and the workflow file on the **default branch**.
- Runs can start a few minutes late when GitHub is busy, especially at the start of an hour; choose an
  unusual minute for time-sensitive work.
- In public repositories, scheduled workflows are disabled after 60 days without repository activity.

## Manual runs with inputs

```yaml
workflow_dispatch:
  inputs:
    check:
      type: choice
      options: [all, links, outdated]
      default: all
```

GitHub shows a form with a drop-down list. Jobs read the choice with `inputs.check`. On a scheduled run
there are no inputs, so `inputs.check` is empty, and the conditions `inputs.check != 'outdated'` and
`inputs.check != 'links'` are both true: every check runs.

Manual runs can also be started from the command line, which makes them easy to script:

```bash
gh workflow run "09 · Scheduled and manual" -f check=links
gh run watch
```

## What the jobs do

- **links:** extracts every `https://` link from the lessons and the README and checks each one with
  `curl`, writing warnings to the run and a count to the summary. Documentation links rot; a weekly check
  finds them before readers do.
- **outdated:** lists outdated development packages in the summary. It reports and does not fail:
  Dependabot opens the actual update pull requests.

## Official documentation

- [Events that trigger workflows: schedule](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows#schedule)
- [Manually running a workflow](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-workflow-runs/manually-running-a-workflow)
- [`gh workflow run`](https://cli.github.com/manual/gh_workflow_run)
