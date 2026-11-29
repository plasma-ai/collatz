# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
positive integers, write x_t = T^t(x) for the orbit of a positive
integer x. An anchor of the orbit is a time c >= 0 with x_c odd and
either c = 0 or x_(c-1) even; its depth is v2(x_c + 1), the exponent of
2 in x_c + 1. Fix an integer k >= 1 and put n = k + 1. A window of k
hops is a positive integer x together with anchors c_0 < c_1 < ... < c_k
of its orbit; for it put d_i = v2(x_(c_i) + 1), G_i = c_(i+1) - c_i - d_i
and K_i = G_i + d_(i+1) (the i-th hop length, 0 <= i < k),
N = K_0 + ... + K_(k-1) and h = log2(x_(c_0) + 1), with log2 the
base-2 logarithm. The window is admissible if 2 G_i < 3 d_(i+1) for
every i < k, N >= 100 h and N >= 1000 n log2(2n). Then every finite
sequence W_1, ..., W_M of admissible windows of k hops, taken on the
orbits of any positive integers, in which for every i < k the i-th hop
length increases strictly from W_r to W_(r+1) (1 <= r < M), has
M <= exp(1000 k), with exp the natural exponential. For k = 1 no window
is admissible. The proof uses Evertse and Ferretti (2013), Theorem 3.1,
as published. [map: T]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x, on the positive integers, and write `x_t = T^t(x)` for the orbit
of a positive integer x. An **anchor** of the orbit is a time `c >= 0`
at which a maximal run of odd values starts: `x_c` is odd, and `c = 0`
or `x_(c-1)` is even. Its **depth** is `v2(x_c + 1)`, the exponent of 2
in `x_c + 1`; the run of odd values from c has exactly that length.

Fix an integer `k >= 1` and put `n = k + 1`. A **window of k hops** is a
positive integer x with anchors `c_0 < c_1 < ... < c_k` of its orbit.
For it put

    d_i = v2(x_(c_i) + 1),    G_i = c_(i+1) - c_i - d_i,
    K_i = G_i + d_(i+1)    (the i-th hop length, 0 <= i < k),
    N = K_0 + ... + K_(k-1),    h = log2(x_(c_0) + 1).

`G_i` is the number of steps from the end of the run at `c_i` to the
next anchor of the window. The window is **admissible** when

    2 G_i < 3 d_(i+1)  for every i < k,    N >= 100 h,    N >= 1000 n log2(2n).

**Claim.** Let `W_1, ..., W_M` be admissible windows of k hops, taken on
the orbits of any positive integers, such that for every `i < k` the
i-th hop length increases strictly from `W_r` to `W_(r+1)`
(`1 <= r < M`). Then `M <= exp(1000 k)`.

For `k = 1` no window is admissible, so the claim has content only for
`k >= 2`.
