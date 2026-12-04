---
name: theory/g0_cycles/L8568_mixed_window_gap_decay/_proof
desc: "Qualified real-linear-form forcing for narrow mixed windows, retaining the closing defect."
tags: []
sources: []
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:10:00Z
---

# theory/g0_cycles/L8568_mixed_window_gap_decay/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/conventions|the literal PS law, canonical recipes, actual normalization and retained-constant conventions]]. Every probabilistic statement includes recipe realization in its event; no conditioning on actual heights or branches preserves the product law.

The proof uses [[theory/g0_cycles/L8560_global_canonical_content/_index|L8560 supplies its stated input]], [[theory/g0_cycles/L8561_actual_canonical_prime_tails/_index|L8561 supplies its stated input]].

**Peak-arc constants.** For a two-window support, let x be the first
active climb row and y the first active descent/closing row. Unroll forward
from x through the peak: Z=R_X*x_x+C_X with R_X=sum_t w_t P_(x,t) and
|C_X|<=u_max*2^(2W+14). Proof: L2320's peak-arc transfer bound
0<=b<=512(1+R) and the climb-window bound O_(x,t)<=35P_(x,t)+1, with
P_(x,t)<=2^(W+1) by (PC) and at most six active rows. The valley unrolling, forward from y through
row K=0 to the climb window, has
Z=R'_Y*x_y+C'_Y with |C'_Y|<=u_max*2^(H-h+2W+8). The difference between the
two constants is why only the peak reference gives H-scale forcing.

**Premise LF3** (L2320 section 1, its imported Matveev Corollary 2.3
consequence, used exactly as stated there). For positive rational R, q>=1,
0<=S<=6q and R*3^q*2^(-S)!=1: |1-R*3^q*2^(-S)|>=exp[-C(1+Hrat(R))log(q+2)],
Hrat(R)=log max(num R, den R). Both uses below have this form, because the
peak and valley arcs are literal row arcs with exponent sum between their row
count and six times it, and the normalizations stay inside R. This is a qualified imported premise; its source proof is not reconstructed here.

**Claim MX-F (forcing; author, conditional on LF3).** For a nonalias close
two-window gap put sigma_w=S_X+S_Y<=120W+1210 (window exponent sums) and
lambda=|s1-s2|ln2+|t1-t2|ln3, an upper bound for Hrat(|u1/u2|). Then both of the following hold:

    (P) s+alpha*t >= H - sigma_w - 3W - C1(W+10+lambda)log(K+2) - 17,
    (V) s+alpha*t >= h - sigma_w - 3W - C1(W+10+lambda)log(H+12) - 11.

Proof of (P). A close gap gives |R_X|<=(|C_X|+2)/x_x<=2^(2W+15-H). Write
R_X=a+U*b, with a and b the X- and Y-local sums referenced at x and y, and
U=P_(x,y). Both are nonzero only if both windows are active. Then
a in (2^(S_X+s)3^t)^(-1)Z and b in (2^(S_Y+s)3^t)^(-1)Z, and U>=2^(-W-2) by (PC).
If a=0 or b=0, |R_X|>=2^(-sigma_w-s-alpha*t-W-2) directly. Otherwise let
R=-b/a. If RU<=0, RU<1/2 or RU>2, |a+Ub|>=max(|a|,U|b|)/2. If RU lies in
[1/2,2], apply LF3 with q=y-x<=K and S=A_y-A_x in [q,6q]. With nu=u2/u1, write
a=u1(a1-nu*a2) and b=u1(b1-nu*b2), where a_i, b_i are the local sums of T_i;
their cleared integers have at most 123W+1220 bits. So
Hrat(R)<=(250W+2500)ln2+lambda. RU=1 would make R_X=0, an alias, which
is excluded. Hence |R_X|>=2^(-sigma_w-s-alpha*t-W-2)exp[-C(W+10+lambda)log(K+2)];
compare. (V) is identical on the valley arc, using x_y>=2^H, |R'_Y|<=2^(2W+9-h)
and a valley-arc length of at most 16(H+10). QED.

The case analysis needs no dominance assumption. A large lambda only
raises the needed height, and the tail pays for it: lambda/ln2<=2*max(s_i,alpha*t_i).


## Actual-branch forcing and the probability sum

For MX, LF3 gives, for an absolute A depending on its stated constant,

    2mu>=H-A(W+10)-A(W+10+mu)log(K+2),
    2mu>=h-A(W+10)-A(W+10+mu)log(H+12),

where mu=max(s1,s2,alpha*t1,alpha*t2). Direct rearrangement forces
mu>=cH/log(K+2), respectively ch/log(H+12), when the width plus its
constant is a sufficiently small multiple of that scale. No branch
enumeration is needed. Exceptional carriers are removed by L8560;
L2328 with a sufficiently small width constant, or L8561, charges one
prime of one form. The high sum is bounded by
sum_(H>(log K)^2) poly(H)*exp(-cH/log K), tending to zero. Below that
cutoff, polynomially many log K recipes are dominated by
exp(-ch/log log K), since h>=log2 K-O(1). These estimates prove the stated mixed-window limit under exactly LF3. No usable numerical range for the small width constant is asserted.

## Verification and limits

This is an author-recorded argument. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/canonical_gaps/content_tails/global_tails/evidence/_index|exact finite checks]] validate their declared finite domains only. No finite pass proves the probability limits, the external premises, or L526.
