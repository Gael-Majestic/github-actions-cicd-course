# Lesson 04 · Caching, artifacts and job dependencies

**Workflow:** [`.github/workflows/04-cache-artifacts-needs.yml`](../.github/workflows/04-cache-artifacts-needs.yml)

## Jobs do not share a machine

Each job runs on a fresh runner. Files created in one job do not exist in the next. Three tools move
information between them:

| Tool | Carries | Lifetime | Typical use |
|---|---|---|---|
| **Cache** (`actions/cache`) | files reused across *runs* | until unused for 7 days or evicted | dependency downloads |
| **Artifact** (`upload-artifact` / `download-artifact`) | files produced by *this run* | retention days (default 90) | build outputs, reports, packages |
| **Job output** (`outputs:`) | short strings | this run | a version number, a file name, a yes/no decision |

## Build it, step by step

```text
build ──► test ──► report
```

1. **Cache dependency downloads** in the `build` job:
   ```yaml
   key: pip-${{ runner.os }}-${{ hashFiles('app/pyproject.toml') }}
   restore-keys: |
     pip-${{ runner.os }}-
   ```
   The **key** must change when the content should change: `hashFiles()` produces a new key whenever
   `pyproject.toml` changes. **restore-keys** fall back to the newest cache with that prefix, because an
   older cache is better than none. The cache is saved automatically at the end of the job if there was
   no exact hit.
2. **Build the wheel** (the installable package file).
3. **Publish step outputs** by appending `name=value` to the file `$GITHUB_OUTPUT`. The step needs an
   `id` so its outputs can be addressed as `steps.wheel.outputs.name`.
4. **Promote them to job outputs** under the job's `outputs:` key, so other jobs can read them.
5. **Upload the wheel** as an artifact with `if-no-files-found: error`: a build that produced nothing
   should fail loudly.
6. **Make `test` wait** with `needs: build`, download the artifact, install **the built wheel** (not
   the source), and run the tests against it. Testing the exact file you will ship catches packaging
   mistakes, such as a module missing from the wheel.
7. **Read outputs in `report`** with `needs.build.outputs.version`. A job can need several jobs:
   `needs: [build, test]`.

## Things to know

- Caches are scoped to the branch and its base branch; a pull request can read the cache of `main`.
- Never cache secrets or build outputs you intend to ship; use artifacts for those.
- Artifacts count toward storage limits: set `retention-days` to what you need.

## Try it yourself

1. Run the workflow twice and compare the "Cache pip downloads" step: a miss, then a hit.
2. Change `pyproject.toml` and see which cache key is restored (an exact or a prefix match).

## Official documentation

- [Caching dependencies](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/caching-dependencies-to-speed-up-workflows)
- [Storing and sharing data from a workflow](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/storing-and-sharing-data-from-a-workflow)
- [Passing information between jobs](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/passing-information-between-jobs)
- [`needs` in the workflow syntax](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions#jobsjob_idneeds)
