---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation
title: Power separation through endpoint heights and binary restrictions
desc: Two full-prefix arithmetic constructions are tested on fixed histories. Moving endpoint coefficients retain positive height proportion, while a transfer to restricted binary digits remains missing.
tags: []
sources: []
created: 2026-10-26T07:05:33Z
updated: 2026-10-27T09:11:49Z
---

# Power separation through endpoint heights and binary restrictions

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/evidence/_index|evidence/]]: Replays four complete fixed integer futures, computes reduced endpoint heights and binary factors, and retains the three-minus and base-five controls.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/_index|joint_residue_transfer/]]: A scoped cut-lattice obstruction, an exponent-carry repair, exact full-past covers, and conditional counting consumers leave correlation and unrestricted H2 coverage open.

***

The fixed-family question is

```text
fut(Z_a) < N_a := floor(log_2 Z_a)+1,
Z_a=7(3^k-1)/22, k=3a+2,
a>=6, a=1 mod 5, v_2(Z_a) in {2,3}.
```

The two constructions below yield **no concrete exclusion at this scale**.
The first preserves the exact power at three in a two-coordinate point, but
the endpoint coefficient has a positive proportion of its height. The second
uses that the same integer has one ternary nonzero digit, but no implication
from a long P5 future to sufficiently restricted binary digits is available.
These failures do not refute the displayed bound, stronger instruments, or
the exact-power hypothesis. The analysis and finite checks are
author-recorded; no independent verification is claimed.

The decisive tests use the complete accepted futures at a=40806 and
a=1778076 and the two non-power integers retained by
[[theory/g2_divergence/L4051_rational_boundary_countermodels/_index|L4051 to test the omission of exact-power arithmetic]].
No census of additional parameters is used. The
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|runwise estimate of L1024]]
is the comparison bound; the stronger fut(Z_a)<4a is not the target here.
The separate all-boundary and general-H2 reductions remain open.

## Fixed history and exact height cost

Fix one ordinary a and its actual positive orbit. For its accepted word
w=d_1...d_m, put T_j=sum_{i<=j}(d_i+1), O_j=sum_{i<=j}d_i,
T=T_m and O=O_m. Define E by

```text
E_empty=0, E_(wd)=3^d E_w+2^(T_w+d),
D=22E-7*3^O.
```

All departure and terminal anchors belong to D_0={z>=4:v_2(z) in {2,3}};
the exit block is excluded. The exact equality and positive interval are

```text
22*2^T*y-D=7*3^(k+O),                                  (1)
Z_a*3^O/2^T <= y < (Z_a+4)*3^O/2^T.                    (2)
```

The interval follows from 0<=E<4*3^O. It is never replaced by y=0 or by
a real limit. The full signed terminal term of
[[theory/g2_divergence/L4050_signed_terminal_bank_denominator/_index|L4050's exact bank]]
also remains between 3^k+9/7 and 3^k+81/7. The evidence checks (1) and
the carry interval at every accepted prefix, and this terminal interval at
each true-power prefix and at the two non-power endpoints.

For a nonempty word, E=2^(T-1) modulo three, so D is a three-adic unit.
Also D is odd and D=-7*3^O modulo eleven. Every noninitial anchor y is two
modulo three. Once m>=2, the four possible two-block words give
E/3^O >=344/729; this normalized carry only increases on extension.
Consequently

```text
3*3^O < D < 81*3^O  (m>=2).                           (3)
```

Write h for natural logarithmic rational or projective height. The new
two-coordinate construction is

```text
x=(3^(k+O):2^T),  L(X_0,X_1)=7X_0-22yX_1,
L(x)=-D.
```

The coordinates of x lie in a fixed rank-two group of units at {2,3}.
They are coprime, and 3^O>2^T. Thus the complete reduced heights are

```text
h(x)=(k+O)log 3,
h(L)=log(22y/g_7),  g_7=gcd(7,22y) in {1,7},
h(L)=h(x)-T log 2+O(1).                               (4)
```

The last error is absolute, uniformly in the word, by (2). This accounts
for the endpoint as a coefficient, not just for the height of D.

At the first prefix reaching N_a, one has N_a<=T<=N_a+3. Set
K=k log_2 3 and beta=O log_2 3/T. Then

```text
T=K+O(1),
(2/3)log_2 3 <= beta <= (3/4)log_2 3,
h(L)/h(x)=beta/(1+beta)+O(1/k).                         (5)
```

The limiting interval in (5) is approximately 0.514 to 0.543. In particular
the coefficient height is not o(h(x)) along any unbounded sequence of such
crossings. For infinitely many prefixes of one fixed a, (4) also gives
liminf h(L)/h(x) >=1-3/(2 log_2 3)>0. Neither interpretation supplies small
moving coefficients. This is a calculation for this construction, not a
lower bound for every possible arithmetic representation.

## Instrument one: moving targets and its explicit three-adic test

Vojta's published author exposition, *Nevanlinna Theory and Diophantine
Approximation* (1999), Definition 7.4 and Theorems 7.6–7.7, printed
pp.552–554 (physical PDF pp.19–21), requires fixed projective dimension,
general position of the chosen hyperplanes, independence over the
coefficient field on every infinite coherent subset, and
h(H_j)=o(h(x)). Its conclusion is an eventual proximity inequality, not
the location of every exceptional point. These statements and the
coefficient-field definition were inspected on the
[author exposition's page images](https://library.slmath.org/books/Book37/files/vojta.pdf).
The original Ru–Vojta 1997 paper and the theorem's proof were not read.

Formula (5) directly fails the small-coefficient hypothesis, before any
coherent-subsequence independence or exceptional-point question is settled.
Adding fixed coordinate hyperplanes cannot remove that failure. Dividing L
by a large factor does not change its projective height.

An explicit test of the same construction uses the published
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent two-logarithm bound]],
now at three rather than only at two. Put

```text
alpha=D/(22y),
2^T-alpha=7*3^(k+O)/(22y),
v_3(2^T-alpha)=k+O.                                   (6)
```

Both 2 and alpha are rational three-adic units. They are multiplicatively
independent: D is not divisible by eleven, whereas the reduced denominator
of alpha is, so alpha is not a signed power of two. The field parameters
are D_field=f=1 and g=2; the exponents are T and 1. Moreover (1) implies

```text
gcd(D,22y) divides 7,
h(alpha)=log(max(|D|,22y)/gcd(D,22y)).                   (7)
```

For m>=2, (2), (3) and (7) give the full cost

```text
h(alpha)=max{(k+O)log 3-T log 2, O log 3}+O(1).         (8)
```

In particular numerator cancellation is not a missing saving. For m=1 the
two possible D values are 25 and -13, and (7) applies directly.

Choose log A_1=log 3 and log A_2=h(alpha). The maximum in the source bound
is 10 log 3 for this family. Indeed for m>=2, (3) and (7) imply
h(alpha)>(O-1)log 3, while T<=3O/2 and O>=4; hence
b'=T/h(alpha)+1/log 3<3/log 3. The two one-block cases have much larger
height and satisfy the same bound. Therefore the specialized estimate is

```text
k+O <= (7200/log 3)h(alpha).                           (9)
```

This is a valid power-sensitive estimate, but not a useful exclusion.
At a first crossing its right side divided by k+O tends to
7200 beta/(1+beta), more than 3600. It imposes no saving beyond L1024.
Even a hypothetical generic rational-approximation exponent two would not
contradict these sizes: the required ratio
(k+O)log 3/h(alpha) tends to 1+1/beta<2. This last observation is a size
comparison, not an invocation of a Roth theorem with a moving target.

The source's hypotheses and Theorem 3 were read on the primary author-copy
pages 2–4; its published proof is an external premise, not re-derived here.
The displayed constants and field specialization are the author calculation.

### Expanding the carry does not remove the cost for free

The exact expansion is

```text
E=sum_(j=1)^m 2^(T_(j-1)+d_j)3^(O-O_j).
```

As a polynomial E_w(X,Y), this has m monomials and total degree T-1:
the j-th total degree is O+j-1. The entire equation (1) has m+3 terms.
Normalizing by 7*3^(k+O) gives an S-unit equation with n=m+2 variables

```text
(22y/7)*2^T*3^(-k-O) + 3^(-k)
 -(22/7)*sum_j 2^(T_(j-1)+d_j)*3^(-k-O_j) = 1.         (10)
```

For a fixed y, the declared ambient group is <2,3>^n, of rank exactly
2n. This is an ambient rank, not a proved minimal rank of the orbit
points. A fixed word can lie in a smaller subgroup, but then its growing
y remains a coefficient. Moving y into a coordinate loses the fixed
{2,3}-unit hypothesis: at a D_0 endpoint its outside-{2,3} logarithmic
height is exactly log y-v_2(y)log 2, since v_3(y)=0.

Nondegeneracy is not the difficulty in (10). A subsum containing its first
positive term remains positive even after subtracting all negative terms,
because that difference is 1-3^(-k)>0. A subsum without that term is
either negative, or could vanish only if 7*3^O were divisible by eleven,
after clearing denominators. The latter is impossible. Thus all such
solutions are nondegenerate.

The
[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1|ESS theorem bounds their number for fixed coefficients and a fixed finite-rank group]]
by exp((6n)^(3n)(2n+1)) in this ambient encoding. At crossing,
T/4<=m<=T/3, so both n and this chosen rank grow linearly in k. More
fundamentally, a coefficient-uniform count does not bound the union over
changing coefficients y, locate an exceptional solution, or give a last
height. The source statement and definitions were read on author-copy
pp.1–2; its proof was not checked.

The fixed-function hypotheses of
[[../library/corvaja_zannier_2005_height_sunit_points/_index|Corvaja–Zannier's height theorem]]
also remain unsupplied: E_w is a changing polynomial of growing degree.
Theorem 1, Corollary 1 and the height conventions were inspected on
author-copy pp.1–3; no proof or comparison with the journal version was
made. No assertion that its finite exceptions are empty is used.

The distinct
[[../library/corvaja_zannier_2005_ens/_index|ENS paper has a documented failure in its printed near-S-unit generality]].
Its exact-unit Theorem 3, inspected on printed pp.79–80, needs a fixed
convergent series, fixed dimension and S, exact S-units, zeros tending to
zero at one fixed place, and a height-to-convergence comparison. Expanding
ever longer words supplies no such fixed series in fixed dimension;
absorbing y supplies no exact unit. No ENS theorem is consumed here, and
its proof is not verified. Real convergence of the carry alone supplies
none of these missing data.

## Instrument two: restriction of the binary representation of the same power

The exact power supplies L_{0,3}(3^k)=1. The published
[[../library/stewart_1980_two_bases/theorem_1|Stewart two-base theorem]]
then gives, with one effective constant C>0 depending only on 2 and 3,

```text
L_{0,2}(3^k) > log(k log 3)/(log log(k log 3)+C)-2.      (11)
```

Its definitions and Theorem 1 were inspected on printed pp.63–64;
the proof and a numerical value of C were not checked. The difficulty is
not only the weak rate. The carry expansion is a sum of mixed powers,
not the canonical binary expansion of 3^k. In (1), the endpoint y has
uncontrolled binary weight and every carry summand has a large base-three
coefficient. Thus no matching upper bound for L_{0,2}(3^k) follows.

A primary-literature search on 2026-10-26 also found Bugeaud's preprint
[*On the binary representation of powers of 3*, arXiv:2608.23017v1](https://arxiv.org/html/2608.23017v1).
Its Theorem 1.2 requires the entire base-b word to be a prefix of an
infinite word satisfying p(ell)<=C ell for every ell, for one fixed C,
and a nondivisibility condition on the trailing digits. It claims eventual
exclusion from integers supported on a fixed finite prime set. Theorem 1.1
is the Sturmian special case. These statements and definitions were
inspected in the primary HTML and on PDF pages 1–2; the proofs were not
re-derived, and no
preprint conclusion is a premise here. The statement is compared only to
identify a sharper candidate hypothesis.

For b=2 and S={3}, an odd power satisfies the prime-support and trailing
digit requirements once the length exceeds the fixed C-dependent cutoff.
The missing input is a uniform low-complexity extension of its **binary
word**, derived from a P5 future reaching N_a. Restricting the orbit depths
to an alphabet of two letters does not assert this. A fixed forbidden
depth block also cannot supply a universal separator, by
[[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023's realization of every finite future word with varying parameters]].
This is not an identification of that varying family with one infinite
ordinary-integer history.

The four tests below count factors over the full canonical binary word of
the same U, and over the complete cylinder's low binary digits. In the
weak non-power witness, the latter already include the entire U. Its
p(12)=2856 excludes every proposed linear-complexity constant C<238
for that word. The longer witness has p(12)=4096, excluding C<4096/12.
These are explicit failures of such small constants under the weakened
premises, not disproofs of every fixed-C bound under U=3^k. The latter
power-sensitive transfer remains unproved, and an eventual theorem would
still leave its finite exceptional powers to handle.

## Complete fixture costs

The exact values below are recomputed by the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/evidence/_index|four-history evidence]],
not read as success inputs. The labels strong and weak refer to the stronger
4a threshold and the displayed threshold, respectively, in L4051.

| U | k | blocks m | runs | T | O | N=bit_length(Z) | v_3(U) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| power, a=40806 | 122420 | 4 | 4 | 14 | 10 | 194030 | 122420 |
| power, a=1778076 | 5334230 | 7 | 5 | 23 | 16 | 8454553 | 5334230 |
| strong non-power | 122420 | 46590 | 23456 | 163224 | 116634 | 194030 | 1 |
| weak non-power | 3020 | 1362 | 696 | 4786 | 3424 | 4786 | 0 |

The actual true-power words are 3232 and 2232232. Their exit blocks are
excluded. All prefixes satisfy (1), while a non-power witness has
7*3^O*U on its right. The three-adic orders are respectively 122430,
5334246, 116635 and 3424; the latter two would need 239054 and 6444.
This is exactly the hypothesis excluding those witnesses, independently
of every real-size comparison.

| U | bits of y | bits of D | h(L)/h(x), approximate | terms in (1) | n in (10) | ambient rank |
| --- | --- | --- | --- | --- | --- | --- |
| power, a=40806 | 194032 | 20 | 0.999928 | 7 | 6 | 12 |
| power, a=1778076 | 8454556 | 31 | 0.999998 | 10 | 9 | 18 |
| strong non-power | 215666 | 184866 | 0.569214 | 46593 | 46592 | 93184 |
| weak non-power | 5427 | 5432 | 0.531722 | 1365 | 1364 | 2728 |

For the non-power rows these are the same coordinate-height calculations
with x=(U*3^O:2^T). They do **not** assert that this x belongs to the
true-power rank-two group, or that (10) applies to it with the stated
power variables. Likewise its formal term counts are comparison costs.

The full height h(alpha)/log 2 in (7) is approximately 194032.959,
8454559.687, 215670.433 and 5431.603. At the two true powers the
three-adic Bugeaud–Laurent right sides are approximately
8.8143 times 10^8 and 3.8406 times 10^10, against actual orders 122430
and 5334246. The computation also supplies an exact, deliberately weak
lower bound on each right side exceeding the observed order; the conclusion
of vacuity does not rely on these rounded logarithms. At two, the terminal
frozen-target bounds are approximately 264455 and 682973, against precision
19 and 29. They remain the familiar height-charging estimates, not a
new sum over all switches.

| U | binary ones in U | binary ones in y | binary ones in abs(D) | nonzero ternary digits in U | p(12,U) |
| --- | --- | --- | --- | --- | --- |
| power, a=40806 | 97194 | 97163 | 9 | 1 | 4096 |
| power, a=1778076 | 4228284 | 4226434 | 11 | 1 | 4096 |
| strong non-power | 97116 | 107970 | 92319 | 68578 | 4096 |
| weak non-power | 2389 | 2689 | 2680 | 1988 | 2856 |

The witnesses fail the pure-power hypothesis, so they do not refute a
digit-transfer theorem that genuinely uses it. The table instead exposes
the endpoint and mixed-power digit costs that a proposed transfer must
control. No estimate improves L1024 merely by calling the word sparse.

## Controls, failure point, and what would reopen it

For 3x-1 the positive cycle z=4 has f_2(4)=4 and F_2(4)=0. A purported
nonzero terminal argument transported to it would fail. For 5x+1 the
coordinate z=3x+1 must be positive and one modulo three. The retained
z=14743768, word 332223 fixture stays in that lattice. The normalization
that would replace 3^k-1 by 5^k-1 requires the root coefficient -236,
which is negative and one modulo three, whereas an integral root in the
required lattice needs a coefficient zero modulo three. The two control
facts are checked separately. The real convergence and elementary height
accounting alone have no base-three exclusion force.

The first attempted proof would combine (1) with a small-coefficient
moving-target theorem, then locate every exceptional point. Its first link
is false for the displayed representation, by (4)–(5). Expanding the carry
and applying an explicit three-adic form were the two repairs within that
construction; the former pays growing dimension or coefficients and the
latter gives (9). A repair would need a different collection of forms
with a proved smaller total height cost, preserving (1), the positive
interval, exact powers and actual-word conditions, together with control of
the exceptional solutions. None is supplied by the compared theorems.

The second attempted proof would transfer a full-scale P5 word to binary
sparsity or uniformly small factor complexity of 3^k, then apply a
power-specific digital theorem. The transfer is unknown; the two-symbol
alphabet and finite-cylinder realization do not establish it. The checks
also show why the endpoint cannot be omitted. No concrete surviving
construction is identified in these two instruments. A renewed argument
would need an actual height compression or a binary-transfer lemma before
further theorem application; renaming (1) as a congruence supplies neither.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/_index|joint residue construction retains several actual cuts, derives a nonlinear exponent carry, and supplies a conditional full-count consumer]].
Its unweighted lattice has an exact height cost; its broader canonical
shortcut count still needs a joint correlation bound. A fixed depth-three
H2 alphabet has positive marginal entropy, so the unrestricted coverage
step requires additional arithmetic saving. None of these partial results
settles the exact-power boundary bound on this page.
