---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/simultaneous_digits
title: Simultaneous binary and ternary source lifts
desc: Two bounded phase directions force complete binary and ternary digits on growing literal windows; the full denominator and content isolate the remaining H1 price.
tags: []
sources: []
created: 2026-10-30T08:10:47Z
updated: 2026-10-30T12:19:30Z
---

# Simultaneous binary and ternary source lifts

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/resonant_sources|fixed-window S-unit obstruction]] leaves growing source windows open. This construction forces binary
and ternary contact together with bounded complex weights, while keeping
the entire original denominator and coefficient content. Its arithmetic
existence theorem is proved here at author standing; its cofinal price
is not. The original source notation and consumer are those of
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/rational_circle|the full fixed-source setup]].

## A growing source that forces ternary digits

Let eta^2+eta+3=0, eta'=-1-eta, and theta=eta/3=1/eta'. At the prime
pi above 3 dividing eta, v_pi(eta)=1 and theta is a unit with residue
2. At the other prime eta is a unit. At 2 the residue field is F4,
with basis 1,eta. All arithmetic below uses this integral basis.

Keep the complete previous prefix a and k consecutive complete
deposits b_j=2^T_j(2^r_j-1)/3^L_j, j=0,...,k-1. Let 3^G be the
least denominator of a, nu_j=v3(2^r_j-1), and set

    m_j=L_j-G+j-nu_j,
    beta_j=ceil(m_j log2(3)/2),
    phi_j=b_j eta^m_j/2^beta_j.

Both signs of m_j are allowed. Since E_j>=j and nu_j,G>=0, m_j<=T_j;
positive beta_j<=T_j, so these full terms have no binary denominator.
The phase weight has complex absolute value at most one and greater
than one half. Exactly

    v_pi(phi_j)=j-G,
    v2(phi_j)=T_j-beta_j=:c_j.

Moreover 3^G phi_j=3^j u_j with u_j a pi-adic unit. Starting from
3^G a, choose delta_j in {-2,-1,0,1,2,3} to cancel the next ternary
digit. Each required residue has exactly two representatives in this
set. The full 2^k tree gives

    alpha=a+sum delta_j phi_j,  v_pi(alpha)>=k-G.

Let 3^h be the least denominator of the two coordinates of alpha, and
H=Norm(3^h X+3^h alpha). Its content is a power 3^kappa; the leading
coefficient excludes every other prime. The ternary contact implies

    kappa>=kappa0:=min(h,max(0,h-G+k)).

Indeed the constant coefficient has ternary valuation at least
h-G+k after clearing, the linear coefficient at least h, and the
leading coefficient 2h. This is a lower bound on the ENTIRE content,
not a substitution of a chosen partial factor.

The earliest unequal binary clocks are an obstruction to this simple
one-direction construction. In the exhaustive tests through k=12,
no branch has any binary cancellation beyond the minimum valuation
of its literal terms. At C28 the best gains at k=2,4,6,8,10,12 are
-2.3862,-2.1968,-2.1968,-5.5854,-10.9259,-8.5853. At C65536 and
k=4,8,12 they are -3.1127,-2.0989,-2.3475. All images are nonreal,
and no source root is discarded. The 105897 exact checks include
every branch, full denominator, exact full content and source order.

This is a finite obstruction to the tested instances, not a proof
that all growing ternary trees fail. It motivated the next repair.

## Two directions and simultaneous binary cancellation

Use the same literal deposits, a,G,m_j and maximal bounded-weight
binary clocks c_j. For the entire finite window set

    t0=min(v2(C+a), min_(0<=j<k)(c_j-j)),  t_j=t0+j.

Require t0>=0. The
[[theory/g1_tower/L13119_paid_growing_source_windows/_index|automatic paid-window lemma]]
supplies cofinal growing windows: at complete even-block time T0,
k=1+floor(T0/8) has t0>=floor(T0/8). This holds on the unchanged
source without an H1 premise; arbitrary chosen windows still require
their own clock check. Define the rescaled terms

    Phi_j=2^t_j(2^r_j-1)eta^m_j/3^L_j.

Their phase weights relative to b_j have absolute value at most one,
because t_j<=c_j. Also v_pi(Phi_j)=j-G and v2(Phi_j)=t_j. The second
channel theta Phi_j has the SAME pi valuation and binary clock, and
complex size smaller by sqrt(3). Its full denominator is retained.

Suppose the previous choices leave

    v_pi(alpha)>=j-G,  v2(C+alpha)>=t_j.

Choose d_j,e_j in {-2,-1,0,1,2,3} and add

    d_j Phi_j+e_j theta Phi_j.

The next ternary digit imposes one congruence on d_j+2e_j modulo 3.
After division by 2^t_j, Phi_j and theta Phi_j are an F2-basis of F4:
the first is a unit, and theta reduces to eta. Thus the next binary
digit imposes exactly one parity on each of d_j and e_j. Among the
three values of each prescribed parity in the six-element digit set,
all ternary classes occur exactly once. Exactly THREE pairs satisfy
both conditions. No binary residue direction is omitted.

Iterating, the full 3^k tree gives

    alpha=a+sum(d_j Phi_j+e_j theta Phi_j),
    v_pi(alpha)>=k-G,  v2(C+alpha)>=t0+k.

The total added complex mass is at most (3+sqrt(3))*B<5B, where
B=sum b_j. Consequently on every sufficiently late window of a
divergent ordinary source, C+a>5B ensures C+alpha!=0 for ALL choices.
Finite tests check equality directly; they do not assume this late
inequality prematurely. Nonreal alpha has automatic nonvanishing at
the real integer C. Rational images remain legitimate affine squares
and are never silently removed from the finite tree.

### Exact complete price

Write alpha=u+v eta, D=3^h its least coordinate denominator, and
kappa the exact content exponent. The raw polynomial coefficients are

    D^2(u^2-uv+3v^2), D^2(2u-v), D^2.

Thus its normalized coefficient price is exactly

    ell(alpha)=1+|2u-v|+u^2-uv+3v^2,
    1<=ell(alpha)<=(1+a+5B)^2.

Put e=v2(C+alpha)-(t0+k)>=0. Inertness at 2 and odd primitive
content give the exact identity

    g(J)=t0+k+e-(h-kappa/2)log2(3)-log2(ell(alpha))/2.       (P)

The forced congruences alone prove the weaker lower bound

    g(J)>=t0+k-(h-kappa0/2)log2(3)-log2(1+a+5B),
    kappa0=min(h,max(0,h-G+k)).

Both directions of (P) include the entire original prefix and both
coordinates of the phase denominator. The bounded weights do not
make h free. This is the precise remaining arithmetic price.

### Complete finite test

Every branch through k=8 is retained, not a beam. The checks are
integer/rational; floating logarithms only label displayed gains.

| C | k | t0 | Best g | Binary order | h | kappa | kappa0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 28 | 2 | 11 | -1.390347 | 30 | 14 | 8 | 8 |
| 28 | 4 | 11 | 0.000398 | 34 | 18 | 15 | 14 |
| 28 | 6 | 11 | 0.790179 | 42 | 24 | 24 | 22 |
| 28 | 8 | 11 | 0.790179 | 42 | 24 | 24 | 24 |
| 65536 | 2 | 30 | -1.510051 | 66 | 26 | 10 | 9 |
| 65536 | 4 | 30 | 1.094210 | 68 | 27 | 13 | 12 |
| 65536 | 6 | 30 | 3.299471 | 76 | 33 | 23 | 20 |
| 65536 | 8 | 30 | 3.299471 | 76 | 33 | 23 | 22 |

The displayed gains are approximate; integer orders and content exponents
are exact. All best images are nonreal; there are no source roots anywhere in
these trees. Maximum extra binary cancellation is four digits. The
forced lower bound remains negative in every row, while some complete
choices have positive gain. Thus the repair genuinely recovers binary
cancellation lost by the one-direction test, but does not provide an
unbounded cofinal source supplier. The checker passes 147744 exact
obligations, including the rational inequality for the fully paid
lower bound, under optimized Python where assertions are disabled.

## Whole-target placement and exact open link

The hardest supplier in the whole L527 sketch remains cofinal original
nonroot polynomials with unbounded g. A universally H1-restricted
supplier implies L527 by the consumer; L527 makes its domain empty.
It is therefore target-equivalent, not a claimed strictly weaker K.

For this new growing construction the acting tool is simultaneous
ternary/F4 lifting of complete literal deposits, with the actual
least denominator and primitive content. The exact unproved link is:
on every actual H1 source, select retained digit choices at cofinal
paid windows for which

    t0+k+e-(h-kappa/2)log2(3) -> +infinity.                  [GAP 6-P2]

At late windows ell(alpha) is bounded, so (P) would complete the proof.
Neither H1's depth count nor fixed-length S-unit finiteness bounds
this expression. The two-channel first tests certify lift existence;
they leave denominator cancellation and excess precision selection
unpriced. Affordability itself is supplied by the automatic window
lemma. This is a concrete tested repair, not a free congruence-to-height
implication. A quantitative continuation must
control this SAME price, rather than count lift solutions or delete
directions.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/rational_circle|rational-circle optimizer and lattice-volume calculation]] have a separate unresolved cofinal orientation price. Neither that
fixed-cut algorithm nor the current digit-lift existence theorem proves
the simultaneous price (P).

The controls are preserved. The source-seven determinant
9(M-7)/4096 remains zero at the actual seven. Signed 3x-1 cycles do not
meet divergent distinct-state summability; no claimed contradiction
applies to them. A multiplier-five source changes its denominator and
the quadratic field computations; no five-map exclusion is claimed.
The finite simultaneous-lift construction itself is algebraic and
does not distinguish these maps; only a future, presently missing H1
price could do so. Changing seeds or formal 2-adic lifts is not used
to infer any actual integer H1 property.


## Verification record

Author-recorded derivations of the simultaneous congruence lift, nonroot
condition and exact complete price. The finite trees retain every local
choice and all original coefficients. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/evidence/_index|shared exact checker]] recomputes the trees; its success does not prove a cofinal H1 bound,
an infinite integer source, or independent verification.

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/cyclotomic_norms/source_image_prices|complete image continuation]]
allows the entire local CRT coset and arbitrary bulk digits and real
budgets. Its generic covering guarantee is bounded at every length,
without bounding actual selected gains. Complete disk propagation
repairs false greedy emptiness. Infinite coherent paths and full affine
norm secants have separate precise limitations; their literal cofinal
price remains open.
