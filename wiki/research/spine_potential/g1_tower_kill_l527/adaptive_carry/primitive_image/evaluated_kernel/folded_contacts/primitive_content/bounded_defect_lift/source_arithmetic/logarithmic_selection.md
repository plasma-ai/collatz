---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/logarithmic_selection
desc: "Complete positive tolls prevent an unproved small-height inference from tending depths alone."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/logarithmic_selection

***

[[theory/g1_tower/L3973_complete_gap_reduced_height_exclusion/_index|L3973 proves the complete-gap transfer and its reduced-height logarithmic bound]].
For `2^B m'=3^A m+c`, set `h=gcd(m,c)`,
`L=log max(m/h,c/h,2)` and
`P=max(log(A/L+1/log 3)+log log 2+2/5,10)`.
These definitions retain every shallow and even-gap deposit.

The bound is `B <= (48 log 3/(log 2)^4) L P^2`, apart from the
dependent face `c/m=3^j`, where `B<=2` instead.

**Proved exclusion.** No sequence of exact positive-integer transitions (1)
can have B_i tending to infinity and

    L_i P(A_i,L_i)^2 = o(B_i).

A simpler sufficient asymptotic is
`L_i(1+log(A_i+2))^2=o(B_i)`. For example, if A_i=O(d_i),
B_i is bounded below by a positive multiple of d_i, and
`log m_i+g_i=o(d_i/(log d_i)^2)`, then (2) bounds L_i and (3) contradicts
the displayed valuation demand. This is a precise thin-height exclusion,
not an all-H1 theorem.

**Unproved stronger horn inference.** The suggested assumptions
`log m_i=o(d_i/log d_i)` and merely `g_i=O(d_i)` do not make the stated
logarithmic argument close. Even a first-power logarithmic bound would
still pay the height of c_i. The assertion that that whole horn is excluded
is *not refuted as a mathematical statement*; the proposed derivation lacks
the small reduced-toll input. No integer H1 counterexample is asserted.

For the complete calibrated gap `0(11010)^N`, there is an exact diagnostic:

    g=1+5N, o=3N,
    c=(56*32^N-51*27^N)/5,
    log2 c=5N+log2(56/5)+o(1).                   (4)

Thus a gap comparable to the depth can itself cost a comparable number of
bits before a gcd with m is proved. H1 supplies no such gcd estimate here.

The ordinary real-place repair has the same missing currency. It starts from

    0 < B log 2-A log 3-log(m/m')
        = log(1+c/(3^A m)) < 2^g/(3^d m),

but its rational logarithm pays the reduced height of m/m'. That height is
not controlled just by small incoming m. Combining the real and 2-adic
bounds needs a small endpoint ratio or a small complete toll; neither is a
consequence of the currently held H1 estimates.

## Combining complete hops

Combining complete transitions does remove intermediate banks. It gives

    2^K m_n=3^D m_0+C,
    C_(j+1)=3^A_j C_j+c_j 2^K_j.                (5)

It does not remove their positive tolls. On the formal H1 ramp d_j=4+j,
g_j=1, set

    D_n=4n+n(n-1)/2, K_n=D_n+2n.

For any fixed positive real initial bank,

    m_n=(3^D_n/2^K_n)
         [m_0+sum_(j<n) 2^K_j/3^D_(j+1)],
    log2 m_n=(log2 3-1)n^2/2+O(n).              (6)

The bracket has a finite positive limit: its summands decay quadratically
in j. This is an exact size calculation for the word; it is not an integer
realizer. If an integer realizer were assumed, its moving banks would have
this same large size. The local bound (3) is then compatible with B~n,
rather than contradictory.

At the fixed original bank, (5) has

    C_n >= 3^(D_n-4),
    gcd(C_n,m_0)<=m_0.

Its reduced rational height is consequently at least
`(D_n-4)log 3-log m_0`, while K_n~D_n. The displayed bound (3), with its
max term at least 10, cannot contradict that demand. Combining these ramp
hops has traded the large moving bank for a large accumulated toll.

This failure covers the local and fixed-origin uses just described. It
does not bound all moving intervals: an unexpectedly large gcd on a
selected interval would be additional arithmetic information, not supplied
by this argument.

## Finite identity tests

`evidence/util/logarithmic_probe.py` checks 46,233 complete hops over starting integers
1 through 4096. These include shared orbit segments and are identity tests,
not independent statistical samples. All reset identities, positive odd
deposit bounds, gcd reductions, and exact valuations pass. Of the hops,
2,880 lie on the dependent face, all with B<=2; 28,930 have positive
clearance. Positive clearance was *not* imposed on every hop of a convergent
orbit: H1 is what eventually excludes the omitted depth-zero pd events.

The largest tested B is 20, at seed 3831, t=0 to 12:
`d=3,d'=11,g=9,o=4,m=479,m'=1,c=1003`. The displayed bound's diagnostic
value is about 157873. Numerical logarithms in the JSON are illustrative;
the asserted identities use exact integers.

For the formal ramp, at indices 16,32,64 the real bank logarithms are about
75.66,301.04,1201.06 bits, against local demands 22,38,70. The corresponding
complete original tolls cost 285.69,983.07,3595.09 bits. These samples agree
with (6), whose proof, not the samples, establishes the asymptotic failure.

**Post-mortem.** The tending depth does enter a genuine arithmetic valuation
bound. The missing step is selection of small reduced height; it is not an
unpaid constant. Retrying with the real place and combining positive hops
both leave that same exact missing input. A signed cancellation would again
require controlling its full coefficient/content price. The logarithmic
route is retained at this narrower scope and does not close either source arithmetic or arbitrary-H1 selection.
