---
name: theory/g0_cycles/L10593_four_phase_closed_return/_proof
desc: "Exact four-phase relation, closed source clock, literal target and original-maximum comparison."
created: 2026-10-28T18:42:29Z
updated: 2026-10-28T18:42:29Z
---

# theory/g0_cycles/L10593_four_phase_closed_return/_proof

***

Let D=2^24-3^15=2428309=13*186793 and let
C(w)=sum_i 3^(14-i)2^s_i. The actual source is
x_i=C(rot_i w)/D. The four selected phase numerators are

    (D x_7,D x_11,D x_13,D x_14)
      = (286045739,1457971559,1641735697,615954425).

The coefficients (-13561,100198,-86610,-26) sum to one, and their dot
product with these numerators is 24469883=131*186793. Consequently their
actual-source affine combination is 131/13, as claimed. This relation
reconstructs a selected closed root; it alone would not supply a return.

For the original word e=w, multiplier 3 and Q=13, start the clock of
[[theory/g0_cycles/L10592_closed_source_clock/_index|L10592]] at r_0=131.
The states and their exact valuations are

    r = (131,203,311,473,716,1100,1676,2540,3836,5780,
         8696,13096,19696,14824,5572),
    h = (0,0,0,0,2,2,2,2,2,2,3,3,4,3,2).

They satisfy 2^e_i r_(i+1)=3r_i+13*2^h_i, including the last equation
128*131=3*5572+13*4. Dividing out the odd parts gives exactly the target
phases in the statement. Their exponent word is e+Delta h, namely
(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5). The target seam is
32*131=3*1393+13. All fifteen positive numerators are distinct, so the
primitive period is fifteen. Each reduced denominator is thirteen.

The source maximum is 2188171493/D, and

    1853*186793 = 346127429 < 2188171493.

This proves strict maximum descent against the original primitive source.
The four-phase root relation and the actual incident source row
1=4x_13-3x_12 together express every target row as a rational linear
circuit on at most five actual source phases. All forcing is still one.

For a source-only finite construction, anchor at the least phase x_0 and
try every integer root in [13x_0,26x_0], requiring
13x_i<=r_i<=26x_i at every source phase, exact return after fifteen steps,
nontriviality and the strict original maximum guard. There are 77 roots,
78 through 154. Exact replay selects the displayed root and target.
The certificate above proves the existence claim without assuming that
the bounded window is generally sufficient or that the root is unique
outside this window. The target word is an output of this construction.
