# DevOps Workflow

1. Create a feature branch for each change.
2. Run `npm install` and start the relevant application locally.
3. Exercise health and CRUD endpoints with curl or Postman.
4. Review code, validate configuration and keep secrets out of Git.
5. Commit with a descriptive message and push to GitHub.
6. For a production pipeline, add CI jobs for linting, tests, dependency audit and build.
7. Build immutable container images, scan them and deploy via a controlled environment.
8. Monitor health, latency, error rate and resource usage; maintain rollback capability.

Suggested future improvements: Dockerfiles and Compose, automated tests, OpenAPI specs, environment-based service URLs, database adapters and GitHub Actions CI.
