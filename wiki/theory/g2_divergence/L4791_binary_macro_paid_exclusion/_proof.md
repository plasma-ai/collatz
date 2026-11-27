---
name: theory/g2_divergence/L4791_binary_macro_paid_exclusion/_proof
title: "Binary macro dictionary and a paid exclusion criterion: proof"
desc: "Complete author argument with its scope and coefficient costs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Binary macro dictionary and a paid exclusion criterion: proof

***

An odd shortcut run of length d, followed by its even step, sends
z=x+1 to f_d(z)=(3^d z+2^d)/2^(d+1). Composition gives

    23: (243z+172)/128,      32: (243z+136)/128.

The parity blocks and their complete depth profiles are

    1101110: 2,1,0,3,2,1,0;
    1110110: 3,2,1,0,2,1,0.

Conversely a final integral endpoint of either composition forces each
intermediate endpoint integral: multiplying the earlier numerator by
the remaining odd slope cannot remove its power-of-two denominator.
For one step, 2^(d+1) dividing 3^d z+2^d forces v_2(z)=d.
An infinite sequence supplies the next macro and hence every terminal
guard. A finite sequence still needs its last guard separately; for
example 23 at z=92 ends at z=176 of depth 4.

Macro anchors grow by more than 243/128. Each of the seven internal
positions has a fixed positive linear comparison with its starting
anchor, so the full ordinary orbit tends to infinity. All depths are
at most 3. In the pd definition used by
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], a current
depth-3 term contributes 9, whereas every term k>=1 steps later has
3d-2k<=9-2k<9. Thus every depth-3 position is pd.

Set w_j=115z_j+136. Then

    128 w_(j+1)=243 w_j+4140 epsilon_j.

After the first macro, 9 divides w_j, since it divides 243 and 4140.
The next integral macro forces 4 to divide w_j. Thus y_j=w_j/36
is an ordinary positive integer on this actual tail. Its recurrence is
the one in the statement. The z-integrality coset gives
y_j=136*36^(-1)=106 modulo 115. Reduction of the recurrence modulo
128 gives y_j=-epsilon_j modulo 128, because 243=128+115 and
115 is invertible modulo 128. Equivalently, for k_j=(y_j+epsilon_j)/128,

    y_j=128k_j-epsilon_j,     y_(j+1)=243k_j-epsilon_j.

Conversely the coset reconstructs integral z_j=(36y_j-136)/115.
Its smallest positive y is 106, giving z=32 and x=31>0. The
reconstructed macro recurrence and the infinite guard argument above
recover the literal parity tape. The coset is essential: the allowed
integer transition y=128 to 243 alone does not reconstruct integral z.

For the original macro start put A_0=243(115z_0+136), M=4140,
F_m=sum_(j<m) epsilon_j X^j. Iterating the integral recurrence gives
v_2(A_0+M F_m(128/243))>=7m. If the infinite F were rational, its
nonnegative real value and negative two-adic value -A_0/M would
contradict one another, as explained in
[[theory/g2_divergence/L4788_unbounded_balanced_orders/_index|L4788]].
That theorem supplies unbounded balanced orders m=2h and algebraic
independence of the two degree-h directions.

If the integer rows of the statement exist at unbounded such orders,
[[theory/g2_divergence/L4789_paid_auxiliary_values/_index|L4789's sign-free source bound]]
gives

    128^m <= (A_0+4140)243^(m/2)8^m.

The right side divided by 128^m is
(A_0+4140)(243/256)^(m/2), which tends to zero for this one fixed
ordinary source. This contradiction proves the conditional exclusion.
Passing to the normalized actual tail replaces the source price by
243y_0+115, a fixed factor improvement only; it never permits a freely
chosen new initial state.

The inequality uses 3^5<2^8. At the literal quinary slope 5^5/2^7,
the analogous ratio contains (3125/256)^(m/2) and grows. The native
3x-1 cycle has zero centre and lacks the positive nonzero source.
The complete-digit control at a=3,b=2 has both residue classes
available; its coefficient threshold is different. None is excluded
by this conditional consumer. Algebraic rank and generic determinant
estimates do not supply the required 8^m bound.
