---
name: theory/g2_divergence/L4296_previous_depth_affine_shift_classification/_proof
title: "Previous-depth affine recodings for depths two, three and four \u2014 proof"
desc: "Exact argument, hypotheses, computational reduction and remaining scope."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# Previous-depth affine recodings for depths two, three and four — proof

This is author work on a specified repair of the P5 descent. It does not
classify arbitrary finite-state or orbit-conditioned operations.

Let a positive literal shortcut history consist of words 1^d0 for
d in {2,3,4}, and write x_j for its anchors. After the first block,
x_j=31 mod 36, provided the following depth is at least two. Thus
v_j=(x_j+5)/36 is an integer and

    q_d v_(j+1)=p_d v_j+e_d,
    p_d=3^d, q_d=2^(d+1), e_d=2^(d-2)-3^(d-2).

For j>=2, if r is the preceding depth, the coordinate also obeys

    r=2: v_j=0 mod 9;
    r=3: v_j=5 mod 27;
    r=4: v_j=53 mod 81.

These stronger guards use an integer PREVIOUS coordinate. They need two
initial input blocks and must not be imposed on the first anchor for free.

Consider every map y_j=a v_j+b_r with a common real slope and arbitrary
real potentials indexed by the preceding depth. Require each output block
to have the same length and odd count as the corresponding input block,
but allow its single even step anywhere. Its deposit belongs to

    C_2={5,7,10}, C_3={19,23,29,38}, C_4={65,73,85,103,130}.

The necessary and sufficient formal affine equations are

    q_d b_d-p_d b_r+e_d a=C_(r,d) in C_d       (r,d in {2,3,4}).

The nine equations have four real unknowns. Their coefficient matrix has
rank four already on rows (2,2),(2,3),(2,4),(3,2). More explicitly,

    b_2=-C_(2,2),
    b_3=(8b_2-C_(3,2))/9,
    a=16b_3-27b_2-C_(2,3),
    b_4=(5a+81b_2+C_(2,4))/32.

Consequently the 3*4*5*3=180 assignments of these four deposits exhaust
ALL real solutions, without any coefficient or denominator cutoff. Checking
the other five equations leaves exactly these seven maps:

| a | b_2 | b_3 | b_4 | shortcut time shift |
| --- | --- | --- | --- | --- |
| 32 | -5 | -5 | -5 | -3 |
| 36 | -5 | -5 | -5 | 0 |
| 48 | -7 | -7 | -7 | -2 |
| 54 | -7 | -7 | -7 | 1 |
| 72 | -10 | -10 | -10 | -1 |
| 81 | -10 | -10 | -10 | 2 |
| 256/9 | -5 | -47/9 | -50/9 | -6 |

For the last map the output deposit rows, indexed by preceding depth, are
(5,23,85), (7,29,103), (10,38,130). Its dyadic-denominator restriction would
lose a valid integer operation: the stronger preceding-depth guards above
make all its outputs integral. Conversely, subtracting row equations only
restricts potential differences to 0, +/-2/9, +/-1/3, +/-5/9; that
intersection does not force constant potentials.

Every map in the table is an ordinary time shift of the same orbit.
For the six constant maps this follows from the common final input suffixes
110, 10, 0, and the two odd steps available at the next anchor. The seventh
map, in the x coordinate, is

    r=2: y_j=(64x_j-85)/81;
    r=3: y_j=(64x_j-103)/81;
    r=4: y_j=(64x_j-130)/81.

The last six literal input bits before the anchor are respectively
110110, 101110, 011110. Each has four odd steps; its deposit is precisely
85, 103, 130. Thus this map is exactly the inverse of the preceding six
steps, with no new orbit component. At the first universally guarded
anchor j=2 its source is

    y_2=T^(d_0+d_1-4)(x_0),

where 0<=d_0+d_1-4<=d_0. These are only initial odd steps, so y_2>=x_0,
with equality exactly for d_0=d_1=2. A factor 64/81 observed at a later
anchor therefore buys no original-source descent.

The other six maps also give no source absent from the original orbit.
They cannot contradict a least positive H2 source through a newly created
smaller H2 orbit. This is the exact failure of the one-previous-depth repair.
More past or future memory, nonconstant slopes, variable clocks and rules
defined only on a particular integer's language remain outside the theorem.

The shared evidence utility previous_depth_profile.py regenerates the complete 180-case classification
using exact rationals, checks the full potential-difference intersection,
and tests the integer guards, literal output blocks, time-shift identities
and original-source comparison on 243 positive finite histories. Each
history has its own positive source; no infinite integer realizer is inferred.
