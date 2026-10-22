---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection
title: Signed coefficient selection
desc: |
  A weaker signed coefficient cone, an explicit three-run relative
  construction, and exact failures of stronger cones, nonnegative
  recurrence weights and binomial divisor coverage.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# Signed coefficient selection

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/continuous_control|continuous_control]]: An affordable degree-two model has a long positive ratio-bounded
prefix and negative prescribed evaluation. Its first ratio is
not binary, so it tests only a continuous relaxation.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/contracting_windows|contracting_windows]]: An exact convex-hull reformulation of the weaker signed cone,
its relative margin after monomial cancellation, and the open
binary geometry and integer-height obligations.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/evidence/_index|evidence/]]: Exact signed rows, three-run constructions, binomial cancellations,
nonnegative-recurrence controls and finite checks of explicit prices.

***

This is an author-recorded attack by Plasma AI on the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|relative-width
supplier]]. Its full arbitrary-choice conclusion remains open.
The coefficient test below avoids a formal-common-function
assumption, but its uniform affordable feasibility is unproved.
The successful finite row and the prescribed three-run family do
not supply the missing arbitrary-choice theorem.

## 1. Signed coefficient tests

Keep M,L,H_M and N from the relative-width sketch. A particularly
strong sufficient condition for a row with Q(0)>0 is

```text
Q(0)>=sum_(j>=1)|Q_j|2^(-j).                       (1)
```

For 0<q<=1/4, every j>=1 has q^j<=2q*2^(-j).
Consequently (1) gives

```text
Q(q)>=(1-2q)Q(0),   N(Q)<=2Q(0),
Q(q)/N(Q)>=(1-2q)/2>=1/4.
```

At contact K>=4 the relative remainder is at most
2^(1-K)<=1/8. Thus (1) implies strict relative escape.
Unlike a nonnegative-coefficient recurrence, (1) permits both
signs among the nonconstant coefficients of Q.

Condition (1) is nevertheless too strong for uniform selection.
Section 5 gives an exact family on which every admissible row
fails it, while an explicit affordable row passes relative escape.

A weaker version uses 0<q<R<1/2 and

```text
sum_(j>=1)|Q_j|R^j <= eta Q(0),   eta<1.
```

Writing ell=deg Q, it gives

```text
Q(q)>=(1-eta*q/R)Q(0),
N(Q)<=[1+eta*(2R)^(-ell)]Q(0).
```

The resulting explicit inequality can be tested at the retained
contact. If a common z^v is removed, that contact is M-v;
discarding the initial coefficients without changing the contact
would be an incorrect price.

Use the normalized matrix A and coefficients beta_j from the
relative-width sketch. For a fixed endpoint with a nonzero
constant coefficient, set W_0=1 and minimize

```text
sum_(j=1)^L beta_j R^j |W_j|   subject to A W=0.     (2)
```

This is a rational linear program when R is rational. It is a
test of the entire contact space at that endpoint. If A_0
lies in the span of the other columns, the usual finite-dimensional
norm duality gives the optimum as

```text
max_lambda lambda dot A_0,
subject to |lambda dot A_j|<=beta_j R^j (j>=1).
```

The sign of the primal equality can be reversed by replacing
lambda with -lambda. A feasible dual vector of value at least
1 prevents a strictly dominant row at that endpoint. If A_0
is outside the span, no row there has a nonzero constant
coefficient, and monomial cancellation must be priced first.

The active version uses R=1/7 and a nonconstant mass at most
Q(0). On the cofinal band q in (1/8,251/2000), it implies
relative escape at every allowed monomial valuation for M>=32.
The [contracting-window formulation](contracting_windows.md)
proves this implication and expresses feasibility as an exact
convex-hull condition on the binary coefficient windows.

The real or rational optimum does not price an integer row.
Clearing denominators can exceed D^(M/4)exp(O(M)); a basic
solution's general determinant bound is quadratic in M in
logarithmic height. The proposed supplier owes both the cone
intersection and its arithmetic price, uniformly in the word.
The cone is applied to the final row. General common-factor
removal can change its coefficient norm and requires a new test;
the monomial covariance alone does not justify that operation.

## 2. An exact signed row where nonnegative coefficients fail

The retained choice word is

```text
1101111001110000001101100111111000001001101011001110111011000000
```

At M=64,L=40,d=10,D=59049,x=8192, the
[complete integer pair](evidence/assets/signed_cone_row.json)
satisfies contact, is primitive and coprime, and has height
less than 2^72. Its exact weighted tail ratio is

```text
sum_(j>=1)|Q_j|2^(-j)/Q(0)
 =64493876331256643/17103860523187863552 < 1/32.
```

It follows that Q(q)/N(Q)>=31/33 for 0<q<=1/2,
so it passes the required relative inequality for every
q in (1/8,1/4). Its price is below D^(M/4), even without
an additional exponential factor. These are the same finite
word and parameters as the coprime bad-row controls, not the
actual rule M=ceil(16*2^n/(n+6)). This good row confirms that
those bad rows do not refute selection from the full kernel.

There are no repeated factors of length 22 among the first
63 transition bits. The next section therefore excludes every
nonnegative-coefficient recurrence at every allowed monomial
valuation on this same word. The successful row must use the
signed freedom. Its entry point checks the full coefficient
arrays, not a cached optimizer verdict.

## 3. Why nonnegative recurrence coefficients cannot be universal

Suppose positive coefficients c_n with binary adjacent ratios
satisfy

```text
c_n=sum_(j=1)^ell alpha_j c_(n-j),  alpha_j>=0,
```

at every n=a,...,b, with a>=ell. At two consecutive
indices the recurrence gives

```text
c_(n+1)/c_n
 =sum_j [alpha_j c_(n-j)/c_n]
         [c_(n+1-j)/c_(n-j)].
```

The bracketed weights are nonnegative and sum to 1. The
left side is an endpoint, 1 or 2, of the possible values
on the right. Hence every j with alpha_j>0 repeats that
transition: b_(n-j)=b_n. This holds throughout n=a,...,b-1.
Conversely an allowed lag repeating this whole transition
block supplies a one-lag recurrence after fixing its
coefficient with one value of c.

For an order-M row of degrees at most L, division by z^v
leaves degrees at most L-v and contact M-v. There are still
r=M-L-1 tail equations, at n=L-v+1,...,M-v-1.
A denominator with positive constant coefficient and all
other coefficients nonpositive would therefore require a
repeated factor of length r-1=M-L-2 in the transition word.
The earlier occurrence starts at a positive index because
the lag is at most L-v.

For all sufficiently large M, let j=ceil(log_2 M) and take
the first M-1 bits of a binary de Bruijn cycle of order j.
All its length-j factors are distinct; as M-L-2>=j
eventually for L=floor(5M/8), its longer factors are distinct
as well. Such a cycle exists by an Euler circuit in the
directed graph of (j-1)-bit words, with one edge for each
j-bit word. Each vertex has indegree and outdegree 2 and
the graph is connected in both directions. The evidence
gives a deterministic Euler construction and an actual
window at n=11.

At k=2^n the windows are disjoint for n>=11. Placing these
words in every sufficiently late window, and filling the
unused bits arbitrarily, therefore gives one infinite
choice word on which this nonnegative-recurrence supplier
fails at every such window, including after any allowed
monomial cancellation.

**Post-mortem.** Positivity of recurrence weights turns the
extreme binary ratios into exact block repetition. Arbitrary
choice words need not repeat such a long block. This settles
the nonnegative-weight restriction, not the signed kernel.
Weakening it to a signed coefficient norm is a necessary
change of construction; the finite row in Section 2 shows
that this change can make a difference.

## 4. A priced binomial class and its coverage limit

[[theory/g1_tower/L751_binomial_relative_rows/_index|L751]]
supplies the relative inequality, including after primitive
gcd removal, whenever a contact denominator of degree at
most L can be written

```text
B(z)=product_(p,s)(1-2^s z^p),   p>=1, 0<=s<=p.
```

Repetitions are allowed. Its coefficient price is exp(O(M)),
and its band q<=1/5 occurs cofinally for the actual q_n.
This includes delayed mixtures of periodic functions;
the coefficient word need not itself continue periodically.

This class still cannot be a universal supplier. Here is an
unbounded counting obstruction, rather than a finite census.
Let F(L) count multisets of allowed pairs with total degree
at most L. For L>=1 put

```text
J=ceil(L^(1/3)),
A=J(J+3)/2,   B=floor(L/(J+1)).
```

There are A possible pairs with p<=J, each with at most
L copies. At most B factors have p>J, drawn from at most
2L^2 possible pairs. Counting them as ordered lists only
overcounts the multisets. Therefore

```text
F(L)<=(L+1)^A (B+1)(2L^2)^B,
log_2 F(L)=O(L^(2/3) log(L+1)).                    (3)
```

Fix an allowed monomial valuation v and one such binomial
product of degree at most L-v. After cancelling z^v,
choose the first L-v transition bits. They determine the
coefficients through degree L-v. Since B(0)=1, the tail
contact equations determine each subsequent coefficient
through degree M-v-1 uniquely. At each step the determined
coefficient either has a permitted binary ratio or does not.
The v ignored final transitions are free. Thus this fixed
product and valuation cover at most 2^L of the 2^(M-1)
transition words.

The union over all valuations and products covers at most

```text
(L+1) F(L) 2^L = 2^(L+o(M))                       (4)
```

words when L=floor(5M/8). This is smaller than 2^(M-1)
for every sufficiently large M. Scalar multiples and later
gcd removal do not add words: any covered word must already
have satisfied the original product contact equations.

Since the actual shifted windows are disjoint, uncovered
finite words can again be assigned in every sufficiently
late window of one infinite choice word. Equation (4)
therefore defeats cofinal universal coverage by this
particular product class, even without imposing a height
limit. It does not exclude general signed denominators,
nor all divisors of products whose unreduced degree exceeds L.

**Post-mortem.** The binomial construction prices a useful
structured class, including all its common-factor removals,
but its parameter count is too small for the unrestricted
word family. More choices of periods within the same
degree budget cannot repair this deficit. The next supplier
must leave this exact product class; no census of its
members can establish the missing coverage.

## 5. Three runs: exact failure and a successful replacement

For every M>=64, put L=floor(5M/8) and
h=ceil((M-1)/3). The explicit transition word

```text
0^h 1^h 0^(M-1-2h)
```

has the coprime contact pair

```text
G=1+2^h z^h,
P=(1-2z)G+z^(h+1),
Q=(1-z)(1-2z)G.
```

[[theory/g1_tower/L752_three_run_relative_rows/_index|L752]]
proves contact at least M, degrees h+1,h+2<=L,
height at most 3*2^h, and the exact estimates

```text
N(Q)=6,       Q(q)>=3/8 for 0<q<=1/4.
```

This supplies strict relative escape at every actual evaluation
point on this prescribed family. The first forbidden transition
of P/Q occurs after K=3h+1 coefficients and has ratio
1+2^h; the model is not an infinite binary continuation.

Since L+h+2<M, every competing contact pair shares this
rational function formally. Writing its denominator after
monomial removal as V_0=QS, the separated coefficient blocks
give N(V_0)>=4|V_0(0)|, including after further common-factor
cancellation. Thus (1) fails for every such row, without any
height restriction. The failure holds at arbitrarily large
actual window scales, not just at a small diagnostic size.

Every product of the allowed binomials divisible by Q has
degree at least 2h+1>L. Nevertheless

```text
Q=(1-z)[1-(2z)^(2h)]/[1+2z+...+(2z)^(h-1)]
```

is a low-degree divisor of a larger product. Its cancellation
is explicit and its price is computed directly. At radius
1/7 this very denominator has total weighted coefficient
mass at most 648/343<2, so the weaker cone survives.

**Post-mortem.** Constant dominance at radius 1/2 is an
unnecessary obstruction: every row fails that selector on
windows where a cheap relative row is known. The replacement
must weaken the coefficient condition. Cancelling a geometric
factor from a larger product constructs the required row for
this family, so failure of the smaller product class does not
preclude that construction.

The full rational-divisor class is also priced by L751.
Normalize each denominator by Q(0)=1. Gauss's lemma makes
it integral; its root bound gives N(Q)<=2^(deg Q).
Contact then bounds |P_n| by 2^n N(Q), so the joint
height is at most 4^L. Removing a common factor of degree
g improves that bound to 4^(L-g), with no contact loss.
Every contact row in this class therefore supplies affordable
relative escape on the cofinal band q<=1/5.

The larger divisor class has its own decisive limit.
[[theory/g1_tower/L753_binomial_divisor_coverage/_index|L753]]
allows rational divisors of binomial products of unrestricted
degree. There are at most 4d^6 irreducible types of degree
at most d. If J=ceil(L^(1/7)) and T=floor(L/(J+1)),
the number of normalized denominators of degree at most L is
at most

```text
(L+1)^(4J^6)(T+1)(4L^6)^T=2^(O(L^(6/7)log(L+1))).
```

The same contact-word count as in Section 4 then supplies
one infinite choice word missed by this entire enlarged
class at every sufficiently late window.

**Post-mortem.** Allowing arbitrary geometric cancellations
repairs the explicit three-run case but not universal coverage.
Any construction confined to these rational divisor types is
too small. The next supplier must allow more general poles;
the signed cone does so. This counting obstruction places no
restriction on all root-stable denominators.

## 6. What the spectral relaxation misses

The [continuous control](continuous_control.md) constructs
degree-two rational functions with arbitrarily long positive
prefixes, every ratio in [1,2], the required coefficient
price, and negative value at the prescribed q. Every
admissible contact pair has that same quotient. On the
small cofinal band its denominator has a root below 1/7.
Its first ratio is not binary.

**Post-mortem.** A spectral argument based only on ordinary
growth, positivity and the available height cannot prove
the desired root assertion. The exact binary transitions
must enter a successful argument. This counterexample
does not refute the binary radius-1/7 hypothesis.

## 7. Remaining construction

The radius-1/7 signed coefficient cone in Section 1 is
the active replacement; the radius-1/2 version is disproved.
A proof must supply a row at the
literal M,L, account for any initial zero coefficients,
and control its integer height. The exact dual gives a
way to falsify proposed cone-intersection arguments without
renewing a recurrence census. A failure at one endpoint
must be distinguished from failure after all allowed
monomial cancellations.

The contracting-window formulation isolates its real geometry:
one of the scaled consecutive windows must belong to the
absolute convex hull of its predecessors. A finite binary
word gives exact ratios 1/7 or 2/7 in each coordinate.
Ordinary contraction with intermediate ratios is insufficient,
as the continuous control shows. Binary quantization and the
overlap of successive windows must therefore enter the proof.
Even a proof of real feasibility would leave the integer
height bound to establish.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls|exact
overlap controls]] refute stopping at the first dependence
or after one additional degree. They also give a successful
repair at the following degree for either next bit. A general
construction needs a bound on total repair delay and integer
height, rather than that fixed local rule.

[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754]]
supplies prescribed binary-feedback windows with cheap primitive
relative rows outside every dyadic-binomial divisor class. Their
positive pole derived from an algebraic unit is forced by contact uniqueness.
The arbitrary feedback block does not cover arbitrary choices
in the whole window; these rows even satisfy the stronger cone
which L752 excludes on its three-run family.

The alternative primitive-model branch also remains open:
formal common-function reduction and the binary root bound
are separate obligations. The continuous control settles
neither for binary inputs. Neither the positive binomial
construction nor the successful finite signed row closes
uniform selection. The final implication still has exactly
the positive-realizer scope and the provisional height
premises stated in the owning relative-width sketch.
