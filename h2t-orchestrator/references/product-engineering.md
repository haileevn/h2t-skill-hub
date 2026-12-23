# Product engineering packs

## SaaS / Digital Store
- Map tenant, user, membership and role before implementing endpoints. Derive tenant context from verified identity, not a client parameter alone. Enforce authorization in service and database boundaries; test cross-tenant access and revoked membership.
- For PostgreSQL use constraints, transactional migrations and indexed foreign keys where justified by queries. Test concurrent updates and migration compatibility. Use RLS where the chosen architecture requires it; test policies using actual non-admin roles.
- For billing and wallet use integer minor units, immutable ledger entries, unique provider event IDs and atomic balance updates. Verify payment signatures and amount/currency server-side. Handle duplicate, delayed and out-of-order notifications. Never store card data unnecessarily.
- Separate inventory reservation, payment, fulfillment and refund states. Respect vendor licenses and authorized distribution. Audit privileged operations without recording secrets.

## Garden / ESP IoT
- Separate device identity and ownership from user identity. Use per-device revocable credentials; authenticate pairing, command and telemetry topics. Reject cross-tenant subscriptions.
- Define firmware states: boot safe, connected, offline, watering, fault and manual override. Default actuator to safe off after reboot or uncertain state. Bound valve run time locally; never depend on cloud timers to shut off water. Use calibrated sensor ranges, stale reading detection and hysteresis.
- Support offline schedules only with valid local time and explicit safe bounds; deduplicate commands with IDs and expiry. Reconnect with backoff; report last seen, firmware version and command acknowledgment. Test loss of Wi-Fi, sensor failure, brownout and stuck actuator; distinguish simulation from hardware validation.
- OTA: verify image authenticity and compatibility, support rollback where available, avoid updating during watering. Do not expose live devices to experimental commands without permission.

## Motion Studio / Design Engineering
- Read motion.md and existing renderer code. Separate timeline model, scene state, preview renderer and export pipeline. Keep seeded effects deterministic where reproducibility matters.
- Use native CSS or SVG for simple effects, GSAP for coordinated timelines, WebGL for genuinely GPU-driven scenes. Track resource ownership; dispose textures, buffers, shaders, listeners and RAF callbacks. Handle context loss and reduced motion.
- Verify canvas scaling, transparency, aspect ratio and export frame timing. Benchmark representative devices; report measured frame times, not guessed FPS. Cap pixel ratio or particle counts adaptively if needed.
- Maintain unique H2T signature collections; record accepted design decisions per project DESIGN.md only when user has approved them.

## Arcade
- Separate fixed-step game simulation from rendering; cap catch-up after hidden-tab pauses. Support keyboard and touch input, cancellation and focus restoration. Test pause/resume, game over, restart, resize and resource cleanup.
- Keep scores authoritative server-side if rewards or leaderboards matter; validate submissions and rate limit. Use licensed assets and accessible controls. Avoid unrequested gambling mechanics.

## Education / Be On Tap
- Specify grade, topic and difficulty before generating exercises; validate solutions independently. Avoid collecting unnecessary child data. Use readable Vietnamese, printable layout, keyboard access and supportive feedback. Test answer validation, retry, progress and printing.

## Restaurant
- Model order states and explicit kitchen checklist per order. Preserve price snapshots, quantities and due times; schedule reminders with deduplication and timezone awareness. Test partial fulfillment, amendments, cancellation and deposit reconciliation. Separate customer details from kitchen-only views. Keep payment confirmation server-side.
