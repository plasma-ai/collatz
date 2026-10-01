---
name: theory/models_computation/L140_nonaffine_boundary_empty/_proof
desc: |
  Proof of L140: v_2-step facts F1-F3; the shape-(a) kill (the
  halving-cycle ties forced by L139 land where the 2-adic datum is
  flat, so the lex secondary must satisfy f(0) > f(0)); the
  generalized-secondary corollary (per-edge constancy turns the
  demand into a strictly descending cycle in a strict order); the
  shape-(b) kill (capped v_2 keys are exactly periodic mod 2^(K+1),
  making the shape per-residue affine — dead by L139 Corollary S
  through L138's localization); post-mortems and scope notes.
tags: []
sources: []
created: 2026-07-23T18:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L140_nonaffine_boundary_empty/_proof

[[theory/models_computation/L140_nonaffine_boundary_empty/_index|..]]

***

Conventions as on
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]] and
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]: T is
the shortcut map (T(n) = n/2 for even n, (3n + 1)/2 for odd n), MS
the macro-step certificate class over the T1-T7 table of D, v_2
the 2-adic valuation. Throughout, "boundary trajectory" is the
restriction of a certificate Phi to the pure encodings
S1(n, 0) = a^n, as on L138.

## The v_2-step facts

For every n >= 2:

- **(F1)** n odd: v_2(T(n) + 1) = v_2(n + 1) - 1 exactly.
  (T(n) + 1 = (3n + 3)/2 = 3 (n + 1)/2, and 3 is odd; n odd makes
  v_2(n + 1) >= 1.)
- **(F2)** n == 0 mod 4: v_2(n + 1) = 0 and
  v_2(T(n) + 1) = v_2(n/2 + 1) = 0. (n even makes n + 1 odd; n/2
  even makes n/2 + 1 odd.)
- **(F3)** n == 2 mod 4: v_2(n + 1) = 0 and v_2(n/2 + 1) >= 1
  (n/2 is odd), and v_2(n/2 + 1) takes every value >= 1 as n
  ranges over the class.

All three are one-line congruence checks; the evidence exercises
them to 10^6.

## Shape (a): lexicographic pairs — empty

**The shape, made exact.** A lex-pair boundary is
phi(n) = (A(n), B(n)) with: primary A: Z_{>=1} -> Q_{>=0}
eventually per-residue polynomial (any modulus M, any threshold,
any degrees — the affine seed is the degree <= 1 case); secondary
B = f(v_2(n + 1)) for an arbitrary f: N -> (W_B, <) into an
arbitrary well-founded order; target ordered lexicographically.

This is a legitimate MS boundary shape needing a decision, not a
disqualification: above its threshold A takes values in
(1/q) Z_{>=0} for q the lcm of its coefficient denominators
(finitely many polynomials, integer arguments), plus finitely many
extra values below threshold — a well-ordered subset of Q_{>=0}.
So image(A) x W_B under lex is well-founded, and by
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
(shape localization) an MS certificate with boundary phi exists if
and only if (A(n), B(n)) >_lex (A(T(n)), B(T(n))) for every
n >= 2 — that is, at every n: either A(n) > A(T(n)), or
A(n) = A(T(n)) and f(v_2(n + 1)) > f(v_2(T(n) + 1)).

**Theorem (shape (a) empty).** No such pair (A, f) exists. Hence
no MS certificate has a lex-pair boundary of this shape — any
modulus, any degrees, any well-founded secondary target.

*Proof.* The lex condition makes A weakly T-monotone:
A(n) >= A(T(n)) everywhere. Apply
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]: there
is a realized halving-cycle edge family such that every
sufficiently large instance n of any edge satisfies A(n) = A(n/2)
and n == 0 mod 2W with W >= 4 — in particular n == 0 mod 4 and
n/2 == 0 mod 4. At every such instance the lex condition demands
f(v_2(n + 1)) > f(v_2(n/2 + 1)), which by (F2) reads
f(0) > f(0) — impossible in a strict order. QED.

**Why the shape was plausible, and what actually kills it.** By
(F1), v_2(n + 1) strictly drops at every odd step, so f = identity
makes the secondary handle all odd ties. By (F3), the 2-mod-4
halving ties need only f(0) > f(k) for k >= 1, which is
satisfiable (send 0 to a maximal element, e.g. f(0) = omega,
f(k) = k for k >= 1, into omega + 1). Every naive tie family is
survivable: the only unsatisfiable demand is a tie on a 0-mod-4
halving step, and that is exactly the family
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
forces. The kill is sharp — the theorem plants ties precisely
where the v_2 datum is flat.

**Corollary (generalized secondaries).** The same holds for any
secondary of the form B(n) = g(n mod Q, min(v_2(n + 1), K)), any
Q >= 1, K >= 0, and any g into any well-founded order.

*Proof.* Refine
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]'s
modulus to P = lcm(4, M, Q): the theorem is stated for lcm(4, M),
and its proof runs verbatim at any multiple. Around the forced
halving cycle, each edge fixes n mod P (hence n mod Q) and its
instances have v_2(n + 1) = 0, so B is constant per edge source.
Writing beta_i for the value at the source of the i-th of the t
edges, the lex condition around the cycle demands
beta_0 > beta_1 > ... > beta_{t-1} > beta_0 in W_B — impossible in
a strict order. For Q = 1, K = 0 this recovers the theorem above
(a constant secondary must strictly descend around a cycle). QED.

**Scope note (what leaves the shape).** Secondaries depending on n
through data that is neither eventually periodic nor capped-v_2 —
e.g. B(n) = n itself — leave the seeded shape. For the record,
B = n dies anyway on
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]'s
-1 self-loop tie family: there A ties eventually (the self-loop
kills degree, making the class polynomial constant), while B = n
increases along its odd steps (T(n) = (3n + 1)/2 > n) — so the lex
condition fails outright.

## Shape (b): v_2-keyed piecewise-affine — empty, every cutoff

**The shape.** phi(n) = lambda_k n + c_k with
k = min(v_2(n + 1), K), lambda_k, c_k in Q, values in Q_{>=0},
plus optional further keying on n mod M.

**Key observation (exact periodicity).** min(v_2(n + 1), K) is a
function of n mod 2^(K+1): v_2(n + 1) >= j iff n == -1 mod 2^j, so
the key equals j < K exactly on the classes
n == 2^j - 1 mod 2^(j+1), and equals K on n == -1 mod 2^K. Hence
shape (b) is per-residue affine mod lcm(2^(K+1), M) exactly — not
merely eventually — an eventually per-residue-polynomial function
of degree <= 1. (Sharpening, for the record: every class in the
table above is already determined mod 2^K, so 2^K is the exact
period — mod 2^(K-1) the classes of key K-1 and key K collide.
The stated 2^(K+1) is inherited convenience; any finite period
serves the reduction, and the evidence checks both the periodicity
and the collision below the exact period.)

**Theorem (shape (b) empty, all cutoffs).** For every K and every
mod-M refinement, no MS certificate has a shape-(b) boundary.

*Proof.* By
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]],
such a certificate requires phi(n) > phi(T(n)) for all n >= 2 — a
strictly T-monotone, eventually per-residue-polynomial function
into Q_{>=0}.
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S forbids exactly this. QED.

## Post-mortems

- **Shape (a).** The killing family is the 0-mod-W halving cycles
  of [[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
  (pure even-segment chains at encodings n == 0 mod 2W inside the
  cycle classes), seeded by the -1 self-loop odd family (the
  degree killer) — not the mod-128 window family of L28, which
  stresses amortization margins; lex shapes die earlier, at the
  tie-location level, before any margin accumulates. In tag terms
  the tie families are even segments (rows T1*/T2/T4*/T5 chains),
  where the boundary pair must tie in A and cannot drop in B
  because the segment's 2-adic boundary data is flat (F2).
- **Shape (b).** The same halving cycles, hitting the shape
  through strictness instead of the secondary: the forced ties
  contradict the strict boundary decrease that
  [[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
  extracts from any MS certificate. The v_2 keying is powerless
  because capped-v_2 keys are eventually periodic (mod 2^(K+1))
  and the tie instances carry the same key on both endpoints (key
  0 at n and n/2, by F2).
- **Contrast with the state-affine kill.** The affine grid of
  [[theory/models_computation/L137_macro_step_cone/_index|L137]] dies in
  the interior cone geometry (the odd-growth loop T1-T3-T6-T7 with
  welded banks); shapes (a) and (b) die at the boundary —
  localization moves the whole question there first. Two different
  walls.

## Below-threshold note

All kills above use only above-threshold tie families (infinite AP
tails), so the "eventually" in the shapes costs nothing: no
below-threshold completion argument is ever needed for an
impossibility. (A satisfiable candidate would need one; none
survived.)

## D' mirror

MS(D') is empty outright
([[theory/models_computation/L138_ms_localization_theorem/_index|L138]],
COROLLARY (D' mirror): the E(5) cycle), so shape decisions mirror
vacuously on D'; the sign-visibility of the mechanism (-1 versus
+1 self-loop AP) is recorded on
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]. No
certificate claim is made on this page.

## Machine check

Both decisions are theorem-level: no LP run and no certificate
search is part of the proof. The evidence
(`evidence/main.py --quick` about 0.1 s, full about 1.4 s,
measured)
exercises the arithmetic spine: F1-F3 to 10^6, the exact key
periodicity for K <= 6, the flat-tie kill instances on the
realized halving cycles of a 13-modulus grid, per-edge constancy
of generalized secondaries with the cyclic descent demand
exhibited, the B = n scope note, and mutation probes (a wrong key
modulus is caught by a collision; the flat facts fail off the
0-mod-4 classes).
