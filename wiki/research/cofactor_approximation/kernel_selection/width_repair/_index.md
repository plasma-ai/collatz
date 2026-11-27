---
name: research/cofactor_approximation/kernel_selection/width_repair
title: "Width repair and source separation"
desc: "Constructive discrepancy bounds, actual-source costs, and the unresolved uniform selection input."
tags: []
sources: []
created: 2026-10-28T19:35:00Z
updated: 2026-10-28T19:42:44Z
---

# Width repair and source separation

[[research/cofactor_approximation/kernel_selection/_index|..]]

[[research/cofactor_approximation/kernel_selection/width_repair/evidence/_index|evidence/]]: Exact finite constructions, conditional recovery and native guard checks.

***

The target is an exclusion of one positive ordinary source, not a
statement about independent finite binary words. Keep
qv_(j+1)=pv_j-9+epsilon_j, p=243,q=128,R=115, b_j=Rv_j-9 and rho=p/q.
The physical value is x=36v-5, and every estimate starts at the same v_0.

## Conditional width consumer

For m>=2 and degree allowance d, define M_(m,d)[j,i]=eps_(i+j)-eps_i,
1<=j<m, 0<=i<=d. Let gamma be an integer vector in its kernel, and put
H=sum|gamma_i|, G=sum gamma_i rho^i, t=sum gamma_i eps_i, and
N=sum gamma_i(b_i+eps_i). As in [[theory/models_computation/L9253_binary_block_finite_height/_index|L9253]], column constancy gives
qN_(j+1)=pN_j for j<m, including the last endpoint, so q^m divides N.
An arbitrary real binary continuation of the finite tape gives

~~~text
b_i=kappa rho^i-tau_i,  0<=tau_i<=1,  b_0<=kappa<=b_0+1,
|N-kappa G|<=H rho^(-m).                                  (1)
~~~

The extension defines a real error bound only. It is never assumed to
continue the ordinary chain. In particular

~~~text
H(kappa rho^d+1)<q^m  ==>  N=0.                           (2)
~~~

Both assertions hold for arbitrary d; d=2m+1 was not used. If vectors
satisfying (2) rationally span the kernel, w_i=b_i+eps_i lies in the row
space of M. Writing this row combination gives
b_i=sum_(k=0)^(m-1) c_k eps_(i+k), and therefore

~~~text
e(X)=(qX-p)c(X)-R,
sum e_k eps_(i+k)=0 for 0<=i<=d-1,
deg e<=m,                 e(rho)=-R != 0.                 (3)
~~~

This forces linear complexity L(2m+1)<=m whenever d>=2m+1.

Consequently, fix 2<alpha<log(q)/log(rho)=7.569101815457163... and
C<q/rho^alpha. If, for every sufficiently large m on a hypothetical
chain, some d in [2m+1,alpha m] has a rational spanning set of integer
kernel vectors with norm at most C^m, then (2) eventually applies to
that entire set. Equation (3) holds at every large m. The Massey jump
argument used in L9253 freezes a recurrence, the finite binary state space
makes the tape eventually periodic, and the periodic rational fixed point
contradicts ordinary positive endpoints. This proves the conditional
width consumer, with the spanning hypothesis denoted WBHS.

The base allowances at alpha=2,3,4,5,7 are respectively
35.51545, 18.70773, 9.85428, 5.19073 and 1.44024.

Three qualifications matter:

1. A chain counterexample must have infinitely many m for which w is
   outside the narrow row space, hence outside every wider row space by
   restriction. Otherwise the preceding freeze would apply. This is the
   needed converse. A claim about each individual jump at m=ceil(n/2) needs separate boundary indexing and is not used.
2. On a bad width, (2) gives a **lower bound** on a spanning height,
   q^m/(kappa rho^d+1). It is not an exact formula for that height or a
   proof of geometric decay as d grows. Finite ternary ratios do not establish such a law.
3. The chain-only assertion is equivalent to GE_bin in the conditional,
   hypothetical-chain sense: GE_bin makes it vacuous, and the consumer
   proves the reverse implication. A universal binary-word assertion is
   stronger. No strict ordering between the eventual universal WBHS and
   the refuted all-length BHS has been proved. In particular, their
   quantifiers and their height bases differ. No strict-weakness conclusion follows.

The single-direction consumer is: 106|G|>H rho^(-m)
forces N!=0 and

~~~text
v_0 >= [q^m-H rho^(-m)]/(115|G|).                         (4)
~~~

Subexponential H and d<=alpha m, alpha<7.5691, make the resulting source
bound unbounded. The proposed gap selector is valid: if gamma_d!=0,
there is a gap of s degrees below it, and H<=rho^s/2, then |G|>=rho^d/2.
Existence of such a selector is not proved.


## Constructive repair and its actual-source limit

[[theory/models_computation/L9257_first_discrepancy_kernel_repair/_index|L9257]]
repairs a first periodic defect at position t>=2m-1 at width d>=t-1,
with norm bound 2^m-1 and arbitrary subsequent binary digits. It also
gives the general first-discrepancy bound
A^(m-1)+F(m-1)(A+B)^(m-2). For the two-marker polynomial of
[[theory/models_computation/L9256_two_marker_binary_selector/_index|L9256]],
A,B<=2, F is polynomial, and d<5m, so its polynomial factor times 4^m
fits the allowance 5.19073^m. The simpler useful selector remains available.

[[theory/models_computation/L9258_ordinary_discrepancy_content/_index|L9258]]
identifies the limitation on an actual source: a zero-evaluation relation's
first nonzero discrepancy is divisible by q. Hence A+B>=2q, outside the
small-discrepancy sufficient condition. An independent binary supplier
could still prove exclusion; following a trapped relation is not such a
supplier. Primitive content removal leaves the original-coordinate
certificate with norm at least q^(m-1)/2^v2(v_1-v_0). This rules out that
particular fixed-coordinate repair at growing widths, not arbitrary
overlapping combinations or an optimal useful selector.

The residuals of qX-p on a single-pulse binary tape start q,-p and have
common divisor one, so division of every residual by q is invalid.
Removing the source factor also fails to imply actual nonvanishing:
[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_index|L4292]]
has f(p/q)=q^(-12) but N=0 on a finite ordinary convergent orbit.
The evidence replays its guards and all 887 steps to 1.

The exact increment criterion is q^r | (v_(i+1)-v_i) if and only if the
r+1 digits from i are equal. Thus content cancellation needs actual run
structure. Finite pulse examples with changing originals cannot supply
a uniform bound for one fixed original.

## Coherence and recovery

For a fixed height cutoff T, zero padding gives
S_(m,d,T) subset S_(m,d+1,T), where S is the rational span of all kernel
vectors of l1 norm below T. Consequently restriction of annihilators has
the reverse inclusion under restriction. A uniform cutoff such as C^m over the
whole allowed width interval is a valid repair.

The natural trap cutoff T_d=q^m/(kappa rho^d+1) decreases with d. The
same inclusion for these changing cutoffs is false. An exact counterexample
uses the actual ordinary ternary chain 3b'=4b+eps, eps in {0,1,2}, b_0=106.
For this alphabet the real tail width is 2; use the valid conservative
cutoff T_d=3^m/[108(4/3)^d+2]. At m=20,d=41 the kernel vector

~~~text
f = -3X+X^10+X^11+X^20-X^21-X^25-X^28-X^32+X^38-X^39-X^40+X^41
~~~

has norm 14<T_41, so that short span is nonzero. At width 60, every
column of M_(20,60) is nonzero, as checked on the exact same tape. Thus
every nonzero integer kernel vector has norm at least two. But T_60<2,
so the entire short span at width 60 is zero. Zero padding therefore
does not embed these two short spans, although it preserves the ordinary
kernel. Both widths lie in [2m+1,3m]. This is a finite, exact counterexample
to moving-cutoff inclusion, not a binary GE_bin counterexample.

A separate retained fixture from b_0=1 has a multiple of norm 8756
between consecutive cutoffs. That fixture alone refutes preservation of
the size bound on a vector, **not** preservation of its rational span:
the smaller multiple can still generate it. The zero-span argument above
is what proves the claimed span failure.

Even with a fixed cutoff, two further claims need proofs:

- S^perp=row(M)+Qz presupposes that the omitted kernel dimension is one.
  Neither dimension counting nor WBHS's failure establishes that hypothesis.
- The restriction inclusion supplies neither a prescribed nonzero quotient
  map nor compatible **integral** representatives. A recurrence and bounded
  binary defects do not follow from this inclusion.

The elementary quotient model shows why volume intuition is insufficient.
In G=Z/DZ let every added column class be the same generator. Then
Y_K={y in Z^K: sum y_i=0 mod D}. Differences of unit vectors have norm two
and span a hyperplane. Every vector outside it has norm at least D, and
D E_1 attains that bound. The last rational spanning height is D for all
K, not D^(1/K). This does not realize a binary Hankel tape and does not
refute WBHS. It refutes the proposed generic quotient-collapse explanation.
The first-defect theorem succeeds because it proves special triangular
structure, not because arbitrary quotient classes spread evenly.

For m=20,28,36, use widths 2m+1, floor(5m/2),3m and the same fixed cutoff

~~~text
T=3^m/[3(4/3)^(3m)+2]
~~~

on the ternary chain from b_0=1. Exact integer kernels and their ranks were
computed. In all nine cases the computed short set has dimension one
less than the whole kernel, annihilates the actual w=b+eps, and w is
outside the row space. Since (2)'s alphabet-adjusted version traps every
short vector, this also identifies the full short span in these nine cases.

An integral representative outside the row space was then extracted from
the annihilator and reduced without inserting the source or its recurrence.
It is not itself a bounded-defect source: its maximum |3z_(i+1)-4z_i|
ranges from 12724 to 2273230895642 in these cases.

The next finite test explicitly adds the missing equations. For coprime
2<=q'<=7 and q'<p'<=2q'+1, let D_(p',q') z_i=q'z_(i+1)-p'z_i, and solve

~~~text
D z in span_Q { D(row_j M), eps_(i+1)-eps_i }.            (10)
~~~

If D z=sum c_j D(row_j M)+mu Delta eps with mu!=0, the candidate corrected
vector is w'=q'(z-sum c_j row_j M)/mu. Test b'=w'-eps for ordinary
positivity and q'b'_(i+1)=p'b'_i+(p'-q')eps_i. In all nine cases the only
tested base is 4/3, and it recovers b'_0=1 and the actual ordinary endpoints.

This is a successful **finite conditional recovery**, not a general
closest-vector theorem. It still imposes the affine defect equation (10)
and searches a finite list of bases. The existence, normalization and
compatibility of such corrections for arbitrary partial spans remain open.
Calling recurrence-free extraction alone a recovery theorem would be false.


The precise moving-cutoff claim and refutation are
[[theory/models_computation/L9259_moving_cutoff_short_spans/_index|L9259]].
Fixed-cutoff nesting leaves codimension, integral representative
compatibility, and the affine defect equation open. The equation imposed
in the finite recovery check cannot be treated as a consequence of nesting.

## A finite-index obstruction to unit-vector recovery

For m=24 the binary recurrence epsilon_(i+6)=epsilon_i+epsilon_(i+1)
modulo two, initialized at 100000, has period 63. Its length-m difference
matrix has rational rank 23 at all tested widths 2m+1,floor(5m/2),3m.
Nevertheless epsilon_i+epsilon_(i+2)+epsilon_(i+6)+epsilon_(i+7)=0 modulo
two, so rows 2,6,7 sum to zero modulo two. Its column lattice cannot
contain the row-2 unit vector at any width. Full rational row rank does
not supply integral unit-vector saturation. The finite tests still find
useful selectors; this does not obstruct rational spanning with charged
index and height. Similar retained tests use periods 127 and 255.

Across 63 exact kernels on phase-slip, period-change, marker and finite-field
words, every case supplied a useful signed relation. Each computed kernel
had exact membership and full rational rank checked. These are finite
upper bounds, not a uniform binary-word classification or positive sources.
Once a useful vector exists at fixed m, padding to a larger width preserves
its norm and geometric evaluation. Optimizing later continuation to make
full spanning expensive cannot remove that existing useful direction.

## Additional ordinary block languages and controls

| Parity blocks, in eps=0,1 order | Numerators and denominator | Ordinary source normalization |
| --- | --- | --- |
| 110, 101 | (9x+5)/8, (9x+7)/8 | x=2v-5; 8v'=9v+eps; v>=3 |
| 11110111000, 11110110100 | (2187x+2363)/2048, (2187x+2491)/2048 | x=128v-17; 2048v'=2187v+eps; v>=1 |

For the second row the common first seven parity bits force x=111 modulo
128, so this v is integral for an actual block path. The first row's
integrality is simply odd x. In each case put b=(p-q)v; then
qb'=pb+(p-q)eps and b+eps=q(v'-v), exactly the source form used above.
The first positive b is at least 3 and 139 respectively.

The conditional kernel consumer therefore has degree limits

~~~text
alpha < log(8)/log(9/8) = 17.654847577...;
alpha < log(2048)/log(2187/2048) = 116.110298602... .
~~~

These larger allowances do not supply a selector. The discrepancy and primitive-content bounds of L9258 apply with their native q=8 and q=2048 and still block the same
automatic discrepancy repair. Both ordinary exclusions remain open additional targets of a convergence route. Periodic-word exclusion, a negative real fixed
point, and a finite positive residue lift do not settle either target.

The exact first tests enumerated every binary block word of lengths one
through eight (510 per pair). For each word an ordinary finite source
was reconstructed, every shortcut parity guard replayed, every normalized
endpoint checked, and b+eps=q(v'-v) verified. No finite representatives
were glued into an infinite original. The scripts also derived the native
3x-1 and 5x+1 affine constants independently.

The sign control is especially sharp here. Under 3x-1, the word 110
repeats on the positive cycle 5,7,10 and 101 repeats from 7. The word
11110111000 repeats on the positive cycle

~~~text
17,25,37,55,82,41,61,91,136,68,34.
~~~

All guards and returns were checked. Under the corresponding signed
normalizations x=2v+5 and x=128v+17, the starts 5 and 17 have v=0.
The 101 cycle has v=1 with signed digit -1; its geometric leading
constant is zero. Thus a signed recurrence alone cannot supply the
strictly positive leading constant needed by the 3x+1 consumer.
The 5x+1 native pairs have numerators (25x+7,25x+9) over 8 and
(78125x+26623,78125x+26751) over 2048. Their own expansion and height
budgets must be used. Nothing here excludes their native cycles generally.


The ordinary-source divisibility and sign controls do not give a universal
selector. For the original seven-bit language, native 3x-1 changes the
digit sign and the positive-source normalization; native 5x+1 has
p=3125,q=128 and q^3/p^2<1. Their cycles are not excluded by this argument.

## Remaining link and recognized implications

The remaining input is quantitative separation on the partial short span,
allowing expensive complementary directions, or a source-recovery theorem
deriving its affine equation and compatible ordinary representatives.
The finite recovery tests support testing that implication; they do not
prove it. No normalized original is newly paid, and the arithmetic eta
estimate, actual successor transfer, and universal occurrence remain open.

Lagarias's Divergent Trajectories Conjecture implies GE_bin, and his
Periodicity Conjecture implies that conjecture: see the corresponding
statements in sections 2.7 and 3.2 of
[[../library/lagarias_1985_generalizations/_index|Lagarias (1985)]].
Every GE_bin path diverges since block starts grow geometrically and
intermediate values stay above one quarter of their block start.
No converse is established. Mahler's base-3/2 Z-number problem is an
analogy here, not an imported implication. No other recognized implication
for eta separation or universal WBHS is established here. Unrestricted
original-preserving capture is equivalent to convergence; no strictly
weaker keystone classification is asserted.

## Evidence and standing

The three claims and this conditional argument are author-recorded.
The finite evidence checks 680 small first-defect instances, larger
arbitrary continuations, 15 general discrepancy examples, 63 adversarial
kernels, nine conditional source recoveries, primitive-content and native
controls, and 1020 additional block guard fixtures. Exact retained
polynomials are checked directly. Lattice-reduced norms are only upper
bounds, and no finite test supplies an infinite-source conclusion.

Run `uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/evidence/main.py`.
All inputs resolve from the ordinary repository and output is disposable.
