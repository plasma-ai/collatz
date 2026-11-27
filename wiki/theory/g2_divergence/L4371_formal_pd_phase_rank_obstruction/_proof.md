---
name: theory/g2_divergence/L4371_formal_pd_phase_rank_obstruction/_proof
title: "Proof: A bounded-depth formal pd phase-rank obstruction"
desc: "An explicit positive-drift depth-two formal tape has finite deposit and cofinal pd times while its ideal pd columns have rank at most 512 at order 512; it fails fixed-seed branch admissibility."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Proof: A bounded-depth formal pd phase-rank obstruction

***

For R>=1 put rho=log_3(2), K_s=ceil(s rho), H_s=3^K_s/2^s.
For 1<=x<3 define the aligned integer row

```text
N_s(x)=floor(R H_s x)              if H_s x<3,
       3 floor(R H_s x/3)         if H_s x>=3.
```

The phase parameter is x=3^b, 0<=b<1. On an actual clean start t,
x=(1+c_infinity)3^O'(t)/2^t and R=(z_0+c_infinity)/(1+c_infinity).
For a full-phase lattice no actual realization is assumed. Every finite
row set is constant on finitely many half-open phase cells, and each cell
value occurs in its interior.

## Construction and rank loss

A bounded-depth H2 word with positive drift need not supply full pd phase rank.

Let q=101/100, rho=log_3 2, and let h_t=3^ceil(t rho)/2^t. Put

    epsilon_t = 1  iff  t is not 2 modulo 3 and h_t>=q.

This is the periodic 110 word with additional zeros at visits to the
phase arc U=[0,log_3 q). All odd-run depths are at most two. Exact
arithmetic gives

    q < min_(1<=d<=27) min(h_d,3/h_d),
    3^53 > 2^84.

Visits to U are therefore at least 28 steps apart. Every interval of
84 positions has its 56 baseline ones and loses at most three. It has
at least 53 ones, so the formal multiplier grows at least geometrically
by 3^53/2^84 per block. In particular the formal total deposit is finite.
This uniform drift argument needs no probabilistic premise or empirical
frequency. Equidistribution also gives the optional exact density
(2/3)(1-log_3 q)>rho.

Every time in U is NON-pd in the infinite word. Its depth is zero. At
t=0 or 2 modulo 3, the next position has depth at least one and gives
a larger score. At t=1 modulo 3, the position t+2 has depth two and
score 6-4>0. The separation from U at offsets 1,2,3 guarantees these
stated future bits. Conversely every depth-one or depth-two position
is pd: in depth two the global depth cap suffices; after depth one the
next depth is zero, and all later scores are smaller. Thus there are
cofinally many pd times of depth at most two, but their phases omit U.

This also produces rank loss, not just a missing phase cell. For every
1<R<4/3, the lifted floor function has exactly two interior jumps, at
2 and 3, no boundary jump, and these jumps are in the same rotation
orbit. The rows N_0,...,N_m have exactly m+2 distinct circle jump
points. In [1,3) they therefore have at most m+3 distinct columns.
Every column change is componentwise nonnegative and nonzero, so
different cells have different columns.

At m=512 an exact, rotation-independent four-gap calculation gives

    max cyclic x_(i+4)/x_i
      = 713623846352979940529142984724747568191373312
        /706965049015104706497203195837614914543357369
      < 101/100,

where the x_i are the sorted phases h_0,...,h_513 and cyclic extensions
are multiplied by three. Every translate of U therefore contains four
jump points and at least three entire phase cells. The ideal pd columns
omit these three distinct columns. Their total number is at most 512,
so their rank is at most 512, whereas the full-phase rank is 513.
The clockwise/counterclockwise choice does not change the largest
cyclic four-gap length.

The parameter range can be made consistent with this formal tape's
finite deposit. Its prefix 010 followed by the unmodified 110 tail has
total deposit 13. Deleting further ones only increases every subsequent
deposit sum, so c_infinity>=13. With the ordinary seed parameter z_0=3,

    1<R=(3+c_infinity)/(1+c_infinity)<=8/7<4/3.

The ideal phase is shifted by beta=log_3(1+c_infinity); the four-gap
bound works for every rotation of U, so this shift does not affect the
rank conclusion.

**Integrality boundary.** This is NOT an infinite positive integer
Collatz realization. For z_0=3 (x_0=2), the first four prescribed
branches are legal, but the prescription takes the odd branch at t=4
when x_4=2 is even; its next forced value would be 7/2. Other finite
parity prefixes have ordinary integer realizers, but no one fixed
positive integer realizer of this infinite word is asserted. Original
inverse branch/residue admissibility is exactly the condition absent
from this counterexample. The result refutes completion from formal
H2 geometry, bounded run lengths, positive drift, and the ideal shadow
alone. It does not refute completion on an actual divergent H2 orbit,
nor prove that adding exceptional columns cannot repair the rank.

## Exact certificate

The evidence reconstructs the phases as rational powers of two and
three. It verifies the displayed largest four-gap ratio and all
27 separation inequalities exactly, without logarithmic rounding.
The infinite implications use the bounded-depth and uniform-block
arguments above. Formal geometry alone is the refuted premise;
actual Collatz residue admissibility and exceptional columns remain
outside that obstruction.
