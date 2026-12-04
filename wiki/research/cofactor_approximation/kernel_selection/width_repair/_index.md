---
name: research/cofactor_approximation/kernel_selection/width_repair
title: "Width repair and source separation"
desc: "Constructive discrepancy bounds, actual-source costs, and the unresolved uniform selection input."
tags: []
sources: []
created: 2026-10-28T19:35:00Z
updated: 2026-10-28T22:24:28Z
---

# Width repair and source separation

[[research/cofactor_approximation/kernel_selection/_index|..]]

[[research/cofactor_approximation/kernel_selection/width_repair/evidence/_index|evidence/]]: Exact finite constructions, conditional recovery and native guard checks.

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|normal_indices/]]: Canonical nonzero certificates reduce the source-exclusion input to quantitative control along unbounded normal indices.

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
and searches a finite list of bases. Calling recurrence-free extraction
alone a recovery theorem would be false.

[[theory/models_computation/L9260_trapped_source_recovery/_index|L9260]] identifies the solutions of (10) for the true base. Let S be any set of kernel vectors
annihilating w, and let one member gamma* have G(gamma*)!=0. Then the
vectors of S^perp satisfying (10) form exactly row(M)+Qw. If w is outside
row(M), each such vector outside row(M) has a unique normalization mu and
its corrected vector is w itself. No codimension
hypothesis is needed. The integer solutions of Dw=q Delta eps are w+Zg with
g_i=p^i q^(d-i), and w=w~-(gamma*.w~/gamma*.g)g for any rational solution
w~. Codimension one enters only the wrong-base criterion: a base
p'/q'!=p/q recovers a vector outside row(M) only where eps satisfies a
nonzero recurrence of degree at most m+1 whose polynomial takes the value -R
at rho. This is a necessary condition; the finite tests separately exclude
the other tested bases. The complementary
labeling eps -> c0-eps recovers -w. For GE_bin this gives b'=-b-1 and
v'=17/115-v, which is not ordinary, so positivity and the class
b=-9 modulo 115 select the ordinary direction. Kernel vectors divisible by
qX-p with a sufficiently small **integer** cofactor annihilate every solution
and carry no source information. The integral hypothesis is essential;
rational scaling refutes the unrestricted version.

Recovery is therefore an identity within a prescribed affine solution
family. Given the finite tape and recurrence, one useful trapped vector
selects a member of w+Zg; the full infinite address already fixes the source.
The identity
holds equally for negative shadows and native 3x-1 cycles, so it excludes
nothing by itself. It also does not imply (10) for every vector in S^perp.
For example p=3,q=2,m=2,d=3, eps=(0,0,1,0,0), w=(4,6,10,14) and
S={(-4,1,1,0)} satisfy its hypotheses, but z=(0,0,0,1) is in S^perp
and fails (10). A codimension-one hypothesis would make the intersection
all of S^perp; it is not supplied by the recovery identity.


The precise moving-cutoff claim and refutation are
[[theory/models_computation/L9259_moving_cutoff_short_spans/_index|L9259]].
Fixed-cutoff nesting leaves codimension open. Once the affine recurrence
is imposed, [[theory/models_computation/L9260_trapped_source_recovery/_index|L9260]] gives exact normalization and integral compatibility from a useful trapped
vector. Deriving the recurrence on every annihilator class remains a
separate obligation if that stronger conclusion is used.

## Shift transport and the remaining supplier

Neighboring windows make the missing affine condition explicit. Set
M=M_(m,d), M+=M_(m+1,d-1), and D z_i=qz_(i+1)-pz_i. If r_j is row j of M
and a_j is row j of M+, then

~~~text
D r_j = q a_(j+1)-p a_j-q a_1,
row(M+) = D(row(M))+Q Delta eps.                         (11)
~~~

The second identity follows recursively from the first and a_1=Delta eps;
it needs no rank hypothesis. Since D is onto, its inverse-image annihilator
is D^T ker(M+). In polynomial coordinates D^T beta=(qX-p)beta. Thus a
subspace S of ker(M) annihilating w satisfies the missing affine condition
on every vector of S^perp if

~~~text
(qX-p)ker(M+) subset S.                                  (12)
~~~

If S also contains a relation nonzero at rho, L9260 then gives
S^perp=row(M)+Qw. Inclusion (12) is an additional supplier hypothesis,
not an automatic property of a partial short span. Directly multiplying
by qX-p costs between (p-q)||beta||_1 and (p+q)||beta||_1.

There is another way to construct enough directions. Choose 0<=k<=d and
an integer f in ker M_(m+k,d-k). Its weighted digit columns
B_j=sum f_i eps_(i+j) are constant for 0<=j<m+k. Consequently
X^a f lies in ker M_(m,d) for every 0<=a<=k, without changing its norm.
For the actual source let F_j=sum f_i w_(i+j). The identity

~~~text
qF_(j+1)-pF_j=q(B_(j+1)-B_j)                             (13)
~~~

shows that F_0=0 propagates through all shifts j<m+k. In particular an
affordable seed at the longer window supplies k+1 relations annihilating
the original w, even if none is affordable at the target window's cutoff.
This does not assert inclusion between the two moving-cutoff short spans.
At an offset J on the same actual source, the sufficient seed cutoff is

~~~text
T_seed=q^(m+k)/(kappa_0 rho^(J+d-k)+A),
T_target=q^m/(kappa_0 rho^(J+d)+A),
q^k <= T_seed/T_target <= p^k,                           (14)
~~~

where digits lie in [0,A] and the positive leading constant is that of
this source. The real-tail estimate and integral trap are the
alphabet-adjusted versions of (1)-(2). In particular no new original
replaces kappa_0, and shifting the starting point still costs rho^J.

A small supplier would suffice for recovery at certain widths. Put m=2k,
d=4k+1, with k>=1, and take two trapped integer seeds f,g in
ker M_(3k,3k+1). If h=gcd(f,g) over Q and

~~~text
max(deg f,deg g)-deg h > k,                              (15)
~~~

their 2(k+1)=m+2 shifts through degree k are linearly independent. Indeed
Af+Bg=0 implies A=t(g/h), B=-t(f/h), which is impossible for nonzero t
when deg A,deg B<=k. If rank M_(m,d)=m-1 and w is outside its row space,
these shifts span exactly ker(M) intersect w^perp by dimension. Their
annihilator is therefore row(M)+Qw. For coprime f,g at least one has
nonzero geometric evaluation, so L9260 also supplies normalization.
There is no proof here that every source supplies such affordable seeds;
common factors and deficient ranks remain separate cases.

Coprimality alone does not turn this recovery into exclusion. Write
M_0=3k and suppose both seeds have degree M_0+1. A reduced Bezout identity
Af+Bg=1 can require deg A=deg B=M_0. Equation (13) guarantees F_j=0 only
through j=M_0-1. At the next shift put

~~~text
delta_f=sum f_i(eps_(M_0+i)-eps_i),
delta_g=sum g_i(eps_(M_0+i)-eps_i).
~~~

Then F_(M_0)=delta_f, and the corresponding identity for g gives the exact
boundary term

~~~text
w_0=A_(M_0) delta_f+B_(M_0) delta_g.                     (16)
~~~

This uses the next digit beyond the seed window. When the ordinary chain
continues one further step, (13) implies q divides both discrepancies;
it does not make them zero. Bezout coefficients are rational, so that
divisibility alone cannot contradict (16).

Four retained pairs test (11)-(16) on the ordinary ternary control
3b'=4b+eps, eps in {0,1,2}, at b_0=1,106 and m=20,28, d=2m+1,
k=m/2. Each pair is coprime, trapped at its seed cutoff, and supplies the
full codimension-one span after shifting. In all four, the Bezout degrees
equal M_0 and both boundary terms are nonzero; (16) recovers the actual
positive w_0 exactly. For b_0=106 both seed norms exceed the target cutoff.
These are exact finite recovery witnesses on a system with infinite
positive sources, not a binary exclusion. A uniform affordable-pair or
shift-image supplier, and any additional exclusion estimate on the boundary
terms, remain open.

[[theory/models_computation/L9261_narrow_relations_boundary/_index|L9261]]
puts (16) in a complete integer normal form c w_0=t Delta_phi, using the
lcm of all reduced Bezout coefficient denominators. Its finite gcd
propagation also treats two degree-at-most-m relations with m zero
shifts. The identity does not prevent a further binary-specific estimate
from contradicting a hypothetical source; no such uniform estimate is
supplied here.

There is a conditional exclusion that bypasses classification of varying
common factors: two independent narrow annihilators at every sufficiently
large scale force eventual Hankel singularity and hence periodic digits,
which a positive ordinary expanding source cannot have.
[[theory/models_computation/L9262_normal_index_source_certificate/_index|L9262]]
proves this and gives a canonical single relation at each nonsingular
Hankel index. The
[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/_index|normal-index supplier analysis]]
keeps its complete primitive-minor quotient and the unchanged original
clock. The quantitative input is a height or evaluation bound along
unbounded normal indices; it remains open.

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
allowing expensive complementary directions. [[theory/models_computation/L9260_trapped_source_recovery/_index|L9260]] supplies conditional source recovery as
an identity, so recovery supplies no selection. No normalized original is
newly paid, and the arithmetic eta estimate, actual successor transfer, and
universal occurrence remain open.

In the source coordinate, with f_c(x)=(128x+c)/243 and c=9-eps_j, a GE_bin
source is an integer v_0>=1 in the 2-adic attractor of {f_8,f_9}, a set of
Hausdorff dimension 1/7 in which every binary address is admissible. The
real attractor of the same maps lies in [8/115,9/115]. An eventually
periodic address has the same rational value in both completions, so it
gives no integer. Repetition supplies an elementary consumer. Suppose the
address agrees on its first N blocks with an eventually periodic word
U V V V..., and 128^N>243^(|U|+|V|)(v_0+1). Then v_0 equals that word's
value, which lies in (0,1). The proof: the value is a/b with b odd and at
most 243^(|U|+|V|), while v2(bv_0-a)>=7N and |bv_0-a|<=b(v_0+1). For a
square VV at block J the exact sufficient inequality is

~~~text
|V| > J log(243/128)/log(128^2/243)
      + log(v_0+1)/log(128^2/243).
~~~

The periodic-prefix selectors are instances of this consumer. They do not
cover arbitrary binary tapes, even when all eventually periodic comparison
prefixes are allowed. Here is a direct proof at v_0+1=128^8, without an
external word-avoidance theorem. For t=|U|+|V|, let N_t be the least integer
with 128^(N_t)>243^t*128^8. Since 243^8>128^9, one has
N_t-t>=9+floor(t/8). A fair binary tape agrees through N_t with its own
prefix U followed periodically by V with probability 2^(-(N_t-t)). There
are t choices of |U|,|V| at this t. The union bound over all t gives

~~~text
sum_(t>=1) t*2^(-(N_t-t))
 <= 2^(-9) sum_(t>=1) t*2^(-floor(t/8))
 = 184/512 = 23/64 < 1.
~~~

Thus some binary tapes admit no comparison passing this sufficient price
bound. This remains true at every larger v_0. It is an alphabet-only
obstruction: these tapes have not been shown to arise from positive
ordinary sources. It does not refute a repetition theorem restricted to
such sources, nor every comparison exploiting a smaller reduced denominator.
Universal selection on a hypothetical chain remains equivalent to GE_bin.
The problem has the type of integer points in a 2-adic Cantor set together
with a sign input. For the two additional block languages above, native
3x-1 has the positive cycles through 5 and 17, respectively; a consumer for
those languages must retain the sign and their own source normalization.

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
controls, 1020 additional block guard fixtures, and four retained shifted
pairs with their exact Bezout boundary terms. Exact retained
polynomials are checked directly. Lattice-reduced norms are only upper
bounds, and no finite test supplies an infinite-source conclusion.

Run `uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/evidence/main.py`.
All inputs resolve from the ordinary repository and output is disposable.
