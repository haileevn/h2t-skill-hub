# H2T Skill Hub v2.0 — local edition
Requires Python 3.9+; no third-party packages. From the installed orchestrator directory:

```
python3 scripts/hub.py inventory
python3 scripts/hub.py lock > h2t-lock.json
python3 scripts/hub.py compare h2t-lock.json
python3 scripts/hub.py gate assets/quality-report.example.json
python3 scripts/hub.py serve
```
Open http://127.0.0.1:8765. Search actual skills and filter potential duplicates or invalid entrypoints. Refresh the page after updating skills. Export inventory JSON through the provided link. For project skills pass --root /absolute/path/to/project/.agents/skills before the subcommand (repeatable). The local server is read-only and loopback only; stop with Ctrl+C. Do not publish via Coolify, reverse proxy or tunnel: no authentication. It does not install skills, store credentials, execute tests, schedule jobs or connect to live MCP services. Production Skill Hub would need authenticated users, tenant isolation, audited jobs and explicit permission controls.
