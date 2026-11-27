---
name: research/models_computation/native_source_modules/exact_offset
title: "Exact offset, prime layers and the real inverse price"
desc: "Fixed ordinary-source controls separate finite prime-depth data from the literal unit offset; exact carries and real-image bounds isolate the unpaid useful inverse."
tags: []
sources: []
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# Exact offset, prime layers and the real inverse price

These author derivations continue
[the finite-congruence and exact-contact analysis](dyadic_contact.md). No
independent standing, full-target supplier, or weaker keystone is claimed.
The source is one positive ordinary integer throughout every construction.
The bounded-offset controls below are deliberately different dynamical
systems: they do not refute any statement retaining the exact offset +1.

## Whole argument and the remaining link

For the literal ternary shortcut, write e_j=x_j mod2, o_j=sum_(i<j)e_i,
y_j=x_j/3^o_j and f_j=e_j/3^o_(j+1). Then

    2y_(j+1)=y_j+f_j,
    t_j=2^j y_j=N+sum_(i<j)2^i f_i.

The retained reciprocal census gives t_j<=L(N)<infinity under hypothetical
divergence. Ordinary integrality and nonperiodicity give cofinal unit
parity Hankel orders. At such an order d, M=2d and T=2^M, the exact
balanced contacts have the full image basis Q0,Q1, where

    (A(2),(N A(2)+P(2))/T)=(u,v),
    (A,P)=uQ0+vQ1,
    AE-P=0 mod X^M, deg A,deg P<=d.

Coprime odd u,v give the primitive original pair (u,Tv-Nu), conductor
M, and bill F(u,v)=N||A||_2+||P||_2 after the entire least odd clearing
is refunded as original affine content. Its odd-coset minimum mu is at
least T. The signed-contact bound gives, eventually at a hypothetical
divergent source,

    mu/T-1 >= N/(L(N)(L(N)-N)) * (4/9)^d.             (P1)

The argument below strengthens the domain of this lower bound: it holds
already for the continuous real-image minimum nu, before integer image
selection. Thus a cofinal upper nu/T-1=o((4/9)^d), conditioned on literal
positive ternary divergence, would suffice for a contradiction.

[GAP P1] No such upper estimate, nor another contradictory exact-source
estimate, is proved. The acting tool is a bound on the signed rational
inverse or on the distance of its contact space from the nonnegative
coefficient cone, using the exact unit offset at the unchanged integer
source. The proposed universal divergence-conditioned upper is equivalent
to L529 by this consumer and vacuity. It is not a weaker K. A relation to
the entire seven-interface arithmetic target has not been graded.

[GAP P2] If an application requires an actual primitive integral form,
rather than the analytic contradiction just described, the full odd-image
selection cost must still be paid. The exact real/odd comparison below
isolates that cost and does not prove it small at the necessary orders.

[GAP P3] No beta=2 calculation here supplies GE root credit or either
other fixed-ratio language, arbitrary H1 acquisition, the complete Thue
reset height, fixed-u0 stabilization, originally paid native re-entry,
common-endpoint population constants, or occurrence on nontrivial cycles.

## Full higher-layer equations and their refund

Clear normalized high row k by 3^o_(k+1). For the exact offset +1 its
entry in column j is

    R_(k,j)=e_(k-j) 3^(o_(k+1)-o_(k-j+1)),
    d+1<=k<2d, 0<=j<=d.                              (P2)

The nonzero entries, read by increasing j, are exactly 1,3,...,3^(r-1).
There are no missing powers: each successive nonzero entry crosses one
earlier odd position. For a varying integer offset b_i, replace each
entry by b_(k-j) times that power. This is the precise structure lost by
the earlier ceiling-path control; the new controls retain the actual
odd-count exponents and alter only b_i.

If c_j are the integer coefficients of a cleared head, let j_1<...<j_r
be the nonzero columns. The complete row equation is equivalent to

    C_0=0,
    C_l=(C_(l-1)+b_(k-j_l)c_(j_l))/3 is an integer,
    C_r=0.                                          (P3)

Indeed the first coefficient must be divisible by 3. Divide it out and
repeat; the final condition is exactly the original weighted sum being
zero. This proves the converse as well. The same calculation uses 5 for
the quinary controls and retains the sign for the signed controls.

This gives all valuation layers, not just their unit columns. It does
not by itself pay the original price. If the least polynomial clearing
is D and the image is coprime odd, the entire original affine content
is D. The carries in the fully refunded row are C_l/D. A nonzero integer
carry supplies a quantum 1/D, not a unit quantum after that refund.
The prime-to-3 part of D is not an additional price that can be charged
again. It remains in the actual rational coefficients whose norm is F.
This is the exact failure of the simple integer-carry lower-gap shortcut.
It does not preclude a new bound on those exact rational coefficient ratios.

## Fixed original controls with any prescribed finite 2- and 3-adic depth

Fix any positive odd N, K>=2 and H>=1. Put Q=2^K 3^H. We construct one
infinite positive ordinary path, with a bounded sequence of positive odd
offsets, using

    x_(j+1)=(3x_j+b_j)/2 if x_j is odd,
    x_(j+1)=x_j/2       if x_j is even,
    b_j=1 mod Q on every odd step.                   (P4)

The source N does not change when a longer prefix is examined. The first
K parity letters agree with the literal +1 path from N. After that finite
prefix, the path diverges, its parity is not eventually periodic, and
its completely normalized boundary t_j=2^j x_j/3^o_j stays bounded.
The balanced image interpolation still holds on each unit order: modulo
2, both f_i and y_i equal e_i. Expand the image matrix along the row
(1,2,...,2^d) modulo 2; the remaining high and endpoint rows, with
columns reversed, are precisely the unit parity Hankel matrix. Thus its
determinant is odd and both complete image basis rows exist over Z_(2).
This is the needed interpolation proof for the modified path; it does
not assume that a theorem stated only for constant offsets transfers.
The bound on every odd offset is the fixed finite number

    B=1+Q(2^(K+1)-1).                                (P5)

### Bootstrap without moving the source

Let x_K^* and O be the endpoint and odd count of the first K literal
steps from N. Change only the first offset to 1+Qh, with
0<=h<2^K; keep the other odd offsets in this prefix equal to 1.
Every one of its K parity letters is unchanged, since the initial
change is divisible by 2^K and each later division loses at most one
factor of 2. The entire endpoint becomes

    x_K=x_K^*+3^(O-1+H)h.

The coefficient of h is odd, so one unique h modulo 2^K gives
x_K=-1 mod2^K. All endpoints are positive ordinary integers. This
step also works when the literal orbit has already entered its cycle.

### Two expanding block types

Start a block at x=-1 mod2^K. Its first K steps are odd if its first
offset is 1+Qh and its remaining K-1 offsets are 1. The endpoint is

    w=(3^K(x+1)-2^K)/2^K + 3^(K-1+H)h.

Choose 0<=h<2^(K+1) so that w is either -1 or -2 modulo 2^(K+1).
The first choice completes the block; the second appends one actual
even step. In either case the next block starts at -1 modulo 2^K.
The two actual parity blocks are O^K and O^K E. At block endpoints,

    x_next >= (3^K/2^(K+1)) x,    3^K>2^(K+1).        (P6)

Hence the path tends to infinity, including between block endpoints.
Choose the optional E by the Thue-Morse bit tau_r, the parity of the
binary digit sum of the block index r. This sequence is not eventually
periodic. For completeness, an eventual period can be divided by powers
of 2 using tau_(2r)=tau_r. An odd eventual period p would give both
tau_(r+(p-1)/2)=1-tau_r and tau_(r+(p+1)/2)=1-tau_r, forcing eventual
constancy, contrary to tau_(2r+1)=1-tau_r. The block coding is uniquely
decoded by counting groups of K odds. If its output were eventually
periodic, the successive distances between its even letters would make
tau eventually periodic. Thus the actual path has nonperiodic parity
and consequently cofinal unit parity Hankel orders.

### The full boundary, not a discarded endpoint

Put y_j=x_j/3^o_j and f_j=e_j b_j/3^o_(j+1), with f_j=0 at even
steps. The complete identity 2y_(j+1)=y_j+f_j still holds. All f_j>=0.
Let s=K be the end of the bootstrap, let

    q=2^(K+1)/3^K<1,
    C_K=sum_(r=0)^(K-1) 2^r/3^(r+1).

At each next block, the scale 2^j/3^o_j is multiplied by at most q.
The entire increase in t in that block is at most the starting scale
times B C_K. Therefore the finite, explicit bound

    t_infinity <= t_s+(2^s/3^o_s) B C_K/(1-q)         (P7)

pays every prefix and endpoint of the same ordinary path. No density or
moving-source lift is being used. The controls retain integrality,
positive corrections, the literal odd-count normalization, bounded
forcing, and arbitrary fixed finite congruence depths at both primes.
They do not retain the exact offset +1.

These controls also pay the previous signed-excess obstruction. Their
initial bootstrap is finite and all later even runs have length one,
so every high column eventually contains an odd correction. Each nonzero
2^i f_i is at least (1/3)(2/3)^i. With L equal to the finite bound (P7),
the sign-balance argument gives (P1), also for their real minimum nu.
Consequently the desired smaller upper excess cannot follow from only
the retained hypotheses of these modified paths. Bounds that use the
exact offset, or a height restriction excluding (P5), remain unrefuted.

## What complete finite Smith data do and do not preserve

For the same parity tape, let R^1 be (P2) with offset exactly 1 and R^b
the actual control matrix. Every entry of R^b-R^1 is divisible by 3^H.
If the largest 3-adic Smith exponent of R^1 is less than H, all its
Smith exponents are preserved. To see this, use integer Smith changes
of basis, factor 3^s_i from row i, and reduce modulo 3. The perturbation
is zero and the leading square block is still invertible. Thus each
normalized row invariant remains a unit. This argument works over
Z_(3) and includes every row invariant of the rectangular high matrix.

This is finite-order stability, not a claim that one fixed H preserves
the infinite sequence of all Smith profiles. Higher layers can detect
the offset. At N=871,M=8,d=4 change just offset b_5 from 1 to 769.
This is a change by 2^8*3, so the whole eight-letter parity prefix stays
11101111. The high matrices are exactly

    R^1 = [1, 3, 0, 9, 27],   R^b = [769,    3,    0,  9, 27],
          [1, 3, 9, 0, 27],         [  1, 2307,    9,  0, 27],
          [1, 3, 9,27,  0];         [  1,    3, 6921, 27,  0].

Their 3-adic Smith exponents are (0,2,3) and (0,2,2). The modified
ordinary prefix is 871,1307,1961,2942,1471,2207,3695,5543,8315.
This repairs the failure of a unit-column-only description by displaying
information at the higher layers, at the same source with all endpoints.
Nor is R^1 on the control tape asserted to have an ordinary endpoint at
N: only R^b belongs to the constructed ordinary path. That distinction
prevents silently treating the control as a literal Collatz orbit.

## Separate the real price from integer image selection

[The bounded-boundary argument](boundary_compactness.md), equation (B6),
supplies the basic real/odd sandwich, reproduced here to identify the
remaining costs.
The refinements are the theta<3nu endpoint selection, the explicit
source-zero inverse-tail lower bound, and extension of the preceding
quantitative signed-excess benchmark to the continuous minimum itself.

At any unit order define

    nu=min_(u in R) F(u,1),
    theta=min_(u odd integer) F(u,1),
    sigma=F(1,0).

The following estimates are exact and use the complete refunded norm:

    nu <= mu <= theta <= nu+sigma.                   (P8)

The function F(u,1) is coercive, convex and piecewise linear. A minimum
occurs at a coefficient-zero breakpoint -Q1_j/Q0_j. Rounding a real
minimizer to the nearest odd integer moves u by at most one, and the
norm triangle inequality proves the last bound. Conversely, change the
sign so v>0. Every odd-image row satisfies
F(u,v)=v F(u/v,1)>=v nu>=nu. If theta<3nu, every minimizer has v=1
and mu=theta: other positive odd v are at least 3. This gives an exact
finite test for when a larger odd endpoint image cannot help.

There is also a source-zero lower bound that prevents free rounding.
In a positive channel write a_j=2^j A_j for Q0. It has
sum a_j=1 and sum a_j t_(M-j)=0. Put delta=t_M-t_d>0. Let S+ and S- denote
its positive and negative head masses. Then S+-S-=1 and
0>=t_d S+-t_M S-, whence S->=t_d/delta. Its tail polynomial evaluates
to -N. Thus

    sigma >= N(1+2t_d/delta)+N
          = 2N t_M/(t_M-t_d).                        (P9)

No opposite bound is obtained. A small real minimum alone therefore
does not certify a cheap integral image.

Finally the previous exact high-row sign balance applies to every real
u with v=1. Indeed F(u,1)=T+2(N times negative head mass plus negative
tail mass), and the endpoint identity forces positive head mass at
least T/t_M. The positive high-row sums force negative head mass at
least min(r_j)/max(r_j) times that. This proves (P1) for nu itself
once the same source-paid no-zero-column condition holds.

## First tests and exact failure points

The [evidence entry point](evidence/main.py), through `util/exact_offset.py`,
constructs all its inputs
from literal sources and explicit block rules. It uses integer Smith
forms, exact rational inverses, the complete original affine content,
certified odd-coset minima, and the actual carried equations (P3).
The large generated JSON is disposable output; it is not an input or a
necessary retained data asset. All checks remain active under python -O.

The main sample consists of 28 native spaces, including the exact
3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17, and
25 spaces from five fixed-source offset controls. Those controls have
(N,K,H)=(27,2,32),(27,4,32),(27,8,32),(871,2,32),(27,8,64), each
with 128 explicit blocks after its bootstrap. All full integer endpoint
and boundary-majorant checks pass. Twenty of the 25 finite Smith
comparisons satisfy the sufficient H>max(s_i) condition; the other five
are not covered by that stability proof. The evidence reports their
actual profiles separately. No asymptotic profile inference is made.
All 25 actual finite profiles happen to agree, including the five outside
the sufficient stability bound. The separate one-offset search makes
991 comparisons through d=18 with H=1,2,3 and multipliers 1,2, retaining
the displayed detecting witness at H=1. The absence of an H=2 or H=3
witness in that finite search gives no higher-depth invariance theorem.
Its full inverse and primitive price are checked too: 54 inverse spaces
in total. The strict theta<3nu certificate forces v=1 in 21 of them.

For literal source 27 at d=40, nu/T is approximately 5.6608815...,
while sigma/T is approximately 3.2379...e-19. For 871 at d=40 these values
are approximately 7.0812537... and 1.5195...e-17. The real envelope already
accounts for essentially the whole odd minimum in these finite examples.
In both of these d=40 examples sigma/T<(4/9)^d holds exactly; this is
a finite separation of the rounding cost from the continuous obstacle,
not a cofinal claim. The selected rows' least clearings have respective
3-parts 3^2 and 3^5, with prime-to-3 parts of 252 and 203 bits. All their
integer carry chains close, but those parts are completely refunded.
By contrast, the H=64,K=8 control at source 27 and d=40 has nu/T about
1.3002... but mu/T about 1.016...e13. Its full Smith valuation profile agrees
with its unit-offset tape matrix. Every large offset, coefficient and
original content is included; none is silently dropped from the price.

The finite-depth repair is refuted in its stated extended class by the
infinite fixed-source construction. Keeping all exact layers repairs that
obstruction: the carry system is exact and can detect offset changes.
Its simple integral-carry argument still fails at the actual content
refund, and no useful signed inverse bound follows. The real/odd repair
then isolates the unresolved continuous geometry and the separate lattice
cost, instead of conflating either with the determinant clearing.

The next literal-source test is a bound on the real minimizing breakpoint
and its signed mass from the exact +1 carry equations, together with the
actual source-zero cost if an integral form is required. These finite
breakpoints and costs have been computed here; no uniform inequality or
selection of affordable cofinal orders has been established. Failure of
the finite-congruence extension is not failure of that exact-offset route.
All seven application suppliers and the full-C occurrence gap remain open.
