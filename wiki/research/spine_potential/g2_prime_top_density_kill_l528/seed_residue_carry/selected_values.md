---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/selected_values
title: Selected values, full content and the cost of primitive direction
desc: Exact selected-value duals and anchored asymptotic prices separate high binary precision from a useful cofinal image; accumulated forcing requires growing supports.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:40:00Z
---

# Selected values, full content and the cost of primitive direction

***

These author-recorded constructions refine the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/paid_support|fully paid original-source interface]].
They leave its cofinal H2 supplier open. Throughout, the original integer
n stays fixed; signed and quinary sources are controls.

## A selected-value norm

For T_(a,b), use z=(a-2)x+b and prefix pairs F_t(n)=2^t*z_t.
At a bank (T,S), set R_0j=z_(T+j), R_1j=z_(T+j+1),
E_j=z_(T+j+2), rho_j=2^(S-j), and Phi_j=rho_j*F_(T+j+2).
Then H(q)=sum rho_j*|q_j| and, with L=T+S+2,

$$ (\Phi q)_0n+(\Phi q)_1=2^LE(q). $$

On the real kernel of R, define

$$\beta=\max_{Rq=0,\ H(q)\le1}|E(q)|
 =\min_{\alpha,\gamma}\max_j
 \frac{|E_j-\alpha R_{0j}-\gamma R_{1j}|}{\rho_j}.$$

Linear-program duality gives the second expression. Splitting positive
and negative coordinates shows that an extreme maximizing circuit
uses at most rank(R)+1<=3 columns; proportional pairs and zero columns
are included. A rational circuit and matching dual certify each finite
value without a floating optimum.

For an actual integer history and E(q) nonzero, the odd part g_odd of
the raw image gcd divides E(q). Hence

$$H(q)\ge g_{\rm odd}2^{v_2(E(q))}/\beta.$$

On a formal real trace, E(q)=u/D may instead be rational. The price
bound must retain D and its valuation; no baseline precision L follows
merely from the formal row identity. On several banks aligned at
L_*=min L_i, the sum has selected value
sum 2^(L_i-L_*)E_i(q_i), bounded in absolute value by
sum 2^(L_i-L_*)beta_i*H_i. Odd content divides this total, not each
summand. Separate precision gains cannot be added.

At n=27,T=6,S=6, beta=413/8. Its maximizing circuit
q=(0,0,0,0,0,3,-2) has H=8, E=413, full image content 4 and quality
2048/78187. Maximizing selected value per price does not maximize
primitive image quality.

## Native content and independent image directions

For two independent image lifts u,v, write e_u=E(u), e_v=E(v),
d=gcd(e_u,e_v), p=a^(o_T), and e_*=lcm(d,p). Bezout gives q_* with
E(q_*)=e_*; every coefficient vector in this pair with that selected
value is

$$q(k)=q_*+k((e_v/d)u-(e_u/d)v).$$

Its direction is source-zero. The original price is convex and
piecewise linear, so floors and ceilings of coefficient zeros give
the exact integer minimum on this line. Requiring gcd(q_j)=1 prevents
a common scaling from masquerading as native content. Common coefficient
divisors divide a fixed nonzero two-column minor; unless a prime divides
both complete coefficient vectors, each relevant prime excludes at most
one parameter class. CRT leaves primitive parameters. Nearest primitive
integers on both sides of each price breakpoint give the constrained
minimum on that line. This is not a global bank optimum.

At n=27,T=6,S=6, the primitive coefficient vector
(-7,3,0,-37,0,10,28) has E=243, H=888, full content 1944,
primitive image (63,347), precision 11 and quality 1024/205.
The vector (81,-2,0,78,0,-81,-76) has E=1944, H=6110,
full content 486, primitive image (2547,-3233), precision 16 and
quality 16384/1445. The binary content is essential in both comparisons.

## Arbitrary precision is available on a fixed bank

Any rank-two integer image contains Delta*Z^2 for a nonzero determinant
Delta of two retained image vectors. Put N=|n|,
A_m=sign(n)*floor((2^m-1)/N), and B_m=2^m-n*A_m.
Then 1<=B_m<=N and the full primitive quality of this direction is

$$Q_m=\frac{N2^m}{2^m+(N-1)B_m}\longrightarrow N.$$

The common factor of A_m,B_m is a bounded power of two. Explicit
adjugate lifts therefore give arbitrarily large primitive precision,
with their original price paid. This conclusion does not use H2.

The literal anchor q_0=1 and prescribed native prefix content do not
remove this issue. [[theory/g2_divergence/L4708_anchored_precision_price/_index|L4708 supplies the exact affine selected-value progression, odd-content classes and asymptotic anchored price]].
Its leading coefficient is the rational norm

$$\kappa=\min\{H(q):Rq=0,\ q_0=0,
 \Phi q=(p2^L/n,0)\}.$$

When its hypotheses hold, the bounded-intercept images have optimal
leading price H=y*kappa+O(1). The leading constraint is q_0=0 because
the literal anchor 1 tends to zero after rescaling. The theorem's
constants depend on the bank. It gives no cofinal upper price bound.

At n=27,T=6,S=6, kappa=16157876/53217. A matching rational primal is
(0,0,0,1790780/53217,0,93181/53217,-22538/729); with rows
R_0,R_1,Phi_0/p,Phi_1/p a matching dual is
(-6428/177025,14632/177025,4039469/8073216,-446391/1495040).
For y=2^16 an anchored lift is
(1,-79,73,2205369,-97,114750,-2026082), with H=19902682,
full content 486, primitive image (19884105,77) and precision 29.
The finite rounding price is not asserted to be a global integer minimum.

There is also a genuine odd obstruction. At n=27,T=9,S=6,
y=183 modulo 413 and the normalized source-zero step is 9.
For r=16+174*j the selected unit is 585 and at most 195 of it can
enter odd content. The primitive evaluation retains odd factor 3,
so quality is at most 9. The periodicity follows from
2^174=1 modulo 413*9. At r=16 the primitive image (477218587,39)
has precision 32, full content 852930, and an anchored lift of price
98522607262. Other classes on this same bank permit odd defect one.

## Accumulated forcing requires longer supports

Write F_T=((a-2)p,U_T). A local word of length j has transformed
prefix (p_j,D_j), with recurrences

$$p_{j+1}=a^vp_j,\qquad D_{j+1}=a^vD_j+b(1-v)2^j.$$

Then F_(T+j)=p_j*F_T+(0,2^T*D_j). The constraints defining kappa force
sum rho_j*q_j*D_(j+2)=-U_T*2^(S+2)/(n*(a-2)). Consequently

$$\kappa\ge\frac{|U_T|2^{S+2}}
 {|n(a-2)|\max_{0\le j\le S}|D_{j+2}|}.$$

The maximum is nonzero under the rank and feasibility hypotheses.
For odd a>2 and b=+/-1, |U_T|>=|b|p and
|D_j|<=|b|(a^j-2^j)/(a-2), so

$$\kappa\ge\frac{p2^{S+2}}{|n|(a^{S+2}-2^{S+2})}.$$

Thus a uniform ceiling H<=C*y*2^S+O(1) for these images requires
S>=o_T-O_(n,C,a)(1). This necessary range holds on the signed and
quinary controls too. Actual ternary divergence makes o_T grow, but
does not supply the upper price or primitive direction required for L528.

At consecutive genuine depth-at-most-two source-27 anchors with S=6,
kappa/2^S is approximately 4.7441,9.7806,40.1532,261.3776,
32466.6760,124015.5706 at T=6,7,9,11,15,20. These are observations
on a complete convergent history, not a cofinal estimate. Longer banks
can lower price without producing quality beyond the fixed-source cap.

## Scope and the remaining link

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact evidence]]
checks 152 selected-value norms, 738 independent pair lines on 19 banks,
51 actual anchored-bank cases, and six cleared formal banks. Forty-two
actual cases and all six formal cases supply matching tangent norms;
six actual cases have no native-content anchored lift and three have
fixed selected value. All three formal fixtures use a prescribed real
start 3, which does not realize their parity tapes. Only the imposed
linear combination is integral; individual formal states are not.

The 48 norms and 288 main targets, plus the periodic defect tests at
r=16,190,364, retain original-source evaluation, the anchor, full gcd,
integer price and exact binary precision. Signed cycles and quinary
source 7 approach their own source caps. No control is excluded.

The open link remains an H2-dependent estimate on growing supports
that simultaneously supplies a useful primitive direction, nonzero
evaluation and precision after full content removal. Increasing r in
one bank cannot replace it. This is a whole-target gap, not a claimed
strictly weaker keystone or a closure of all certificate constructions.

The elementary source cap cannot itself close contradiction arguments.
For a k-period prefix of (110)^infinity, p=9^k, q=8^k and B=5(p-q),
so every integer source satisfies n=-5 modulo 8^k. If one positive n
realized every prefix, the nonzero form n+5 would have quality 8^k/6,
contradicting its fixed-source cap. Each finite prefix nevertheless has
the positive realizer 8^k-5 and endpoint 9^k-5. The infinite implication
retains one n; changing finite realizers is only a control. The 3x-1
positive cycle survives because its corresponding form n-5 vanishes.
This excludes a prescribed grammar, not general H2, and demonstrates
why the correct source bound is not a method-closure theorem.
