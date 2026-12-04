---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/comparison_algebra
title: "Native polynomial comparisons and their selection gap"
desc: "Complete conditional dividend and source-cap arguments, root removal, rational-generator repairs and the exact one-point exception."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Native polynomial comparisons and their selection gap

***

The arguments here are author-recorded. The exact tests and their required
inputs are retained at
`wiki/research/models_computation/annular_gluing/coupled_payment/binary_integer_clock/comparison_tests/evidence/main.py`.
No proof of C, GE_bin or uniform GH, no strict-keystone classification, and no
independent verification tier is claimed. [[research/models_computation/annular_gluing/coupled_payment/original_bank/_index|The original-bank sketch]] gives the whole conditional argument.

## 1. Whole sketch and what this attempt can supply

Keep the actual positive odd original m, x=2^A/3^s, E=C/3^s,
S=xn=m+E and W=x(n-1). The coupled lift L9283 consumes an integer
H>=S+x with drop at least 1+8 Delta floor(log2 n). An exchange has equal
gross income and liability and supplies no credit. The held finite-chart
consumer retains beta from L5000 and d(p)=tau(p)+beta(E(p))-beta(p).

The missing whole-C input is one finite original bank for every prefix,
including arbitrary repeated returns, censored charts/climbs, interior
cycles and terminal liabilities. The bound s+8 floor(log2 n_s)<=B(m)
is C-equivalent. Its explicit enlarged comparison-mass consumer is held;
constructing B(m) is OPEN.

The binary language is a mandatory restricted hard instance. Put
P=243, Q=128, R=115, lambda=P/Q and u=Q/P. After the first native block,

    Q y_(i+1)=P y_i+R e_i,  e_i in {0,1},
    y_i>0, y_i=106 mod R, y_i=-e_i mod Q.

GE_bin excludes an infinite path of one positive integer in this native
coset. GH's stronger quantitative bound remains open outside its retained
finite scope. The construction below gives a different conditional source
cap; it neither proves GH nor pays continuation after the already-paid rise.

## 2. Logical scope

The following scope restrictions are part of the argument.

- C implies GE_bin. A converse has not been proved or refuted. Restricting the
  class of paths does not prove strict logical weakness. No independent review
  has given a strict-keystone ruling. No strict weakening of C is asserted.
- GE_bin+ (all integer points of the binary 2-adic attractor are 0,-1) is a
  stronger proposed statement. No equivalence with the coset-106 statement
  GE_bin is established. Do not replace GE_bin by GE_bin+.
- ADX-2 excludes the words satisfying its explicit early-return inequality;
  it does not, as stated, exclude every linearly recurrent word. Keep the
  exact return constant, not that broader description.
- A rational-base window resemblance is not a proved hardness reduction.
  No external rational-base statement or Subspace-Theorem application is a
  premise here. This modular construction uses no outside theorem.

## 3. ADX-1 and ADX-2: proved, with an exact collapse

ADX-1 is correct. Every binary word has a real tail

    r_i=(R/P) sum_(h>=0) e_(i+h) u^h in [0,1].

The identities y_i+r_i=(y_0+r_0)lambda^i and the phase windows follow.
These real windows impose no additional condition on an already chosen
binary word. The 2-adic evaluation remains a separate requirement.

ADX-2's divisibility is correct on an actual integral path. Suppose two
equal windows of length L start at i<j. Choose any b in [0,L], set
a=L-b, n=i+b and m=j+b. The claimed two-sided congruence is

    Q^a P^b divides y_(j+b)-y_(i+b).

But transporting through the shared b digits gives the exact identity

    Q^b (y_(j+b)-y_(i+b)) = P^b (y_j-y_i).

Consequently that two-sided congruence is exactly equivalent to
Q^L dividing y_j-y_i. The alleged new source lower bound is also independent
of the split:

    Q^a P^b lambda^(-(j+b)) = Q^L lambda^(-j).

Thus adding a past half to this repeated-window argument introduces no
independent source separation. This is an exact redundancy result, not a
refutation of ADX-2 itself or of every use of past arithmetic.

For completeness, finite paths need no infinite real twin: iteration gives
0<y_j<lambda^j(y_0+1). Strict growth and integrality therefore prove

    y_0+1 > Q^L lambda^(-j).

A sharper source bound keeps the exact initial offsets. Write
y_i=lambda^i y_0+c_i, c_0=0, c_(i+1)=(P c_i+R e_i)/Q. Then

    y_0 >= (Q^L-c_j+c_i)/(lambda^j-lambda^i).        (A)

The prefix-return consequence with coefficient
log(Q)/log(lambda) survives. It handles only the indicated early returns.

First test: replayed all 42 retained minimizers and 300 independently
constructed finite native paths, of lengths 8..42 for the latter. The checker
tested 169403 split congruences, transport identities and identical bound
values without failure. It maximized (A) over maximal equal substrings and
also checked the weaker bound. Neither bound established GH on any of the
42 retained minimizers. At N=42 the source has 258 binary digits, while the
ceiling of the strongest bound (A) is only 21608930271. These are witness
tests, not a new certification of the minima.

## 4. The proposed 3-adic self-reference: valid identity, missing inequality

For t steps let

    T_t=sum_(i<t) e_i Q^i P^(t-1-i).

Then y_t=R T_t Q^(-t) mod P^t. If Q^t>y_0+1, the upper bound above implies
0<y_t<P^t, so y_t is the least positive representative of that residue.
This residue identification is PROVED.

It provides no extra exclusion as currently formulated: both the residue
and the size follow from the same finite native recurrence. Every tested
instance with Q^t>y_0+1 satisfied it (112 instances in the first test).
The needed inequality is still a lower bound on these particular least
residues, or on the original source, uniform in t. No such inequality follows
from identifying a least residue. The generic-word step is OPEN at this
missing source-sensitive bound, not false at a counterexample.

## 5. Repair: polynomial combinations of the digit relations

Single repeated windows discard generic words. The repair combines many
shifted digit relations and retains the native dividend class. It is a
short-polynomial rational comparison construction, not another minimum census.

Fix a legal N-digit prefix of the one source y>0, and put

    F_N(X)=sum_(i<N) e_i X^i,  d=floor(3N/4).

Seek integer polynomials B,A of degrees at most d with

    B F_N-A = 0 mod X^N,                              (P1)
    H=sum |coefficient of B| <= (N+1)^2,              (P2)
    U=P^d B(u)>0,  V=P^d A(u)>=0.                    (P3)

All degrees and norms are part of the statement. A is the truncation of
B F_N through degree d. Conditions P1 and P2 alone do not assert payment.

### 5.1 Coefficient-cleared native consumer: PROVED

Integrality of the N-step orbit gives

    y+(R/P)F_N(u)=0 mod Q^N

in rationals with odd denominators. Multiplying by B and using P1 proves

    D=P y U+R V is an integer multiple of Q^N.        (P4)

P3 and y>0 force D>0, so D>=Q^N. The native coset supplies the stronger
bound: D=-2U mod R, since P*106=-2 mod R. Define

    ell = (-2U Q^(-N) mod R), replacing residue 0 by R.

Then D/Q^N is a positive integer in class ell mod R, and D>=ell Q^N.
This keeps the original coset rather than inferring it from invariance.

Because 0<u<1 and every e_i is 0 or 1,

    |U|<=P^d H,
    |V|<=P^d H/(1-u)=P^(d+1)H/R.

It follows that

    y+1 >= ell Q^N/(P^(d+1)H) >= Q^N/(P^(d+1)(N+1)^2).   (P5)

The exact constants suffice: Q^4>16P^3, hence Q^N/P^d>2^N.
For N>=17, (N+1)^2<=2^(N/2). Thus P1--P3 imply the finite cap

    N <= max(16, 2 bitlength(P(y+1))-1).               (P6)

Uniform existence of P1--P3 on all prefixes of the fixed source would prove
GE_bin. The rate is weaker than GH; it is still sufficient for qualitative
binary exclusion. It would supply only a restricted clock to a stopped-bank
consumer, with a correspondingly changed cap. No arbitrary renewal is paid.

### 5.2 Unoriented short relations exist: PROVED

There are r=N-d-1 linear constraints on b_0,...,b_d, namely the coefficients
of B F_N at positions d+1,...,N-1. Each matrix entry is 0 or 1. Send the
(N+1)^(d+1) vectors in {0,...,N}^(d+1) to these r integer sums.
Each sum has at most N(d+1)+1 <= (N+1)^2 values, and d+1>2r.
Two input vectors therefore agree. Their nonzero difference gives P1 and

    max |b_i|<=N,  H<=N(d+1)<(N+1)^2.

This elementary counting proof needs no general lattice theorem. It says
nothing about P3. Cardinality has constructed a comparison, not paid time.

### 5.3 Zero evaluation is a real failure, and it has a repair

The inference 'a nonzero short coefficient vector has U nonzero' is FALSE.
Take N=243, d=182, the actual native source y=63*128^243 and the word
0^243. Then B=243X-128, A=0 satisfies P1, max|b_i|<=N and H=371,
but U=V=D=0. The orbit is one positive native integer throughout.

This failure is repairable uniformly for N>=17. Indeed

    Q^N > P^(d+1)(N+1)^2.

If U=0, P4 says Q^N divides V; the coefficient bound gives |V|<Q^N,
so V=0. The primitive integer factor P X-Q therefore divides both B and A.
Divide it from both. The quotient polynomials are integral, retain P1
because the factor has nonzero constant term, and have smaller degrees.
For any integer polynomial C,

    ||(P X-Q)C||_1 >= (P-Q)||C||_1=115||C||_1.

Thus division preserves P2 and strictly lowers its norm. Repeating removes
every root at u and terminates with U nonzero. Orienting B,A together makes
U positive. The all-zero native first test divides B to 1 and A to 0 and
then has a positive dividend. The checker verifies the original zero
dividend, the native source and this repair exactly.

Consequently, for N>=17 there is always a short relation with U>0. What has
NOT been proved is that one can choose it with V>=0. In particular, a
nonzero-evaluation comparison could still point along the actual positive
source: V/U=-P y/R gives zero dividend. Eliminating a common polynomial
root does not exclude that direction.

### 5.4 First test of the sign selection

The exact search forms the integer kernel, reduces a rationally generated
integer sublattice, and tests its basis vectors and their pairwise sums and
differences. This is a construction search, not an exhaustive search of P2's
box; failure would not by itself refute the existence statement. Every
successful candidate is checked by exact polynomial cancellation, exact
U,V signs, P4, the native ell congruence and inequality P5.

It found P1--P3 on all 42 retained minimizer words and 64 seeded random
native paths of lengths 8..64: 106/106 witnesses. Every norm was at most
(N+1)^2; the largest was 869 at N=64. At the N=42 minimizer a returned
comparison has

    B(X)=1+2X^2+X^3-X^7-X^8-2X^17,
    H=8, d=31, ell=115.

Its A coefficients, positive U,V, source and cleared dividend are reproduced by the retained comparison evidence. Its signs use exact integers, not a floating tolerance. The
checker also checks P6 on every successful witness.

The uniform SIGN SELECTION condition P3, within the bound P2 and after
common-root removal, is OPEN. The construction survived its first test;
finite successes neither prove it nor show that its universal version is
easier than GE_bin. This is the precise remaining input of the repaired
modular attempt. It is not being declared a strictly weaker keystone.

## 6. Controls and where integrality is used

The comparison checks keep each tested original throughout its complete replay. A
different finite word's CRT source is never used as a successor of that
original. Integrality supplies Q^L divisibility in section 3 and the integer
dividend in P4. Positivity together with the two signs in P3, not merely
nonvanishing, supplies the lower bound D>=Q^N.

The control replay gives exactly:

| Native map | Start | Odd lap time | D | Endpoint difference |
| --- | --- | --- | --- | --- |
| 3n-1 | 5 | 2 | 4 | 0 |
| 3n-1 | 17 | 7 | 2224 | 0 |
| 5n+1 | 13 | 3 | -36 | 0 |
| 5n+1 | 17 | 3 | -48 | 0 |

Repeating a lap incurs an unbounded unit-time sum. ADX-2 cannot assert its
positive endpoint difference on these laps. The polynomial consumer is for
the particular expanding binary recurrence with positive R=P-Q and the
native signs; those hypotheses have not been transferred to the control
cycles. Their nonzero D values remain no source of payment. No skip-free
property of the native-five maps is used.

## 7. Link-by-link disposition and post-mortem

| Link of the whole sketch | Standing |
| --- | --- |
| Coupled lift and conditional finite-chart consumer | PROVED at L9283/L5000's stated scopes. No new global premise supplied. |
| GAP 1: one bank for all prefixes, censored cases and terminal liabilities | OPEN, C-equivalent; missing uniform original-dependent solvency. |
| GAP 2: mixed MC2/HV | OPEN; finite h<=84 does not supply the uniform height/source-direction exclusion. |
| Mixed stopped payment and once-only continuation | PROVED conditionally at L9304/L9306's scope. |
| GAP 3: arbitrary renewal after the paid rise | OPEN; the automatic sufficient rule is FALSE at 9->7->11 (L9311), not a substitute premise. |
| Binary mass/variation bounds | PROVED at L9307's scope; do not pay the remaining unit clock. |
| GAP 4: native GE_bin | OPEN; early repetition is scoped, two-sided splitting adds no bound, generic residue escape is unproved. |
| GH | OPEN; L9314 remains finite through 41 signed steps. P5 is a different conditional, weaker rate. |
| ADX-1 / ADX-2 | PROVED as above; strict weakening and broad recurrence/hardness claims removed. |
| Least past representative | PROVED identity with size condition; its claimed exclusion input remains OPEN. |
| P1/P2 existence and root removal | PROVED here; the false nonzero-evaluation inference has an exact witness and a proved repair. |
| P1--P3 to finite binary source cap | PROVED here conditionally, retaining the native dividend. |
| Uniform P3 selection in the short-relation box | OPEN, after the exact 106-word construction test; no source-direction exclusion theorem. |
| GAP 5: ZQ3 | OPEN at positive-real escape; its finite interval tests are not a height estimate. |
| CP/CCP/H alternatives | OPEN at unbounded interrupted runs and censored horizons; finite/bounded-run results keep their scopes. |
| GSC3/WC alternatives | OPEN at uniform actual-source clock/carry estimates; prior exact counterexamples to crude bounds remain. |
| Full assembly | OPEN: even a binary clock must be carried and paid across arbitrary language changes. |

The repeated-window attempt broke as a supplier of new separation: its two
divisibility factors were correlated through the same common word. The past
least-residue repair identifies the same arithmetic without estimating its
small representative. The polynomial repair retains many simultaneous
relations and produces an actual conditional source bound. Counting gives
the needed small relation, and common-root division repairs one concrete
failure. The unresolved part is orientation, namely choosing a short
relation whose numerator and denominator evaluate with the payment signs.

The next mathematical attack is precisely this
selection theorem, using the actual native word and dividend. A proof that
all short comparisons must align with a negative value under a hypothetical
positive infinite source would identify the surviving source-direction
obstruction, not discharge it. Neither another source-minimum census nor
repeating the two-sided identity addresses this selection.


## 8. Nonzero dividends and rational-generator repairs

### 8.1 A weaker payment certificate: PROVED conditional consumer

Keep P1, P2, the actual source y and the native coset. A comparison need not
satisfy P3 if its cleared dividend is known to be nonzero. Indeed

    D=P y U+R V != 0

is a multiple of Q^N, hence |D|>=Q^N, while

    |D|<=P^(d+1) H (y+1).

This proves the same source lower bound and finite cap P6. The native class
is still D/Q^N=-2U Q^(-N) mod R. If its residue is h, the absolute dividend
is at least Q^N times min(h,R-h), with R used when h=0. Positivity of D
is not needed; positivity of the actual y is still used in the upper
bound.

Two comparisons with

    Delta=U_1 V_2-U_2 V_1 != 0                       (PAIR)

certify the needed nonvanishing without knowing which comparison pays:

    U_1 D_2-U_2 D_1=R Delta != 0.

Thus one dividend is nonzero. This is a weakening of the proposed
certificate requirements, with a proved consumer. It is not a strict
weakening of GE_bin or a proved uniform existence theorem.

First test: rebuilt exact integer comparison bases for the same 106 words,
selected basis vectors of coefficient norm at most (N+1)^2, and tested
their evaluated determinants. PAIR was found in 103 cases. In the other
three, the full rational comparison space evaluated to one line; a short
comparison on that line had the signs P3. Every dividend, its native class,
the absolute bound and the nonzero determinant were checked exactly. These
checks retain each one original throughout the orbit replay. No expanded
minimum census is involved.

### 8.2 Why demanding a pair everywhere fails

Already a long all-zero word has only the ratio A/B=0 once N>d. There is
also an explicit nonconstant family for which every comparison of the
allowed degrees has the same ratio, and no recurrence-state repetition
explains its long binary prefix.

For an integer p>=2, consider the rational generating function

    G_p(X)=1/(1-X^p)+X/(1-X^(p+1))=A_p(X)/B_p(X),

where

    A_p(X)=1+2(X+...+X^p),
    B_p(X)=(1-X^p)(1+X+...+X^p)
          =(1+...+X^(p-1))-(X^(p+1)+...+X^(2p)).

Its coefficients are the sum of the indicators i=0 mod p and i=1 mod p+1.
The first overlap is i=p^2. Thus its first p^2 coefficients are binary,
but its coefficient at p^2 is 2. A finite binary prefix therefore does not
in general extend to a binary sequence under its recovered recurrence.

Take p=10, N=84 and d=63. The generator has order r=20, its first 84
coefficients are binary, and its term at index 100 is 2. If A,B satisfy
P1 with degrees at most d, then

    A B_10-B A_10 = 0 mod X^84.

The left side has degree at most 63+20=83. It is identically zero. Every
evaluated comparison therefore lies on the same line, so PAIR is
impossible even if its coefficient bound is removed.

The exact test constructs the least positive native y in coset 106 for
this 84-digit word, replays it, checks the polynomial identity and full
evaluation rank one, and finds no repeated 20-digit recurrence state in
that prefix. The retained evidence reconstructs this exact source and word. It checks the first
nonbinary term at index 100. This refutes both the pair-only supplier and
the proposed shortcut that 4r+4 binary terms force such a recurrence to
remain binary forever. It does not refute GE_bin or the original sign
selection condition.

This particular failure has a parameterized repair: for 0<u<1,
B_p(u)>0 and A_p(u)>0, and ||B_p||_1=2p. Whenever the binary prefix has
d>=2p, this generator is a short sign-correct comparison (P1--P3).
For p=10 the height is 20. Thus positive rational generators can pay a
collapsed comparison line even when recurrence-state repetition cannot.
The same exact test verifies the repaired signs and coefficient bound.

### 8.3 A proved guard for binary continuation of a rational recurrence

There is a sufficient continuation test with an explicit quadratic, rather
than linear, length requirement. Suppose a rational sequence z_n follows
a homogeneous rational linear recurrence of order r from its r-term initial
state. If

    z_n in {0,1} for 0<=n<L_r,  L_r=r(r+3)/2,          (BOOL)

then every z_n is in {0,1}.

Proof. Represent z_n=l T^n v using the r-dimensional companion state.
The sequence z_n^2 is represented on the symmetric square of that state,
of dimension r(r+1)/2. Consequently z_n^2-z_n is a matrix coefficient
on a space of dimension L_r. Cayley--Hamilton gives it a monic homogeneous
linear recurrence of order at most L_r. Its first L_r terms are zero by
BOOL, so all its terms are zero. Thus z_n is always a root of z^2-z. This
uses a rational recurrence and exact initial values, not numerical closeness.

A sequence proved binary this way has an absolutely convergent generating
series on 0<u<1 with nonnegative value. Hence its reduced rational generator
has nonnegative value there too. For N>=17, if a supplied generator A_0/B_0 has order
r (deg A_0<r, deg B_0<=r, B_0(0)!=0), matches the N-digit prefix, and

    d+r<N,  N>=L_r,

then every degree-d comparison has A B_0-B A_0 identically zero by the
same cross-product argument. The short comparison supplied in section 5,
after common-root removal and orientation, therefore satisfies P3.
This proves a low-order fallback; it does not classify every collapsed
comparison space or cover all orders r<N-d.

First tests used all binary seeds of length 2r for r=1,...,7, recovered
their exact recurrences and retained those of returned order r remaining
binary through 4r+4 terms. There were 1235 retained cases; all already
had repeated recurrence states, and none had a negative generator value
at u=128/243. Of these, 461 met BOOL from the tested prefix, and exact
forward continuation also remained binary. This is an exploratory finite
screen of the specified seeds, not a complete theorem about higher orders.

The p=10 family is a targeted negative test of the guard: N=84 is below
L_20=230, and its first nonbinary term is 100. The guard correctly makes
no claim there. Its separate positive rational generator supplies the
payment, not an illicit continuation inference.

### 8.4 The remaining source-direction obstruction, exactly

The attempt has not manufactured a uniformly nonzero dividend. In fact the
following collapse is PROVED directly from the coefficient bound. If a legal
native source obeyed

    y+1 < Q^N/(P^(d+1)(N+1)^2),                      (SMALL)

then every comparison satisfying P1 and P2 would have |D|<Q^N. Its integer
divisibility forces D=0. After root removal, all such evaluated comparisons
would satisfy

    V/U=-P y/R<0.

Thus dimension counting that merely constructs short vectors cannot itself
settle payment. It must exclude this particular negative evaluation line
for the actual binary coefficients. The pair repair expresses one way to
exclude it; the positive-generator fallback expresses another. SMALL is a
conditional implication, not a constructed counterexample to the desired
height bound.

The exact unresolved alternatives are:

1. Construct two short comparisons with distinct evaluated ratios for the
   native word, or otherwise prove one short dividend is nonzero. Full
   rational rank two alone does not bound the heights of two independent
   integer comparisons. The one-vector pigeonhole proof does not do so.
2. When the useful comparisons share one ratio, prove that the ratio has the
   payment sign, or supply a different nonzero dividend. The low-order
   guard proves this for a supplied generator with N>=r(r+3)/2; the explicit
   positive generators above handle another family. The intermediate-order
   and general cases remain OPEN. No classification theorem or coefficient
   height bound has been smuggled into this case split.

These alternatives were first-tested by the exact pair search and the
collapsed-generator tests. They remain credible, unrefuted repairs of the
same modular construction. Their universal coverage has not been proved.



## Exact selection gap and strengthened consumers

For a supplied row with U!=0 let rho=-RV/(PU). Its integer dividend
proves exactly this alternative: every legal positive source equals rho
or satisfies y+1>=Q^N/(P^(d+1)(N+1)^2). A source below the threshold
forces every short dividend to vanish. The converse has not been proved:
excluding sources below the threshold does not exclude an aligned source
at or above it. No native counterexample to that converse is claimed.
The exact selection test for this row is y!=rho; the stronger sufficient
size inequality y>P^d(N+1)^2 follows from |rho|<=P^d H.

The [[theory/models_computation/annular_gluing/L9318_comparison_module_dichotomy/_index|full module dichotomy]] supplies a low-degree
generator only when the full evaluated space collapses, not when a
bounded subset happens to have rank one. The
[[theory/models_computation/annular_gluing/L9319_root_radius_orientation/_index|root-radius guard]] covers that degree range under its
explicit root hypothesis, and [[theory/models_computation/annular_gluing/L9322_weighted_comparison_price/_index|weighted coefficient payment]]
permits useful rows outside the original height box. Uniform root control
and source-direction escape remain open. These are conditional consumers;
they do not identify comparison completeness with qualitative exclusion.
