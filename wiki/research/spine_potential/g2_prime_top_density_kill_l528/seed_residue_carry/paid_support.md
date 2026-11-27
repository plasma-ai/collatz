---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/paid_support
title: Paid support, image multiples and boundary circuits
desc: Exact dual norms and affine content progressions price full original-source lifts; cheap support growth alone does not supply primitive image quality.
tags: []
sources: []
created: 2026-10-27T17:11:09Z
updated: 2026-10-27T17:11:09Z
---

# Paid support, image multiples and boundary circuits

***

This construction retains one original positive integer n, both literal
value constraints, the complete image lattice, and the original coefficient
price. All results are author-recorded. No signed image region is identified
with the Abel partial-sum cone, and no cofinal H2 supplier is asserted.

## Literal banks and the effective support

For the map with odd a and b, put z=(a-2)x+b. Its two branches are
z'=az/2 for odd x and z'=(z+b)/2 for even x. Let F_t be the full
original-n affine pair satisfying F_t(n)=2^t z_t. At a bank starting at T,
with columns j=0,...,S, take

$$R_{0j}=z_{T+j},\quad R_{1j}=z_{T+1+j},\quad
\Phi_j=2^{S-j}F_{T+2+j},\quad H(q)=\sum_j2^{S-j}|q_j|.$$

The domain is the complete integer kernel Rq=0. The selected evaluation is

$$\Phi(q)(n)=2^{T+S+2}\sum_jq_jz_{T+2+j}.$$

All image heights below refer to original-n coordinates. Removing the full
gcd, including its power of two, is mandatory. An odd raw leading
coefficient is a useful restricted class: it is equivalent to q_S odd,
and its content is odd. The final section keeps circuits outside this class.

If H(q)<=U and 2^(S-j)>U, then q_j=0, by integrality. Thus only the last
floor(log_2 U)+1 columns can be active; q0!=0 costs at least 2^S.
If q0,...,q_(j0-1) vanish, the same vector is exactly a bank beginning at
T+j0 with support S-j0. Its weights, original-prefix image and baseline
T+S+2 are unchanged. Retaining the original source does not require q0=1;
that is a separate diagnostic imposed only where stated.

## The quotient price and the complete multiple cutoff

For a primitive target W=(A,B) in the real image, define

$$\lambda(W)=\min_{Ru=0,\ \Phi u=W}\sum_j\rho_j|u_j|,
\qquad \rho_j=2^{S-j}.$$

This is positive for nonzero W. Stack R and Phi into C. A real vector d
with |(d^t C)_j|<=rho_j proves
H(u)>=d^t(0,0,A,B). A feasible u and d with equal objective certify the
norm exactly. In rank four a minimizing basic solution uses at most four
columns: split u into positive and negative parts and take an extreme
point of the weighted linear program. The evidence retains exact rational
primal and dual certificates, not approximate optimizer values.

Suppose the full image lattice has row HNF
(alpha,beta),(0,gamma). The least positive integer multiple of W in it is

$$g_0=\operatorname{lcm}\left(
\operatorname{den}(A/\alpha),
\operatorname{den}((B-\beta A/\alpha)/\gamma)\right).$$

Indeed these are exactly W's coordinates in the lattice basis. All integer
image multiples are g=g0*m. Since W is primitive, g is their full content.
Every lift satisfies H(q)>=g*lambda(W), so a known lift of price U reduces
the complete search for a cheaper lift to

$$1\le m\le\left\lfloor\frac{U}{g_0\lambda(W)}\right\rfloor. \tag{1}$$

In the odd-leading class, A and g0 are odd and m is restricted to positive
odd integers. In the general class m can be any positive integer, and
precision is always v2(nA+B) after full content removal. An odd-local
image description alone does not pay this cost.

Fixing q0=1 can impose another phase. In the odd class write g=2k+1 and
solve the integer affine system in (q,k). If p is one solution and K_i a
complete homogeneous basis, all allowed k are
p_k+gcd_i((K_i)_k)Z. Hence the allowed odd contents form an exact affine
progression. A zero gcd means one fixed content. For unrestricted g use
the projection to g itself. This is a necessary and sufficient arithmetic
description, not a genericity assertion. Together with (1), it gives a
finite paid search. HNF constructs the full preimages; basis reduction
only improves a witness and confers no minimum claim on its own.

## Exact finite tests

The literal source-27 bank at T=6 extends the
[[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/priced_bank|four-column price polygon]].
The following targets all retain the same source 27. The lower bound is
ceil(g0*lambda); the displayed integer minima are separately checked by
excluding a cheaper lift in every content stratum permitted by (1).

| S | Primitive W | g0 | Lower price | Free minimum | q0=1 minimum |
| --- | --- | --- | --- | --- | --- |
| 3 | (75,23) | 156735 | 55163 | 55163 | impossible |
| 4 | (151,19) | 470205 | 162675 | 163399 | impossible |
| 5 | (303,11) | 3645 | 2523 | 2659 | 295535 |
| 6 | (605,49) | 2187 | 2593 | 2833 | 6935 |
| 7 | (1213,17) | 2187 | 1862 | 3263 | unresolved; upper 10667 |
| 8 | (2427,7) | 729 | 454 | unresolved; upper 2593 | 2593 |

At S=5, anchoring requires g=426465 mod 532170, so the first positive
content is 117*g0. At S=6 and S=7 it requires only g=2187 mod 4374;
at S=8 the progression is g=729 mod 1458.

For S=6, lambda=2839067/2394765. Exact witnesses are

```text
free: q=(0,19,73,68,-97,16,-93), H=2833;
anchored: q=(1,113,73,-204,-97,15,37), H=6935.
```

Both have full content 2187 and primitive target (605,49). At either price
ceiling, (1) permits only that content.

The least permitted odd multiple is not necessarily the cheapest integer
lift. At S=8 with q0=1, content 729 has no lift of price at most 3543;
content 2187 has minimum price 3543. Yet content 3645 admits

```text
q=(1,0,0,-3,0,248,-15,0,-197), H=2593,
```

the global anchored minimum for the same primitive target (2427,7).
The unanchored global minimum remains unresolved; 2593 is only an
upper bound in that unrestricted case.

These target-dependent prices should not be confused with the separate
small-price witnesses

```text
S=6: q=(-1,0,0,-1,0,1,1), H=75,
     full content 3, primitive image (-5103,6709), precision 17;
S=7: q=(1,2,-2,4,-3,-1,-6,5), H=429,
     full content 3, primitive image (9477,6265), precision 18.
```

Their qualities are 32768/2953 and 131072/7871, respectively. They are
finite witnesses, not global optima or an infinite supplier.

Thirteen banks through S=16 retain exact norm certificates and full-content
witnesses, including source 27 at T=20, source 1410123943, the positive
3x-1 cycle starting at 5 and a finite quinary source-7 window. The latter
has free minimum 74822300667 and anchored minimum 673368975187, with the
anchor first admitting the ninth odd multiple of g0. The signed-cycle
target (51,1) has minima 249 and 297. No quinary divergence is asserted.
The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|shared evidence]]
reconstructs all matrices from actual prefixes and verifies the held
certificates in `assets/paid_support.json`.

Choosing test targets from the original source cannot itself produce a
contradiction. If q=2^M>n, A is the largest odd integer at most q/n and
B=q-nA, then 0<=B<2n and q/(A+B) tends to n at fixed n. Pricing these
directions tests the lift; their quality is bounded by construction.

## A depth-only price obstruction and its repair

The [[theory/g2_divergence/L4707_shallow_support_price/_index|complete halving-family theorem]]
shows that globally pd depth-one sources can require unbounded prices at
fixed short support. A general control formula includes both signs and
the five-map. Let n=(2^(k+1)-b)/a be positive odd, R=2^k,
z=(a-2)n+b, K=(a-1)n+b and D=2^(k-S), with 2<=S<=k. The first
step is R, followed by halving to 1. The two value constraints imply

$$b\sum q_j=-(a-2)Kq_0,\qquad
D\sum\rho_jq_j=Kq_0.$$

In the genuine class q_S odd, K is odd and v2(q0)=k-S. Consequently

$$H\ge R+(a-1)|z|D.$$

With F=K-R and G=-(a-1)zD/b, the three coefficients
q0=D, q_(S-1)=F-G, q_S=2G-F give an exact lift of price at most
R+3|F|+4|G|. At S=k, q0=1 and this is O_a(2^S). This is a tested
logarithmic-support repair, not a prohibition on longer windows.

For a=3,b=1 choose odd k; for a=3,b=-1 choose even k; for a=5,b=1
choose k=3 mod 4. These complete histories have initial globally pd depths
one, two and two, respectively. They converge to their respective cycles.
The evidence checks 347 cases over all intermediate supports.

The ternary repair has H=(22R+19)/3 but primitive quality at most 3240/R,
tending to zero. Thus bounded normalized coefficient cost does not by
itself supply a useful direction or full image content. The remaining
estimate must control price and primitive height jointly.

## Cheap delayed circuits outside the odd-leading class

Let C denote the x-even branch and E the x-odd branch. On an actual
C^(d+1)E word starting at T, d>=2, q=(1,-3,2) with weights (4,2,1)
has price 12 and annihilates all d initial value rows. It is the
annihilator of an affine geometric sequence with ratio 1/2. At t=T+d,
its raw original-source image is exactly

$$4F_t-6F_{t+1}+2F_{t+2}
=2(a-1)F_t+(0,2(a-3)b2^t). \tag{2}$$

Indeed F_(t+1)=F_t+(0,b2^t), and F_(t+2)=aF_(t+1). For a=3, either
sign, (2) is 4F_t. The selected value is z_t, which is odd. Full content
is 4*gcd(F_t), so the baseline t+2 loses exactly two bits and leaves
precision t. The primitive direction is exactly the ordinary prefix
direction. This circuit alone creates no new ternary direction, although
discarding it before analyzing combinations would be unjustified.

The even-content extension of (1) exactly prices this rank-one case:
g0=4*gcd(F_t) and lambda=12/g0. For a=5 the extra constant in (2)
survives. There are 170 exact actual-circuit checks, delays through 23,
including 65 ternary and 105 quinary cases. Full content and binary losses
are charged in each case.

## Open cofinal estimate

Availability of images, paid integer realization, and primitive quality are
separate obligations. Actual ternary divergence and H2 must still force
cofinally nonzero original-n images with
M-log_2(|A|+|B|) tending to infinity. The fixed-source bound then gives
the contradiction; none of the preceding finite constructions provides
that implication.

The concrete continuation is a directional estimate for the quotient price
ball across growing supports, retaining the original modular phase,
anchor progressions when imposed, real-face conditions when used, and
every binary-content stratum. Its components have explicit first tests.
The cost-only repair, odd-index improvement and source-selected target
table are each insufficient for the stated reason. The entire cofinal
estimate remains a whole-target gap, not a strictly weaker keystone.
