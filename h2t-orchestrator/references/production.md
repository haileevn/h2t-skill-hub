# Production, security and release pack

## Security review
- Inventory public endpoints, secrets, privileged roles, external callbacks and trust boundaries. Check authentication, object-level authorization, input schemas, rate limits and CSRF where applicable. Use parameterized queries and safe output encoding. Validate uploaded file type, size and storage permissions; prevent unsafe remote URL fetches.
- Verify webhook signatures on raw request bodies where required; protect against replay and duplicate processing. Keep tokens server-side, redact logs, and use least-privilege credentials. Do not print environment values or copy production data to test environments.
- Review dependency changes and lockfile. Run available vulnerability checks; distinguish confirmed vulnerabilities from scanner warnings. Do not automatically force major upgrades.

## Docker / Coolify
- Inspect existing deployment contract before changing ports, paths, services or domains. Prefer reproducible locked dependencies and multi-stage builds where appropriate. Run as non-root when compatible, avoid secrets in build layers and images, and expose only necessary ports.
- Document required env names, persistent volumes, database connectivity, migrations and health/readiness endpoints. Avoid assuming localhost connects separate containers. Verify build, startup, health, graceful shutdown and persistence locally if tooling exists.
- Separate staging and production. Plan backward-compatible migrations, backup and restore verification before irreversible changes. Record previous image tag/digest and rollback command suited to actual infrastructure. Do not claim rollback works until tested.
- Cloudflare: preserve DNS/TLS and proxy settings, distinguish cacheable assets from authenticated responses, avoid caching private data. Do not change DNS or deploy production without authorization.

## Release gate
1. Record baseline commit, intended scope and acceptance criteria.
2. Check diff, tests, build, security, migration and deployment readiness as applicable.
3. Mark every check PASS / FAIL / NOT RUN with command or observation. Block release recommendation for unresolved critical security, data-loss or broken core flows. Document exceptions explicitly.
4. Prepare changelog, migration notes, environment changes and rollback steps. Do not invent a version or tag unless requested; propose it first. Never push, tag or deploy without scope authorization.
