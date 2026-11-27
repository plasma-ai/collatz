---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/image_count
title: Exact counts of original-source images
desc: Euclidean floor sums minimize image height in a certified cone wedge; source transport, the next-bit split and fixed-source caps isolate the missing infinite arithmetic input.
tags: []
sources: []
created: 2026-10-27T15:31:26Z
updated: 2026-10-27T17:19:46Z
---

# Exact counts of original-source images

***

This construction advances the small-image step of the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/_index|seed-residue sketch]].
Every minimum below is over a specified inner wedge, not the whole
projected cone. All mathematical conclusions are author-recorded.

## Image lattice and a certified wedge

Use the saturated finite kernel, original-prefix pullback and common
integer image map from
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/integral_cone|the integral-cone construction]].
Let the rank-two image have row Hermite basis
`(h11,h12),(0,h22)`, with h11 odd. Put

$$N=v_2(h_{22}),\qquad q=2^N,\qquad
R=-h_{12}h_{11}^{-1}\pmod q.$$

An integer pair (A,B) has an odd-denominator preimage precisely when

$$R A+B\equiv0\pmod q. \tag{1}$$

Indeed its basis coordinates are `A/h11` and
`(B-h12*A/h11)/h22`; the first has odd denominator, and (1) is exactly
the condition for the second. Retain N separately from the uniform
binary precision M of the endpoint identity: N can exceed M.

Two positive first-coordinate images with relative-interior preimages in
the same cone face certify every slope between them. Divide each preimage
by its first image coordinate; convex combinations then have image
`(1,s)`, for `l<=s<=h`. This gives an inner wedge

$$A>0,\qquad l A\le B\le h A,\qquad 0\le l<h.$$

The retained inputs are the two endpoint polynomials themselves. Their
cancellation equations and partial sums establish the real preimage
claim; no optimization solver's status is a premise.

## Exact counting and minimization

Let C(H;l,h,R,q) count integer pairs in this wedge satisfying (1) and
`A+B<=H`. Define

$$S(n;m,a,b)=\sum_{A=1}^n\left\lfloor\frac{aA+b}{m}\right\rfloor.$$

Write l=ln/ld and h=hn/hd in lowest terms, and put
`J=floor(H/(1+l))`, `I=min(J,floor(H/(1+h)))`. Then

$$\begin{aligned}
C(H)={}&S(I;q h_d,Rh_d+h_n,0)\\
 &+S(J;q,R-1,H)-S(I;q,R-1,H)\\
 &-S(J;q l_d,Rl_d+l_n,-1). \tag{2}
\end{aligned}$$

To prove this, write `B=qk-RA`. For each A, the upper bound on k is
the floor of `(RA+min(hA,H-A))/q`. The count's lower subtraction is
the floor of `(RA+ceil(lA)-1)/q`, which equals
`floor(((Rld+ln)A-1)/(qld))`. The upper boundary changes at I.
Summing gives (2), including both boundary lines.

Euclidean reciprocity evaluates each floor sum exactly, allowing negative
a and b after quotient extraction. Binary search in H finds the minimum
height. A second search restricting the A range recovers a pair. A retained
candidate at height H is certified globally in this wedge by
`C(H-1)=0<C(H)`. A positive rational wedge always contains a point of the
finite-index congruence lattice, so the initial doubling search terminates.

Once the target is selected,
[[theory/g2_divergence/L4703_odd_denominator_cone_lifting/_index|L4703 lifts its compatible real and odd-local preimages]].
Removing the full target gcd g costs v2(g) bits from the common M. A
particular polynomial may have more precision than this guaranteed value.

The six retained finite instances give:

| Word | Blocks | Common M | Image N | Primitive precision | Surplus, approximately |
| --- | ---: | ---: | ---: | ---: | ---: |
| First explicit depth-two/three word | 20 | 139 | 139 | 139 | 62.159 |
| Second explicit depth-two/three word | 32 | 223 | 223 | 223 | 97.114 |
| Thue--Morse depth-two/three word | 32 | 224 | 226 | 224 | 100.406 |
| Square-band word, after its first 42 bits | 20 | 4660 | 4660 | 4661 | 2283.496 |
| Actual source 1410123943 | 20 | 199 | 199 | 198 | 28.888 |
| Actual five-map source 7 | 32 | 320 | 320 | 319 | 2.310 |

Surplus means primitive precision minus the base-two logarithm of the
primitive image's positive coordinate sum. Explicit words, endpoint
polynomials, lifted polynomials and minimum pairs are held in
`evidence/assets/image_wedges.json`. The
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|evidence entry point recomputes every certificate and the two height counts]].
These are finite certificates; they give no cofinal supplier from actual H2.

## Why area and persistence do not suffice

Fix a positive integer n, phase R=n modulo q, wedge [0,1], and
`H=floor(q/(2(n+1)))`. Each candidate satisfies
`0<nA+B<=nH<q`, so C(H)=0. Yet the wedge triangle has area H^2/4,
and area divided by index q tends to infinity. A symmetric difference
body can instead detect the short source-zero vector (1,-n).

More exactly, for fixed n>1 and fixed 0<=l<h, for all sufficiently large q
the minimum in the source congruence lattice is

$$A_0=\left\lfloor\frac q{n+l}\right\rfloor,\quad
B_0=q-nA_0,\quad H_0=q-(n-1)A_0. \tag{3}$$

This first-level point eventually meets the upper wedge boundary. At
congruence level `nA+B=kq`, height is at least
`kq(1+l)/(n+l)`. Levels k>=2 are therefore more expensive than (3)
once q is large. Consequently
`H_min/q -> (1+l)/(n+l)`. For n=1, a feasible first-level point has
height q. Formula (3) exactly agrees with both retained actual-source minima.

For q=2^N, N>=1, remove pairs with binary content by

$$C_{\rm odd}(H;R,q)=C(H;R,q)-C(\lfloor H/2\rfloor;R\bmod(q/2),q/2).$$

The wedge parameters are unchanged. This counts precisely the pairs with
odd A: if A is even, the congruence forces B even. Such a pair survives
exactly one of the next residue bits, giving

$$C_{\rm odd}(H;R,q)=C_{\rm odd}(H;R,2q)+C_{\rm odd}(H;R+q,2q). \tag{4}$$

Indeed if `RA+B=qk`, exactly one of k and k+A is even. This partition
does not say which branch an ordinary source takes. For source 3, q=8,
wedge [4,6], H=6, the sole pair is (1,5). It survives at R=11 modulo 16
and disappears at the actual zero-bit lift R=3. Source 3 has a complete
bounded positive history. A proof of infinite nonstabilization must use
divergence, beyond the local count identity.

## Transport retains the original source cost

Suppose an actual prefix satisfies `q0*x=a0*n+b0`, q0=2^t, a0 odd.
Put P0=a0/q0 and S0=b0/a0. The local pair (u,v) pulls back to

$$ (A,B)=(a_0u,b_0u+q_0v). \tag{5}$$

Local precision N becomes N+t before full gcd removal. Conversely an
original pair with `An+B` divisible by 2^(N+t) has odd-local inverse

$$u=A/a_0,\qquad v=(B-b_0A/a_0)/q_0.$$

The source equation shows that v has odd denominator and that
`ux+v` is divisible by 2^N in the odd-local ring. Thus source transport
does not supply a second independent congruence.

The local wedge becomes
`S0+l/P0<=B/A<=S0+h/P0`. Its correct raw height is
`A+B=(a0+b0)u+q0v`, and

$$\frac{2^{N+t}}{A+B}
=\frac{2^N}{P_0(1+S_0)u+v}. \tag{6}$$

Local growth of x reappears in this denominator; it cannot be counted as
free original-source gain.

For a primitive positive original image of precision M and slope B/A>=s>=0,
ordinary positive-source integrality gives the sharper cap

$$\frac{2^M}{A+B}\le\frac{n+B/A}{1+B/A}\le\frac{n+s}{1+s}. \tag{7}$$

The final inequality uses n>=1. In the Abel cone, s can be the full
original-source normalized forcing at the earliest endpoint r-p. This
follows from
[[theory/g2_divergence/L4701_finite_abel_carry_certificate/_index|L4701's positive partial-sum identity]].
Formally, if S and these earliest endpoints tend to infinity, the surplus
cap tends to zero. On an actual divergent positive ternary orbit this case
is excluded by [[theory/g2_divergence/L4706_drop_charged_occupancy/_index|reciprocal summability]].
Its S-convergent tail satisfies the fixed-ratio good-window condition
eventually everywhere. The required infinite image supplier is still open.

The open step is to couple (2), (4) and changing cone faces to actual ternary
forcing at shallow returns of one divergent source. The five-map certificates
and all fixed positive histories obey (7); signed cycles remain compatible
with the algebra because the positive-source nonvanishing conclusion does
not apply to their negative counterparts.
