---
name: research/models_computation/annular_gluing/coupled_payment/mixed_motifs
title: "Mixed motifs, signed reconstruction and the unpaid continuation"
desc: "A coupled reserve through the first mixed-language exit, exact comparison failures, a finite source theorem and the remaining uniform lattice construction."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T14:27:56Z
---

# Mixed motifs, signed reconstruction and the unpaid continuation

***

The target remains termination of every positive integer orbit. The
[[research/models_computation/annular_gluing/coupled_payment/_index|coupled original-bank sketch]]
requires a finite bank for every prefix of one actual original, including
censored charts and terminal liabilities. This approach constructs such a
bank on a larger stopped language with arbitrarily many falling interruptions.
Its uniform source clock and arbitrary continuation outside that language
are separate gaps. A restricted
[[theory/models_computation/annular_gluing/L9306_mixed_falling_continuation/_index|falling-tail extension]]
prices the following falling interval and one rise with a larger bank
chosen at the original. All results here are author-recorded at their
stated scope.

## The source-clock repairs that remain insufficient

For an exact native valuation word, write
2^A*n_t=3^t*p+C and M=2^(A+1). Its source is the unique odd residue
p_w=(2^A-C)*3^(-t) modulo M. For a string of complete expanding bursts
(ell,b), the last boundary satisfying A+1<=lambda=bitlength(p) has
t_free<=lambda-1-number_of_bursts. Afterwards p is the least positive
representative of each longer compatible cylinder. This determinism is
not a bound on the remaining time.

The proposed remaining allowance 2lambda+1 is false: p=63 has bursts
(6,4),(2,2),(3,2),(4,2), total T=15, A=21 and lambda=6. Its first
burst already exhausts the boundary budget, so t_free=0 and 15>13.
The desired total clock
[[theory/models_computation/annular_gluing/L9301_expanding_body_clock/_index|GSC3]]
still holds there. Its exact remainder obligation is
T_post<=3log2(p+1)-t_free, not the failed allowance.

For a final repeated burst with alpha=3^ell, B=2^(ell-1+b),
C_b=alpha-2^ell and delta=alpha-B>0, pull its negative fixed point
-C_b/delta back through the preceding bursts. The resulting native rational
rho=a/d<0 has d odd. It follows the entire word, and

\[
dp-a=MN,\qquad N\in\mathbb Z_{>0},\qquad p\ge\rho+M/d.
\]

If the last run is repeated k times, d divides delta*3^T_pre and
M/d=e*2*x_pre*B^k/delta for an integer e>=1. This gives a last-run
clock at the transported scale; it is not a whole-body estimate.

Even retaining every prefix, every periodic suffix pulled back to its
original, every pullback of -1, and each transported native burst-size
bound is insufficient. At p=3739 the body is
(2,2),(4,2),(2,2),(4,3),(6,3), T=18. The largest of those lower bounds
and 1 is L_opt=3851/81. The proposed sufficient inequality
2^T<=(L_opt+1)^3 clears to the false comparison
139314069504<=60791173568. This refutes that certificate family, not GSC3
or every possible comparison construction.

A precision allowance at exhaustion also fails. If e is the first exhausted
boundary, R_e=3^e/n_e is not a prepaid resource satisfying
2^T_remaining<=R_e^3. At p=91, e=5, A_e=7, n_e=175 and four steps
remain, but 16>(243/175)^3. Using stepwise exhaustion fails at p=27,
e=4, A_e=5, n_e=71: three steps remain and 8>(81/71)^3.

The exact discarded quotient can be restored:

\[
N\equiv-aM^{-1}\pmod d,\qquad a+MN>0.
\]

The least N satisfying both conditions gives precisely the least positive
source (a+MN)/d. Positivity of N alone is insufficient when a is negative.
The final-body least quotients at p=27,63,3739,4591,4064103 are respectively
5,5,173,83419,541789067. A uniform estimate for this least quotient is
still the native-source gap. These failures motivate using relations among
the coefficients of the entire word rather than discarding all but N>=1.

## A mixed language with a coupled mass cap

Use f=12 and g=1122, with weights 1 and 2. A complete word of weight h
has time 2h and valuation sum 3h. Its local maps are
8n'=9n+5 and 64n'=81n+73. Writing x=2^A/3^t and E=C/3^t,
every accepted partial motif satisfies E<=5(1-x). Concatenation retains
the original scale:

\[
E_{\rm new}=E_{\rm old}+x_{\rm old}E_{\rm local},\qquad
S+x=p+E+x\le p+5-4x<p+5.
\]

This pays mass through arbitrarily many changes without resetting p. It
does not pay an unbounded unit clock. The missing input is
[[theory/models_computation/annular_gluing/L9302_mixed_motif_clock/_index|MC2: p+5>=2^h]].
Under MC2,
[[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_index|L9304]]
proves that L=bitlength(p+5), K=2(p+5)+12L+24 and
H_t=K-t-8j(n_t) fund the path through its first incompatible native edge.
That edge's liability is explicitly bounded by 2(p+5).

This is not an empty interruption test. The least sources
p_k=(-73*17^(-1) mod 2^(6k+1)) follow g^k. Every nonempty prefix has
x<1 and E>0, hence n_t>p_k: first descent has not yet occurred.
The word has at least k expanding bodies separated by falling bursts.
Its positive integer dividend gives

\[
2\,64^k\mid17p_k+73,\qquad
4k\le\tfrac23\log_2((17p_k+73)/2),\qquad
E_{4k}=\tfrac{73}{17}(1-(64/81)^k).
\]

Thus a bound on the number of bodies before first descent cannot be inferred
from a single-body clock. The restricted repeated family has its own exact
payment, while arbitrary mixed and post-exit changes still require work.

## Sparse coefficients and failed comparison windows

Let J be the nonadjacent starting weights of g motifs. In the shifted
coordinate Y=n+5 the maps are f:Y'=(9/8)Y and
g:Y'=(9/8)^2Y-12/64. Define

\[
P_J=\sum_{j\in J}8^j9^{h-j-2},\qquad M=2\,8^h.
\]

Then 9^h(p+5)-12P_J=8^h(n_end+5), so the shifted original is in the
even residue class R=12P_J*9^(-h) modulo M. MC2 excludes 5<Y<2^h
from this class. No original is changed at a prefix or a motif switch.

The direct rational comparison is
R_J=(4/27)sum_(j in J)(8/9)^j, with 0<=R_J<12/17.
For nonempty J, its first and last elements j0,j1 give
v2(Y)=3j0+2 and den(R_J)=3^(2j1+3). Therefore
Y>=2^(3j0+2) and Y>=R_J+M/den(R_J). These bounds fail to pay the
whole clock already on gg: h=4, p=2887, R_J=580/2187 and their
maximum is 2924/729<16. The repeated-g center repairs gg alone.

Allowing every odd-denominator comparison a/d in [-1,5] at every earlier
complete motif boundary still fails. For

\[
w=\text{gfffffgfffggfg},\quad h=19,\quad
p=47088540050221127,\quad M=288230376151711744,
\]

let d_i be the minimum odd denominator in that comparison window for each
complete motif prefix. Every unit-dividend lower bound from those boundaries is
at most M_i/d_i+5. The exact maximum of these upper bounds is
288234529554749819/830680607615<524288=2^19. The original easily
satisfies MC2; the failed assertion is that this bounded comparison family
supplies it. Bounds for one original combine by maximum, not by adding
independent unit dividends.

This certificate failure is scoped to complete motif boundaries. No claim
that all comparisons at interior odd steps also fail is needed here.

The retained minimum-denominator calculation uses the rational interval
[(R-5)/M,(R+1)/M]. Jumped Stern--Brocot neighbors have determinant one;
the first mediant in the interval minimizes the denominator. If it has even
denominator, both adjacent denominators are odd. On each side, any smaller
candidate lies outside the interval until the first interior mediant with
that adjacent neighbor. These two mediants therefore suffice to minimize
the odd denominator. The checker also compares the routine with direct
enumeration on 2044 even residue/window pairs at moduli 2^2 through 2^10.

The local rule d_new<=4*d_old for f or d_new<=16*d_old for g is false
as well. On f^k g, odd d and congruence force v2(a)=3k+2. The window
therefore requires d>=4*8^k/5, whereas the preceding f^k comparison has
denominator 1. This diagnoses the local rule, not a universal prohibition
on comparison exchange.

## Signed repair and the remaining zero direction

[[theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/_index|L9303]]
allows |a|<M instead of a bounded real comparison interval. If
dY-a is a multiple of M and a/d cannot be an allowed integer source,
then dY-a>=M and Y>=(M+a)/d. On the weight-19 failure, a=315372,
d=31609 gives lower bound 288230376152027116/31609>2^19.
The original-coordinate rational 157327/31609 follows the same 38 native
steps, yet both numerator and denominator are below 2^19 and its shifted
real value is below 10. This also refutes a proposed rational-height
replacement for integer-source separation.

The zero exception is essential on the actual integer 71, word gf:
(a,d)=(76,1) has dividend zero. It cannot supply a unit of payment.
The repair (-36,13) has dividend 1024. Even d is allowed in the
coefficient argument but need not describe a native rational shadow, and
never serves as a replacement for an integral comparison center.

For k=2^h, M=2k^3 and H=2k^2, define HV as a vector satisfying
1<=d<=H, |a|<=H, a=dR modulo M, excluding a/d equal to any even
integer greater than 5 in the residue class. L9303 proves that HV is
equivalent to MC2 for this class. Its implication uses Y>=k-1 and even
rounding; its converse is a ceiling construction or pigeonhole approximation.
Generic lattice volume cannot prove HV: at residue R=6 and h>=3 every
vector in this box lies on a=6d and has zero dividend. This residue is
not asserted to arise from a mixed word. Excluding such positive integer
directions using the nonadjacent defect polynomial is the exact open input.

## Concrete operations and parameterized repairs

Keep one comparison (a,d) through the prefix equation
9^h*a-12P_h*d=M_h*Q. Extension acts by

\[
f:\ P'=9P_h,\quad Q'=9Q/8,\quad Q\equiv0\pmod8;
\]

\[
g:\ P'=81P_h+8^h,\quad Q'=(81Q-6d)/64,
\quad Q\equiv38d\pmod{64}.
\]

These are nested lattices of indices 8 and 64. Integer combinations can
enforce the next congruence before any height bound is asserted. Keeping
the vector inside HV's box and away from the zero direction is open.
Q is a coefficient coordinate, not income. Transporting a prior certificate
by multiplying a,d by M_new/M_old preserves its lower bound exactly and
creates no additional payment.

There are two parameterized last-switch repairs. For f^k g, k>=0, the
least shifted source is Y=4*8^k*r_k, where
r_k=(3*9^(-k-2) mod 32) is odd. The vector (0,32) gives
Y>=M/32=4*8^k>=2^(k+2). For g^k f, k>=1, the transported vector
(96,136) gives Y>=(2*64^k+12)/17>=2^(2k+1). At k=1 the last
comparison clears to 140>=136; for k>=2 the powers increase its margin.
These prove restricted unbounded families, not arbitrary changes.

The fixed Euclidean construction examines principal vectors and end
semiconvergents without adjusting the height cap. All 196416 words of
weight at most 24 admit a current even-coefficient HV certificate. With
odd denominators alone, retaining earlier certificates suffices over that
finite range, but the current certificate can fail on g^11 f. Ten
Thue--Morse motif words of lengths 1,2,4,...,512 also pass; the longest
has weight 768 and a 2305-bit original. Its one final vector is checked
through every preceding Q transition. Nine of those originals are checked
through their actual first incompatible edge with one K and no replenishment.

[[theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/_index|The exhaustive finite theorem]]
goes beyond those tests: source monotonicity proves MC2 for every word of
weight at most 84, and every original p+5<2^84 has maximal completed
mixed weight at most 35. No unpruned branch is censored. This makes the
stopped mixed bank unconditional on that finite range and leaves all
post-exit payment unproved.

## Complete clock consumer and the whole-target gap

A finite all-prefix clock would suffice even without a cubic payment rate.
Assume every successive actual odd record low r>1 has a finite first
descent. There are finitely many such record lows below the original m;
their actual durations sum to the finite hitting time L. Since
n_next+1<=(3/2)(n+1), every prefix including 1 obeys
t+8j(n_t)<=B=6L+8bitlength(m)+1.

For completed chart ports at elapsed time s, the cumulative L5000 signed
debit telescopes to s+beta(port)-beta(m). If its final maximal climb ends
at q after a further L(port) steps, put u=s+L(port). Then
s+beta(port)=u+F(j(q)), where F(j)=2^(j+1)-2. The whole-clock bound
gives cumulative debit at most B+F(floor(B/8))-beta(m). The endpoint
climb is included in u, not dropped.

Terminal comparison mass also needs an allowance. Because x<=S on positive
integers and S_next=S+x/3, one has S+x<=2m(4/3)^t<=2m*2^B.
Thus K=B+2m*2^B and H_t=K-t-8j(n_t) supply the complete
[[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|integral coupled lift]],
including the terminal singleton and all matched exchanges. Using the
observed finite L does not construct an unconditional original bank.
Existence of such a finite bank for every m is C-equivalent; no logarithmic
restriction is imposed on it.

The full conditional sketch therefore has two live alternatives. The cubic
consumer needs arbitrary finite CP and its censored extension. The mixed
consumer needs uniform MC2 and a finite original-dependent payment for
every post-exit continuation, overlap and unfinished climb. L9306 pays
only the following falling tail and one rise. The
[[research/models_computation/annular_gluing/coupled_payment/continuation_clock|binary clock obligation]]
shows that even bounded total positive reserve variation leaves time
unpaid. The
[[research/models_computation/annular_gluing/coupled_payment/real_windows|positive-real window reduction]]
is a separate attempted source-clock supplier; its uniform exclusion is
open. None of these global gaps follows from the finite source theorem.
The next concrete mixed-word test is height-preserving vector construction
through the two displayed lattice transitions with explicit zero-direction
exclusion. Its signed first tests survive; no whole-frame impossibility
has been established.

## Controls and evidence

The native 3n-1 laps through 5 and 17 and 5n+1 laps through 13 and 17
have D=4,2224,-36,-48 and times 2,7,3,3. Repeating them has unbounded
unit cost despite their nonzero D. Their affine equations differ from the
mixed 3n+1 equations; in the 3n-1 f-cycle the fixed-source dividend is
zero. No native-five skip-free assumption is used. The positive rational
f^4 and weight-19 witnesses isolate the need for ordinary integer
separation. Independent CRT originals and rational shadows cannot supply
successive payments for one actual original.

The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|retained evidence]]
rebuilds the exact failures, finite theorem, parameterized samples and
same-original banks. Tests of a construction and proofs of its symbolic
restricted families are distinguished from the open uniform supplier.
