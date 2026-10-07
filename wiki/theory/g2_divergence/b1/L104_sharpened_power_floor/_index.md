---
name: theory/g2_divergence/b1/L104_sharpened_power_floor
desc: |
  L104 (sharpened power-law size floor): the L81 statement at
  theta = 27/64 -- a nonempty B forces an odd m in S_V with
  N_B(x) >= c_* (x/(3m+1))^(27/64) for all real x >= 3m+1, c_* an
  explicit certified rational (~3.7372e-3). L81's floor-agnostic
  mod-3 bridge consuming the sharpened root-uniform predecessor
  floor (L52) at the even root 3m+1; exponent rises 0.225 ->
  0.421875, exact crossover vs L81 at x/(3m+1) ~ 1.87e9. Proved;
  map: C.
tags: []
sources: []
id: L104
statement: |
  Charter map C on Z_{>=1}: C(n) = n/2 for even n, C(n) = 3n + 1
  for odd n; T the shortcut map (T(n) = n/2 for even n,
  (3n + 1)/2 for odd n). Let
  B = {n in Z_{>=1} : the C-orbit of n never contains 1}, V = 2^68
  (the verified convergence floor of L9(b)), sigma_T(n) the least
  k >= 1 with T^k(n) < n (infinity if none),
  S_V = {m > V : sigma_T(m) = infinity}, and
  N_B(x) = #(B cap [1, x]). For y in Z_{>=1} let
  Pred(y) = {n in Z_{>=1} : C^k(n) = y for some k >= 0} (k = 0
  allowed) and P_y(x) = #(Pred(y) cap [1, x]). Let
  c_* = 8095023335726428583502783 / 2166063406385685928716795904
  (an explicit certified absolute rational, ~3.7372e-3).
  If B is nonempty, then there exists an odd m in S_V (necessarily
  m > V) such that, with m' := 3m + 1:
  (i) 3 does not divide m', and m' in B with m' > 3V;
  (ii) Pred(m') is a subset of B;
  (iii) for every real x >= m':
  N_B(x) >= P_{m'}(x) >= c_* (x/(3m+1))^(27/64).
  Same statement shape as L81 with (theta, c) = (9/40, 1/4)
  replaced by (27/64, c_*); all constants absolute; no averaging,
  no density input, no exceptional set. [map: C; sigma_T enters
  only through the definition of S_V]
status: proved
tier: 0
depends_on:
  - L9
  - L81
  - L52
created: 2026-07-23T20:55:00Z
updated: 2026-10-07T22:39:51Z
---

# theory/g2_divergence/b1/L104_sharpened_power_floor

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L104_sharpened_power_floor/_proof|_proof]]: Proof of L104 (sharpened power-law size floor): L81's
floor-agnostic mod-3 bridge consumed verbatim, then the two-line
counting consumption of the sharpened root-uniform predecessor
floor (L52, theta = 27/64, constant c_*) at the even root 3m+1 --
with the load-bearing interface check that the consumed floor's
quantifiers cover even roots.

[[theory/g2_divergence/b1/L104_sharpened_power_floor/evidence/_index|evidence/]]: Machine evidence for L104: the exact rational c_* pinned with a
certified decimal enclosure, exponent and exact-integer crossover
arithmetic vs L81 (t* = 1869983658, certifying ~1.87e9), bridge
hygiene, the end-to-end sharpened floor at concrete even shifted
roots over all real x, and a sterile control showing the mod-3
hypothesis is load-bearing. Documents the not-machine-checkable
conditional B-side split.

***

**Significance.** The exponent of the unconditional in-corpus size
floor on a nonempty bad set rises from
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]]'s
9/40 = 0.225 to 27/64 = 0.421875 -- nearly double -- at the price of
the constant dropping from 1/4 to the certified c_* (~3.7372e-3).
This is the first sharpened rung of the predecessor-floor ladder
actually consumed by a B-structure theorem: L81's mod-3 bridge is
floor-agnostic, so the sharpened root-uniform floor
([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]],
the consumed certificate: for every positive-integer root m
with 3 not dividing m and every real x >= m,
P_m(x) >= c_* (x/m)^(27/64), absolute constants, even roots and cycle
members included) chains through it in two lines.

**Interface honesty: the even-root coverage is load-bearing.** The
shifted root m' = 3m + 1 is EVEN (m odd), so the consumed floor's
quantifiers must cover even roots -- they do, explicitly, with the
same shape as
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s
(every root not divisible by 3, every real x >= root, absolute
constants). Any future rung consumed through this bridge must be
checked against exactly that interface; the check is recorded in
[_proof.md](_proof.md).

**Crossover vs L81.** Both floors hold simultaneously; with
t = x/(3m+1), the sharpened floor dominates exactly when
c_* t^(27/64) >= (1/4) t^(9/40), i.e. t^(63/320) >= 1/(4 c_*), i.e.
t >= (1/(4 c_*))^(320/63), which is ~1.87e9 (decimal parenthetical;
the comparison itself is exact rational-power arithmetic,
machine-checked in `evidence/main.py`). Below the crossover L81's
larger constant wins; above it this claim dominates and the gap
widens as a positive power.

**Honesty: constants and provenance.** The 27/64 and c_* are the
consumed floor's absolute constants, uniform in the root by that
claim's quantifiers -- an exact-rational certificate (a six-class
Perron-type system whose load-bearing inequalities reduce to integer
power comparisons), NOT an extrapolation from finitely many roots.
The witness parameter m enters only through the explicit
(x/(3m+1))^(27/64) scaling. This claim's standing rises and falls
with the consumed floor: the certificate lives on
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52's page]]
(the floor this claim consumes), and this page asserts nothing about
it beyond the interface quantifiers named above.

**Honesty: distance to the terminal target.** Both rungs remain far from
theta -> 1, the exponent needed for a clash with the zero-density inventory --
the fences on that route are recorded on L81's
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|density_clash
door]] and are not repeated here. Within the k = 2 class-system method that
certified 27/64, measured (float-grade, uncertified) frontiers put the
truncation ceiling near ~0.4261-0.4350 and the untruncated k = 2 ceiling near
~0.4366, so only ~0.013-0.015 of exponent remains in that architecture. The
material lift needs a finer class system and is filed: the k = 3 and k = 4
ladder rungs
[[theory/g2_divergence/b1/L148_kl_ladder_rung3/_index|L148]] (149/256) and
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]] (41/64) are
consumed through this bridge as
[[theory/g2_divergence/b1/L190_b_floor_theta3/_index|L190]] and
[[theory/g2_divergence/b1/L191_b_floor_theta4/_index|L191]] (all four proved,
tier 0); the
[[research/g2_divergence/b1/sharpened_power_floor_l104/doors/next_rung/_index|next_rung
door]] records the unworked within-k = 2 rung.

**Witness bookkeeping.** As in L81: any m in S_V works, no minimality
used; by
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]](d) the floor
instantiates at (the successor of) any B-orbit minimum, and the
constant improves with smaller m.

**How to verify.** [_proof.md](_proof.md) is the complete argument
(bridge recap + the two-line consumption). `evidence/main.py`
machine-checks the constant c_* (exact rational, decimal enclosure),
the exponent comparison 27/64 > 9/40, the exact integer crossover
against the claimed ~1.87e9, the end-to-end floor inequality (iii) at
concrete shifted roots over all real x by exact integer comparisons,
and a sterile control showing the 3-does-not-divide hypothesis is
load-bearing at this exponent too. The B-side inequality
N_B(x) >= P_{m'}(x) is conditional on a hypothetical bad element and
is not machine-checkable; the evidence documents that split.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L104 as the ladder's second size-floor transport: the 27/64 rung
consumed through L81's floor-agnostic bridge]].

**Standing.** Proved by the argument in [_proof.md](_proof.md),
conditional in standing on the consumed sharpened floor
([[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]])
exactly as stated -- every dependency here is a filed corpus claim, and
L52 itself reads tier 0 in the live ledger. Recorded by its author
(tier 0). This card describes a fresh-context refutation review that
matched the filed statement to the registry row (c_* verified
digit-exact across this statement, this _proof.md, and L52's statement;
the same two editorial derived clauses as L81); confirmed the thin
composition sound (L81's Steps 1-3 genuinely floor-agnostic, the even
bridge root covered explicitly by L52's filed quantifiers, the crossover
t* = 1869983658 recomputed by a different algorithm with a strict flip
at t* - 1); found both evidence modes green with four mutation probes,
three convicting red and fast; and mounted original attacks (deep-bite
box-closure counts at the sparse bridge root m' = 2986 to t = 2^22 --
the first non-vacuous exercise of this floor's growth anywhere in the
corpus -- plus sterile-ray violations at t = 2^40 and 2^80 and a
201-root battery echo) that failed to refute the claim. Two review
findings are closed by the review's harness, retained verbatim under
[[theory/g2_divergence/b1/L104_sharpened_power_floor/evidence/verify/_index|evidence/verify/]]
as a reviewer leg (without a report or grade, so it confers no tier):
the primary evidence's local c_* transcription had no exact-provenance
pin (a 1-ulp mutation stayed green; the second route pins the constant
digit-exact across all three pages), and its end-to-end floor leg never
reaches the floor's bite threshold (t ~ 5.7e5; the deep-bite leg
exercises the floor where it demands up to 3 predecessors). No record of
that review (revision, scope, verdict, grade) is retained.

## Roadmap

The delivered consumption, the certified crossover, and the described
scrutiny are folded into the standing prose. The verification record and
the door:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, date and verdict, graded by a separate grader, with the
  dependencies L9, L81 and L52 reading tier at least 1 at filing (L9
  reads tier 1 in the live ledger; L81 and L52 read tier 0). The review
  described in Standing has none; the retained harness is a leg, not a
  report.

- [ ]
  [[research/g2_divergence/b1/sharpened_power_floor_l104/doors/next_rung/_index|next_rung]]
  (dormant) -- a further exponent lift through the same bridge; only
  ~0.013-0.015 of exponent remains in the k = 2 architecture, and the
  material k = 3 and k = 4 lifts are filed as L190 and L191.

**Next:**

1. Certify a deeper truncation of the same k = 2 class system (a
   rung like 55/128 = 0.4296875 is plausibly certifiable) and consume
   it through the bridge -- the interface check is already written.

## Research

Approaches and exploratory work concerning L104 are collected in
[[research/g2_divergence/b1/sharpened_power_floor_l104/_index|its research collection]].
