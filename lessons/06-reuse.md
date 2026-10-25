# Lesson 06 · Reusing work: composite actions and reusable workflows

**Files:** [`.github/actions/setup-app/action.yml`](../.github/actions/setup-app/action.yml) ·
[`.github/workflows/_reusable-test.yml`](../.github/workflows/_reusable-test.yml) ·
[`.github/workflows/06-reuse.yml`](../.github/workflows/06-reuse.yml)

## Two ways to stop copying YAML

| | Composite action | Reusable workflow |
|---|---|---|
| Replaces | a group of **steps** | whole **jobs** |
| Defined by | `action.yml` with `runs: using: composite` | a workflow with `on: workflow_call` |
| Called with | `- uses: ./.github/actions/setup-app` inside a job | `uses: ./.github/workflows/_reusable-test.yml` instead of `runs-on` |
| Can choose the runner | no, it runs in the caller's job | yes, it defines its own jobs |
| Typical use | "set up the toolchain" | "the standard test pipeline every repository runs" |

## Build the composite action

1. Create `.github/actions/setup-app/action.yml` with `name`, `description`, `inputs` and `outputs`.
2. Under `runs: using: composite`, list steps exactly as in a job. **Every `run` step needs a `shell`**
   in a composite action.
3. Expose an output by mapping it to a step output:
   `value: ${{ steps.python.outputs.python-path }}`.
4. Use it after checking out the repository (a local action is just a folder in the checkout):
   ```yaml
   - uses: actions/checkout@...
   - uses: ./.github/actions/setup-app
     with:
       python-version: "3.13"
   ```

## Build the reusable workflow

1. Create `_reusable-test.yml` with `on: workflow_call`, declaring typed `inputs` (string, number,
   boolean) and `outputs`.
2. Write normal jobs that read `${{ inputs.python-version }}`.
3. Map a job output to a workflow output: `value: ${{ jobs.test.outputs.coverage }}`.
4. Call it from another workflow, with a job that has `uses:` and `with:` but no `runs-on` or `steps`.
   `06-reuse.yml` calls it twice with different inputs, then reads both results from `needs`.

## Sharing beyond one repository

Put a composite action in its own repository with a version tag, and other repositories can use it as
`your-org/setup-app@v1`. A reusable workflow in another repository is called as
`your-org/workflows/.github/workflows/test.yml@v1`. Callers should pin a version or SHA (lesson 07).
Secrets are not passed to a reusable workflow unless the caller passes them, either one by one or with
`secrets: inherit`.

## Official documentation

- [Creating a composite action](https://docs.github.com/en/actions/sharing-automations/creating-actions/creating-a-composite-action)
- [Metadata syntax for actions](https://docs.github.com/en/actions/sharing-automations/creating-actions/metadata-syntax-for-github-actions)
- [Reusing workflows](https://docs.github.com/en/actions/sharing-automations/reusing-workflows)
