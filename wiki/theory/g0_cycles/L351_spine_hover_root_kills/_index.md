---
name: theory/g0_cycles/L351_spine_hover_root_kills
desc: |
  L351 (spine hover-root arithmetic): Theorem R3-1(b), the
  unconditional anti-merge kill — the root N = -(2^k+1)/3 dies at
  step 1 by minimality via x_min == 3 (mod 4), no pinch, no floor,
  no transcendence; the master integer identity and twin-flow
  decomposition mu_{r+1} = (3 mu_r - 1)/2^{v_x(r)} (the +1 of the
  forward map IS the -1 of the defect flow); the S-bridge. Proved;
  map: exact (3x+1)/2^e steps.
tags: []
sources: []
id: L351
statement: |
  Exact dynamics x -> (3x+1)/2^{v_2(3x+1)} on positive odd integers;
  pair orbit (x_r, y_r), both coordinates iterating the exact map,
  with root offset N = y_0 - 2^k x_0; A^x_r, A^y_r the accumulated
  halving exponents, S_x(r) = sum_{i<r} 3^{r-1-i} 2^{A^x_i} (S_y
  alike), v_x(r) = v_2(3 x_r + 1), e_r = A^y_r - A^x_r - k,
  k_r = -e_r, N_r = y_r - 2^{k_r} x_r.
  (R3-1(b), unconditional anti-merge kill — no pinch, no floor, no
  transcendence) at the minimum of any spine-j hover cycle, the
  anti-merge root N = -(2^k+1)/3 (k odd; within a root box the
  only state with v_2(3N + 1 - 2^k) >= k+1, uniqueness conditional
  on a root box no corpus page defines; L183 defines none) dies at
  step 1 by minimality: 3y_0 + 1 = 2^k(3x_min - 1) exactly,
  x_min == 3 (mod 4) unconditional at any nontrivial cycle minimum, so
  y_1 = (3x_min - 1)/2^{v_2(3x_min - 1)} <= (3x_min - 1)/4 < x_min;
  kills (1,-1), (3,-3), (5,-11), (7,-43), ... at every window (the
  twin mirror N = +(2^k+1)/3 at x_min == 1 (mod 4) transports only
  for x_min > 1, failing exactly at the trivial twin cycle — no
  false twin claim).
  (Master integer identity + twin-flow decomposition, exact,
  unconditional) 2^{A^y_r} N_r = 3^r N + S_y(r) - 2^k S_x(r) in the
  regime e_r < 0, and the defect head mu_r = ax_r (N/2^k) - bx_r
  (ax_r = 3^r/2^{A^x_r}, bx_r = S_x(r)/2^{A^x_r},
  by_r = S_y(r)/2^{A^y_r}) satisfies
  mu_{r+1} = (3 mu_r - 1)/2^{v_x(r)} with N_r = 2^{k_r} mu_r + by_r:
  the defect of the 3n+1 pair orbit follows the 3n-1 (twin) map's
  affine form driven by the x-orbit's halving word (non-autonomous
  skew product; mu_r a dyadic rational; the divisor is
  v_2(3 x_r + 1)); the merge/anti-merge rays swap under the sign
  flip — the +1 of the forward map IS the -1 of the defect flow
  (twin-side mirror mu'_{r+1} = (3 mu'_r + 1)/2^{v'_x(r)}, both
  signs flipped).
  (S-bridge) for any q-step segment with halving-word sum A = p - k
  and Delta_p = 2^p - 3^q:
  S_x(q) = x_0 Delta_p + 2^{p-k}(x_q - 2^k x_0); at the spine
  minimum S(first half-word) = x_min Delta + 2^{p'-k} N — hover is
  exactly the failure of the half-word to solve the corner
  congruence, quantified in units 2^{p'-k}, and the full-cycle
  closure form (y_{q'} = y_0, A^y_{q'} = p') is
  3^{q'} N + S_y(q') = 2^k x_min (2^{p'} - 3^{q'}) + 2^{p'} N.
  [map: exact (3x+1)/2^e steps]
status: proved
tier: 0
depends_on: [L183]
created: 2026-07-24T12:40:00Z
updated: 2026-10-07T20:42:09Z
---

# theory/g0_cycles/L351_spine_hover_root_kills

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L351_spine_hover_root_kills/_proof|_proof]]: Proofs of L351: the mod-4 pin at a nontrivial cycle minimum,
Theorem R3-1(b) with the ray table and the twin-mirror caveat, the
master integer identity by affine expansion, the twin-flow
decomposition and its 3n-1 recursion, and the S-bridge with the
full-cycle closure form.

[[theory/g0_cycles/L351_spine_hover_root_kills/evidence/_index|evidence/]]: Machine evidence for L351, exact integers and rationals: the ray
table and integrality, the mod-4 pin sweep, the R3-1(b) step-1
kill grid with random large minima, the root-box distinguisher
valuation, the twin mirror with its exact failure at x_min = 1,
the master identity (Z[1/2] and integer regimes) and twin-flow
recursion along sampled pair orbits, the twin-side mirror, and
the S-bridge segment and hover-root readings.

***

**Significance.** A hover cycle rides above the survivor spine: at
its minimum it must present a root state (x_min, k, N) with y_0 =
2^k x_min + N. This claim is the exact arithmetic of those roots.
R3-1(b) kills the entire anti-merge ray N = -(2^k+1)/3 — the root
the [[theory/g0_cycles/L367_rc0_statement/_index|RC-0]] (R1) clause
consumes — with no pinch, no floor bound, and no transcendence
input: the +1's dyadics pin any nontrivial cycle minimum to
x_min == 3 (mod 4), and the root's algebra then forces the next
iterate below the minimum. The master identity reduces the whole
k-dependence of the defect transcript to one shifted carry sum, and
the twin-flow decomposition is its structural reading: the defect
head evolves by the 3n-1 map driven by the x-orbit's own halving
word, so hover freeze-out is a statement about the twin map's
affine flow — the sharpest wall receipt in the family (the sign is
consumed twice in R3-1(b), and the merge/anti-merge rays swap under
the sign flip). The S-bridge closes the circle: hover is exactly
the failure of the half-word to solve the corner congruence,
quantified in units 2^{p'-k}.

**Riders, binding.** The root-box uniqueness clause (N is the only
state in the root box with v_2(3N + 1 - 2^k) >= k+1) is conditional
on a root box that no corpus page defines (the
[[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] card, proof
and evidence define none) — the kill itself is unconditional. The twin mirror
transports the kill only for x_min > 1: at x_min = 1 it fails
exactly at the trivial twin cycle, and no twin claim is made there.
mu_r is a dyadic rational and the twin flow is the twin map's
affine form as a skew product driven by the x-word — not the
autonomous 3n-1 system.

**How to verify.** [_proof.md](_proof.md) is elementary: the mod-4
pin is one dyadic valuation at the minimum, R3-1(b) is exact
integer algebra plus that pin, the master identity is the affine
expansion of both orbits, the twin-flow recursion is a two-line
telescoping of S_x, and the S-bridge is the segment form of the
same expansion. `evidence/main.py` re-verifies in exact integers
and rationals (no floats) the ray table, the kill sweep, the
identity and both defect flows along sampled orbits, and the
S-bridge segment and hover-root readings; it does not check the
full-cycle closure form. ~0.2 s quick, ~1.5 s full.

**Standing.** Recorded by its author (tier 0): proofs
self-contained in [_proof.md](_proof.md) modulo an undefined root
box (consumed only by the uniqueness rider), evidence green in both
modes, awaiting an independent adversarial pass. On 2026-10-07 the
statement's root-box citation was corrected from "within the L183
root box" to a root box no corpus page defines, since the L183
card, proof and evidence (Hercher Theorem 21 repair) define none:
the uniqueness rider has no located premise. On 2026-10-07 the
statement's full-cycle closure form was corrected from
3^{q'} N + S_y(q') = x_min Delta 2^k (Delta undefined) to
3^{q'} N + S_y(q') = 2^k x_min (2^{p'} - 3^{q'}) + 2^{p'} N, which
is (E) of [_proof.md](_proof.md) for the closed y-orbit with
y_0 = 2^k x_min + N (sec 5 "Closure form"; at the trivial cycle
with k = 1, N = -1 both sides are -2, while x_min Delta 2^k is 2).

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as an RC-0 dependency bundle converted to a claim: the
unconditional anti-merge ray kill and the twin-flow defect
decomposition behind the spine's hover arithmetic]].

## Roadmap

- [x] R3-1(b) proved: the anti-merge root ray killed at step 1 by
  minimality, unconditional — no pinch, no floor, no transcendence;
  the twin-mirror caveat at x_min = 1 disclosed.
- [x] Master integer identity, twin-flow decomposition, and S-bridge
  proved by exact affine expansion; evidence green in both modes.
- [x] Root-box uniqueness rider disclosed as conditional on a root
  box no corpus page defines; the kill itself unconditional.
- [ ] Independent fresh-context adversarial verification (tier
  0 -> 1).

**Next:**

1. An independent adversarial pass over [_proof.md](_proof.md) and
   the evidence — the only open work the card names.

## Research

Approaches and exploratory work concerning L351 are collected in
[[research/g0_cycles/spine_hover_root_kills_l351/_index|its research collection]].
