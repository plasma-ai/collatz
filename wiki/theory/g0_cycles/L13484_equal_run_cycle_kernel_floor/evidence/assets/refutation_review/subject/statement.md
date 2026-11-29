# The statement field

This is the exact `statement:` field of the claim card.

For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
positive integers, fix an integer k >= 2 and put lam = floor(k log2 3),
l = lam - k and eps = k log2 3 - lam, so that 0 < eps < 1 and l >= 1.
Let a positive T-cycle have, over one least period, a parity word that
is a concatenation of m circuits, each circuit being k odd steps
followed by l even steps (a short gap) or l+1 even steps (a long gap);
let m1 be the number of long gaps, and read gcd(m, 0) as m. Let x_0 be
a circuit start, let zeta_i in {0, 1} (i >= 0, continued with period
m) be 1 exactly when the i-th circuit from x_0 has a long gap, and put
z_j = zeta_0 + ... + zeta_(j-1). For an integer r >= 1 let Lam_r be the
set of q = (q_0, ..., q_(2r)) in Z^(2r+1) with
sum_{i=0}^{2r} q_i 2^(z_(n-i)) = 0 for n = 2r+1, ..., 3r, and for q in
Lam_r put gamma_n(q) = sum_{i=0}^{2r} q_i 2^(z_(3r+1+n-i) - z_(n+r+1))
(integers, n >= 0), Gamma(q) = max_n |gamma_n(q)| and
|q|_1 = sum_i |q_i|. (i) If q in Lam_r is nonzero, Gamma(q) < 2^lam and
2r < m / gcd(m, m1), then
3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))) > 2^(lam (3r+1) + z_(r+1)).
(ii) If (2r+1)^2 16^r <= 2^lam and 2r < m / gcd(m, m1), then the least
element x_min of the cycle satisfies
log2(x_min + (2r+1) 4^r) > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).
The order of the two gap lengths along the cycle is arbitrary and m is
unbounded. [map: T]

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
**long gap**). Let m be the number of circuits in one least period and
`m1` the number of long gaps among them; read `gcd(m, 0)` as m.

Fix a circuit start `x_0`. For `i >= 0` let `zeta_i = 1` when the i-th
circuit from `x_0` has a long gap and `zeta_i = 0` otherwise, continued
with period m, and let

    z_j = zeta_0 + ... + zeta_(j-1)    (z_0 = 0).

For an integer `r >= 1` the **kernel lattice** `Lam_r` is the set of
integer vectors `q = (q_0, ..., q_(2r))` with

    sum_{i=0}^{2r} q_i 2^(z_(n-i)) = 0    for n = 2r+1, ..., 3r.

For `q` in `Lam_r` and `n >= 0` put

    gamma_n(q) = sum_{i=0}^{2r} q_i 2^(z_(3r+1+n-i) - z_(n+r+1)),
    Gamma(q) = max_n |gamma_n(q)|,    |q|_1 = sum_i |q_i|.

The exponents are nonnegative, so each `gamma_n(q)` is an integer, and
the sequence is periodic in n, so the maximum exists.

**Claim (i), one kernel vector.** If `q` in `Lam_r` is nonzero,
`Gamma(q) < 2^lam` and `2r < m / gcd(m, m1)`, then

    3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))) > 2^(lam (3r+1) + z_(r+1)).

**Claim (ii), explicit form.** If `(2r+1)^2 16^r <= 2^lam` and
`2r < m / gcd(m, m1)`, then the least element `x_min` of the cycle
satisfies

    log2(x_min + (2r+1) 4^r) > (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).

Nothing is assumed about the order in which the two gap lengths occur,
and there is no upper bound on m.

**Size of the bound.** The condition `(2r+1)^2 16^r <= 2^lam` allows r
up to `lam/4 - O(log lam)`. With such r the right side of (ii) is
`lam^2 / 4 - O(lam log lam)`, quadratic in k.
