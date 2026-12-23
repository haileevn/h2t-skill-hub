# Execution modes and evidence
Choose the lightest suitable mode; user instructions override mode selection within safety constraints.

| Mode | Trigger | Workflow |
|---|---|---|
| Quick Fix | Small isolated bug | Reproduce, minimal patch, focused regression, diff |
| Feature | New feature | Acceptance criteria, plan, vertical slice, tests, review |
| Design Polish | UI refinement | Inspect baseline, select references, implement, browser checks |
| Audit | Review request | Read-only findings ranked by impact; no edits unless authorized |
| Release | Build/package request | Production pack, build, artifact verification, rollback notes |

## Skill selection
Pick one lead workflow and at most the specialists needed for the current stage; add others only with a concrete reason. Read exact installed instructions. Do not recursively load every source or treat repository descriptions as installed skills. Reuse project conventions over generic advice. For unfamiliar APIs inspect official docs or installed version before editing.

## Evidence report
- Scope and decisions: what changed and why.
- Skills: actual skill files read; missing or conflicting skills.
- Files: changed paths and any generated artifact.
- Checks: command, exit status or observed result, PASS/FAIL/NOT RUN.
- Risks: remaining bugs, security concerns, unverified hardware or browser behavior.
- Release: readiness, migration, backup and rollback notes where applicable.

## Examples
- Garden valve bug: Quick Fix + IoT pack; reproduce disconnect, test local shutoff and stale commands; report hardware checks not run.
- Motion Studio shader collection: Feature + Design Polish; use motion and product packs, test preview/export, repeated mounting and context loss.
- Store release: Release + SaaS and production packs; test duplicate webhook and tenant denial, then verify container startup. Do not deploy implicitly.

For ongoing tasks, use the project-intelligence reference before implementation and update the handoff only if within scope. Audit mode remains read-only, including memory files.
