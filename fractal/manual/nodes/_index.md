---
name: nodes
desc: |
  The node canon: the authoring rules every future NODE.md inherits
  (node_authoring), the commissioning taxonomy (node_types), the step
  doctrine (steps), the verifier charter (verify), the per-role
  charters and step canons (area_manager, crew, scout, steward), the
  scout fan-out skill (workflow), and the codex agent instructions
  (codex_math_instructions); the deployable files are the templates
  under nodes/.
tags: []
sources: []
created: 2026-07-23T16:01:34Z
updated: 2026-09-05T00:43:44Z
---

# nodes

[[_index|..]]

[[nodes/area_manager|area_manager]]: The area-manager charter: how an area of
the corpus is reorganized without losing mathematical content — cluster shape,
cap pricing, verifier ceremony, tools contract, losslessness, and the tooling
friction every scribe must know. Calibrated by a landed exemplar
(`collatz/theory/spine_potential/`).

[[nodes/codex_math_instructions|codex_math_instructions]]: The codex system
layer — the replacement base prompt every step gpt-5.6-sol crews (the crew
ATTACK, the scout EXPERIMENT, and the steward EXECUTE) runs under via
model_instructions_file. Every template under fractal/nodes/ carries the
deployed file byte-for-byte as agents/codex/math_prompt.md beside the
config.toml that names it (key above the first [section] header); fractal
deploys both into the node's .codex/ at init; codex fails closed if absent.

[[nodes/crew/_index|crew/]]: The crew step-prompt canon, 00-PREPARE through
08-COMMIT: the single attack-role profile for every crew node, root to leaf. The
loop is fixed — nine steps, fixed pins, MANAGE required unless leaf as the one
structural condition. Each page is the doctrine of one step file of the crew
template, fractal/nodes/crew/steps/.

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
(00-PREPARE through 06-COMMIT) whose deployed step files are the scout
template's (fractal/nodes/scout/steps/), plus the design that binds them — one
persistent scout per managing crew node, depth over polish, width from fan-out,
the whole-iteration tranche.

[[nodes/steps|steps]]: The step-structure doctrine: what a step list is and the
attached/detached distinction with PREPARE as its worked example, the fixed
nine-step crew loop with its one structural condition, the attack, altitude, and
proportionality invariants, the reserve-exit wind-down filing protocol, the
literature license, the cache-optimality rationale for the pin layout, and the
respect doctrine that governs the crew.

[[nodes/steward/_index|steward/]]: The steward type — the one template for every
non-crew, non-scout node: five canonical step files (PREPARE, PLAN, EXECUTE
detached on gpt-5.6-sol at max, AUDIT attached, COMMIT) deployed from one
template per commissioning profile (fractal/nodes/steward_verify, _kernel,
_compute, _general) with the profile's procedures fixed in source and the charge
rendered from commission inputs. AUDIT is mandatory on every steward; PREPARE is
always present, its behavior the profile's.

[[nodes/verify|verify]]: Commissioning independent verification with Fractal:
frozen seeds, subscriptions and inbox boundaries, deployment checks, local
runtime records, and transport of durable mathematical reports for grading.

[[nodes/workflow|workflow]]: The scout fan-out skill — the seed surface at
$NODE_DIR/skills/workflow/ whose SKILL.md owns how SURVEY launches its priced
width of opus-pinned ultracode agents and where the run is recorded. The
deployed file is the scout template's
fractal/nodes/scout/skills/workflow/SKILL.md, seeded by fractal at node init and
proved by node diff.

***

Reference for selecting, commissioning, operating, and changing the node
families. The actual deployable source is `fractal/nodes/`; these pages preserve
its rationale, contracts, and useful step-specific procedures. Shared corpus
rules live in the repository guidance, especially
[anatomy](../../../wiki/anatomy.md) and
[verification](../../../wiki/verification.md).

Start with [[nodes/node_types|node types]] for role selection,
[[nodes/node_authoring|node authoring]] for template maintenance, and
[[nodes/steps|steps]] for the loop's design. Crew, scout, and steward subpages
explain individual steps without duplicating the authoritative prompt bytes.
