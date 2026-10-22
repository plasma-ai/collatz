---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima
title: Restricted minima and an integral quotient
desc: |
  Sublattice avoidance retains a determinant/minimum estimate after an
  exact integral lift. A qualifying window has 613 independent
  height-one nonescaping directions and a certified escaping height
  strictly between 2^704 and 2^708. No asymptotic selector is proved.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T12:50:33Z
---

# Restricted minima and an integral quotient

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence/_index|evidence/]]: Exact replay of the interleaved r=613 window: complete signed score,
actual jump and rank certificates, a monic recurrence and primitive
quotient generator, and bounds on every integral modular witness.

***

**Standing.** Author investigation by Plasma AI. The quotient and lifting
arguments below are elementary author-recorded proofs. The geometry bound
uses the published source stated below. The finite example has exact
executable evidence, including a lower bound applying to every escaping
integer vector. None of these results proves an eventual height estimate.

Use the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
lead's]] matrix and integral kernel

```text
M_r[i,k]=a_(2r+1+i-k),   0<=i<r, 0<=k<=2r,
Lambda=ker_Z M_r,       a_j in {-1,1}.
```

At a full, untrapped level over an odd prime p, put n=2r+1, d=r+1,
V=ker_R M_r, K=V intersect [-1,1]^n, and

```text
Gamma_p={q in Lambda: p divides sum q_k},
mu_p=lambda_1(K,Gamma_p),
h_p=min{||q||_infinity: q in Lambda \ Gamma_p}.
```

The kernel reduction argument on the sum-modulus lead gives
[Lambda:Gamma_p]=p. Thus Gamma_p is a proper lattice of the same
rank as Lambda, rather than a lattice in a proper real subspace.

The target remains a fixed c<5 and an unbounded set of actual
Lemma-J levels over 5 or 23 with E_r<r/10 and h_p<=2^(cr), or
the corresponding full rational spanning bound of SM(b).
The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/difference_quotient|signed
score and its low-collision domain]] are unchanged.

## What restricted-minimum avoidance supplies

Henk and Thiel, *Restricted Successive Minima*, Pacific J. Math. 269
(2014), 341--354,
[[../library/henk_thiel_2014_restricted_successive_minima/corollary_1_3|Corollary
1.3]] on page 343, gives

```text
h_p <= 2^d det(Lambda)/(mu_p^(d-1) vol_d(K))
       + lambda_1(K,Lambda).
```

The [published paper](https://msp.org/pjm/2014/269-2/pjm-v269-n2-p06-p.pdf)
was read through that statement and its section 3 argument; the displayed
corollary was checked on the page image. This use imports the corollary,
Minkowski's first theorem and Vaaler's cube-section inequality, the latter
two as stated on the paper's pages 341--342. Their external proofs have
not been reconstructed here. This source use has no independent
verification.

Let Delta be the gcd of the r-row minors of M_r. Complementary primitive
exterior coordinates give

```text
det(Lambda)=sqrt(det(M_r M_r^t))/Delta
           <= n^(r/2)/2^(r-1).
```

Indeed the row lattice has covolume sqrt(det(M_r M_r^t)); saturation
divides it by Delta, and a primitive lattice and its orthogonal integer
kernel have equal covolume. Subtracting the first row from each other
row of a sign minor shows 2^(r-1) divides Delta. Hadamard bounds
the row Gram determinant. All determinants here are intrinsic
Euclidean covolumes.

The quoted cube-section inequality gives vol_d(K)>=2^d, and
Minkowski gives lambda_1(K,Lambda)<=det(Lambda)^(1/d)<=sqrt(n).
Consequently the specialization is

```text
h_p <= det(Lambda)/mu_p^r + sqrt(n).                    (1)
```

For example, mu_p>=sqrt(n)/32 would imply
h_p<=2*16^r+sqrt(n), within the SM budget eventually.
That sufficient first-minimum estimate is false on the finite
qualifying class: the example below has n=1227 and mu_5=1.
This does not refute an unspecified eventual estimate or (1).

## Removing short directions has an exact integral lift

Let b_1,...,b_k be independent members of Gamma_p of height at
most T. Set U=span_R{b_i} and L=Lambda intersect U. If
L is not contained in Gamma_p, there is an escaping integer vector
of height at most kT/2. To see this, take q in L\Gamma_p, write
q=sum t_i b_i, and subtract sum round(t_i)b_i. The difference
is still integral and escaping and has the stated height.
The displayed b_i need not be a basis of L.

Suppose instead L is contained in Gamma_p and k<d. Let pi be
orthogonal projection from V onto W=V intersect U^perp, and put

```text
Lambda_bar=pi(Lambda),  Gamma_bar=pi(Gamma_p),  K_bar=pi(K).
```

These are lattices of rank m=d-k, and
[Lambda_bar:Gamma_bar]=p. The exact kernel L is primitive in
Lambda, so a basis of L extends to one of Lambda; projecting
the added basis vectors proves discreteness and

```text
det(Lambda_bar)=det(Lambda)/det(L).                     (2)
```

The index assertion follows from L contained in Gamma_p.
An escaping y in Lambda_bar of K_bar-gauge at most H has an
integral escaping lift of height at most H+kT/2. Choose v in V
with pi(v)=y and ||v||_infinity<=H, and any integral lift q in
Lambda. Write q-v=sum t_i b_i and subtract the rounded combination.
The same norm estimate applies, and the quotient coset remains
escaping. Thus no rational-vector denominator is being ignored.

For m>=2, write D=det(Lambda)/det(L) and
mu_bar=lambda_1(K_bar,Gamma_bar). Applying the same source bound
in W gives the sufficient estimate

```text
h_p <= D/mu_bar^(m-1) + D^(1/m) + kT/2.                (3)
```

Here K_bar contains W intersect [-1,1]^n, so the quoted
cube-section bound still gives vol_m(K_bar)>=2^m.
For m=1, a shortest nonzero generator of Lambda_bar escapes;
the rounding argument still applies directly.

Equations (2)--(3) supply an integral construction conditional
on a bound for the projected lattice. They do not estimate its
determinant or first minimum. In particular, removing one or a
few short directions is not justified by the low signed score.

## A monic recurrence gives a computable quotient

There is a denominator-free specialization. Suppose G in Z[X]
has degree e<=2r, leading coefficient 1 or -1, G(1)=0, and

```text
[GF]_j=0 for e+1<=j<=3r.                               (4)
```

Every X^s G with 0<=s<=2r-e belongs to Lambda. Division by
G gives each integral q of degree at most 2r a unique expression

```text
q=G S+T,   S,T integral,   deg S<=2r-e,   deg T<e.
```

Condition (4) proves q in Lambda if and only if T in Lambda.
Moreover q(1)=T(1). Hence

```text
Lambda = G Z[X]_(<=2r-e) direct_sum Lambda_<e,          (5)
```

where Lambda_<e is the integral kernel restricted to degrees
below e. This proves saturation of the multiple sublattice,
not merely rational independence of its generators.

Let B_G be the integer matrix whose k-th column is the coefficient
vector of X^k mod G, 0<=k<=2r, in degrees below e. Then
T=B_G q. If M_r has rank r and e=r+1, Lambda_<e has rank one.
Let R be a primitive integer generator. For every q in Lambda,

```text
B_G q=t R for an integer t.                            (6)
```

Primitivity is enough: if an integral vector is a rational
multiple of R, a Bezout combination of R's coefficients makes
that multiple integral. If p does not divide R(1), q escapes
exactly when p does not divide t. For any row j of B_G, of
1-norm C_j>0, (6) therefore proves

```text
ceil(|R_j|/C_j) <= h_p <= ||R||_infinity.               (7)
```

The upper bound uses R itself. The lower bound applies to
every integral escaping q, including those obtained by adding
arbitrarily large multiples of G. This is an exact quotient
certificate; it does not mistake the cost of one chosen basis
for a lower bound on all witnesses.

## A qualifying window with only one long direction

The literal input in
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/restricted_minima/evidence/_index|the
evidence record]] interleaves two sign periods b and c of lengths
151 and 157:

```text
a_0=1,
a_(2t+1)=b_(t mod151),  a_(2t+2)=c_(t mod157).
```

Retain only a_0,...,a_1839 and put r=613, p=5. The following
are exact checks on this one prefix:

- The difference complexity has an actual jump
  L_g(1224)=612 to L_g(1225)=613. Its Lemma-J level is 613.
  Separate recurrence-system ranks check both the stated
  complexities and failure at one smaller order.
- M_613 and its appended ones row have ranks 613 and 614
  over F_5.
- The complete signed scan has 846230 maximal runs. Its maximum
  of 1750R-231(i+k) is 12355, at (i,k,R,sign)=(17,28,13,+1).
  The exact comparison 243^250>2^1981 gives beta>231/250.
  Extending any subinterval to its maximal run only increases
  its score, so E_613<12355/250<613/10.

The four-term polynomial

```text
Q=(1-X^302)(1-X^314)
```

annihilates the stream wherever all its input indices are
positive. A stronger integral recurrence is

```text
G=Q/(1-X^2)
 =(1-X^302)(1+X^2+...+X^312),   deg G=614.              (8)
```

For completeness, if B(Y)=sum_(j<151)b_j Y^j and
C(Y)=sum_(j<157)c_j Y^j, the periodically continued series is

```text
F(X)=1+X B(X^2)/(1-X^302)+X^2 C(X^2)/(1-X^314).
```

Multiplication by G gives a polynomial H of degree at most
614: the two quotients by 1-X^2 are finite geometric sums.
This proves (4), and its required coefficients are also
checked directly from the literal finite prefix.

G has height one, G(1)=0, and leading coefficient -1.
Its 613 shifts X^sG, 0<=s<=612, are independent height-one
members of Gamma_5. Therefore

```text
lambda_i(K,Gamma_5)=1 for 1<=i<=613.                   (9)
```

The lower bound 1 follows from nonzero integrality. Thus
short nonescaping directions can occupy all but one dimension
at an actual full/untrapped low-collision jump window.

The restricted 613-by-614 matrix has rank 613 over F_5.
The retained primitive R is in its integer kernel and has
R(1)=4 modulo 5. The literal R and one full row of B_G
certify

```text
2^704 < h_5(613) < 2^708.                              (10)
```

The selected row has 1-norm 7; the greatest row 1-norm of B_G
is 11. The evidence checks (7) by exact integer comparisons,
without logarithmic rounding. Equations (5)--(6) show that
the 613 shifts and R are an actual integer basis of Lambda.
In particular, this example has a large escaping minimum
despite all the first 613 minima in (9) being one.

Projecting away any k<613 dimensions leaves at least 613-k
independent projected vectors of K_bar-gauge at most one.
Whenever the proper-index quotient of (2) applies, it therefore
still has mu_bar<=1. If all 613 multiple directions are removed,
their saturated sublattice is contained in Gamma_5, and the
rounding bound gives

```text
lambda_1(K_bar,Lambda_bar \ Gamma_bar) > 2^704-613/2.
```

Thus the large remaining minimum is present even in the intrinsic
quotient gauge; it is not caused solely by using polynomial
remainder coordinates.

One way to construct R is to invert H modulo G over Q and
reduce X^1840/H modulo G, then clear denominators and take
primitive content. The retained input is checked independently
by integer convolution, coefficient gcd, the restricted matrix's
rank and the remainder row. The proof of (10) does not rely
on the extended-Euclidean implementation returning a saturated
lattice basis.

## Outcome and remaining sketch

The attempted route was restricted-minimum avoidance followed
by removal of a small collection of short nonescaping directions.
The source theorem has the correct full-rank sublattice interface,
and the integral lifting construction works. The proposed easy
lower bound on the first minimum fails. The interleaving also
shows that removing only a small fraction of short directions
is not justified: the finite example has r such directions.
Its remaining rank-one quotient has an intrinsically large
integral generator, certified for all escaping vectors.

This does not refute the required exponential rate. The explicit
upper bound 2^708 is much smaller than 2^(5*613). No unbounded
family violating a fixed rate, no all-order first-minimum
classification and no counterexample to SM is established.
Every aperiodic extension preserves the finite certificates;
none is shown to repeat them at unbounded levels.

The four-term Q also explains a limitation of this test.
It gives a weight-four relation on positions 1,303,315,617
for 1223 shifts. In any aperiodic extension the relation
eventually fails: a fixed recurrence on a finite alphabet
cannot persist forever without eventual periodicity.
Its first nonzero discrepancy has absolute value at most four.
Thus the author-recorded
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|relation-run
bound]] applies. Such constructions at unbounded scales with
unbounded relation score would already exclude a rational
F_2, despite their small pair-agreement score. This finite
example is not an infinite rational-value counterexample.

The exact unresolved link is a height bound for the remaining
integral quotient, or another construction covering the same
unbounded eligible levels. In (3) both D and mu_bar must be
controlled; in (5) the primitive reduced kernel must be controlled.
Neither low quotient dimension nor monic division supplies that
bound. Replacing 32 by a fitted constant, or extending a finite
table, does not address it. A new estimate could still make
quotienting useful, but no credible uniform estimate is proved
or proposed here.

The current sketch therefore retains SM's original height gap.
An eventual selector would still consume SM0--SM2, Lemma J,
THEOREM U and I.5/(0.1) at their candidate tier-0 standing.
Extension beyond pair balance, P5 and full L528 remain
separate gaps. The finite refutations and exact quotient
construction do not close any of them.
