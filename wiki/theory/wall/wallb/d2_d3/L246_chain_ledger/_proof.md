---
name: theory/wall/wallb/d2_d3/L246_chain_ledger/_proof
desc: |
  Proof of the chain ledger law: window composition telescopes
  delta-validity along hop chains; with alpha = 0 the drop budget
  is boundary reads + osc(gamma); shallow ends pin the reads and
  cancel B0; the hop-funneling corollary follows by rearrangement.
tags: []
sources: []
created: 2026-07-24T02:37:50Z
updated: 2026-10-19T19:53:44Z
---

# theory/wall/wallb/d2_d3/L246_chain_ledger/_proof

***

Setting as in the claim statement: horizon schedule k(x) =
bitlen(x) - 1, hop(x) = T^{k(x)}(x), MARF R with alpha = 0 (forced
for the horizon class by the L301 slope rows, imported here as a
hypothesis), delta-validity R(hop(x)) - R(x) <= -delta for every
x >= n0.

## Composition and telescoping

The horizon window from x is the parity word of x, x's full bit
budget: it ends at hop(x), which is where the next window starts.
For any hop chain x_1, x_2 = hop(x_1), ..., x_{r+1} = hop(x_r) with
every x_i >= n0, summing the r validity inequalities gives

    r*delta <= R(x_1) - R(x_{r+1}).

Nothing about the schedule is used beyond composability; this holds
for every certificate shape.

## The law

With alpha = 0, R(x) = sum_u beta_u nu2(u(x)) + gamma_{x mod 2^m}.
Bound the right-hand side ends separately:

- R(x_1) <= sum_u [beta_u]+ nu2(u(x_1)) + max(gamma) — drop the
  negative-coefficient terms (each nu2 >= 0);
- R(x_{r+1}) >= -sum_u [-beta_u]+ nu2(u(x_{r+1})) + min(gamma) —
  drop the positive-coefficient terms.

Subtracting,

    r*delta <= sum_u [beta_u]+ nu2(u(x_1)) +
               sum_u [-beta_u]+ nu2(u(x_{r+1})) + osc(gamma).

That is the whole proof. The content is negative: with the
Archimedean atom zeroed, the only budget available to pay r*delta is
boundary 2-adic data at the two chain ends plus the oscillation of a
finite table — none of which grows with r.

## The shallow-boundary form

Let x == 2 mod 4. Then x/2 is odd, so nu2(x) = 1; and modulo 4,
x + 1 == 3, x - 1 == 1, x + 3 == 1, 3x + 1 == 3 are all odd, so
their valuations are 0. The U_PRIMARY read vector at x is exactly
(1, 0, 0, 0, 0) and

    R(x) = B0 + gamma_{x mod 2^m}.

For a chain with BOTH ends == 2 mod 4 the telescoped difference is

    R(x_1) - R(x_{r+1}) = gamma_{x_1 mod 2^m} - gamma_{x_{r+1} mod 2^m}
                        <= osc(gamma):

the B0's cancel and no sign hypothesis on any beta is used. Hence
r*delta <= osc(gamma) on every such chain.

## The hop-funneling corollary

Assume a delta-valid (R, delta, n0) exists, alpha = 0 as forced.

**(i) Some beta_u < 0 strictly.** Suppose not: then
[-beta_u]+ = 0 for every u, and the law over any chain whose START
is == 2 mod 4 reads r*delta <= B0 + osc(gamma) (the start reads are
pinned at (1, 0, 0, 0, 0), so the first sum is at most [B0]+ <= B0
when B0 >= 0; if B0 < 0 the bound is osc(gamma) alone and the
argument only tightens). The right side is a constant while r grows
— a contradiction as soon as chains of unbounded length with a
2-mod-4 start exist above n0. Such chains are supplied by the L247
construction (its fence F-a applies to the all-(n0, r) clause); the
committed exhibits alone (r up to 16) already refute every
candidate in this case with delta > (B0 + osc(gamma))/16.

**(ii) Linear funneling.** Along the hop subsequence h_0 = x,
h_{i+1} = hop(h_i) of an n0-high orbit, the law applied to the
length-i chain from h_0 gives

    i*delta <= sum_u [beta_u]+ nu2(u(h_0)) +
               sum_u [-beta_u]+ nu2(u(h_i)) + osc(gamma).

Set C(x) = sum_u [beta_u]+ nu2(u(h_0)) + osc(gamma) (finite) and
S = sum_u [-beta_u]+ (> 0 by (i)). Rearranging,

    max over negatively-weighted u of nu2(u(h_i))
        >= (i*delta - C(x)) / S.

A large valuation nu2(u(h_i)) for u(x) = cx + a places h_i
2-adically close to the root -a/c: the roots of the U_PRIMARY forms
are x - 1 -> 1, 3x + 1 -> -1/3, x + 3 -> -3, x -> 0, x + 1 -> -1.
So the orbit's hop samples sink at least linearly deep (in hop
count) into the 2-adic neighborhoods of the roots of R's
negatively-weighted forms, forever.

**(iii) Contrapositive — the kill direction.** One n0-high hop chain
per length r with both ends == 2 mod 4 refutes every candidate with
osc(gamma)/delta < r, by the shallow form directly; general boundary
classes work at the cost of the two boundary-read terms. Chains, not
orbits, suffice. This is the direction L247 executes: its backward
construction supplies both-ends-shallow chains at every (n0, r), so
no alpha = 0 candidate survives.

## Delineation: why this mechanism is new at the horizon

At alpha != 0 telescoping extracts nothing: R(x_1) - R(x_{r+1})
carries alpha(log2 x_1 - log2 x_{r+1}), which along a
forward-shrinking chain is of order alpha * bitlen(x_1) —
unboundedly positive for alpha > 0 — so the fixed-template analysis
(L167) needed its four-family LP machinery instead. L167's
amortization proposition covers adaptive windows with k(x) <= K_max
bounded, through a sign dichotomy: its B1 > 0 case requires the
window from the climb-entry predecessor to end INSIDE the climb at
trailing-ones depth t - k + 1, and its remaining cases spend the
sign of alpha. At the horizon both inputs are gone — the window
rides through the entire climb (L301: JUMP_X1 endpoint depth +1
constant), and alpha = 0 is forced. The ledger is the (elementary)
mechanism that closes the case the fixed-template kill provably
does not reach.
