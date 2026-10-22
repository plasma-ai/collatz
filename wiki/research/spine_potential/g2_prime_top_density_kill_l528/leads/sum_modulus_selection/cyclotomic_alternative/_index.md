---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative
title: A cyclotomic alternative to a bounded-weight multiplier
desc: |
  Cyclotomic kernel polynomials with controlled multiplicity at one satisfy
  the height and real-separation budgets without a sparse multiplier.
  A qualifying seven-period window separates this test from a
  six-binomial cover. The inverse selection implication remains open.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T16:46:19Z
---

# A cyclotomic alternative to a bounded-weight multiplier

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/evidence/_index|evidence/]]: Exact replay of one seven-period qualifying window, its cyclotomic
recurrence, degree obstruction to a six-binomial cover, complementary
integral escape, and coprime denominators in a proper evaluation
hyperplane. No general selection implication is checked.

***

**Standing.** Author-recorded arguments and finite checks by Plasma AI.
The alternative below is proved from the stated seed and forcing
interfaces. Its occurrence at unbounded levels of an arbitrary source is
not proved. It supplies neither a general modular selector nor a new
unconditional exclusion of the low-collision residual.

Use the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|sum-modulus
lead's order kernel and forcing lemmas]]:

```text
alpha=128/243, beta=log_2(243/128),
F(X)=sum_(j>=0) a_j X^j, a_j in {-1,1},
M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
Lambda_r=ker_Z M_r.
```

A proposed positive integer realizer z of the pair-balanced depth germ
forces F_2=-(27/2)(z+154/115). This consumes THEOREM U and
I.5/(0.1) through the sum-modulus lead, at their candidate author
standing. The real value F_infinity satisfies
|F_infinity|<=243/115; the two values are not identified.

The selector target still asks for one fixed c<5 and unbounded actual
full, untrapped jump levels over 5 or 23 with E_r<r/10, carrying
either an integral escaping vector of height at most 2^(cr), or a
full rational spanning family of integral vectors at that height.
The alternative on this page can replace the selector at a level
by a contradiction to the proposed realizer. It does not turn a
nonescaping polynomial into an escaping one.

## The bounded-weight route and its degree cost

Suppose nonzero G in Lambda_r and nonzero H in Z[X] satisfy

```text
h=deg H<=floor(r/2), K=HG, ||K||_1<=127.
```

The convolution coefficients of KF vanish on
2r+1+h<=n<=3r. Indeed each is a combination of coefficients of
GF in its known interval. At n_0=2r+1+h, reverse the nonzero
coefficients K_j into the forward relation with positions n_0-j.
Its smallest position is at least 2r+1-deg G>=1, its largest
at most n_0, and it vanishes for at least r-h shifts.

On a source which is not eventually periodic this fixed relation
eventually fails. Otherwise its nonzero last coefficient determines
the next sign from a finite state of preceding signs, and a repeated
state makes the tail periodic. At the first failure R>=r-h, the
nonzero discrepancy has absolute value at most 127, hence valuation
at most six. The
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|tier-1
relation-run bound]] therefore applies. Its score is greater than

```text
7(r-h)-7-(2r+1+h) = 5r-8h-8 >= r-8.
```

Here beta<1 was used. Thus such pairs at unbounded levels exclude
every fixed rational F_2. No multiplier-degree cost is omitted.

A proposed way to obtain H is a divisibility certificate
G | product_(j=1)^t(1-epsilon_j X^(d_j)), with t<=6 and
total degree at most deg G+r/2. After primitive normalization
of G, rational divisibility gives integral divisibility by
Gauss's lemma. This is only one sufficient constructor. Sparsity
alone does not control weight, and minimizing the number of terms
without bounding degree can consume the entire known zero run.
The six-binomial constructor does not exhaust the bounded-weight
alternative.

## A multiplier is unnecessary for cyclotomic denominators

Let Phi_n be the monic n-th cyclotomic polynomial. Suppose a nonzero
Q in Lambda_r has the supplied factorization

```text
Q=epsilon X^s product_n Phi_n(X)^(m_n),
epsilon in {-1,1}, s>=0, m_n>=0,
e=deg Q<=2r, m_1<=r/4.                              (C)
```

Only finitely many m_n are nonzero. The empty product is allowed.
There is no restriction on the multiplicities at other roots.
Then

```text
||Q||_1<=2^e<=2^(2r),
|Q(alpha)|/(||Q||_1 alpha^(3r+1)) > 2^(r/20).        (1)
```

In particular, squarefree cyclotomic Q satisfies this conclusion
at every r>=4. More generally m_1=o(r) suffices eventually.
These statements concern the supplied factorization; no
factorization of an arbitrary kernel vector is asserted.

Here is an elementary uniform bound behind (1). Put
P_alpha=product_(d>=1)(1-alpha^d). The inequality
product(1-x_j)>=1-sum x_j for nonnegative x_j with sum less
than one gives

```text
P_alpha >= (1-alpha)(1-alpha^2)
           (1-alpha^3/(1-alpha))
         = (1-alpha^2)(1-alpha-alpha^3) > 1/5.        (2)
```

The last comparison is exact rational arithmetic at alpha=128/243.
Möbius inversion of X^n-1=product_(d|n)Phi_d(X) gives, in
absolute value at alpha,
|Phi_n(alpha)|=product_(d|n)(1-alpha^d)^(mu(n/d)).
Each numerator is a finite subproduct of P_alpha; each
denominator is at most one. This proves |Phi_n(alpha)|>1/5,
including n=1 by taking absolute values.

For every n>=2 there is the stronger degree-dependent bound

```text
|Phi_n(alpha)| > 2^(-phi(n)/4).                     (3)
```

For phi(n)>=10, this follows from (2) and 5^4<2^10.
The elementary totient estimate

```text
phi(n)^2/n
 = product_(p^a || n) p^(a-2)(p-1)^2 >= 1/2
```

holds because every odd-prime factor is at least one and the
2-factor is at least 1/2. Thus phi(n)<=8 implies n<=128.
The complete list with n>=2 is

```text
(n,phi(n)) =
(2,1),(3,2),(4,2),(5,4),(6,2),(7,6),(8,4),(9,6),
(10,4),(12,4),(14,6),(15,8),(16,8),(18,6),(20,8),
(24,8),(30,8).
```

For these cases, direct substitution in their cyclotomic polynomials
gives the exact rational inequalities
Phi_n(alpha)^4*2^(phi(n))>1. The evidence regenerates every
polynomial by division of X^n-1, checks its degree from the
totient formula, and verifies these inequalities. For n>=3 the
totient is even, so there is no omitted degree-nine case.
This proves (3).

Put d=sum m_n phi(n)=e-s and v=m_1.
Every root of the cyclotomic part has absolute value one.
Expanding the product of its linear factors thus gives
||Q||_1<=2^d. Equation (3) and Phi_1(alpha)=-(115/243)
give

```text
|Q(alpha)| >= alpha^s (115/243)^v 2^(-(d-v)/4).
```

Also (243/115)^8<2^9 and 243^250>2^1981 prove
log_2(243/115)<9/8 and beta>231/250, while beta<1.
For d>0 this gives

```text
log_2 [ |Q(alpha)|/(||Q||_1 alpha^(3r+1)) ]
 > beta(3r+1-s)-(5/4)d-(7/8)v
 >= (3beta-5/2)r + beta + (5/4-beta)s - (7/8)v
 > (3*231/250-5/2-7/32)r
 = 213r/4000 > r/20.
```

The empty product follows directly from Q=epsilon X^s.
This proves (1).

**Composition with the realizer interface.** Suppose (C) holds at
unbounded r for one fixed source and suppose z realizes its germ.
The height bound in (1), with c=2, makes Lemma SM1 apply eventually.
It forces P_Q(alpha)=F_2 Q(alpha). On the real side,

```text
|Q(alpha)F_infinity-P_Q(alpha)|
 <= ||Q||_1 alpha^(3r+1)/(1-alpha).
```

Substituting the forced value and |F_infinity|<=243/115 gives

```text
(115z+136)|Q(alpha)| <= 18||Q||_1 alpha^(3r+1).
```

But 115z+136>=251 and (1) contradict this inequality.
This repeats the real-separation argument with the exponential
height allowance proved here; it does not apply the original
Criterion SR outside its stated SP norm bound.

No modular-escape hypothesis is needed in this alternative.
When Q already escapes, its height separately meets SM(a).
When Q(1)=0, the real argument still works. Fullness and jump
eligibility are not needed for the alternative's own implication;
when it is used in a proposed jump-level disjunction, its
polynomial must belong to that same level's kernel.

This proves a positive-realizer exclusion under (C) at unbounded
levels, not irrationality of F_2. The constant source illustrates
the distinction: Q=1-X works at every level, while
F_2=F_infinity=243/115 is rational.

## A qualifying seven-period test

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/cyclotomic_alternative/evidence/_index|literal
evidence]] specifies seven sign periods of lengths

```text
p=(17,19,23,29,31,37,41),
a_(7j+i)=b_i[j mod p_i], 1<=i<=7, a_0=1.
```

Only a_0,...,a_4008 are used. Set r=1336 and

```text
G=(1-X^7) product_(i=1)^7
      (1+X^7+...+X^(7(p_i-1))).
```

The degree is 1337=r+1. The rational series obtained by
periodically continuing the seven channels has denominator G;
multiplication gives a numerator H of degree at most 1337.
Thus [GF]_n=0 for 1338<=n<=4008, in particular G belongs
to the original Lambda_1336.

The exact finite certificates are:

| Property | Certificate |
| --- | --- |
| Actual F_5 jump | L_g(2670)=1335, L_g(2671)=1336. |
| Jump level | ceil(2671/2)=1336. |
| Full and untrapped ranks | rank M=1336, rank [M;1]=1337 over F_5. |
| Complete signed scan | 4016127 maximal runs; maximum 1750R-231(i+k)=11690 at (i,k,R,sigma)=(6,4,8,-1). |
| Low score | E_1336<11690/250<1336/10. |
| G height and weight | 4600333 and 350097666, respectively. |
| G sum | G(1)=0. |

The actual complexities also have separate recurrence-system
existence and minimality rank certificates. All tests concern
the same literal prefix. No generated random population is
being substituted for these checks.

The factorization of G is squarefree:

```text
G=-(Phi_1 Phi_7) product_i(Phi_(p_i) Phi_(7p_i)).
```

There are sixteen cyclotomic factors, and the multiplicity at one
is one, so (C) applies. Its positive-realizer composition is only an
unbounded-level implication; this single window alone excludes
no arbitrary fixed realizer.

In contrast, no product of six signed binomials can be a multiple
of G at total degree at most

```text
deg G+floor(r/2)=2005.
```

For each i, such a product must vanish at a primitive root of the
odd order 7p_i. A plus binomial 1+X^d never vanishes there.
A minus binomial must have 7p_i dividing d. One binomial of
degree at most 2005 cannot cover two of these orders, since
their pairwise least common multiples are at least
7*17*19=2261. Seven distinct factors therefore require at
least seven binomials.

The evident seven-binomial multiple
product_i(1-X^(7p_i)) has degree 1379, multiplier degree 42,
and weight 128. Its weight is exact: all exponents 7p_i are
odd, so equal subset sums have equal cardinality parity and
opposite signs cannot cancel. This does not prove that every
multiple of G inside the degree budget has weight at least
128. It refutes only the proposed six-binomial cover for this G,
not the general bounded-weight alternative.

The window also has a primitive complementary kernel vector R
with degree 1336, height below 2^457 and R(1)=4 modulo 5.
It is retained and checked. Thus this example already has a
small escaping vector and is not a counterexample to any
exponential selector bound or to the proposed disjunction.
Its role is to test the new alternative and the multiplier's
precise degree and factor-count restrictions.

## Why evaluation vanishing does not supply a common recurrence

One attempted inverse step was to make the short pairs' forced
rational evaluation relation imply a common polynomial divisor.
The following exact module calculation shows why evaluation
vanishing alone cannot provide that step.

For s_0>=1 put
A_(s_0)={(Q,P):QF-P=0 modulo X^(s_0)} over Q[X].
Let V_1=(Q_1,P_1), V_2=(Q_2,P_2) be a module basis with
det(V_1,V_2)=D X^(s_0), D nonzero, as supplied by the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|primitive
order-basis construction]]. Fix a rational b and put

```text
v_j=P_j(alpha)-b Q_j(alpha), C=243X-128.
```

After exchanging columns if necessary take v_1 nonzero. Both
v_j cannot vanish because their determinant at alpha is nonzero.
The submodule of pairs satisfying P(alpha)=bQ(alpha) has basis

```text
W_1=C V_1, W_2=v_2 V_1-v_1 V_2.                      (4)
```

Indeed if V=u_1 V_1+u_2 V_2 has zero evaluation functional, then
u_1+(v_2/v_1)u_2 vanishes at alpha and is divisible by C over
Q[X]. This expresses V in (4), and their determinant is
-v_1 C D X^(s_0).

Nevertheless the denominator components in (4) have gcd one.
First gcd(Q_1,Q_2)=1, since A_(s_0) contains a pair with
denominator 1. A common divisor of C Q_1 and
v_2 Q_1-v_1 Q_2 can therefore only be C. But

```text
(v_2 Q_1-v_1 Q_2)(alpha)=D alpha^(s_0) != 0.
```

So C is not common either. Primitive integer normalization of
the columns preserves this rational gcd statement.

This phenomenon occurs inside the degree bound at the qualifying
seven-period window. The retained pairs (G,H), (R,P_R) have
determinant D X^4009, D nonzero. Take b=-(27/2)(4+154/115).
The two pairs in (4) have component degrees (1338,1337) and
(1337,2672). The 1335 allowed shifts of the first pair and
the second pair span the 1336-dimensional evaluation hyperplane,
strictly below the full kernel dimension 1337, while their
denominators have gcd one.

The second primitive pair has coefficient height of binary length
21645. It is far outside the SM budget. This is an exact
counterexample to a purely algebraic common-divisor inference,
not to an inference that also supplies a quantitative shortness
hypothesis. Nor is b the 2-adic value of a claimed realizing
source. The test fixes a rational evaluation functional on a
qualifying finite kernel.

## Current sketch and post-mortem

The attempted disjunction retains the original short integral
selector or full spanning set, and allows either of two alternative
contradictions at the same unbounded eligible levels: the
bounded-weight relation with its multiplier-degree budget, or (C).
The implications from either alternative to the required
realizer exclusion are proved above, at the stated author
standing. The cyclotomic branch removes the sparse-multiple
search and its degree cost for that specified denominator class.

The missing inverse implication is unchanged in substance:
failure of short modular selection has not been shown to force
either kind of relation. Excessive displayed generator height
is not failure of all short selectors. A proper space of pairs
obeying a rational evaluation relation need not have a common
denominator factor. Even a proved common factor would still
need the bounded-weight constructor or the cyclotomic
factorization and multiplicity estimate.

The six-binomial test explains why the specific sparse-cover
constructor cannot be asserted automatically. The module
calculation explains why forced evaluation vanishing cannot
replace an arithmetic estimate by a gcd argument. Neither
finding refutes the proposed quantitative disjunction. A retry
must control the heights and polynomial index of the entire
space of short pairs, or construct the alternative directly;
testing more isolated periodic examples does not supply it.
No such uniform estimate or positive contributor interface is
proved here.

Thus the alternative-to-exclusion link has been enlarged, but
no asymptotic selector-height link has moved and no new portion
of the eventual low-collision residual has been shown to have
one of the alternative outputs. The extension beyond pair
balance, P5 and
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|full
L528]] remain separate open obligations. L683 is not a premise.
