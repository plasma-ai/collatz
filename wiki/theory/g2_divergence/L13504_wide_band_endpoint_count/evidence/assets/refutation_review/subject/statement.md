# The statement field

This is the exact `statement:` field of the claim card.

For an odd positive integer z put O(z) = (3z + 1) / 2^(v2(3z + 1)). A
path of length n is a sequence z_0, ..., z_n of odd positive integers
with z_(i+1) = O(z_i). Let R be 5 or 8. A band system of width R is a
finite list of reals L_1 < ... < L_J with L_1 >= 1 and
L_(j+1) >= 2 R L_j; its bands are the intervals [L_j, R L_j), U is
their union, and it is below X when R L_J <= X. A step of a path is
bad when its two values lie in no common band. Put alpha = log2 3,
d_5 = 285 / (360 alpha) = 0.49948... and
d_8 = 354 / (360 alpha) = 0.62041....
(a) For each R and every eta > 0 there are reals rho > 0, eps > 0 and
Y_0 such that, for every real Y >= Y_0 and every band system of width
R, with k = ceil((4/3) log3 Y): the paths of length k whose values all
lie in [Y^(1-rho), Y^(1+rho)] and that have at most eps k bad steps
have at most Y^(d_R + eta) distinct endpoints z_k in [Y, 2Y).
(b) For each R, every real sigma with d_R < sigma <= 1 and every
c > 0 there are delta > 0 and X_0 such that, for every real X >= X_0
and every band system of width R below X: if N >= c X^sigma
consecutive values of an orbit of O are pairwise distinct, then more
than delta N of them lie outside U. For R = 5 this includes
sigma = 1/2.
(c) There is z_0 such that, if O permutes cyclically a set of K odd
positive integers that all lie in [z, 5z), for a real z >= z_0, then
K <= z^0.4998 and K (n - K alpha) < z^(-0.0004), where n is the sum
of v2(3x + 1) over the set.
No threshold is effective, and nothing is asserted at any explicit
size. The proof uses the finite-place rational Subspace theorem with
two variables and the places infinity, 2 and 3, as published, and an
exact finite computation.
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

**Bands.** Let R be 5 or 8. A **band system of width R** is a finite
list of reals `L_1 < ... < L_J` with

    L_1 >= 1,    L_(j+1) >= 2 R L_j.

Its **bands** are the intervals `[L_j, R L_j)`, and U is their union.
Consecutive bands are at least one octave apart. The system is **below
X** when `R L_J <= X`. A step of a path is **bad** when its two values
lie in no common band.

**The exponents.** Put `alpha = log2 3` and

    d_5 = 285 / (360 alpha) = 0.49948...,
    d_8 = 354 / (360 alpha) = 0.62041... .

**Claim.**

- **(a), the count.** For each R and every `eta > 0` there are reals
  `rho > 0`, `eps > 0` and `Y_0` such that the following holds for every
  real `Y >= Y_0` and every band system of width R. Put
  `k = ceil((4/3) log3 Y)`. The paths of length k whose values all lie
  in `[Y^(1-rho), Y^(1+rho)]`, and that have at most `eps k` bad steps,
  have at most `Y^(d_R + eta)` distinct endpoints `z_k` in `[Y, 2Y)`.
- **(b), residence.** For each R, every real `sigma` with
  `d_R < sigma <= 1` and every `c > 0` there are `delta > 0` and `X_0`
  such that the following holds for every real `X >= X_0` and every
  band system of width R below X. If `N >= c X^sigma` consecutive
  values of an orbit of O are pairwise distinct, then more than
  `delta N` of them lie outside U. For `R = 5` this includes
  `sigma = 1/2`.
- **(c), cycles.** There is `z_0` such that, if O permutes cyclically a
  set of K odd positive integers that all lie in `[z, 5z)`, for a real
  `z >= z_0`, then `K <= z^0.4998` and
  `K (n - K alpha) < z^(-0.0004)`, where n is the sum of `v2(3x + 1)`
  over the set, that is the number of points of the corresponding cycle
  of the shortcut map.

No threshold is effective, and nothing is asserted at any explicit size.
The proof uses one published theorem and one exact finite computation,
both named under Standing.
