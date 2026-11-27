---
name: theory/g0_cycles/literal_compensation/L10612_sharp_native_fold_tube/_proof
desc: "The native 3x+13 source through 131 has sharp lower-target source-ray tube radius 53, attained by a closed primitive five-cycle."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# theory/g0_cycles/literal_compensation/L10612_sharp_native_fold_tube/_proof

***

The source phases are

    x=(131,203,311,473,179,275,419,635,959,1445,
       1087,1637,1231,1853,1393).

For any positive word of counts(K,A), every nonempty prefix is maximized
by placing all A-K extra twos in the first letter. Consequently

    Cmax=m^(K-1)+2^(A-K+1)*(m^(K-1)-2^(K-1))/(m-2)

is a valid maximum carry. Every phase of a positive native cycle lies
at most floor(b*Cmax/D). Here that is 26156. Enumerate each positive
odd seed through this bound and follow exactly15 accelerated steps,
allowing target repetitions, retaining closure, total 24 and the phase
bound at every step. The complete finite census gives eight classes:
one primitive 15 class and seven primitive 5 classes. No larger period
can occur in15 steps; a period divides15 and its total must scale to24,
so the only possible primitive lengths are5 and 15. The census also
reproduces the same-count classification described in L10604.

Integrate each aligned target word minus the source word to get its
normalized clock. L10610's interval criterion gives the seven lower
classes' minimum radii, after minimizing over every alignment:

    53,55,62,66,67,68,74.

L10610 also proves that dyadic rescaling cannot lower these minima.
Therefore all radii at most52 fail on every lower same-count target.
The sharp witness is

    h=(0,0,0,0,0,1,1,1,1,3,3,3,2,2,3),
    r=(259,395,599,905,341,518,790,1198,1810,2728,
       2072,3160,2396,3620,2728),
    y=(259,395,599,905,341)^3,
    f=(1,1,1,3,2)^3.

At radius 53 its alpha interval is[3567/1853,2782/1445). Every native
row, odd valuation and the full seam is checked. The source-only cap 3
integer-clock constructor also finds this witness from r_0=259. The
target is repeated only for its15-row certificate; its true period is 5,
and the original primitive source remains15.

The full census and interval calculation are recomputed in the evidence.
The radius calculation is independently implemented by exact interval
binary search in addition to the pairwise formula. The theorem refutes
the particular cap 2*abs(b), not every possible radius bound and not an
ordinary-unit guarantee using additional integer-source structure.
