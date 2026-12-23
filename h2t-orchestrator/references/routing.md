# Routing matrix
| Task | Lead | Specialists / review |
|---|---|---|
| New feature or architecture | Superpowers | Matt Pocock selected TDD/architecture skills; Ponytail review |
| Bug | Superpowers systematic debugging or Matt Pocock diagnosing bugs (choose one) | Regression test; Ponytail only for necessary simplification |
| Web/UI creation or polish | H2T Design System + Unslop + project DESIGN.md | UI UX Pro Max, Frontend Design; Web Design Guidelines audit |
| Motion, icons, shader UI | H2T design workflow | Emil design/animation guidance, GSAP for implementation where appropriate; existing WebGL stack for shaders |
| UI interaction polish | Emil design engineering | mobile-native, gestures, break-ui, interrupt-ui, fix-layout-shift as relevant |
| Browser regression | Playwright Skill | Agent Browser for interactive inspection, screenshots and console |
| Next.js | Next Best Practices | Existing framework version and official docs; do not migrate automatically |
| PostgreSQL / multi-tenant SaaS | Supabase Postgres Best Practices | TDD, authorization, migration and tenant isolation checks |
| Cloudflare | Cloudflare Skills | Existing Docker/Coolify deployment rules; no forced platform migration |
| Agent integrations | MCP Builder | Validate auth, scopes, schemas, timeouts and side effects |
| n8n automation | n8n Skills | Idempotency, error branches, retries, secret credentials |
| Unknown specialization | Find Skills | Research only, review source before installation |

## Product profiles
- Motion Studio: purposeful GSAP, SVG/WebGL rendering, Nagi signature, frame budget, GPU cleanup, export fidelity.
- Garden / ESP IoT: device ownership, offline operation, safe valve limits, MQTT reconnect, sensor validation, device identity and tenant isolation.
- Cơm Tấm Ông Mập: order state, kitchen readiness, date-based reminders, idempotent QR reconciliation, touch-friendly UI.
- Bé Ôn Tập: age-appropriate Vietnamese content, printable worksheets, accessible controls, verified answer keys.
- Arcade: input responsiveness, game loop cleanup, pause/resume and asset licensing.
- Digital Store: stock reservation, role permissions, payment reconciliation and lawful licensed delivery.
- Huyền học: distinct visual atmosphere; clearly label interpretive content, avoid presenting readings as scientific fact.
- Code Manager: preserve worktrees and uncommitted changes; never run destructive git commands automatically.

## v1.2 domain routing
For product-specific implementation use product-engineering.md; for Docker, Coolify, security or release use production.md. Use execution.md to choose Quick Fix, Feature, Design Polish, Audit or Release. Keep all v1.1 specialist routes.

## v1.5 gateway routing
MCP discovery, cross-project integration or gateway implementation: read mcp-gateway.md; use MCP Builder for protocol implementation, Security Reviewer for identity/scopes, QA for contract and isolation tests, DevOps for staging only. Start with a narrow read-only pilot. The example registry is a design artifact, not live configuration.
