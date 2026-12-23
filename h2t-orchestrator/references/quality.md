# Quality gates
Use relevant checks only; record PASS, FAIL or NOT RUN with evidence.
- Baseline: inspect git diff/status, lockfiles and project scripts. Avoid unrelated formatting churn.
- Code: run existing lint, typecheck, focused unit tests and production build; add regression tests for changed behavior. Do not delete failing tests to pass.
- UI: inspect actual pages at mobile and desktop widths; verify keyboard navigation, visible focus, contrast, loading/empty/error/success states, Vietnamese text and reduced motion. Compare to product identity, not a universal template. Capture screenshots if browser available.
- Motion: cleanup listeners, RAF, timelines, WebGL resources; test repeated mount/unmount and fallback when GPU unavailable. Prefer transforms and opacity when appropriate.
- Backend: validate inputs, least privilege, server-side authorization, cross-tenant denial, secret redaction, bounded retries, idempotent webhooks and safe migration/rollback. Never treat client payment success as proof of settlement.
- Deployment: verify Docker build or existing equivalent, health checks, environment variable names (not values), persistence, backup and rollback plan. No production changes without permission.
- Report actual commands and failures; identify unverified dependencies and residual risks.

- Interaction polish: test rapid repeated clicks, reversed transitions, keyboard input, touch scrolling, long/empty data and layout stability on slow loads. Verify reduced motion and preserve focus. Use actual browser evidence; do not claim a frame rate without measurement.

- v1.2: use the domain-specific failure cases in product-engineering.md and release gates in production.md. Distinguish simulation, local integration tests, staging and real hardware. Critical security or data-loss defects block a release recommendation.
