# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
positive integers, a cycle is the set of points of one periodic orbit,
each point counted once, and {1, 2} is the trivial cycle. Let P be the
set of points of all nontrivial cycles, F(V) the number of points of P
in [1, V], theta = log2 3 and ln the natural logarithm; for a
nontrivial cycle C with n points, K of them odd, put
eta_C = n - K theta and z_C = min C. Let m be the number of maximal
runs of consecutive odd points of C in cyclic order, R the ratio of the
largest to the smallest first point of such a run, and call C flat when
R <= m. Let (H68) be the hypothesis that the T-orbit of every positive
integer below 2^68 contains 1.
(a) F(V) <= 10 V^(19/20) for every real V >= 1.
(b) For every real Z >= 1, the sum of eta_C over the nontrivial cycles
C with z_C >= Z, each cycle once, is at most (50 / ln 2) Z^(-1/20).
Under (H68), the sum of eta_C over all nontrivial cycles is less than
1/4; hence every nontrivial cycle has n = ceil(K theta) and
ceil(K theta) - K theta < 1/4, whatever K is.
(c) Put B(K) = (50 10^(1/19) / ln 2) (2 log2(2K) / K)^(1/380). Every
flat nontrivial cycle has eta_C < B(K); B(K) decreases for K >= 2 and
tends to 0; and the set of the odd-step counts K of flat nontrivial
cycles has natural density zero. Under (H68), every flat nontrivial
cycle has ceil(K theta) - K theta < min(1/4, B(K)).
Only the two sentences that begin "Under (H68)" use (H68), which the
published verification below 2^68 supplies; every other sentence holds
without it. [map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. A **cycle** is the set of points of one
periodic orbit, so each point counts once; `{1, 2}` is the trivial cycle.
Let P be the set of points of all nontrivial cycles, and put

    F(V) = #(P ∩ [1, V]),    theta = log2 3.

For a nontrivial cycle C with n points, K of them odd, put

    eta_C = n - K theta,    z_C = min C.

The **margin** `eta_C` is the excess, in bits, of `2^n` over `3^K`. Let
m be the number of maximal runs of consecutive odd points of C in cyclic
order, and R the ratio of the largest to the smallest first point of
such a run. C is **flat** when `R <= m`. These are the conventions of
[[research/g0_cycles/sdw_ceiling_anatomy_l116/flat_cycle_exclusion/_index|the
flat-cycle ruling, where R <= m is flat-cycle exclusion at exponent
one]].

**Hypothesis (H68).** The T-orbit of every positive integer below `2^68`
contains 1. The published verification of Barina supplies it; see
Standing.

**Claim (a), counting.** `F(V) <= 10 V^(19/20)` for every real `V >= 1`.

**Claim (b), collective margin.** For every real `Z >= 1`,

    sum of eta_C over the nontrivial cycles C with z_C >= Z
        <=  (50 / ln 2) Z^(-1/20),

each cycle counted once, cycles with the same n and K included. Under
(H68),

    sum of eta_C over all nontrivial cycles  <  1/4,

so every nontrivial cycle has `n = ceil(K theta)` and
`ceil(K theta) - K theta < 1/4`, whatever K is.

**Claim (c), flat cycles.** Put

    B(K) = (50 10^(1/19) / ln 2) (2 log2(2K) / K)^(1/380).

Every flat nontrivial cycle has `eta_C < B(K)`. `B(K)` decreases for
`K >= 2` and tends to 0, and the odd-step counts K of flat nontrivial
cycles form a set of natural density zero. Under (H68) a flat nontrivial
cycle has `ceil(K theta) - K theta < min(1/4, B(K))`.

Only the two sentences that begin "Under (H68)" use the published
computation. Claim (a), the first sentence of (b) and the rest of (c)
hold without it. Nothing here asserts that a nontrivial cycle exists.
