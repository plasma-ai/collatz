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

**Status: open route (tier 0 throughout, author-recorded; the candidate
lemma has survived one fresh-context adversarial walk — every component
independently re-derived, no component refuted; exact-arithmetic checks:
all 16,382 words of length ≤ 13 at every position, 4,132 integer seeds to
300 bits with both N_0 off-by-ones refuted on every seed, 8,191 prefixes'
tracked continuations, six-way mutation controls all caught). Owner: the
L527 front — the mint decision is the front's.**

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
pruning, and the exit-law gap into ONE pointwise object. IDENTIFICATION
(load-bearing at mint): the bit streams of this dictionary and of
[[spine_potential/L527_g1_tower_kill/leads/tape_bit_dictionary/_index|tape_bit_dictionary]]
are provably the SAME stream — `eta_N ≡ bit_N(nu(w))`, and the two
past-functions are equal, `b_N = parity(T^N(R_N)) = bit_N(−S_N)` (the
forecast bit is a bit of the negated deposit sum; `nu(w) = −S_∞` in Z_2) —
one bit equality derived by two routes (carry-side vs orbit-side); the two
entries are one instrument, never to be counted twice. Further exact
structure: tracking freezes the least representative (`R_N = R_ℓ` along
any tracked stretch; `R` changes exactly at non-tracked letters, by
`+2^N`), the exactly-tracked continuation is unique while the
EVENTUALLY-tracking continuations of a length-`ℓ` prefix form exactly the
fibre `{orbit word of R_ℓ + t·2^ℓ : t ∈ Z_{≥0}}` — choosing a continuation
that eventually tracks is choosing the representative, every unit of `t`
paid in seed bits above the read prefix (buying pd depth beyond the
representative's budget IS spending seed bits above the read prefix).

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

Two exact readings sharpen what the census is. (i) LAST-MAX-IS-PD: on any
orbit whose depth maximum is attained a last time (every convergent
orbit), the last global-max-depth time is pd — so
`d_pd_max(M) = max_k v2(x_k + 1)` and the census is the plain
orbit-depth-manufacture census: no odd seed below `2^24` ever visits `x`
with `2^{bitlen(M)+2} | x + 1` (machine-asserted on every seed at `2^18`
and `2^22` independently). (ii) NOT A UNIFORM CAP: the correct pricing of
a depth-`D` event on the convergent bulk is two-completion — residue
`2^{−D}` times martingale altitude `2^{−D}` (the harmonic exponent
`alpha = 1` is exact: `(3/2)^alpha + 2^{−alpha} = 2`) — giving `4^{−D}`
per event; the realized E-distribution corroborates this against the
one-completion `2^{−D}` heuristic by two orders, and it predicts `E >= 2`
seeds above `2^24` at a constant thin rate per bitlen band. Consumers must
not read `E <= 1` as a structural constant; and the altitude factor is not
consumable pointwise against a divergent enemy (a divergent orbit
pre-finances altitude — that is DIV*): the bridge from the census to H1's
demand must run through the bit-level alignment cost, never through size.

## Posed sub-problems (the route's docket)

1. One-page fresh-context adversarial walk of the three-line derivation —
   EXECUTED once (status block above; walk survived whole, one repair: the
   identification note now on this page; riders: `N_0` is the least
   TAIL-ONSET index, tracking non-monotone below it, witness `M = 2^k`;
   `M = 0` corner excluded from the formula). Mint decision the front's;
   evidence owed at mint: port the walk's checks to `evidence/main.py`
   grade with mutation controls.
2. The Strassmann companion: the exit-law single-block increment (the
   affine scalar channel is machine-confirmed — 8,176 parity/target cases
   for `D = 4..12`, scalar bound sharp, zero failures). The multi-slot
   reduction now has a CANDIDATE answer: the system scalarizes exactly —
   per cell one fibered scalar Strassmann instance controls all
   collaborative zeroing (pivot forced into ONE class mod
   `2^{(L+D−a_1)−3}`, solubility decided by two cell constants,
   collaboration provably transparent: it relocates the root, never
   creates/destroys/splits the class or amortizes the bill; five-line
   proof from `v2(9^t − 9^s) = 3 + v2(t − s)` and the `1 + 8Z_2` subgroup
   image; machine face exhaustive over 534 target-cells including
   valuation ties and exact unit cancellation, zero violations). Scope
   fence, verbatim at any consumption: a per-window capacity bound cannot
   alone conclude the exit law — the adversary needs ONE hit per window,
   and counting does not exclude scheduled existence; the remaining body
   is the discrete hit recurrence (forced classes of index `2^{D−O(1)}`
   against grammar-legal supply linear in position, along H1's schedule),
   whose finite shadow is this route's own census.
3. Novelty check — DISCHARGED with attributions. The series is
   Bernstein 1994 eq. (2) / Bernstein–Lagarias 1996 (1.6); the abstract
   XOR/strict-past normal form holds for every solenoidal bijection
   (BL96 App. A; the invertible-T-function frame, Klimov–Shamir 2002;
   Anashin); the flip differential is printed inside Bernstein 1994
   Cor. 2's proof (Müller 1991). NEW as packaging only: the explicit digit
   LAW `bit_N(nu(w)) = b_N XOR omega_N` with `b_N = bit_N(−C_N 3^{−O_N})`
   named and used as an instrument, the tracking collapse statements, and
   the census statistic `E(M)` (data-grade; no matching published record
   genre). Cite-and-distinguish at mint: Maria Monks 2009 (a DIFFERENT
   published XOR conjugacy — the discrete derivative on word bits);
   Rozier 2019 Thm 1 (the printed `(x+1)`-clock conjugation — the
   depth/LOCK ledger's citation); López–Stoll 2009 (empirical digit
   reading of Phi-images, no law). Design fences bought by the check:
   the forecast automaton is infinite-state (exact prefix split
   `Φ(p + 2^N y) = Φ(p) + 2^N 3^{−O(p)} Φ(y)` + the van der Put
   finiteness criterion) — finite-state instrument proposals are dead;
   and orbit-bit prediction is NC¹-hard at horizon O(log x)
   (Stérin–Woods 2020) — "cheap local forecast" variants are dead.

## Lens accounting

Completion pair literal: the two readings of one deposit sum `S_N` — Z2
bits must freeze (tracking) against the least representative must grow
(rent). Sign-site: the forecast stream IS the deposit sum (`b_N` trivial at
`c = 0`). Ghost: the [[g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]
ghost has no forecast (no cylinder identity feeds it). Creature: outside
the H1 antecedent. Twin: rides `x − 1`, divergence-side only.
