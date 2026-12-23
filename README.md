# H2T Skill Hub 2.0.1 — Server Edition

Read-only dashboard for bundled H2T Orchestrator. Includes the original v2.0 skill and CLI. This server does not scan your Mac, install skills, run agents or expose MCP. No host filesystem mounts are needed.

## Coolify

Create a private GitHub repository and push this directory. Create a new application from that repository using the Dockerfile build pack, branch main, base directory /, Dockerfile /Dockerfile, port 8080. Set `H2T_HUB_USER=admin` and a unique random `H2T_HUB_PASSWORD` (at least 24 characters) as runtime secrets. Use `openssl rand -hex 32` locally to generate the password. Configure an HTTPS domain (e.g. https://skills.h2t.dev if owned and DNS configured); never expose the application over plain HTTP or directly publish port 8080 to the internet. Configure health check GET /healthz, status 200. Deploy and confirm anonymous requests to / and /inventory.json return 401, authenticated requests return 200. Use Coolify's proxy and restrict network access as appropriate. Basic auth is a minimal single-user protection, not full production identity management; add upstream rate limiting or access gateway before public exposure. No default password. No secrets in Git.

## Local test

Set the runtime env variables, run `python3 server.py`, access http://localhost:8080 on a trusted local network only (binds all interfaces). For original loopback-only hub, use `python3 h2t-orchestrator/scripts/hub.py serve`.

## GitHub

Create repository `h2t-skill-hub` (private recommended), then from this directory: `git init -b main`, `git add .`, `git commit -m 'H2T Skill Hub 2.0.1'`, `git remote add origin https://github.com/haileevn/h2t-skill-hub.git`, `git push -u origin main`. Review source and third-party license terms before public release.
