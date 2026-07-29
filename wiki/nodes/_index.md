---
name: nodes
desc: |
  The node canon: the authoring rules every future NODE.md inherits
  (node_authoring), the commissioning taxonomy (node_types), the step
  doctrine (steps), the verifier charter (verify), the per-role
  charters and step canons (area_manager, crew, scout, steward), the
  scout fan-out skill (workflow), and the fenced agent instructions
  (codex_math_instructions).
tags: []
sources: []
created: 2026-07-23T16:01:34Z
updated: 2026-07-29T07:27:24Z
---

# nodes

[[_index|..]]

[[nodes/area_manager|area_manager]]: The area-manager charter: how an area of
the old corpus is rewritten into math/ — cluster shape, cap pricing, verifier
ceremony, tools contract, losslessness, and the tooling friction every scribe
must know. Calibrated by a landed exemplar (`math/spine_potential/`).

[[nodes/codex_math_instructions|codex_math_instructions]]: The codex system
layer — the replacement base prompt every step gpt-5.6-sol crews (the crew
ATTACK, the scout EXPERIMENT, and the steward EXECUTE) runs under via
model_instructions_file. The fenced block is the deployed file, byte-for-byte:
extract it verbatim to the node's .codex/math_prompt.md, named by config.toml
with the key above the first [section] header; children receive it through
fractal's seeding; codex fails closed if absent.

[[nodes/crew/_index|crew/]]: The crew step-prompt canon, 00-PREPARE through
08-COMMIT: the single attack-role profile for every crew node, root to leaf. The
loop is fixed — nine steps, fixed pins, MANAGE required unless leaf as the one
structural condition. Each page's fenced block is the deployed step file,
extracted verbatim per node_types.

[[nodes/node_authoring|node_authoring]]: The node-authoring canon: what every
NODE.md commissioned on this corpus must contain — the binding-context preamble
and compact seed block, seed morale, the corpus rules restated for nodes,
decomposition and envelopes, commissioning defaults, operator discipline,
wind-down, and the role-charter pattern. For every campaign.

[[nodes/node_types|node_types]]: The corpus's node-type charter: the inventory
of the two core node types (crew, scout) and the steward template with its four
profiles (verify, kernel, compute, general), each type's step inventory with
agent/model pins and its deployment, config, and seeding rules. It closes the
propagation recursion: an operator stands up the root from here, and every node
seeds its own children from the corpus alone.

[[nodes/scout/_index|scout/]]: The scout step canon: the seven step prompts
(00-PREPARE through 06-COMMIT) whose fenced blocks are the deployed step files,
plus the design that binds them — one persistent scout per managing crew node,
depth over polish, width from fan-out, the whole-iteration tranche.

[[nodes/steps|steps]]: The step-structure doctrine: what a step list is and the
attached/detached distinction with PREPARE as its worked example, the fixed
nine-step crew loop with its one structural condition, the attack, altitude, and
proportionality invariants, the reserve-exit wind-down filing protocol, the
literature license, the cache-optimality rationale for the pin layout, and the
respect doctrine that governs the crew.

[[nodes/steward/_index|steward/]]: The steward type — the one template for every
non-crew, non-scout node: five canonical step fences (PREPARE, PLAN, EXECUTE
detached on gpt-5.6-sol at max, AUDIT attached, COMMIT) deployed byte-exact with
four named slots fixed by commissioning profile (verify, kernel, compute,
general). AUDIT is mandatory on every steward; PREPARE is always present, its
behavior the profile's.

[[nodes/verify|verify]]: The verify charter: how a fresh-context verifier is
commissioned, seeded, priced, and graded — the only road to tier 1. Seed
contents and exclusions, subscription independence, the report contract, the
grading flow on the claim card, vehicle isolation, and the audit checklist of
canonical failure modes.

[[nodes/workflow|workflow]]: The scout fan-out skill — the seed surface at
$NODE_DIR/skills/workflow/ whose SKILL.md owns how SURVEY launches its priced
width of opus-pinned ultracode agents and where the run is recorded. The fenced
block is the deployed file, byte-for-byte: the root's copy is installed at
operator stand-up, and each scout's copy is placed by its spawner between node
init and node start.

***

The pages here are role charters, not node instances: a charter binds every node
of its type, and its friction lists are updated by the nodes that hit the
friction.
