# Design provenance

Research reviewed 2026-12-18. These are design references, not dependencies, endorsements, or code copied into this skill. The implementation is original prose under the repository's Apache-2.0 license.

- [Cursor workflow-from-chats](https://github.com/cursor/plugins/blob/main/cursor-team-kit/skills/workflow-from-chats/SKILL.md): directly relevant to extracting transferable preferences from conversations and selecting the artifact type. Our design additionally distinguishes independent task episodes from repeated mentions, scopes authorisation, requires counterexamples and separates effectiveness from preference evidence.
- [AltrinaAI skill-miner](https://github.com/AltrinaAI/skill-miner): useful gate combining repeated work with a reason to improve it, and checking the installed portfolio before creating more. We do not adopt its transcript crawling, model extraction pipeline or automatic writing.
- [ckorhonen reflect](https://github.com/ckorhonen/reflect): portfolio-level reflection, feedback and pruning; read the README's testing and safety model. Ours has no automatic modifications or background hooks.
- [SkillMiner (Charansripadi)](https://github.com/Charansripadi/skillminer): paired before/after validation, privacy checks and explicit uncertainty in small pilots. Its reported demo is not independent proof of effectiveness or evidence for our implementation.
- [Anthropic skill-creator, pinned source](https://github.com/anthropics/skills/blob/b0cbd3df1533b396d281a6886d5132f623393a9c/skills/skill-creator/SKILL.md): iterative drafting, comparison with baseline and testing trigger descriptions. Our protocol is vendor-independent and requires authorisation before runs.

No upstream text, scripts or bundled assets were imported, and no upstream licensing grant is assumed for derivative content. Consult the upstream terms before incorporating actual source material in a later revision.
