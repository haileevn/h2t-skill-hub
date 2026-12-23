# Emil design engineering routing
Upstream: https://github.com/emilkowalski/skills (README reviewed). Load only installed relevant skills; no automatic install.

- Lead with H2T Design System, project DESIGN.md, Awesome Design MD references and Unslop; apply emil-design-eng as an interaction-quality lens, not a replacement brand.
- New motion: animate; choreograph for coordinated elements; gestures for direct manipulation. Use GSAP only if justified by timeline or choreography complexity; retain existing libraries. Use animate-expo only for Expo/React Native.
- Audit: find-animation-opportunities or improve-animations, then review-animations and remove-animations. Prefer no motion for frequent actions when it adds latency.
- Runtime: animation-performance, interrupt-ui, fix-layout-shift; test interrupted and reversed motion, cleanup, reduced-motion preferences and layout stability.
- Mobile: mobile-native and gestures; check safe areas, keyboard, scroll and touch targets.
- Design exploration: ui-research or prototype only when scope warrants; pick-ui-library only when current stack lacks required capabilities. ask-sonner only for Sonner.
- Stress-test with break-ui; cover Vietnamese diacritics, long labels, large counts and empty/error states.
- Use learn-taste only to capture actual user-approved design corrections into project DESIGN.md. Preserve existing rules, avoid recording secrets or globalizing project-specific choices. Report any doc changes.
- Use ask-emil for ambiguous specialist routing, animation-vocabulary for precise motion descriptions. apple-design provides principles, not a mandate to imitate Apple's visual identity.

Quality gate: run relevant browser/Playwright checks, report actual evidence and skipped checks. No blanket animation or fixed timing across products.
