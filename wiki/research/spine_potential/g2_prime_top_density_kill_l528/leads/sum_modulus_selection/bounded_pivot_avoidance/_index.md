---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance
title: Bounded pivots and integral congruence avoidance
desc: |
  An exact bounded-pivot lift isolates the missing congruence estimate.
  A qualifying window has a cyclic chart whose escaping free minimum is
  ceil(delta/8), even in ten dimensions. Every bounded pivot and
  ten-coordinate block with nonzero prime character has a large gap
  above its index's tenth root. The exponential selector remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T20:34:58Z
---

# Bounded pivots and integral congruence avoidance

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/bounded_pivot_avoidance/evidence/_index|evidence/]]: Exact replay of the qualifying r=613 prefix and its bounded cyclic
chart, prime character, ten-coordinate escaping minimum and lift.
Integer inequalities certify the all-pivot volume comparison.

***

**Standing.** Author-recorded construction and finite hypothesis test by
Plasma AI. This account proves neither a source-uniform height bound nor
a counterexample to eventual modular selection. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
criterion]] remains conditional on sufficiently short escaping vectors
or a full rational span at unbounded usable levels.

Write M=M_r, n=2r+1 and Lambda=ker_Z M, with
M[i,k]=a_(2r+1+i-k), 0<=i<r and 0<=k<=2r. A usable level is an actual
difference-complexity jump over p=5 or 23, full and untrapped over that
same field, with E_r<r/10 in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/difference_quotient|signed-agreement
convention]]. The intended output is q in Lambda with p not dividing
sum q and height at most 2^(cr), for one fixed c<5 at unbounded such
levels. The extension beyond pair balance and then full L528 is separate.

## A bounded pivot controls the lift, not integrality

Choose a nonsingular column minor B=M_I. If a free column m_j has a
coordinate of B^(-1)m_j with absolute value greater than 2, replace
that pivot column by m_j. Cramer's rule multiplies the absolute
determinant by that coordinate's absolute value. Every sign minor has
absolute determinant at most r^(r/2). Thus fewer than
1+(r/2)log_2(r) such exchanges occur, and the resulting pivot satisfies

```text
|(B^(-1)m_j)[l]| <= 2                         (all free j and pivot l).
```

This is an exact finite construction using rational comparisons. It
does not assert a cheap implementation, a cyclic quotient, or preservation
of invertibility of B modulo p.

For J a set of k free coordinates, let C_J contain those columns and put

```text
K_J = {x in Z^J : C_J x belongs to B Z^r},
U_J x = (pivot coordinates -B^(-1)C_J x; free coordinates x).
```

The map U_J is an integral bijection from K_J onto the kernel vectors
supported on I union J. Its height obeys

```text
||U_J x||_infinity <= 2k ||x||_infinity.
```

The prime character is sigma_J(x)=sum(U_J x) modulo p, evaluated after
the integral lift. Rational entries of B^(-1) cannot be reduced modulo p
when p divides det B.

Consequently an x with sigma_J(x) nonzero and height at most 2^(3r)
would give the required selector at c=9/2 for all sufficiently large r,
even with k<=r+1. No such bound on x follows from the lift inequality.

## The congruence index and a cyclic chart

Let L=M Z^n and g=[Z^r:L]. For any J, the image of C_J in
L/B Z^r is finite, and

```text
[Z^J:K_J] = |image(C_J)| <= [L:B Z^r] = |det B|/g.
```

All columns of a sign matrix belong to the parity lattice
P={y in Z^r: all y_i have the same parity}. Hence g>=2^(r-1), giving

```text
[Z^J:K_J] <= r^(r/2)/2^(r-1).                         (1)
```

If L/B Z^r is cyclic of order delta and a free column m_0 generates
it, write m_j=t_j m_0 in that quotient, with t_0=1. Then

```text
K_J = {x : x_0 + sum_(j in J minus {0}) t_j x_j = 0 mod delta}
```

for J containing 0. Its integral basis consists of delta e_0 and
e_j-t_j e_0. The union of these bases over the two-coordinate planes
generates the entire free-coordinate kernel lattice. At a full and
untrapped p-level, sigma is therefore nonzero on at least one such
plane. Enlarging that plane preserves nonzeroness. This assertion gives
no height bound for a short escaping vector.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/_index|integral
saturation argument]] also distinguishes a rational spanning family from
an integral basis. If independent b_1,...,b_k in K_J span its rational
space and sigma_J is nonzero, either some b_i escapes or an integral
escaping x_0 can be reduced by nearest integer multiples of the b_i.
In the latter case all b_i are killed by sigma_J, so the remainder still
escapes and has height at most one half of sum_i ||b_i||_infinity.
Thus a short full rational span in one escaping plane or block suffices
after this actual integral reduction. Simply selecting a member of an
arbitrary rational spanning family does not implement that reduction.

## An exact chart from a unit-leading recurrence

The following construction identifies both the cyclic quotient and the
prime character without inverting a large matrix.

Suppose G has degree e=r+1, leading coefficient +/-1, G(1)=0, and
[GF]_j=0 for e+1<=j<=3r. Suppose the first e columns of M have rank r,
with primitive integer kernel generator R of degree less than e.
For 0<=j<=2r, let w_j be the coefficient vector of X^j modulo G.
Polynomial division is integral, and every multiple of G occurring in
that division belongs to Lambda. Therefore M X^j=M w_j.

Choose t with R_t nonzero, and take the first e columns except t as B.
They are independent: a relation on them would be a multiple of R
with zero t coordinate. All columns of M are integral combinations of
the first e, and the omitted column generates L/B Z^r. Its exact order
is delta=|R_t|. Indeed, the integer relations on the first e columns
are precisely Z R, so a multiple h of the omitted column belongs to
B Z^r exactly when R_t divides h.

For every free j the reconstruction coefficients and residue are

```text
(B^(-1)m_j)[l] = (w_j)_l - (w_j)_t R_l/R_t,     l != t,
t_j = (w_j)_t.                                           (2)
```

Writing h=sum_j t_j x_j, the integral condition is R_t|h. The complete
lift is

```text
q_j = x_j                                      (free j),
q_l = (h/R_t) R_l - sum_j x_j (w_j)_l           (pivot l),
q modulo G = (h/R_t) R,
sum q = (h/R_t) R(1).                                    (3)
```

The last identity follows also from w_j(1)=1. It exhibits the relevant
integer quotient before any reduction modulo p. In particular, if
p does not divide R(1), escape is equivalent to p not dividing h/R_t.

## A qualifying ten-coordinate test

Use the unchanged literal prefix in
`restricted_minima/evidence/assets/interleaved.json`, with its exact
monic quotient argument and full finite qualification. It has r=613,
p=5, an actual jump L_g(1224)=612 to L_g(1225)=613, direct ranks
613 and 614, and the complete signed-score bound
E_613<12355/250<613/10. Its recurrence is

```text
G=(1-X^302)(1+X^2+...+X^312),
deg G=614,          G(1)=0.
```

Choose t=274, where |R_t| is maximal. Formula (2) gives a cyclic chart
whose reconstruction coefficients all have absolute value less than
8/5, and hence at most 2. Delta=|R_274| has 708 binary digits, with
delta=3 modulo 5, while R(1)=4 modulo 5.

Among all 614 free columns, the only nonzero residues are

| Free column j | t_j |
| --- | --- |
| 274 | 1 |
| 614 | 1 |
| 890 | -1 |
| 916 | 1 |
| 928 | 1 |
| 1192 | -1 |
| 1204 | -1 |
| 1218 | 1 |

Take J to be these eight columns together with 615 and 616, which have
residue zero. This has k=10=ceil(log_2 613). By (3), every escaping x
satisfies |h|>=delta, whereas |h|<=8||x||_infinity. Thus

```text
min {||x||_infinity : x in K_J, sigma_J(x)!=0} = ceil(delta/8).   (4)
```

For attainment, partition delta into eight nonnegative integers
differing by at most one, and multiply them by the residue signs and
the sign of R_t. Use those values on the eight active coordinates and
zero on the other two. Then h=R_t, so (3) is integral and has sum R(1).
The free height lies strictly between 2^704 and 2^705. The displayed
lift has height below 2^708 and satisfies all original Mq=0 equations.

The minimum in (4) is more than 2^633 delta^(1/10). Adding further
zero-residue coordinates cannot lower its free-coordinate minimum.
This prime-avoidance minimum lies far above the tenth root of its
index on the actual qualifying class, despite simultaneous cyclicity
and bounded reconstruction. It is not a failure of the proposed 2^(3r) allowance:
the explicit vector lies well below that allowance here.

## Changing the pivot cannot repair the volume estimate here

The retained quotient certificate proves that every escaping vector
in the original Lambda has height greater than 2^704. Consider any
pivot satisfying the reconstruction bound 2 and any ten free columns
whose character is nonzero. For every escaping x in their K_J,

```text
2^704 < ||U_J x||_infinity <= 20||x||_infinity,
so ||x||_infinity > 2^699.
```

Write delta_J=[Z^J:K_J], with no cyclicity assumption. Bound (1) and
the exact integer comparison

```text
613^613 < 2^(2(2230+612))
```

give delta_J<2^2230 and delta_J^(1/10)<2^223. Consequently

```text
||x||_infinity > 2^476 delta_J^(1/10).                         (5)
```

This conclusion covers every qualifying choice of pivot and block at
this fixed input. It does not assert failure at unbounded levels or
rule out a source-dependent eventual constant. A determinant controls
a product of successive minima; adaptive choice of coordinates has
not turned it into a bound on the escaping minimum.

## Proof sketch, failure and remaining obligation

The intended chain is: choose a bounded pivot, choose an integral
congruence block on which the prime character is nonzero, construct an
escaping vector of height at most 2^(3r), and apply the lift and SM(a)
at the same unbounded actual low-collision jump levels. The bounded
pivot construction and the conditional lift are proved. Cyclicity and
the quantitative congruence estimate are not universal consequences
of those constructions.

The attempted repair of the fixed-plane rate used k about log(r),
since (1) then puts delta_J^(1/k) inside an exponential budget. The
test isolates the failure: nearly all free directions can lie in the
prime kernel, while the remaining direction costs a positive fraction
of delta. Both the explicit chart and the all-pivot comparison show
why dimension and determinant alone do not supply the needed estimate.

The uniform height link has not advanced. Its 2^(3r) form is neither
proved nor refuted by this test. Retrying this approach requires an
additional arithmetic property of the actual source windows that
bounds the escaping direction, or a proved alternative contradiction
when that property fails. Merely enlarging J, changing the bounded
pivot, or taking a determinant root does not supply it. No such
source-uniform property is established here.

The finite recurrence in this test also has the four-term multiple
(1-X^302)(1-X^314). As explained in the restricted-minimum account,
long right-maximal runs of such bounded-weight relations are already
covered by L797. The test therefore does not obstruct a dichotomy
that returns a selector or that weighted alternative. Producing either
output from every failed short selection remains an unproved inverse
implication; recognizing this particular alternative is not that proof.

The [evidence contract](evidence/_index.md) describes the fresh replay,
exact input closure and the distinction between the finite comparison
and these open asymptotic obligations.
