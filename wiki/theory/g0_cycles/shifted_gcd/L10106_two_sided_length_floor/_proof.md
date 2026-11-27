---
name: theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_proof
title: "Weighted two-sided residues and the return-length certificate"
desc: "A finite CRT minimum with an elementary tail combines with exact logarithm intervals."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Weighted two-sided residues and the return-length certificate

***

For the ordinary odd recurrence of L2765,

    2^(t_(j+1)+8)z_(j+1)=3^t_j*z_j+1,

the preceding row and t_(j-1)>=11 imply

    2^(t_j+8)z_j=1 modulo 3^11.

The following row gives 3^t_j*z_j=-1 modulo eight. Let f(t) be the least
positive simultaneous solution

    f(t)=2^(-t-8) modulo 3^11,
    f(t)=-3^(-t) modulo eight.

Every positive ordinary z_j is at least f(t_j). The exact check of
t=11,...,80 gives both weighted minima at t=12, f(12)=128743:

    min 3^t*f(t)=3^12*128743=68419308663,
    min 2^(t+5)*f(t)=2^17*128743=16874602496.

For all t the mod-eight condition is five at odd t and seven at even t,
so f(t)>=5. The elementary comparisons
5*3^81>68419308663 and 5*2^86>16874602496 prove that the omitted tail
cannot lower either minimum. Thus these bounds are uniform in the whole
unbounded alphabet t>=11, despite recurrence of the unweighted residues.

Set X_j=3^t_j*z_j. Multiplication of the ordinary rows gives

    2^(T+8m)/3^T=product_j(1+1/X_j).

With X_j>=68419308663 and ln(1+x)<x for x>0, this proves

    0<(T+8m)ln2-T ln3<m/68419308663.

For fixed m, the least positive left side on integer T is attained at
T_m=floor(8m ln2/(ln3-ln2)). The ratio is not an integer, by unique
factorization of powers of two and three. The exact rational intervals

    L_x=2 sum_(j=0)^79 ((x-1)/(x+1))^(2j+1)/(2j+1),
    L_x<ln(x)<H_x=L_x+2*((x-1)/(x+1))^161/
                         (161*(1-((x-1)/(x+1))^2))

for x=2,3 follow from the positive power series for the logarithm and its
geometric tail. The evidence checks every m=1,...,111457. At each m,
the lower and upper bounds for T_m have the same floor. For m<111457
the certified lower gap is at least m/68419308663. At m=111457 the
certified upper gap is strictly less than that threshold, with
T_m=1524296 and T_m+8m=2415952. This proves the stated lower bound and
the scalar passing control.

The finite certificate has this explicit reduction and complete domain;
it is not a sampled search for long cycles. The necessary inequality
still permits infinitely many aggregate lengths, since the least positive
gap is bounded above by ln(3/2), whereas its right side grows with m.
No ordinary closing at any permitted length follows.
