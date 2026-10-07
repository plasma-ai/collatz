---
name: research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs
desc: |
  Falsifier lead (tier 0): every fixed-window adaptive-depth selector
  with W <= 2 is dead — witnessed gcd-resonance runs chain DISTINCT
  primes across consecutive depths, certified at length 3 (j = 171)
  and length 5 (j = 3357). Salvage: the reuse law (common divisors
  of H_u, H_v divide the intervening CF transfer continuant). The
  covering re-pose is argued unprovable — exponential distinct-prime
  budget against linear per-run supply — so posed sub-problem 2 must
  not be cast as a covering problem.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-08-05T00:00:00Z
updated: 2026-10-07T20:57:13Z
---

# research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/leads/adaptive_depth_resonance_runs/evidence/_index|evidence/]]: Evidence for the adaptive-depth resonance-run falsifier -- main.py
re-derives the certified witnessed runs (length 3 at j = 171, length
5 at j = 3357) from interval-certified CF digits of log2 3, checks
the determinant recurrence and consecutive coprimality exhaustively
at both levels, verifies the reuse law on sampled pairs plus the
exact 23-instance (order 11 divides a_2504 = 22), and runs the
adjacent-reuse coprimality control. Exact integers, stdlib only,
exit 0 iff all pass.

***

**Standing: falsifier of record on posed sub-problem 2's design space
(tier 0).** What died is the fixed-small-window IMPLEMENTATION class —
every selector lemma of the shape "every Cond_r-failing level admits a
conductor-coprime depth within a fixed window W <= 2". The adaptive-depth
IDEA survives, sharpened: any surviving uniform window bound has W >= 3,
and no fixed W is safe from longer runs on the recorded evidence
(the run search reaches only j <= 10,000). As a negative result on selector
design it walls nothing on the door itself.

## Setting

For a level j and ladder index r < j write the cross-level determinant

    H_r = p_j q_r - p_r q_j ,

the `d` of the divisor law (bar item 5; the L337(N6) shape): every prime
P dividing gcd(D_r, D_j) has its common 2/3-order
h_P = lcm(ord_P(2), ord_P(3)) dividing |H_r|. Call a prime P a
**witness** at depth m = j - r when h_P divides |H_r| — the exact
necessary condition the divisor law places on any prime obstructing the
selector's coprimality clause gcd(D_{j-m}, D_j) = 1 — and call
consecutive depths each carrying a witness a **witnessed resonance
run**.

## The falsifier

The determinants obey the CF recurrence H_{r+1} = a_{r+1} H_r + H_{r-1}
with consecutive values COPRIME (the recurrence propagates
gcd(H_r, H_{r+1}) = gcd(H_{r+1}, H_{r+2}) up to gcd(H_{j-1}, H_j) =
gcd(±1, 0) = 1), so one fixed prime can never witness two adjacent
depths: h_P > 1 cannot divide two coprime integers. But DIFFERENT
primes chain:

- a search at j <= 500 (witness primes <= 10^5) found 133 adjacent
  witnessed runs including six of length 3, the first certified run
  (j; m, P) = (171; 42, 5), (171; 43, 71), (171; 44, 5);
- the extension to j <= 10,000 found three maximal LENGTH-FIVE runs,
  the first at j = 3357, m = 851..855, with primes (47, 19, 23, 5, 23)
  and common orders (23, 18, 11, 4, 11), each order dividing its
  determinant — and prime 5 reused at gap two in the length-3 run,
  prime 23 reused at gap two in the length-five run (the
  alternating-reuse regime).

The two certified runs are re-derived exactly by `evidence/main.py`
(CF digits of log2 3 interval-certified, all witness orders and
divisibilities exact). The census framing — 629 rows at j <= 60,
m <= 12 (613 exact B_h-lane rows, 16 explicitly non-certifying sieve
rows), 16 exact resonances — is recorded from the source instrument and
not re-run here.

## The generalized reuse law (the salvage lemma)

**Lemma (tier 0, proof below).** For u < v < j, any common divisor of
H_u and H_v divides the CF transfer continuant K(a_{u+2}, ..., a_v);
in particular consecutive H are coprime (empty continuant), and a
prime reappearing at ladder indices u < v has its common 2/3-order
dividing K(a_{u+2}..a_v).

*Proof.* The recurrence solves forward as
H_v = K(a_{u+2}..a_v) H_{u+1} + K(a_{u+3}..a_v) H_u; a common divisor
g of H_u, H_v therefore divides K(a_{u+2}..a_v) H_{u+1}, and
gcd(g, H_{u+1}) = 1 because consecutive values are coprime. ∎

Verified in the five-run: 23's order 11 divides a_2504 = 22 (the
reappearance sits at ladder indices 2502 < 2504, where the intervening
continuant is the single digit a_2504). The lemma is the depth-selector
companion of L372(iii) Theorem CG's uniqueness instance and
[[theory/g0_cycles/L618_depth_m_collapse_identity/_index|L618]](iii)'s gcd
law — it constrains which primes can recur along the H-sequence, and
it is fileable as a small author-recorded lemma beside L618(iii).

## Covering-bound unprovability (the fence)

The natural re-pose — bound the resonance-run length by the
distinct-prime budget of the divisor law — can never close: a length-L
run needs at most 1.585·L bits of prime supply (as few as ~2 primes in
the alternating-reuse regime the certificates exhibit), against a
budget 8 sqrt(alpha q_j) + j that is exponential in j — runs of every
length <= j - 1 are sustainable at every level. By the reuse law, any
actual bound must come from non-divisibility of CF-tail continuants of
log2 3 — out of reach for any current tool. Consequence, binding on the
door: **posed sub-problem 2 must not be attacked as a covering
problem.**

## Scope and honesty

- A witness certifies the divisor law's NECESSARY condition, never an
  actual common factor: the only exact nontrivial cross-level gcd
  through j = 16 is gcd(D_4, D_11) = 23 (L372(iii) Theorem CG), and a
  witnessed run says the coprimality clause cannot be DESIGNED around
  with a fixed window, not that the gcds are nontrivial.
- The falsifier consumes divisibility structure jointly with the
  ladder; it is L5/L118-compliant and asserts nothing about cycles.
- Upgrade path: none needed for consumption — the door's posed
  sub-problem 2 reads this lead as its ground; a proved run-length bound (per
  the fence above, necessarily a CF-tail continuant non-divisibility
  statement) would reopen the covering pose.

## Evidence

`evidence/main.py` — exact integers, standard library only, exit 0
required, ~5 s. Certifies 3,400+ CF digits of log2 3 by interval
arithmetic (two one-sided atanh-series bounds, common CF prefix);
checks the determinant recurrence and consecutive coprimality at
j = 171 and j = 3357 exhaustively; verifies the reuse law on sampled
pairs plus the exact 23-instance (order 11 divides a_2504 = 22); and
certifies both runs — every claimed witness prime, its common order,
and the order's divisibility of the exact determinant, with the
adjacent-reuse coprimality control (no single prime witnesses adjacent
depths in either run).
