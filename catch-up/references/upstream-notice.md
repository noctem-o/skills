# Upstream attribution

Inspired by Lauren Tan (poteto)'s pstack in cursor/plugins, inspected 2026-12-18:
- https://github.com/cursor/plugins/blob/main/pstack/skills/recall/SKILL.md
- https://github.com/cursor/plugins/blob/main/pstack/skills/why/SKILL.md
- https://github.com/cursor/plugins/blob/main/pstack/LICENSE

The pstack directory has an MIT licence (Copyright (c) 2026 Lauren Tan). See the retained licence in this skill. The mutable main branch was inspected; an immutable upstream commit was not established. This is a rewritten adaptation, not a Cursor plugin or an official upstream release.

Retained concepts: scoped retrieval across conversation history and shared records, independent checking of current artifact state, concise brief, historical decision evidence and explicit inference/unknowns.
Changes: strict no-side-effect contract, model/host independence, no transcript path assumptions or delegated investigations, revision- and scope-aware comparisons, distinct validation/acceptance dimensions, contradiction preservation, structured handoff and synthetic regression tests.
