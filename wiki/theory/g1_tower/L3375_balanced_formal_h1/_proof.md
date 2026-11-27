---
name: theory/g1_tower/L3375_balanced_formal_h1/_proof
desc: "A complete formal positive-three H1 word has quadratic price and width bounded away from one, with an explicit actual-bank mismatch."
tags: []
sources: []
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:30:00Z
---

# theory/g1_tower/L3375_balanced_formal_h1/_proof

***

## Word, source and tending H1

Let j start at one and define

    d_j=2+floor(log2(j)/2), O_1=0, O_(j+1)=O_j+d_j,
    t_j=ceil(log2(3^O_j*j)), g_j=t_(j+1)-t_j-d_j,
    h_j=2^t_j/3^O_j, Y=2^20+4.

The logarithmic ceiling is exact: t_j is the bit length of 3^O_j*j-1.
The word consists of d_j ones followed by g_j zeros at each anchor.
It has

    j<=h_j<2j, g_j>=1, g_j<(2/3)d_j+2,
    d_(j+1)-d_j in {0,1}.

For the lower gap bound use 3^d>2^(d+1) for d>=2, together with the
ceiling definition. For the upper bound use 3^3<2^5 and
log2((j+1)/j)<=1; the ceiling difference adds less than one.

Anchor scores 3d_j-2t_j strictly decrease: their change is at most
3-2(d_j+g_j)<=-3. The next-anchor clearance satisfies

    Q_j=3d_(j+1)-2g_j>(5/3)d_j-4 -> infinity.

Every anchor is formally present-dominated. To check tending H1 at all
times, not just anchors, consider a time in its odd run with remaining
depth r. Present domination requires comparison with the next anchor,
which gives 5r>=Q_j. Hence such pd depths tend to infinity. At a time
in the following even gap the next anchor's score exceeds its score
by at least Q_j; no late even time is pd. This proves tending formal H1.

Starting at R_0=Y, evolve the full real chart by R->3R/2 at a one and
R->(R+1)/2 at a zero. There is no omission or reallocation of a source
coefficient. If S_j is its complete affine source at anchor j, then

    S_1=0, S_(j+1)-S_j=(1-2^(-g_j))*h_(j+1),
    Pi_j=Y+S_j.

Since g_j>=1 and j+1<=h_(j+1)<2(j+1), each increment lies between
(j+1)/2 and 2(j+1). Summing gives

    Y+[j(j+1)-2]/4 <= Pi_j <= Y+j(j+1)-2.

In particular the full price grows quadratically and is unbounded.

## Complete real envelope

At an anchor R_j=Pi_j/h_j and 2^d_j<=4*sqrt(j).
For j<=1024, the bank term gives R_j>Y/(2j)>4*sqrt(j).
For j>=1024, the price bound gives R_j>=j/8>=4*sqrt(j).
Thus R_j>=2^d_j at every anchor. Each odd step increases R while reducing
remaining depth. During an even gap R decreases towards its next anchor
value, which is at least four. The real envelope R_t>=2^d_t, including
R_t>=1 at zeros, therefore holds at every time.

## Uniform full-window width bound

Use the pair formula of
[[theory/g1_tower/L3371_mixed_window_value_width/_index|L3371, which identifies the exact mixed value width]]:

    K_n=max_(i<j<=n) |Pi_i*h_j-Pi_j*h_i|/(h_i+h_j).

For n>=1024 put m=floor(n/4). The price bounds imply
Pi_m<=8Pi_n/9. Indeed it suffices that

    Y<=23n^2/16-n/4-4,

which holds at n=1024 and thereafter. Pairs entirely in indices at most
m have width at most Pi_m. For an early/late pair h_early/h_late<2;
its signed expression is a weighted difference of Pi_early and Pi_late,
so its absolute value is at most max(Pi_m,2Pi_n/3).

For two late indices, the ratio of either h to the other is below eight,
because h_i<2i<=2n and h_j>=j>n/4. Each value is at most Pi_n.
Thus their weighted difference has absolute value at most 8Pi_n/9.
These three cases exhaust all pairs and prove K_n/Pi_n<=8/9.

The finite exact width checker may reduce the pairs to vertices of the
convex hull of (h,Pi). For a fixed second point, a signed pair ratio at
a convex combination of first points is a weighted average of their
signed ratios, with positive denominator weights. Its absolute maximum
therefore occurs at a vertex. Apply this in both coordinates. The check
also compares the reduction with every pair on small windows.

## Exact integrality boundary and controls

The chosen bank matches the first two ones and three zeros, arriving at
time five with R=294914. This integer has valuation v2(R)=1, whereas the
formal word prescribes depth two. Consequently it is not the positive
integer orbit from Y-1. All subsequent real-source and H1 statements are
formal statements at this explicitly mismatching bank. No L527
counterexample, compatible dyadic-bank identification or irrationality
principle is asserted.

Replacing three by five in the clock and taking Y=2^20+12 respects the
five-chart residue Y=1 mod 3. The same source computation gives a formal
control: 5^3<2^7 yields g<(4/3)d+2 and clearance>d/3-4, eventually
tending to infinity. Its first 256 complete source and real-envelope
updates are checked. This does not supply a five-map orbit. A negative
offset does not preserve this growing positive-source envelope argument;
no sign-independent conclusion is used.


## Verification standing

This is an author-recorded argument. The exact finite checks test the
specified identities and witnesses; the universal deductions are the
written proof. No independent review or unexamined external theorem
is used as a warrant. The evidence page gives the reproducible scope.
