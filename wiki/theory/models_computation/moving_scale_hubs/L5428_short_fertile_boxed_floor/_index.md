---
name: theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor
title: "A constructive boxed floor with fertile inputs and short depth"
desc: "The retained rational predecessor certificate constructs an odd fertile subset with logarithmic odd depth and no compression logarithm."
id: "L5428"
statement: "Let theta=41/64 and c=236623599/222935164968095780060. For every positive fertile odd integer b and X>=64b, at least c(X/b)^theta distinct fertile odd integers n reach b with the whole path at most X and at most 1+ceil(32 log_2 X) odd-to-odd edges. With C0=2^40, B0=9330 and X=(A/2-1)/C0>=64b, the selected-support code gives at least (c/B0)(X/b)^theta distinct supported lower entrances across heights A and 2A, whose odd parts reach b below A/2 in at most 6+ceil(32 log_2 X) odd edges."
status: "proved"
tier: 0
lean: Collatz.L5428.claim
depends_on: ["L149", "L5412", "L5416", "L40", "L52", "L5405", "L5413"]
created: "2026-10-26T23:10:49Z"
updated: 2026-11-23T20:33:20Z
---

# A constructive boxed floor with fertile inputs and short depth

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_proof|_proof]]: The retained rational predecessor certificate constructs an odd fertile subset with logarithmic odd depth and no compression logarithm.

***

The [[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|retained boxed certificate]]
is used at its existing author-recorded standing. Its construction can retain
only fertile odd inputs from the outset. Consequently the
[[theory/models_computation/moving_scale_hubs/L5412_selected_leaf_floor/_index|finite selected-source code]]
loses only its finite word multiplicity; the preliminary compression of arbitrary
integers is unnecessary. The
[[theory/models_computation/moving_scale_hubs/L5416_unit_entrance_cap/_index|two-height support injection]]
then applies unchanged.

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L5428.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); its proof uses the Lean
declarations of L149, L5412 and L5416. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the card stays author-recorded (tier 0).

This is an existence theorem for a constructed subset. It does not assert that
every boxed predecessor has logarithmic depth. The exponent \(41/64\) and
the explicit constant are from the boxed certificate, not an unboxed published
predecessor theorem.

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared executable evidence]]
reconstructs the finite integer witnesses and identities. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite tests do not prove an eventual upper estimate or award an independent tier.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor/_proof|_proof.md]].

## Roadmap

The stated reduction is proved at author-recorded tier 0. No independent verification is claimed; the upper estimates identified as open remain obligations.
