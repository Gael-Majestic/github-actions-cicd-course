# Lesson 08 · Continuous delivery and releases

**Workflows:** [`.github/workflows/08-delivery.yml`](../.github/workflows/08-delivery.yml) ·
[`.github/workflows/08-release.yml`](../.github/workflows/08-release.yml)

## CI, delivery, deployment

- **Continuous integration:** every change is built and tested (lessons 02–06).
- **Continuous delivery:** every change that passes produces a **deployable artefact**, ready to release.
- **Continuous deployment:** every such change is also deployed automatically.

## The delivery workflow, step by step

```text
image ──► deploy-staging          docs ──► pages
```

1. **Build the container image once** with Buildx and `load: true`, so it exists on the runner without
   being published. The `type=gha` cache stores image layers in the Actions cache between runs.
2. **Test the image, not just the code:** run the container with real input and check its output.
3. **Publish only from `main`.** `docker/login-action` logs in to GHCR with the job's `GITHUB_TOKEN`
   (permission `packages: write`), so no password is stored. Pull requests build and test but never
   publish.
4. **Tag the image** with `docker/metadata-action`: the short commit SHA (immutable, traceable to the
   exact code) and the branch name.
5. **Deploy to an environment.** `environment: staging` records a deployment on the repository's page.
   In repository settings, an environment can require a reviewer's approval, restrict which branches
   may deploy, and hold its own secrets. A production job would add `environment: production` with a
   required reviewer. Here the deployment itself is simulated so the lesson needs no cloud account.
6. **Publish a website with GitHub Pages:** the `docs` job builds an HTML coverage report and uploads it
   with `upload-pages-artifact`; the `pages` job deploys it with `deploy-pages`. Pages verifies the
   deployment with an OIDC token (`id-token: write`, lesson 07).

### Turning on the Pages deployment

The `pages` job runs only when the repository variable `PAGES_ENABLED` is `true`:

1. Settings > Pages > Build and deployment > Source: **GitHub Actions**.
2. Settings > Secrets and variables > Actions > **Variables** > New repository variable:
   `PAGES_ENABLED` = `true`.

The `vars` context reads repository and organisation variables: settings that are not secret.
GitHub Pages for private repositories requires a paid plan; for public repositories it is free.

## The release workflow

Triggered by pushing a version tag:

```bash
git tag v1.0.0
git push origin v1.0.0
```

1. **Check the tag against the code:** the job fails if `v1.0.0` does not match `version = "1.0.0"` in
   `pyproject.toml`, so a release can never mislabel its contents.
2. **Test, then build** the wheel and source archive.
3. **Publish a versioned image** (`1.0.0` and `1.0`, from `type=semver` patterns).
4. **Create the GitHub Release** with `gh release create`, attaching the built files and generating
   release notes from the commits and pull requests since the previous tag (`permissions: contents:
   write`).

## Official documentation

- [Publishing Docker images](https://docs.github.com/en/actions/use-cases-and-examples/publishing-packages/publishing-docker-images)
- [Working with the Container registry](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)
- [Managing environments for deployment](https://docs.github.com/en/actions/managing-workflow-runs-and-deployments/managing-deployments/managing-environments-for-deployment)
- [Using custom workflows with GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
- [Variables](https://docs.github.com/en/actions/writing-workflows/choosing-what-your-workflow-does/store-information-in-variables)
- [About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- Docker: [build cache with GitHub Actions](https://docs.docker.com/build/ci/github-actions/cache/)
