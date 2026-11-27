---
name: theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_proof
desc: |
  Self-contained author proof, with explicit domain and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_proof

***

Author derivation. This is a form of the classical Størmer argument, not a
novelty claim. No S-unit bound, primitive-divisor theorem, hypergeometric
estimate, or external enumeration is a premise. The result concerns integer
pairs, not arbitrary rational or algebraic unit-equation solutions.

Let S be a finite set of s primes containing 2, and put

    X_S = {t >= 1 : every prime of t(t+1) belongs to S}.

Then

    |X_S| <= B(s) := 2*3^(s-1) - 2^(s-1).

In particular every support-preserving operation on these pairs terminates
after at most B(s) distinct parameters. If S contains 3, the subset with
t=3n, n positive odd and 3 not dividing n, has size at most 2*3^(s-2).
Neither bound supplies a cycle-specific growth implication.

## 1. The elementary minimal-unit lemma

For every positive nonsquare integer D, a positive solution

    x^2-D*y^2=1

whose y has no prime divisor outside those of D is the least positive solution
of this norm-one equation. D need not be squarefree.

First consider any D having a positive solution. Let u+v*sqrt(D), v>0, be
the solution with least u. Write epsilon=u+v*sqrt(D)>1. Every positive
integer norm-one solution is epsilon^m for an integer m>=1. Indeed, divide
any such real unit alpha by the unique power epsilon^m leaving a quotient
w in [1,epsilon). The quotient is still a+b*sqrt(D) with a,b integers,
since epsilon^{-1}=u-v*sqrt(D). Its conjugate is 1/w, so

    a=(w+1/w)/2 >= 1,   b=(w-1/w)/(2*sqrt(D)) >= 0.

If w>1, then b>0 and a<u, contrary to minimality. Thus w=1.
This argument needs no assertion of Pell solvability for D with no solutions.

Write epsilon^m=x_m+y_m*sqrt(D), with x_1=u, y_1=v. For m dividing n,
y_m divides y_n, by the binomial expansion of (x_m+y_m*sqrt(D))^(n/m).
Suppose m>1 and choose a prime ell dividing m. If y_m has only primes of D,
then so does

    U_ell = y_ell/v
           = sum over odd j, 1<=j<=ell, of
             binom(ell,j)*u^(ell-j)*(D*v^2)^((j-1)/2).

For every p dividing D, reducing this polynomial modulo p gives
U_ell = ell*u^(ell-1) mod p. Since gcd(u,D)=1, any prime p dividing
both U_ell and D must be ell. Thus U_ell would be a power of ell.

* If ell=2, then U_2=2u. Since u>=2 and gcd(u,D)=1, a prime factor of
  u is outside D. This is a contradiction.
* If ell=3, then U_3=3u^2+Dv^2=4u^2-1=(2u-1)(2u+1). Both factors
  exceed 1 and their gcd is 1. They cannot both be powers of 3.
* If ell>=5 and ell does not divide D, no prime factor of U_ell could
  belong to D. If ell divides D, the first term of its expansion has
  ell-adic valuation exactly one. All intermediate terms have valuation
  at least two, because their binomial coefficient and D are divisible
  by ell. The final term has valuation at least (ell-1)/2>=2. Therefore
  v_ell(U_ell)=1, so the asserted support restriction would force
  U_ell=ell. But U_ell>=ell*u^(ell-1)>ell.

All cases contradict m>1. Hence m=1. The separate ell=3 case is essential:
naive ramified-prime lifting can have extra valuation at 3.

## 2. Injective ternary labels and the count

For t in X_S, factor z=4t(t+1). For each p in S choose

    d_p = 0  if v_p(z)=0;
          1  if v_p(z) is odd;
          2  if v_p(z)>0 is even.

Then D(t)=product p^d_p and y=product p^((v_p(z)-d_p)/2) are integers,
every prime of y divides D(t), and

    (2t+1)^2-D(t)*y^2=1.

D(t) is not a square: otherwise t(t+1) would be a square strictly between
t^2 and (t+1)^2. By section 1 this solution is the least one for D(t).
Consequently two parameters having the same label D(t) have the same
2t+1 and hence are equal.

Because 2 divides t(t+1), d_2 is 1 or 2. There are 2*3^(s-1) possible
label vectors. Among them precisely 2^(s-1) give a square D: d_2=2 and
every other d_p is 0 or 2. This proves B(s).

For t=3n with 3 not dividing n, one has v_3(z)=1, so d_3=1. Holding
d_3=1 and allowing d_2 in {1,2} gives at most 2*3^(s-2) labels. The
odd-input condition only restricts this subset further. The analogous
negative-offset subset has the same upper bound; no sign exclusion follows.

For the support sizes s=2,3,4,5,6,7,10 the bound B(s) is respectively
4,14,46,146,454,1394,38854. The eligible ordinary-row bound is a count
of actual rows; the six solution symmetries are not six new ordinary rows.

## 3. A separate complete-enumeration certificate

The [evidence entry point](evidence/_index.md) also computes exact X_S for several small supports.
It uses squarefree D dividing product(S) and a weaker elementary finite
index bound, avoiding a large ternary-radicand census. The proof follows.

For the least positive unit u+v*sqrt(D), write powers (x_m,y_m) as above.
If v has a prime outside S, this class gives no S-smooth y_m since v|y_m.
For an odd p, let r_p be the first positive index with p|y_(r_p).
Such an index exists at most p+1:

* If p divides D, in the ring F_p[X]/(X^2), the p-th power of u+vX
  is constant, so y_p=0 mod p.
* If D is a nonzero square modulo p, the two evaluations u +/- v*sqrt(D)
  are inverse nonzero residues. Their (p-1)-st powers are both 1.
* If D is a nonsquare, in F_(p^2) Frobenius exchanges those two roots,
  so (u+v*sqrt(D))^(p+1)=1.

The zero positions form a subgroup of Z: whenever y_m=0 modulo p, x_m
is a unit, and multiplication or division by epsilon^m preserves vanishing
of the other coefficient. Thus p|y_m iff r_p|m.

When p|y_r, the binomial expansion shows that multiplication of the index
by a number prime to p preserves v_p(y_r), while multiplication by p
increases it by exactly one. The first term is p*x_r^(p-1)*y_r;
all other terms have larger valuation because p divides y_r. Iterating gives

    v_p(y_m)=v_p(y_r)+v_p(m/r) if r|m, and 0 otherwise.

This use of lifting starts at an actual p-divisible coefficient; it does not
make the false assertion that ramification in D alone suffices at p=3.

At 2, if v is even, r_2=1 and v_2(y_m)=v_2(v)+v_2(m). If v is odd,
r_2=2, odd indices have odd coefficient, and even indices have
v_2(y_m)=v_2(y_2)+v_2(m)-1. These statements follow from
y_(2m)=2*x_m*y_m; once y_m is even, x_m is odd, and odd index
multiplication preserves the valuation by its binomial expansion.

Put c_p=v_p(y_(r_p))-v_p(r_p)>=0 and K=product_(p in S) p^c_p.
The inequality c_p>=0 follows from r_p<=p+1 for odd p: p can divide
r_p only when r_p=p; the assertion at 2 follows from the displayed formula.
If y_m is S-smooth, its valuations give y_m<=K*m. On the other hand,
y_(m+1)=u*y_m+v*x_m>=2*y_m, so y_m>=2^(m-1). For m>=4,
2^(m/2)>=m; hence

    m <= 2*log_2(K)+2.

It suffices to check

    1 <= m <= M=max(3, 2*ceil(log_2(K))+2).

Every integer neighbor pair comes from one of these squarefree classes with
x odd and y even. Conversely if x is odd, D and y are supported in S,
then t=(x-1)/2 and t+1 are both S-smooth, since their product is D*y^2/4.

The program finds the least unit by continued fractions of sqrt(D). The
minimality check uses the following elementary continued-fraction property:
if |alpha-a/b|<1/(2b^2), a/b is a convergent. To see the implication, take
a consecutive-convergent denominator q_j<=b<q_(j+1). Express (a,b) as
r*(p_j,q_j)+s*(p_(j+1),q_(j+1)) in this unimodular integer basis.
If s=0, the approximation error is |r| times the j-th error. If s>=1,
the denominator bound forces r<=-1; if s<=-1, positivity forces r>=1.
Since the two convergent errors have opposite signs, in both latter cases
the two terms in the error have the same sign and its absolute value is at
least the j-th error. This proves
|q_j*alpha-p_j|<=|b*alpha-a|. If a/b differs from p_j/q_j, their nonzero integer
determinant would then satisfy

    1 <= |a*q_j-b*p_j|
      <= (q_j+b)*|b*alpha-a| < 1,

a contradiction. A Pell solution satisfies the required approximation since

    |x/y-sqrt(D)|=1/(y^2*(x/y+sqrt(D))) < 1/(2y^2).

Thus every positive norm-one solution is among the convergents, ordered by
increasing denominator. Each finite case in the program reaches and directly
verifies a norm-one solution, so no universal algorithm-termination assumption
is used for the finite records. The theorem in sections 1–2 needs no
continued-fraction algorithm at all.

## 4. Exact tests and scope

The evidence helper `util/pell_count.py` checks the minimal-unit
lemma for all nonsquare 2<=D<=500 and the first 15 powers (7170 cases),
including nonsquarefree radicands. It checks every local valuation formula with optimization-safe exceptions
at every enumerated index, the finite index bound, and the canonical-label
minimality and injectivity for every returned pair.

The fully enumerated supports and counts are:

| S | Count | Largest parameter |
| --- | ---: | ---: |
| {2} | 1 | 1 |
| {2,3} | 4 | 8 |
| {2,3,5} | 10 | 80 |
| {2,3,5,7} | 23 | 4374 |
| {2,3,5,7,11,13,17} | 108 | 336140 |
| {2,3,5,11,13,83} | 36 | 8168445 |
| {2,3,5,17,43} | 20 | 1376 |

The recomputed disposable output `output/pell_count.json` records every squarefree radicand, least unit, applicable
local ranks and valuation constants, index bound, and retained pair. The
orbit-of-7 completion is checked equal to the full 108-element set. This is a complete finite reduction. A height-cutoff scan on another support does not carry the same completeness conclusion.

No result here controls the number of pairs a hypothetical nontrivial
ordinary cycle forces. The classical count discharges the integer counting
consumer only; the source-conditioned supplier is still the hard gap.

The identical argument for any fixed odd prime p in S gives the bound 2*3^(s-2) separately for t=p*n with p not dividing n, and for t+1=p*n with p not dividing n: in either case d_p=1. The two orientations are not added together in the stated per-orientation bound.
