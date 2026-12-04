---
name: research/models_computation/unit_return_trace/height_depth/first_visits
title: "First-visit mass and the cycle-entry boundary"
desc: "Convergent first-visit potentials, an exact moving-cut reversal, and the cycle defect retained by compensation."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# First-visit mass and the cycle-entry boundary

***

Use T(n)=oddpart(3n+1) on positive odd integers and set

    s=log_2(3), R=6/3^s, u=3076/3075, rho=R*u^(-s).
    w_k(n)=6^k/3^A=R^k*(3^k/2^A)^s,
    h_k(y)=sum_{T^k(n)=y}w_k(n).

Here A is the sum of the exact dyadic valuations along the complete word.
GAP 1* denotes the light-subsequence claim L8138, and G-L the prescribed
finite-source ladder claim L8144. All closed results have author standing.

## finite first-visit potentials and their real boundary

### 10.1 A convergent first-visit construction — proved

The Green-series repair asked for convergence at a discount stronger than
unconditional packing supplies. A separate attempt removes repeated visits
before summing, so that the potential is finite even when cycles are allowed.

Let N=1025. Work on the positive odd integers at least N, with a path killed
the first time it goes below N. For a first-visit path from an integer source
n to y, let alpha=3^k/2^A. Define

    F_N(y)=sum alpha^s,

where the sum is over all sources n>=N which first reach y along an un-killed
path, including the zero-step source y with weight one. There is at most one
summand for each source. Positivity of every additive term in the forward
identity gives alpha<=y/n, so

    F_N(y) <= y^s sum_{n>=N, n odd} n^(-s) < infinity.        (P7)

This does not assume the absence of cycles or finite stopping of every source.
Sources which never hit y simply do not occur. No rate in the first-hit time
has been proved by (P7).

Put g_N(y)=F_N(y)/(y+1/3)^s. Cutting the original sources at an odd B gives a
rigorous, cycle-independent remainder

    0 <= g_N(y)-g_(N,B)(y)
       <= B^(1-s)/(2(s-1)).                                 (P8)

This bound includes every omitted source and every possible ordinary height
of its path. It is a source bound, not a claim that paths stay below B.

Two variants were tested alongside it: the same fixed source cut N without
killing paths below N, and a moving cut which takes sources n>=y separately
for each target y. Each has the same finite-source tail bound. The renewal
identity below is stated for the killed, fixed-cut version, where its lower
boundary is explicit. The unrestricted-path variant has additional returns
through the lower boundary when one restricts its incoming operator to n>=N.

### 10.2 The moving source cut fails — false with an infinite-tail certificate

Let g_diag be the moving-cut version. The proposed strict inequality along
every internal edge is false at 1079->1619. This is a statement about the
entire potential, not only its numerical truncation.

The exact scan of odd original sources up to B=200001 retains their first-hit
depths and dyadic totals. Integer-root interval arithmetic, using

    19/12 < s < 46/29,

gives the following displayed approximations to rigorous rational bounds:

    g_diag,B(1079) >= 0.004683171989985784...,
    g_diag,B(1619) <= 0.003699981555168075...,
    tail(1619) <= 6/(7 floor(B^(7/12)))
                = 0.0006934812760055479... .

The retained rational comparison proves

    g_diag(1079)-g_diag(1619) > 1/4000.                       (P9)

For completeness, each path term is z^s with
z=3^(k+1)/(2^A(3y+1)) in (0,1). Integer roots bound z^(46/29) from below and
z^(19/12) from above on a 2^-80 grid. The inequalities on s are the exact
comparisons 2^19<3^12 and 2^46>3^29. The source tail uses
(6/7)B^(-7/12) as an upper bound in (P8). Consequently no float decides (P9).

The floating scan finds 2799 moving-cut reversals among 8192 tested
internal edges with endpoints between 1025 and 32767. These counts are
diagnostics; (P9) is the exact counterexample being retained.

### 10.3 The fixed cut retains a cycle-entry term — proved identity, open sign

Let K(y,p)=(3/2^a)^s when 3p+1=2^a y and p>=N. If y is not on a cycle in
the killed graph, first-visit decomposition gives

    sum_p K(y,p) F_N(p)=F_N(y)-1.                            (P10)

If y belongs to a cycle Gamma of length r and total exponent A, put

    gamma=3^r/2^A<1,
    J_N(y)=1+sum_{p not in Gamma, T(p)=y, p>=N} K(y,p)F_N(p).

J_N(y) is the mass of sources whose first entry into this cycle is at y.
The correct formula is

    sum_p K(y,p)F_N(p)=F_N(y)-1+gamma^s J_N(y).               (P11)

To prove it, decompose each source by its first cycle-entry phase. If that
phase is different from y, it reaches the cycle predecessor of y before its
first y-visit. If it first enters at y, its first visit to that predecessor
then wraps once around the cycle; appending the final edge creates exactly
one extra lap of weight gamma^s. This includes the source y itself.
All sums are finite by (P7), so the partition is justified.

Already the terminal one-cycle has F=1 on its cycle-only source set and
KF=(3/4)^s>0; deleting the return term would incorrectly give KF=0. Thus
one cannot use the acyclic resolvent identity for a first-visit potential
while assuming cycles are still allowed.

For a cycle phase y the exact incoming-gradient residual is

    y^s [g_N(y)-sum_{p>=N:T(p)=y} g_N(p)]
       =1-gamma^s J_N(y)
          -[1-(3y/(3y+1))^s]F_N(y).                         (P12)

For an acyclic y the gamma^s J_N term is absent. Even there, (P7) does not
give the required sign uniformly in y. On a cycle, (P12) exposes the return
defect that the first-visit restriction leaves behind. No inequality proved
here controls it in the required direction.

The fixed-cut potentials, with and without killing, have no numerical edge
reversal in the initial B=200001, endpoint-height 32767 test. A wider scan
used B=1000001 and all ordinary heights visited by its sources. At N=1025,
the largest observed reversal for either version was approximately
8.97e-12 at 708587->1062881, an edge whose target is outside the source cut.
The source tail bound is approximately 2.64e-4. This does not refute the
infinite fixed-cut potential: the tail is much larger than the reversal.
For N=11 the largest observed reversal was about 4.15e-6 at 1367->2051,
again smaller than the same tail bound. No exact infinite-potential verdict
is inferred from these floating diagnostics.

For a finite source cut, the source term 1 in (P10)-(P11) is replaced by
the indicator of N<=y<=B, and J has the corresponding finite source set.
Thus missing injection beyond B is an actual boundary term, not numerical
evidence against the infinite potential. Blindly enlarging B without a
better tail argument would be a poor next test.

The sufficient candidate still open is strict growth of the infinite g_N
along every internal edge. The stronger incoming-sum version would also
suffice. Their missing input is an arithmetic estimate on the off-cycle
first-entry mass and, if a cycle is assumed, its exact term gamma^s J_N(y).
The formal first-visit identity by itself supplies neither estimate.

### 10.4 Full affine compensation gives monotonicity but no exclusion — proved

A further repair exactly compensates the positive affine factors, rather than
attempting to bound their accumulation. Along a first-visit path,

    y=alpha*n*product_{pre-hit v}(1+1/(3v)).

After multiplying each critical path weight by this product to the power s
and dividing by y^s, the source contribution is exactly n^(-s). This gives
the finite potential

    q_N(y)=sum_{n>=N, n reaches y before being killed} n^(-s).

For every internal edge n->y, the source set reaching n is a subset of the
one reaching y. Hence q_N(y)>=q_N(n). If the edge lies on a cycle, the source
sets coincide and the difference is zero. If it does not, the source y
belongs to the latter set and not the former, so

    q_N(y)-q_N(n) >= y^(-s)>0.                               (P13)

Conversely, equality implies that y eventually reaches n, because otherwise
its own positive source contribution is missing from q_N(n). Thus equality
in this repair occurs exactly on cyclic edges. This is a useful diagnosis of
the boundary correction, not a cycle separator: deciding that all differences
are strict is precisely the original no-cycle issue on this graph. The same
set argument works for the control maps. Full compensation removes the
weight error and simultaneously makes every real cycle flat.



## Literal controls

The first-visit renewal identities are checked on literal cycle graphs with
one additional literal inverse leaf at every phase. Both exponent choices
one and two were used so every finite check was rational; the proof of
(P10)-(P12) is algebraic for any positive edge weights, including exponent s.
Every cycle phase and leaf obeys its actual affine firing equation. The
compensated potential is constant on the cycle and strictly increases from
each leaf for every tested control.

| control | lap slope | least original unit denominator | retained cycle phases |
| --- | --- | --- | --- |
| terminal | 3/4 | 1 | 1 |
| rational 19/5 profile | 27/32 | 5 | 3 |
| rational 5/7 profile | 9/16 | 7 | 2 |
| plus-five cycle at 13 | 125/128 | 1 | 3 |
| plus-five cycle at 17 | 125/128 | 1 | 3 |
| minus-three cycle at 5 | 9/8 | 1 | 2 |
| minus-three cycle at 17 | 2187/2048 | 1 | 7 |
| production-three threshold-ten cycle | 19683/20480 | 1 | 9 |

These are finite-source renewal tests, not assertions that the rational or
minus-three inverse sums obey the positive-integer packing bound (P7).
Rational phases remain in their actual denominator lattices; clearing their
denominators changes the original unit input. The threshold-ten edge remains
10*31=3*103+1 and is not silently replaced by a dyadic edge.

The repetition test independently checked both requested rational profiles
at four laps: each nonintegral pole forces large integer shadows. It also
checked the terminal word and both plus-five cycles at four laps. Their
integral cycle points are the return exception in [[theory/models_computation/unit_return_trace/L8140_repeated_word_height/_index|the repeated-word height dichotomy]]; the next positive
residue representative obeys the large-height alternative. The proof extends
to positive-intercept odd integer production m>=3 with

    C <= 2^(A-r)(m^r-2^r)/(m-2),

and uses gcd(m,2)=1 in the lap-drop divisibility. Thus it is expressly not
the production-three separator. Both minus-three
cycles have negative intercept and expanding lap slope; the contracting,
positive-intercept hypotheses fail. Their cycles are retained by the separate
first-visit tests. The threshold-ten model is retained too; the dyadic-word
congruence test does not erase its non-dyadic threshold.



[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The evidence retains exact witnesses and separates diagnostics from certificates]].
