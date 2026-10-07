---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation
desc: |
  Reformulation lead: the order import's dominant case is equivalent
  (candidate-proof, two-sided, loss O(log^2 M)) to a relation-lattice
  desert at M_pi -- no short relation 2^a 3^b == 1 mod M_pi off the
  line Z(S,-Delta). The UNIVERSAL constant-one desert is refuted by
  four exact off-line witnesses at period-15/16 classes; the
  Carmichael carve-out is a sound one-sided detector, not an exact
  classifier. Survives: the bridge and the restricted-regime ask.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-31T06:20:00Z
updated: 2026-10-07T20:47:51Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/evidence/_index|evidence/]]: Evidence legs for the desert refutation: the exact period-15/16
relation-lattice sweep (probe_relation_desert.py, sympy, under a second),
the stdlib independent verifier (independent_verify.py), and the
audit record reproducing the four short-relation witness keys and
all eleven carve-out mismatch keys (audit.json).

***

**Status: open (as a reformulation coordinate); the universal desert
form is refuted — witnesses below. Tier 0 (author-recorded).** On
2026-10-07 the display of the import's dominant case below was
corrected: it had carried the power form
`ord_{M_π}(2^S) > 2^Δ · M_π^{Δ/S}`, which the import page proves
unsatisfiable at every primitive supercritical pattern; the desert
threshold `2^Δ/S` with loss `O(log² M)` matches the repaired demand in
its generic case `M_π < 2^S`.

**The reformulation.** Direction: FOREIGN ⇒ import (a proved desert
would imply the import's dominant case; the equivalence makes it
two-sided). The dominant case (`r = 0`) of the
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
— `ord_{M_π}(2^S) > 2^Δ · ⌈M_π/2^S⌉`, which reads
`ord_{M_π}(2^S) > 2^Δ` in the generic case `M_π < 2^S` — is, in that
generic case, equivalent by an elementary two-sided argument with loss
`O(log² M)` (candidate-proof rung; the bridge audit, including the
rows with `M_π > 2^S`, is part of any adoption) to: the relation
lattice `Λ_{M_π} = {(a,b) : 2^a 3^b ≡ 1 mod M_π}` contains no point
of length `≲ 2^Δ/S` off the line `ℝ(S, −Δ)`. This is the exact object
of Varjú's pointwise all-`Q` repulsion supply (`λ₂ = ω(log Q)`,
ineffective, explicit-exponent engine) — the only published pointwise
supply at this family shape.

**Bridge obligation.** The equivalence (R1–R3) is candidate-proof and
UNAUDITED. Until audited and filed, any use is two open problems: the
desert statement and the bridge. The grade on this lead prices both.

**The universal form is false.** An exact sweep of all 20 reduced
conductors representing all 284 primitive supercritical necklace
classes of periods 15 and 16 (4,415 rotations; every relation checked
against the full lattice, both successive minima certified by exact
Lagrange–Gauss reduction, independently re-verified by a stdlib
checker that also rejects a one-coordinate mutation —
`evidence/probe_relation_desert.py`, `evidence/independent_verify.py`,
reproduced keys in `evidence/audit.json`) finds four
classes crossing the constant-one threshold `S‖v‖ ≤ 2^Δ`:

| `(L, K, G, M)` | shortest off-line vector | `S‖v‖/2^Δ` |
|---|---:|---:|
| `(15, 12, 61, 52910671703)` | `(−1084390, −1686875)` | `0.628` |
| `(16, 12, 4235, 1247840947)` | `(−344664, −541638)` | `0.105` |
| `(16, 12, 121, 43674433145)` | `(689328, 1083276)` | `0.210` |
| `(16, 12, 55, 96083752919)` | `(1723364, 2708162)` | `0.526` |

At every swept row the shortest vector is collinear with the defining
relation `(S, −Δ)`, so the second Gauss vector is the exact shortest
off-line relation — the witnesses are not artifacts of basis choice.
These witnesses are the lattice-side face of the import's known
falsification: the equivalence maps failing conductor classes to
short off-line relations, and the sweep confirms the translation
fires in practice. Consequently no universal Varjú-facing repulsion
ask can serve the import — any foreign-tool ask must be restricted to
a regime excluding the witness classes.

**The Carmichael carve-out is one-sided.** The feasibility
certificate `λ(M_π·3^r) > min_k 2^{kΔ}·⌈M_π·3^r/B^k⌉` is a SOUND
impossibility detector when it fires, but not an exact classifier of
criterion-losing classes: exact isolation fails at 11 of the 20
reduced conductors, and in every observed mismatch the order
criterion loses while the certificate never fires (e.g. at
`(15, 12, 61, 52910671703)` the actual failure set is `{0,1,2,3}`
and the certificate-failure set is empty). Use it as a cheap sound
pre-filter only; exact routing needs a shape-aware count.

**What survives, and what would upgrade it.** The bridge as a
translation tool (audit owed); the witness table as the restriction
boundary; the sized-down theory ask — a Baker-effective bound for
`gcd(2^a 3^b − 1, 3^Δ − 2^S)` in the bounded regime
`‖(a,b)‖ ≤ K·Δ`, stateable per-relation without factoring the
conductor. Upgrade condition: pose the desert only on the restricted
regime the
[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/_index|factor_aware_two_clause_repose]]
tail clause needs (`r ≥ R(π)`, classes clear of the witnesses), then
audit the bridge against that restricted pose. Regeneration: the
sweep re-runs via `evidence/probe_relation_desert.py --output
result.json --progress progress.json` (sympy; under a second), and
`evidence/independent_verify.py --input result.json --output
audit.json` re-certifies every row; the evidence page gives the
`uv run --with sympy` lines.

**Sign-site.** The `+1` enters through `M_π`. Twin: the relation
lattice degenerates to `ℤ²` at `M = 1` — realized twin cycles have
total cancellation, and the statement is correctly empty there.

**Scope.** Periodic-core boundary; not L260/L261 bulk, not L528.
