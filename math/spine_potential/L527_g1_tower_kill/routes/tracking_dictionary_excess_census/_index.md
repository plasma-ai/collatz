---
name: spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census
desc: |
  The tracking dictionary (candidate lemma, three lines from L601's
  carry recursion): bit_N(nu(w)) = b_N XOR omega_N, b_N the
  carry-forecast bit from the strict past; finite support iff the
  word eventually tracks its own forecast, and the tracked
  continuation IS the least representative's orbit word. Census:
  the pd-record excess E(M) has exhaustive maximum +1 over all odd
  M < 2^24 (witnesses 27, 31), zero rent violations — H1 demands
  E = +infinity.
tags: []
sources: []
status: open
created: 2026-07-31T11:25:00Z
updated: 2026-07-31T11:25:00Z
---

# spine_potential/L527_g1_tower_kill/routes/tracking_dictionary_excess_census

[[spine_potential/L527_g1_tower_kill/routes/_index|..]]

***

**Status: open route (tier 0 throughout, author-recorded; candidate lemma
awaiting fresh-context adversarial walk). Owner: the L527 front — the mint
decision is the front's.**

## The dictionary (candidate lemma)

Three lines from [[g1_tower/L601_tape_infinitude_form/_index|L601]]'s carry
recursion (tier read live at filing: proved 0): writing `b_N` for the
carry-forecast bit computed from the strict past alone,

> `bit_N(nu(w)) = b_N XOR omega_N`.

Consequences carried by the candidate: (i) finite binary support of `nu(w)`
⟺ the word EVENTUALLY TRACKS ITS OWN FORECAST, with the bit-exhaustion
index `N_0 = floor(log2 M) + 1`; (ii) the tracked continuation from ANY
prefix is unique and IS the parity/orbit word of the least nonnegative
representative `R_N` — collapsing the corrected in-window pivot count (0/1
per window; `2^h` only when `h` above-window slots vary), chain-lift
pruning, and the exit-law gap into ONE pointwise object. Distinct from the
inverse-cylinder bit dictionary of
[[spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/_index|tape_bit_dictionary]]
(`eta_N` bits of the inverse cylinder there; forecast bits of `nu(w)`
itself here).

## The census (exhaustive, exact; machine-checked twice independently)

`E(M) := d_pd_max(M) − bitlen(M)`, the pd-record excess. Exhausting ALL odd
`3 <= M < 2^24` (8,388,607 seeds, 551,396,578 pd events, exact integer
arithmetic, an independent small-range implementation agreeing on every
seed below `2^15`):

- maximum excess `E = 1`; **no `E >= 2` seed exists in the range**;
- the only `E = 1` seeds are **27 and 31** (`M = 27`: bitlen 5, pd depth 6;
  `M = 31`: bitlen 5, pd depth 6; an earlier record naming 41 was a prose
  error — 41 has bitlen 6, pd depth 6, hence `E = 0`);
- the rent speed limit `k >= (d − log2 M)/(log2 3 − 1) − 2` holds at every
  pd event, zero violations; smallest margin 0.7548875... at
  `(M, k, d) = (3, 0, 2)`.

H1 demands `E = +infinity` along its schedule; realized data cap at `+1`
over the whole range. The census is the finite-scale shadow of the
realization-side principle: what separates realized orbits from H1's
demand is exactly what a tracking-form integrality statement must consume.

## Posed sub-problems (the route's docket)

1. One-page fresh-context adversarial walk of the three-line derivation
   (mint decision then the front's).
2. The Strassmann companion: the exit-law single-block increment (the
   affine scalar channel is machine-confirmed — 8,176 parity/target cases
   for `D = 4..12`, scalar bound sharp, zero failures; the missing
   reduction of collaborative multi-slot zeroing to one scalar eliminant is
   the open body, and nothing yet obstructs a faithful system-level
   instantiation).
3. Novelty check owed at mint: Bernstein–Lagarias / Wirsching / Rozier —
   the XOR/forecast packaging and tracked-branch-equals-least-rep are
   unfound on the cards read; unverified beyond that.

## Lens accounting

Completion pair literal: the two readings of one deposit sum `S_N` — Z2
bits must freeze (tracking) against the least representative must grow
(rent). Sign-site: the forecast stream IS the deposit sum (`b_N` trivial at
`c = 0`). Ghost: the [[g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]
ghost has no forecast (no cylinder identity feeds it). Creature: outside
the H1 antecedent. Twin: rides `x − 1`, divergence-side only.
