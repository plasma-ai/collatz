---
name: nodes/codex_math_instructions
desc: |
  The codex system layer — the replacement base prompt every step gpt-5.6-sol
  crews (the crew ATTACK, the scout EXPERIMENT, and the steward EXECUTE) runs under via
  model_instructions_file. Every template under fractal/nodes/ carries the deployed
  file byte-for-byte as agents/codex/math_prompt.md beside the config.toml
  that names it (key above the first [section] header); fractal deploys both
  into the node's .codex/ at init; codex fails closed if absent.
tags: []
sources: []
created: 2026-07-24T21:10:03Z
updated: 2026-07-24T21:10:03Z
---

# nodes/codex_math_instructions

The deployed bytes of the codex base-prompt replacement are
`agents/codex/math_prompt.md` in every template under `fractal/nodes/` — six
identical copies, generated together, deployed into each node's `.codex/` beside
the `config.toml` that names them ([[nodes/node_types|node_types]], Codex
instructions staging) — never edited except by sponsor-ruled revision, and kept
out of the repository's formatters. This page is their doctrine; deployment and
verification recipes live in [[nodes/node_types|node_types]].
