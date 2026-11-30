# The statement field

This is the exact `statement:` field of the claim card.

For an odd positive integer z put O(z) = (3z + 1) / 2^(v2(3z + 1)). A
path of length n is a sequence z_0, ..., z_n of odd positive integers
with z_(i+1) = O(z_i). For a real X >= 2, a band system below X is a
finite list of reals L_1 < ... < L_J with L_1 >= 1, L_(j+1) >= 8 L_j
and 4 L_J <= X; its bands are the intervals [L_j, 4 L_j) and U is their
union. The step of a path from z_i to z_(i+1) is clean when both
values lie in one band, and exceptional otherwise. Put
k = ceil((7/10) log2 X) and, for eps > 0, let E(X, U, eps) be the set
of the endpoints z_k of the paths of length k with z_0 and z_k in U and
with at most eps k exceptional steps; the other values of such a path
are not restricted. There are reals eps_0, with 0 < eps_0 <= 10^-4, and
X_0 such that, for every real X >= X_0 and every band system below X:
(a) E(X, U, eps_0) has at most X^0.499 elements.
(b) If z_0, z_1, ... is an orbit of O with pairwise distinct values,
in particular one that tends to infinity, and at most eps_0 N / 16 of
N consecutive indices have their value outside U, then
N <= 2 X^0.499 + 2k + 2J / eps_0.
(c) If O permutes cyclically a set of K odd positive integers that all
lie in [z, 4z), for a real z >= X_0 / 4, then K <= (4z)^0.499 and
K (n - K log2 3) < 2 z^(-0.002), where n is the sum of v2(3x + 1) over
the set.
X_0 is not effective, and nothing is asserted at any explicit X. The
proof uses the finite-place rational Subspace theorem with two
variables and the places infinity, 2 and 3, as published.
[map: odd-point Syracuse map]

# The Statement section of the card

This is the card's Statement section, which states the conventions
and the consequences the card draws.

## Statement

**The odd map.** For an odd positive integer z put

    O(z) = (3z + 1) / 2^(v2(3z + 1)),

the next odd value of the orbit of z. A **path** of length n is a
sequence `z_0, ..., z_n` of odd positive integers with
`z_(i+1) = O(z_i)`.

**Bands.** For a real `X >= 2`, a **band system below X** is a finite
list of reals `L_1 < ... < L_J` with

    L_1 >= 1,    L_(j+1) >= 8 L_j,    4 L_J <= X.

Its **bands** are the intervals `[L_j, 4 L_j)`, and U is their union. A
band covers two octaves, and consecutive bands are at least one octave
apart. The step of a path from `z_i` to `z_(i+1)` is **clean** when
both values lie in one band, and **exceptional** otherwise.

**The counted set.** Put `k = ceil((7/10) log2 X)`. For `eps > 0` let
`E(X, U, eps)` be the set of the endpoints `z_k` of the paths of length
k with `z_0` and `z_k` in U and with at most `eps k` exceptional steps.
The other values of such a path are not restricted: they may lie outside
U and above X.

**Claim.** There are reals `eps_0`, with `0 < eps_0 <= 10^-4`, and `X_0`
such that the following hold for every real `X >= X_0` and every band
system below X.

- **(a), the count.** `E(X, U, eps_0)` has at most `X^0.499` elements.
- **(b), sampling.** Let `z_0, z_1, ...` be an orbit of O with pairwise
  distinct values; an orbit that tends to infinity is one. If at most
  `eps_0 N / 16` of N consecutive indices have their value outside U,
  then

      N <= 2 X^0.499 + 2k + 2J / eps_0.

- **(c), cycles.** If O permutes cyclically a set of K odd positive
  integers that all lie in `[z, 4z)`, for a real `z >= X_0 / 4`, then
  `K <= (4z)^0.499` and `K (n - K log2 3) < 2 z^(-0.002)`, where n is
  the sum of `v2(3x + 1)` over the set, that is the number of points of
  the corresponding cycle of the shortcut map.

`X_0` is not effective, and nothing is asserted at any explicit X. The
proof uses one published theorem, named under Standing.
