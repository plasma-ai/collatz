---
name: theory/models_computation/L5844_long_odd_head_normal_form/_proof
desc: "Residual compiler identities, a fixed-tail cutoff and a complete bound on residual odd reserve."
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5844_long_odd_head_normal_form/_proof

***

Use the coordinates, counts and dyadic guards of
[[theory/models_computation/L5843_affine_count_decoder/_index|L5843's complete decoder]].
Write f=o^t g, where g starts u or p and has counts (a,b).
Put B=g(0)=-D/2^b with D odd, and c=b-a. A cycle head H is strictly
paying when ch(H)<ch(f); it is reduced when its final integer 2,3
loops have been removed. The conclusions concern each fixed g.

## Residual compiler

Let H0 first send B to zero, with counts (a+e,b). For integers
s>=0 and t>=e+s, choose a guarded head J sending

    3^s / 2^(e+s-1)  to  2.

Then H=H0 V^(t-e-s) J sends f(2) to 2. Indeed the difference
between f(2) and B is 3^(t+a)2^(1-t-b); applying H0 multiplies
this difference by 2^b/3^(a+e), leaving 3^(t-e)2^(1-t).
The middle V run leaves exactly the stated input to J.

Set beta=a_J-s and epsilon=b_J-e-s. The full affine composition
fixes x=-3 and has shifted multiplier

    Hf(x)+3 = 2^epsilon 3^(-beta)(x+3),
    Delta W = 2epsilon-3beta = -2e+s+ch(J).

For an actual boundary x+3=2w3^K with a literal forward word f,
K>=beta, 1+epsilon>=0 and Delta W<0, every inverse guard transfers
from the dyadic calculation. In detail, the actual v starts at
2-2w3^K, and its discrepancy from the shadow retains a factor of 3
until each of the total a_f+beta ternary inverse divisions has been
performed. Guarded U,V steps therefore preserve actual integrality;
P has no ternary guard. On nonnegative actual indices all accepted
inverse steps remain nonnegative. The endpoint has shifted factors
w2^(1+epsilon)3^(K-beta). Applying all remaining UV pairs gives
the smaller canonical original by
[[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840's strict monotonicity in W at fixed w]].
An earlier original requires its own endpoint comparison.

The following strict repairs have no paying s=0 finisher, but do
have the displayed residual finisher:

| e | s | J | beta | epsilon | Delta W |
| --- | --- | --- | --- | --- | --- |
| 11 | 1 | PPUVVUVV | 5 | 0 | -15 |
| 17 | 1 | PPUVVVVVPVUVV | 9 | 0 | -27 |
| 29 | 2 | PPPVUVVPUVVVUUUVVVVVVV | 16 | 0 | -48 |

The decoder proves the three s=0 exclusions; direct guarded replay
proves the positive entries. Thus stripping the whole odd reserve
before selecting a finishing head loses valid productions.

## Eventual factorization at each fixed tail

Define L by the exact inequalities

    (3/2)^L <= 6^c(1+D/2^b) < (3/2)^(L+1),
    T_g = 2c+1+L.

Suppose t>=2 and t>T_g. Put a_F=t+a and b_F=t+b. The reduced
denominator exponent of f(2) is b_F-1. L5843 gives
b_H in {b_F-1,b_F,b_F+1}. Strict payment then implies
a_H>=a_F and c_H=b_H-a_H<=c: if a_H<=a_F-1 the charge difference
is at least -2+3>0, and if c_H>=c+1 it is again positive.
Here c_H counts each U once and each P twice.

For the first a_F inverse ternary divisions, the same head is
guarded on B: the difference f(2)-B retains the unspent factor
of 3. Before its first integer the B shadow consumes at most b+1
binary cost. If that first integer is j!=0, all subsequent guarded
integer states remain nonzero.

On rationals, |v|+1 does not increase under V, grows by at most 4/3
under U and at most 4 under P. Thus |j|<=2^c(1+|B|).
On nonzero integers U increases absolute value by at most 5/3,
P by at most 5 and V multiplies it by exactly 2/3. The total U/P
growth is at most 3^c. Since a nonzero integer has magnitude at
least one, there can be at most L further V letters, and at most c
further U letters. Consequently

    a_F <= b+1+c+L,
    t <= 2c+1+L = T_g,

a contradiction. Thus the first integer is zero. Its prefix H0
has binary count exactly b. Since c_H<=c, its ternary excess
e=a_H0-a is nonnegative. If e=0, the remaining non-V budget is
zero, so only cancellation by V remains and payment is impossible.
Absorb all subsequent leading V letters into the middle V run.
There are at most t-e such letters before the remaining state is
an integer; any negative residual ternary power would violate a
dyadic guard. This gives s>=0, t>=e+s and the residual form above.

## A complete bound for residual finishers

For a reduced paying residual head J put d=e+s-1. The three-count
rule gives epsilon in {-1,0,1}; payment forces beta>=0 and
b_J-a_J<=e. If s>0 and J no longer starts with V, its first letter
must be P. On the constant zero shadow U is unguarded, while P
takes zero to 1 and uses two units of non-V cost. The next s ternary
divisions are guarded on this integer shadow: the difference from
the actual residual state retains its remaining power of 3.

At most e-2 non-V units remain. From the integer 1, the same
magnitude estimate bounds the number of V letters by
floor(log_(3/2)(3^(e-2))) and the number of U letters by e-2.
Therefore

    s <= e-2+floor(log_(3/2)(3^(e-2)))  if s>0.

For e=1 only s=0 can occur; its state is the integer 1, which
cannot reach 2. Thus productive excesses begin at e=2. Zero heads
also satisfy e<=b-a-1. These bounds make the list of zero heads and
normalized residual finishers finite and complete. For any fixed g,
all t<=T_g are decided by L5843, and all sufficiently large t are
described by this finite residual list. An eventual productive head
exists precisely when that list is nonempty.

## Limits and checks

The evidence compares the complete (beta,epsilon) spectra with this
normal form on all 728 tails of lengths at most six, at T_g+1 and
T_g+7, giving 1456 comparisons. It decides the complete residual
finisher lists for e<=64; e=7 is a genuine hole, not an unsearched
case. No all-e pattern is inferred.

The theorem fixes g before bounding t. Along an unpaid actual orbit
g, D and T_g can all grow. It therefore provides neither occurrence
of a productive tail nor a decreasing outer rank. Positive-original
integrality and the final threshold comparison cannot be replaced
by the dyadic calculation or by the size of a finite guard union.
