---
name: theory/g1_tower/L11706_complete_window_bank_budget/_proof
desc: |
  Author proof of L11706 with its full arithmetic scope and controls.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11706_complete_window_bank_budget/_proof

***

Use y=x+1. The odd map is y to3y/2 and the even map y to(y+1)/2.
A stretch after a selected run begins with an even letter and has G_i
letters, o_i of them odd. Its full carry A_i is positive and odd, with

    3^D_i u_i+A_i=2^k_i u_(i+1),
    3^o_i<=A_i<3^o_i 2^(G_i-o_i).

For the lower bound, keep the first even contribution, multiplied by
all subsequent odd letters. For the upper bound, start the stretch at
zero: the first even map gives1/2, further even maps preserve a strict
bound by one before odd multipliers are charged, and each odd map
multiplies by3/2. In particular, with lambda_i=k_i-log2 A_i,

    lambda_i>d_(i+1)-(alpha-1)o_i
             >=d_(i+1)-(alpha-1)G_i.

Positive clearance therefore implies

    sum lambda_i>beta F, Delta K=sum k_i<(5/2)F.    (1)

The positive original coordinates of the composed identity are
3^P u_0 and 3^(P-P_(i+1))2^K_i A_i. Their sum is2^K u_r; no nonempty
subsum vanishes. The fixed-term specialization in
[[theory/g1_tower/L1452_fixed_term_run_concentration/_proof|L1452, fixed-term arithmetic input]] gives

    K<=log2 u_0+sum log2 A_i
                 +epsilon log2(2^K u_r)+C_(r,epsilon). (2)

It uses Evertse (1984), Theorem2, p.228, display(14), with the full
outside-{2,3} factors charged. It is uniform over coordinates for
fixed r and epsilon, without any bound on the number of letters
inside a stretch.

The elapsed shortcut time is K+d_0-d_r. Since every letter increases
y by at most3/2,

    2^K u_r<=3^(K+d_0-d_r)u_0<=3^(K+d_0)u_0.

Insert this and (1) in (2) to obtain

    [beta-(5/2)alpha epsilon]F
       <=(1+epsilon)log2 u_0+alpha epsilon d_0+C_(r,epsilon).

This proves the first assertion. For the comparability consequence,
fix a desired lower bound M. Choose r sufficiently large, then epsilon
sufficiently small, so
([beta-(5/2)alpha epsilon]r kappa-alpha epsilon)/(1+epsilon)>M.
For these fixed choices and sufficiently late a, F>=r kappa d_a and
d_a tends to infinity, absorbing the fixed constant. Hence
log2 u_a/d_a>M eventually. Future-minimum anchors exist cofinally
when d_i tends to infinity and have kappa=1.

If log2 u_a<=alpha d_a and all28 future depths are at least d_a/2,
use r=28 and epsilon=1/1000. The displayed inequality gives

    [35-(22+37/1000)alpha]d_a<=C_(28,1/1000).

The coefficient is positive because3^200<2^317. This is impossible
for sufficiently late a, proving the depth-drop consequence.

The source is one positive ordinary integer. Changing its finite
realizer as the window grows does not prove an infinite conclusion.
Negative carries do not satisfy the positive-sum argument. With
multiplier five, beta=(5-3log2(5))/2 is negative, so this favorable
comparison does not transfer; its chart2^d u=1 modulo3 is retained.
No statement about weighted thin-spike mass or a complete H1 selector
has been proved.
