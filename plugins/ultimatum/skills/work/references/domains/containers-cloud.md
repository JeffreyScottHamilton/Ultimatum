# Containers, clusters and delivery

Read when the work is about Docker, Kubernetes, deployment strategy, dev environments, monitoring boards, or Uncloud. Terraform and migrations: `../data-and-infra.md` §4. Deploying needs the user's yes each time: `../release.md`.

## Docker

- Multi-stage build: dependencies first, then source. Pin the base image; run as a non-root user; keep `.dockerignore` current.
- One process per container, `exec` form `CMD`, handle `SIGTERM`, write logs to stdout, add a health check.
- Secrets come in at run time or as build secrets, never `ARG`, `ENV` or a copied `.env`.
- Compose is for local work: named volumes for data, `depends_on` with a health condition, ports bound to `127.0.0.1` unless others need them.

## Kubernetes

- Every container has requests, a memory limit, readiness and (carefully) liveness probes. Liveness must not depend on the database.
- Non-root, read-only root file system, no extra capabilities, its own service account, and a default-deny network policy.
- More than one replica needs a disruption budget and spread. Scale on a measured signal.
- Secrets are only encoded by default; use the cluster's encryption or an outside manager.
- Debug in this order: `kubectl get`, `describe` (events), `logs --previous`, `top`, then an ephemeral debug container. State the context and namespace in every command, and only read unless the user approved a change.

## Rollout

- Rolling is the default; blue-green for instant return; canary when traffic is large enough to show a problem.
- Old and new versions run together, so schema and API changes stay compatible both ways.
- Before release name the signals, limits, watch time and rollback command. Afterwards compare errors, latency and the main user action with the version before. Stop at the first broken limit.

## Look at your own site from outside

Only for a domain the user owns, and only with normal, passive requests: certificate and redirect, security headers, cookie flags, cross-origin rules, exposed files such as source maps, DNS and email records. No scanning, guessing or sign-in attempts. Report what was seen and what could not be judged from outside.

## Boards and alerts

Start from the questions: is it working for users (rate, errors, duration), and what is full (use, saturation, errors). Show units, the usual range and deploy marks. Alert on user pain with a link to what to do; a board nobody acts on is removed.

## Repeatable environments

- Flox or Nix: commit the manifest and lock, keep per-user setup out of it, and verify in a clean shell.
- PM2: an ecosystem file with names, working folders and log paths; check ports first.
- Uncloud: machines are equal peers joined by WireGuard, services deploy from Compose files with `uc deploy`, and Caddy settings go through its own extension fields, never the generated file. Check placement and volumes before removing a machine, because named volumes stay on one host.
- Generated project platforms: the generator must give the same output for the same input, and be tested by building what it makes.
