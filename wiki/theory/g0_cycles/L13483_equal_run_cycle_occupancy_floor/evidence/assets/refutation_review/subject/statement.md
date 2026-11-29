# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
positive integers, fix an integer k >= 2 and put lam = floor(k log2 3),
l = lam - k and eps = k log2 3 - lam, so that 0 < eps < 1 and l >= 1.
Let a positive T-cycle have, over one least period, a parity word that
is a concatenation of m circuits, each circuit being k odd steps
followed by l or l+1 even steps. Its circuit starts are
x_i = 2^k a_i - 1 with a_i odd (0 <= i < m); put a_min = min_i a_i, so
that the least element of the cycle is x_min = 2^k a_min - 1. Then for
every integer j with 1 <= j <= k and 2^j < m:
log2(a_min + 1) > j lam - eps (1 - eps) (2^j + 1), and consequently
log2(x_min + 1) > k - 1 + j lam - (2^j + 1)/4. The order of the two
gap lengths along the cycle is arbitrary and m is unbounded. [map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers. In a cycle, a **circuit** is a maximal
run of odd steps followed by the maximal run of even steps after it. Fix
an integer `k >= 2` and put

    lam = floor(k log2 3),    l = lam - k,    eps = k log2 3 - lam,

so that `0 < eps < 1`, `3^k = 2^(lam + eps)` and `l >= 1`. The claim
concerns the positive cycles in which every circuit has exactly k odd
steps and either l even steps (a **short gap**) or l+1 even steps (a
**long gap**). These are the two gap lengths nearest the critical value
`k (log2 3 - 1)`. Let m be the number of circuits in one least period.

The circuit starts are `x_i = 2^k a_i - 1` with `a_i` odd, for
`0 <= i < m`. Put `a_min = min_i a_i`. The least element of the cycle is
`x_min = 2^k a_min - 1`.

**Claim.** For every integer j with `1 <= j <= k` and `2^j < m`,

    log2(a_min + 1) > j lam - eps (1 - eps) (2^j + 1),
    log2(x_min + 1) > k - 1 + j lam - (2^j + 1)/4.

Nothing is assumed about the order in which the two gap lengths occur,
and there is no upper bound on m.

**Size of the bound.** When `m > 8 lam` and `k >= 6`, a choice of j with
`4 lam <= 2^j < 8 lam` is allowed and gives
`log2(x_min + 1) > lam (log2 lam + 1) + k - 5/4`, about
`1.585 k (log2 k + 1.7)` bits. The [proof](_proof.md) derives this.
