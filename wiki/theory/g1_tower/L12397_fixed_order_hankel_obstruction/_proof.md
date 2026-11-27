---
name: theory/g1_tower/L12397_fixed_order_hankel_obstruction/_proof
desc: A formal H1 clock defeats every fixed determinant order after complete content division.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12397_fixed_order_hankel_obstruction/_proof

***

Consider the single infinite word

product_(i>=1) O^(4i+8) E (O E)^i.                 (P12)

Here O and E are odd and even shortcut branches, alpha=log2(3/2),
and C=x0+1 at the first deep start. Their inverse branches2y and
(2y-1)/3 give nested binary residue classes, hence one fixed formal
point C2 and the prescribed odd normalized states.

Each deep run is followed by i shallow odd runs. Its deep-start scores
drop by12i+6, and every shallow or even position is dominated by the
next deep start. A pd offset r in the deep run obeys
r<=floor((12i+6)/5); hence its depth is at least(8i+34)/5. Thus (P12)
has literal formal H1. It is not a fixed positive integer counterexample.
It also has real-summable source deposits: the odd/even totals at stage i
are5i+8 and i+1, giving increasing real deficit
(5alpha-1)i+8alpha-1. This additional summability does not repair the
clock condition.
Within a stage the real deficit first increases across the deep run,
then decreases across the shallow pairs but ends above its initial
value. Its initial value is quadratic in the stage index. The i+1
deposits of that stage are therefore bounded by a constant times
(i+1)2^(-c0*i^2) for some c0>0, proving the stated summability.

At its deep starts let z_i=(x_i+1)/2^(4i+8). A complete stage gives

    z_(i+1)=a_i z_i+b_i,
    a_i=3^(5i+8)/2^(6i+13),
    b_i=[2-(3/2)(3/4)^i]/2^(4i+12),
    a_(i+1)/a_i=q=243/64.                             (P13)

The ratio is fixed with v2(q)=-6, and the forcing decays, but a_i is
unbounded. The original-prefix multiplier p_j now satisfies

    log2 p_j=(log2 q)j(j-1)/2+O(j).                   (P14)

For each fixed h>=2 let D_h=h(h-1)(4h-5)/6 and
M_(r,s)=z_(j+r+s)/g_(r+s), 0<=r,s<h. Its determinant is affine
in C and nonzero at the formal source. Now g_ell=q^binom(ell,2), so

    v2(det M)=3h(h-1)(h-2),
    T_j=3^(5D_h)det M=A_j C+B_j.                     (P15)

## Fixed-order obstruction

For every fixed h, write T_j=L_(j,h) z_j+T_(j,h).
Its local dyadic
coefficients have numerator and denominator bit lengths O_h(j), since
they are fixed-size determinants of the explicit powers in (P13).
Moreover q_j, the constant term of the original normalized state
z_j=p_j C+q_j, is a ternary unit for j>=2: every b_i is a ternary
unit and every a_i is divisible by3.

Consequently at C=0 every entry of M has ternary valuation
-5*binom(r+s,2). The unique minimum determinant term is now the
IDENTITY permutation (strict convexity maximizes the sum). Its value
is -5D_h. Thus B_j=3^(5D_h)det M(0) is a ternary unit. After clearing
dyadic denominators, the integer constant coefficient b_j' is not
divisible by3.

The coefficient a_j' is a dyadic clearing of L_(j,h)p_j, and the odd
numerator of p_j is a pure power of3. Therefore the full odd gcd of
(a_j',b_j') divides the numerator of L_(j,h) with its ternary factor
removed. In particular its logarithm is O_h(j); the original ternary
prefix, whose logarithm is quadratic in j, cannot be canceled as
content. When L_(j,h)!=0 its absolute value is at least2^-O_h(j).
Using (P14)--(P15), the resulting primitive affine margin is at most

    -(log2 q)j(j-1)/2+O_h(j).                         (P16)

If L_(j,h)=0, the form is constant and has no positive primitive
margin. Thus **no fixed h in this determinant family supplies
unbounded paid gain on (P12)**, even after the strongest full content
division. This is the exact failure of extending the bounded-clock
proof by choosing an arbitrarily large but fixed determinant order.
It is not a barrier to other complete contacts or to h growing with j.

For clarity, p_1=2^-12, q_1=0 and z_j=p_j C+q_j throughout. The
affineness follows directly by writing z_(j+ell)=P_ell z_j+R_ell,
P_ell=a_j^ell q^binom(ell,2). After dividing by g_ell the coefficient
matrix of z_j is the rank-one matrix (a_j^(r+s)). The binary valuation
sequence6*binom(ell,2) is strictly convex, so the unique minimal
permutation is the reverse one. This proves (P15) without assuming
the bounded-multiplier estimate used for the balanced family.

The original integer form after dyadic clearing has margin
v2(aC2+b)-v2(gcd(a,b))-bit_length((|a|+|b|)/gcd(a,b)). Its upper
bound follows from the exact determinant valuation, |L_(j,h)|>=2^-O_h(j)
when nonzero, (P14), and the O_h(j) odd-content bound. If L_(j,h)=0,
primitive division leaves a nonzero constant, so the margin is at most0.
The constants may depend on h: there is no conclusion for h growing with j.

**Verification record.** Author-recorded complete proof. Exact tests at
j=10,20,40,80 and h=2,3,4,6,8,12 check the entire original forms,
their contents and joint contact lifts. These tests do not assert that
all growing-order constructions fail. The balanced-family comparison is
[[theory/g1_tower/L12396_balanced_affine_hankel_supplier/_index|L12396's bounded-multiplier supplier]],
not a premise about this different word.
