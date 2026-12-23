# H2T Multi-Agent Engineering v1.4

## Dispatch
- Quick Fix: one developer, focused regression; no team ceremony.
- Feature: lead + developer; add architect for cross-module changes, designer for UI, reviewer/tester for meaningful risks.
- Design Polish: designer + developer + visual reviewer; use H2T design hierarchy, Unslop, Awesome Design MD and Emil skills. Preserve identity, reduced motion and keyboard/touch behavior.
- Audit: read-only specialists, independent findings, no patches until authorized.
- Release: tester, security reviewer and DevOps as appropriate; lead verifies final integrated build. Deployment needs explicit approval.

## Role contracts
| Role | Owns | Returns |
|---|---|---|
| Lead | Scope, task graph, integration, final decision | Acceptance criteria, consolidated diff and evidence |
| Architect | Interfaces, data model, tradeoffs | Plan, invariants, compatibility and migration risks |
| Designer | Product-specific UI and motion | Design rationale, states, responsive and accessibility criteria |
| Developer | Assigned implementation paths | Patch, tests, assumptions and unresolved issues |
| Tester | Independent verification | Reproduction, commands, exit codes, coverage gaps |
| Security reviewer | Auth, tenant boundaries, secrets, payments, dependency risks | Findings with severity, evidence and remediation |
| DevOps | Build, container, staging and rollback readiness | Build evidence, deployment plan, required approvals |

Roles are responsibilities, not a promise of separate models or independent agents. Do not claim independent verification when the same agent performed every role.

## Execution protocol
1. Read applicable AGENTS.md and project intelligence; inspect git status, current branch and baseline checks. Never stash/reset unrelated user edits.
2. Define observable acceptance criteria and a dependency graph. Assign stable task IDs, explicit file ownership, allowed operations, interfaces and verification commands. Keep tasks small; avoid duplicate analysis.
3. Discover available delegation capabilities from the runtime. If unavailable or disallowed, use sequential mode. Do not fabricate tool names or launch arbitrary CLI processes to simulate agent support. Do not alter model/provider settings.
4. Parallelize only independent tasks. Use separate authorized worktrees/branches for overlapping implementation contexts; if isolation is unavailable, serialize edits. Read-only reviews may share a fixed commit or diff. A single integrator owns shared files, lockfiles, schemas and migrations. Never assume a worktree includes uncommitted user changes.
5. Send each worker the minimum context, relevant installed skills, task contract, baseline revision and restrictions. No secrets, production credentials or unrelated personal data. Workers may not expand scope, install packages, push, deploy or mutate external services without authorization.
6. Require a handoff per task: changed paths, diff or commit reference, tests actually run, outcomes, blockers and remaining risks. Mark dependencies blocked when a prerequisite fails. Do not blindly trust a worker's claims; inspect its output and rerun relevant checks.
7. Integrate in dependency order; inspect conflicts and semantic regressions. Never force-push, overwrite user edits or silently resolve incompatible architecture changes. Reassign conflicts to one owner. Use bounded retries (normally two focused attempts) and report remaining blockers.
8. Review the integrated tree, not separate successful patches. For risky features use a reviewer who did not implement them when possible. Fix confirmed issues, rerun impacted checks, and record actual results. Block release-ready status on unresolved critical/high issues or mandatory unrun checks. Mark unknowns explicitly.
9. Update authorized project memory and handoff; report role execution mode, worker outputs verified, residual risks and rollback plan. Do not claim deployment or background work.

## Example: Garden scheduled irrigation
Architect defines schedule and offline safety; developer implements API and firmware paths with a clear contract; tester simulates stale commands, lost Wi-Fi and max runtime; security reviewer checks cross-tenant device access. Integrator checks compatibility across firmware and backend. Mark physical valve tests NOT RUN unless actually performed on authorized hardware.

## Example: Motion Studio collection
Designer specifies animation states and reduced-motion variant; developer owns shader and preview; tester checks context loss, repeated mounting, export and mobile behavior; integrator reviews browser evidence and build. Do not mark GPU performance verified without measurement.
