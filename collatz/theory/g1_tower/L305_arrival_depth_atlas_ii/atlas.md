---
name: theory/g1_tower/L305_arrival_depth_atlas_ii/atlas
desc: |
  The exploration around the manufacture instrument, digested: the
  lock-pinch package (anchored density floor, dip finiteness on
  divergent orbits, the funded-window value floor and the L3 - 1
  depth-rate ceiling), the preimage depth-spectrum theorem, the
  chain-funding ledger (CL2 exchange rate, joint budget line,
  balanced-ledger post-mortem), the channel map with the pd-shadow
  finding, and the consolidated "what any G1 proof must read"
  list. Fold-home of the lane's page-only satellites.
tags: []
sources: []
created: 2026-07-23T21:15:00Z
updated: 2026-07-23T21:15:00Z
---

# theory/g1_tower/L305_arrival_depth_atlas_ii/atlas

[[theory/g1_tower/L305_arrival_depth_atlas_ii/_index|..]]

***

The instrument of [the claim](_index.md) was the final row of an
exploration lane whose earlier findings frame every number the
census produces. This page digests that exploration -- exact
statements with their one-line proofs where they are proofs, fences
loud where they are data. Conventions as on the claim ([map] tag);
L3 := log2(3); eta~ = the window sum of log2(1 + 1/(3 x_j)) over
odd steps.

## The lock-pinch package (the pricing frame)

The package is minted as its own claim,
[[theory/g1_tower/L521_lock_pinch_package/_index|L521]], with complete
proofs and claim-grade evidence; this section is the atlas's
narrative of it as the lane's pricing frame.

Two exact primitives compose into everything below: the LOCK
(2^v(x) divides x + 1, so 2^v(x) <= x + 1, equality iff
x = 2^v - 1) and the window IDENTITY (x_{s+N} 2^N prod(3 x_j) =
x_s 3^O prod(3 x_j + 1) over odd steps).

- **Anchored density floor (unconditional).** If every odd point of
  the window is >= B then B^O 2^N <= x_s (3B + 1)^O, i.e.
  O/N >= delta*_B (1 - (log2 x_s)/N) with delta*_B =
  1/log2((3B+1)/B) < 1/L3. Proof: the identity plus x_{s+N} >= 1.
- **Dip finiteness on divergent orbits (the anchored kill).** On a
  divergent integral T-orbit, for every rational eps > 0 and fixed
  anchor s, the window lengths N with anchored density
  O/N <= 1/L3 - eps form a FINITE set, N <= (log2 x_s + eta~)/
  (eps L3). The divergence hypothesis is NECESSARY: on a convergent
  orbit the trivial-cycle drag (odd density -> 1/2 < 1/L3) realizes
  permanent anchored dips at every eps < 1/L3 - 1/2. Consequence
  (ratified upstream at the time): the anchored reading of the G1
  rate clause is arithmetic-dead on divergent orbits -- the
  surviving content of the tower hypothesis on its anchored
  inventory is the DEEP-TOP face, and the residual anchored carrier
  is nontrivial cycles (out of lane).
- **Funded-window value floor (the 39-pinch).** For a Phi-funded pd
  window, x_{s+N}^24 (x_{s+N} + 1)^15 >= x_s^24 2^(15 v(x_s)) --
  so the log-value drop across ANY funded window is bounded
  uniformly in N: Delta log2 x >= -(5/13) C_s with
  C_s = log2 x_s + 1 - v(x_s) >= 0. Moving-window price: a
  Phi-funded eps-deficit window from any start s has
  N <= [(5/13) C_s + eta~]/(eps L3) -- each re-anchored deficit
  window costs ~(13/5) eps L3 N pre-banked bits of log-value at its
  own start.
- **Depth-rate ceiling.** On every window, v(x_{s+N}) <= 1 +
  log2 x_s + O L3 - N + eta~; hence the elapsed-step checkpoint
  depth-growth rate is <= L3 - 1 + o(1) < 2/3 (certificate
  3^3 < 2^5), and LINEAR depth growth at rate rho forces sustained
  density >= (1 + rho)/L3 > 1/L3.

## The preimage depth-spectrum theorem (the combinatorics)

Depth-exactly-j values form the single class 2^j - 1 mod 2^{j+1};
the odd T-preimage of y exists iff y == 2 mod 3 and is one deeper.
For every j >= 1, m >= 0: T^{-m}(depth-exactly-j class) is exactly
2^m residue classes mod 2^{j+1+m} (binary branching, no 3-part in
the moduli, ambient density conserved), with germ(-1) depth
spectrum n_{j,m}(d) = 2^{m-1-d} for 0 <= d < m, an EMPTY BAND for
m <= d < m + j, and the single tower class at d = m + j. Reading:
within any m-block, deep arrivals are fed geometrically from
shallow classes plus the single measure-zero all-odd path; nothing
in the band feeds at all. A linear-rate tower must ride the all-odd
path of its own block structure or re-manufacture depth at halvings
inside the block.

## The chain-funding ledger (the balanced post-mortem)

- **Gap-free reduction.** Consecutive eps-deficit windows
  concatenate to one (certificates multiply), so gap-free
  re-anchored chains die by dip finiteness on divergent orbits: all
  surviving chain content lives in the gaps.
- **CL2 (deficit-time exchange rate, unconditional).** For any
  finite disjoint family of eps-deficit windows inside a prefix of
  length E with total window time sum(N) and gap time G:
  eps L3 sum(N) <= log2 x_s + (L3 - 1) G + eta~_E. On divergent
  orbits the asymptotic deficit-time fraction obeys sum(N)/E <=
  alpha*(eps) = (L3 - 1)/(L3 - 1 + eps L3) < 1, with alpha*(1/10)
  in (7/9, 4/5) by the exact certificates 3^3 < 2^5 and
  3^13 > 2^20.
- **Joint budget line.** Adding the endpoint lock: v growth and
  deficit time buy from the same budget -- if depth grows linearly
  at rate rho while deficit windows occupy fraction beta, then
  rho <= (L3 - 1) - (L3 - 1 + eps L3) beta + o(1): every unit of
  deficit time reduces the achievable depth rate at the exact
  exchange rate L3 - 1 + eps L3.
- **Post-mortem (why this shape died).** The chain-funding kill AS
  PURE VALUE ACCOUNTING fails, exactly: the ledger BALANCES. An
  integral orbit can afford an unbounded re-anchored deficit chain
  provided its gaps bank value at the CL2/joint-line rates (the
  2^181 - 1 climber realizes deficit fraction 124/125 at E = 3000
  -- the initial 181-bit bank paying, in vivo). What any successor
  must read: the GAP INTERIORS -- banking gaps are above-critical
  stretches, the chain's deep arrivals must be manufactured
  somewhere, and the claim's strata instrument measures exactly
  that manufacture.

## The channel map (reach of the two funding channels)

On fresh batteries, every strictly-positive funded hop at points
>= 41 was tail-loud XOR the exact ladder quantum (the committed
dichotomy in vivo, 32,472 hops); no funded run longer than k = 3
hops was observed (2,718 dedup'd runs), no run carried two ladder
quanta, and no funded multi-ladder interleave could be constructed
within the stated fillers and horizons (fence, not a verdict --
mechanism: each quantum SHRINKS x by (3x+1)/(4x), and the
interleaving hop must rebuild value and return to a strictly-pd
v = 1 start). Tail-loudness is engineered, never generic (0/256
random members per t; realized minimal price ~2t seed bits against
the recession-necessity floor ~0.082t -- the open price gap). The
OL4-floor-saturated cascades (stages t' = ceil((5t+2)/3)) lift by
CRT to a single residue class at every finite length -- no 2-adic
obstruction anywhere -- cost exactly 1 seed bit per step, and die
exactly where engineering stops.

**The pd-shadow finding (the sharpest datum).** The pd checkpoint
structure of every engineered cascade carries ZERO funded hops, and
the density-1/2 tower schedule's 139-hop shadow is likewise
unfunded. Mechanism, exact: escalation keeps every deep arrival
future-dominated-or-tied, while a funded hop's endpoints are by
definition pd, and a both-pd single odd step pays at points >= 41.
So in these families ESCALATION AND CASHING EXCLUDE EACH OTHER: the
funded tower must alternate loud stages with pd cashes, and every
cash re-prices the next stage's loudness from scratch. The claim's
9/108 block-transition table is this alternation caught in vivo on
the above-critical face -- the funded events are exactly the
escalation steps.

## What any G1 proof must read (the consolidated list)

1. Gap-interior arrival manufacture at critical-or-above density
   (the balanced ledger prices it but does not kill it; convergent
   samples manufacture almost nothing there -- the claim's strata).
2. The spectrum combinatorics (geometric feeding, empty band,
   single tower class per block).
3. The positional constraint: sound mechanisms read arrival
   POSITIONS along the orbit's actual entry sequence -- entry
   residue class, phase, tie data -- never depths-as-numbers
   (depth-only reads reduce to value reads).
4. The exact prices: anchored deficit windows are finite on
   divergent orbits; moving carriers pay per-start prices; CL2's
   exchange rate and the joint line bound any mixed strategy; the
   depth rate at scale is <= L3 - 1.
5. The channel fences: the ladder quantum is value-shrinking and
   isolated; loudness is engineered and priced; the cascade exists
   2-adically at every length and dies where engineering stops; and
   the cash-vs-escalate alternation (the pd-shadow tension) is the
   shape a successor kill most directly targets -- the door
   [killshapes_reopen](../../../research/g1_tower/arrival_depth_atlas_ii_l305/doors/killshapes_reopen/_index.md) is that
   successor route, funded.
6. The manufacture data of the claim itself: the exact deferral
   ledger (the 2/3 exchange is an IDENTITY, not a bound, under the
   strict-interior convention), deferral always carrying positive
   head balance, engineered cascades never deferring past g = 5
   (deferral and engineering are disjoint manufacture channels in
   everything observed), and the funded deep-top events being
   exactly the block transitions.

## Fences (whole-page)

Every leg is a convergent-orbit prefix or an engineered member at
loud horizons -- no divergent orbit exists to sample, and every
"not found" above is fence-bounded by its stated caps. The
lock-pinch and ledger inequalities are proved arithmetic
(hypotheses as stated); everything else is instrument + data. The
funded/Phi legs are 3x+1-specific; the lock/identity/floor/ceiling
legs are map-generic (they transport to 5x+1 with 5-constants and
kill nothing 5x+1 divergence needs -- no proves-too-much exposure).
