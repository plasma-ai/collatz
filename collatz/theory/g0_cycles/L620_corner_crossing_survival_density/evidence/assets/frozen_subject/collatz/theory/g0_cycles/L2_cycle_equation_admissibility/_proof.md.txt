---
name: theory/g0_cycles/L2_cycle_equation_admissibility/_proof
desc: |
  Proof of L2 (cycle equation + admissibility): the orbit formula
  by induction, the cycle equation by closing it up, the four
  consequences, and the integrality-forces-parity-match remark.
tags: []
sources: []
created: 2026-07-23T16:35:50Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L2_cycle_equation_admissibility/_proof

***

Conventions: shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
integers. For any integer x write v(x) := 1 if x is odd, 0 if x is even;
then in both cases T(x) = (3^{v(x)} x + v(x)) / 2.

## Lemma A (orbit formula)

Let x_0 be an integer, x_{j+1} := T(x_j), and v_j := v(x_j). For every
j >= 0:

    x_j = (3^{a_j} x_0 + rho_j) / 2^j,

where a_j := v_0 + ... + v_{j-1} and

    rho_j := sum over 0 <= i < j with v_i = 1 of
             3^{(number of odd steps strictly after i, before j)} * 2^i
           = sum_{0 <= i < j} v_i * 3^{a_j - a_{i+1}} * 2^i.

*Proof.* Induction on j. Base j = 0: x_0 = (3^0 x_0 + 0) / 2^0 with
rho_0 = 0 (empty sum). Step: assume the formula at j. Then

    x_{j+1} = (3^{v_j} x_j + v_j) / 2
            = (3^{v_j} (3^{a_j} x_0 + rho_j) / 2^j + v_j) / 2
            = (3^{a_j + v_j} x_0 + 3^{v_j} rho_j + 2^j v_j) / 2^{j+1}.

Now a_{j+1} = a_j + v_j, and rho_{j+1} = 3^{v_j} rho_j + 2^j v_j agrees
with the defining sum: each existing term (index i < j) has its count of
odd steps strictly after i increase by exactly v_j, and the new index
i = j contributes 2^j (with exponent 3^0) iff v_j = 1. QED

The same induction works verbatim with x_0 an arbitrary rational and the
parities v_j *prescribed* rather than read off the iterates: the affine
composite along any 0/1 word v satisfies the identity with a = sum of v and
rho accumulated by the same recurrence. This formal version is what the
machine evidence exercises on random words.

## Theorem (cycle equation)

Let x_0, x_1, ..., x_n = x_0 be a T-cycle traversal of period n >= 1 (not
necessarily minimal), with k := a_n odd steps, at positions
0 <= q_1 < q_2 < ... < q_k <= n - 1 (i.e. v_{q_i} = 1). Then

    x_0 * (2^n - 3^k) = rho_n = sum_{i=1}^{k} 3^{k-i} * 2^{q_i}.

*Proof.* Lemma A at j = n with x_n = x_0 gives
2^n x_0 = 3^k x_0 + rho_n. For the explicit form of rho_n: the number of
odd steps strictly after position q_i is k - i. QED

## Consequences

**(a) k >= 1 and n >= 1 for every cycle on the nonzero integers.** If
k = 0 the equation reads x_0 (2^n - 1) = 0, so n = 0 (as x_0 != 0), against
n >= 1.

**(b) Positive cycles force 2^n > 3^k.** All k >= 1 terms of rho_n are
positive, so rho_n > 0; with x_0 > 0 the equation forces 2^n - 3^k > 0.
The sign flips for cycles with all elements negative: rho_n > 0 still, and
x_0 < 0 forces 2^n < 3^k -- the behaviour of the known negative cycles;
see [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] for the instance
checks.

**(c) Sharp rho bounds.** Call a position set *admissible* when
0 <= q_1 < ... < q_k <= n - 1. Then q_i >= i - 1 and q_i <= n - k + i - 1
(k increasing integers inside [0, n-1]), so, using the factorization
identity sum_{i=1}^{k} 3^{k-i} 2^{i-1} = (3^k - 2^k) / (3 - 2) =
3^k - 2^k:

    3^k - 2^k <= rho_n <= 2^{n-k} (3^k - 2^k),

with equality on the left iff q_i = i - 1 for all i (all odd steps first)
and on the right iff q_i = n - k + i - 1 for all i (all odd steps last).
For the equality characterizations: each term 3^{k-i} 2^{q_i} is bounded
by its extremal value monotonically in q_i, so the sum attains an extreme
iff every term does.

**(d) Minimum normalization.** Rotate a minimal-period cycle on Z+ to
start at its least element x_min (the orbit is finite, so its minimum is a
cycle element of the same period). Then x_min is odd -- an even x_min
would give T(x_min) = x_min / 2 < x_min inside the cycle -- hence
q_1 = 0, and

    x_min = rho_n / (2^n - 3^k), with
    (3^k - 2^k) / (2^n - 3^k) <= x_min <= 2^{n-k} (3^k - 2^k) / (2^n - 3^k)

by (b) and (c). (Division-free form: x_min (2^n - 3^k) = rho_n with
2^n - 3^k > 0, and the bounds read on rho_n directly.) The transported
upper bound inherits the generic admissible-set extremum of (c); under
the forced q_1 = 0 that extremizer (all odd steps last) is excluded, so
the upper bound is not attained here -- no tightness is claimed for (d),
and it should not be cited as sharp.

**(e) Realizability caveat (necessary, not sufficient).** The equation is
a *necessary* condition. Conversely, an arbitrary parity word
v in {0,1}^n with k ones defines x(v) := rho(v) / (2^n - 3^k) as a
rational (when 2^n != 3^k, i.e. always for k >= 1), and by the formal
Lemma A the affine maps prescribed by v return x(v) to itself -- but x(v)
is an actual T-cycle element only if x(v) is a nonzero integer and the
true parities of its iterates match v. Integrality alone is not claimed
sufficient for a *positive* cycle: x(v) can be negative (see the remark
below). This gap -- sign and integrality -- is where uniform exclusion
must live; see [[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]],
the real-relaxation barrier.

## Remark (integrality forces parity match)

If x(v) is a nonzero integer, the true parities of its T-iterates match v
exactly; the word is realized by the integer cycle through x(v) (possibly
negative, possibly traversed with non-minimal period).

*Proof.* Write y_0 = x(v), y_{j+1} = (3^{v_j} y_j + v_j) / 2 for the
affine iterates, which satisfy y_n = y_0. Suppose some step mismatches;
take the first, at position j, so y_j is an integer whose parity differs
from v_j. Then 3^{v_j} y_j + v_j is odd (v_j = 1 with y_j even gives odd;
v_j = 0 with y_j odd gives odd), so y_{j+1} has 2-adic valuation -1. And
once the valuation of y is negative it strictly decreases at every step:
v2(3^{v} y + v) = v2(y) for v2(y) < 0 (the added v in {0, 1} has
valuation >= 0), and the division by 2 lowers it by one more. So
y_j, y_{j+1}, ... can never return to the integer y_0, contradicting
y_n = y_0. Hence no mismatch exists, and the affine iterates are the true
T-iterates of x(v). QED

The remark relocates the realizability gap: for excluding positive cycles
the open conditions are that x(v) be an integer and that it be positive --
parity fidelity is free. The word (1, 1, 0) shows the sign condition is
real: its realizer is -5, an actual negative cycle.
