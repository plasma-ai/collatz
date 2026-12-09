---
name: theory/models_computation/moving_height_blocks/L11478_residue_reference_bound/_proof
desc: |
  Complete parity averaging bounds the residue reference at every height and pays a growing bank of Fourier frequencies.
tags: []
sources: []
created: 2026-10-29T03:40:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L11478_residue_reference_bound/_proof

***

## Definition of the reference

Fix sigma in {1,-1}. Let T(n)=(3n+sigma)/2 for odd n and n/2 for
even n. For an odd positive y, B(y) iterates the accelerated odd map
until the sum D of valuations first exceeds floor(log2 y), or until 1
is reached. Set B(1)=1 with odd count u=0 and D=0.

For h>=1 and 1<=k<=h put P=3^k, N_k=binom(h-1,k-1), and
W_0=2^(h-1). For P<=z<2P define

    e=z mod 2, m=3z+sigma if e=1 and m=z otherwise,
    v=v2(m), y=m/2^v,
    (u,D)=the odd count and valuation sum of the block from y,
    F_(h,k)(z)=1[y>=2^h z/P] sqrt(3^(k+e+u)/2^(h+v+D)),
    R(h)=sum_(k=1)^h (N_k/P) sum_(z=P)^(2P-1) F_(h,k)(z).

Every reference endpoint is an actual positive integer. The average over
z is deliberately defined; it is not asserted to describe the conditional
distribution of any actual second block. Put

    lambda=(1+sqrt(3))/(2sqrt(2)), rho=29/30, a=3267/3500.

We prove R(h)<(9/2)W_0 a^h, for both signs and every h>=1.

## Exact source interpretation

For 0<=s<2^h, let k be the number of odd terms in the first h shortcut
steps. Induction gives, for 0<=i<=h and b>=0,

    T^i(s+2^h b)=T^i(s)+b 3^(k_i(s)) 2^(h-i).

In particular the parities agree before time h. A second induction gives
0<=T^h(s)<3^k: lifting s by 2^h gives a value below 2*3^k before the
next step; an even step yields at most 3^k-1, and an odd step at most
3^(k+1)-1. The zero source is harmless and stays zero.

Thus for an odd original x=2^h+s,

    T^h(x)=P+r, r=T^h(s) in [0,P),
    2^h r=P s+sigma C,

where C is the positive word carry, updated by C'=3C+2^i on an odd
step at position i. The first raw block has t=k+e, A=h+v, and endpoint
y as defined above. Raw means that the clock continues through 1 if
necessary; actual first survivors never require that continuation.

Each forced-odd parity word of length h has exactly one odd source residue
modulo 2^h. There are N_k such words of count k. Their residues r define
a multiset measure mu_(h,k) of total mass N_k on Z/P. Multiplicity must
be kept; distinct words need not give distinct r.

These statements use the actual representative s in [0,2^h). A 2-adic
source alone has no corresponding archimedean interval. Different lifts
are not successive blocks of one original.

## Bound the remaining odd steps

Set L=ceil(log2 P). Since P is an odd power of 3 greater than 1,
2^(L-1)<P<2^L. For the reference tail followed by the block from y put
n=v+D. If y>1, the final valuation D exceeds floor(log2 y), including
when the orbit reaches 1: every odd update has 3w+sigma>=2w, so absorption
after u>=1 odd updates forces 2^D>=2^u y>y. Consequently

    n>v+floor(log2 y)=floor(log2 m)>=L-1.

If y=1 already, m=2^v>2^(L-1), again giving n>=L.

All odd starts in the second block occur at composite shortcut times at
most v+floor(log2 y)=floor(log2 m). Since m<6P<2^(L+3), this is at most
L+2. The initial tail has at most one odd start, at time zero. Consequently
at most three odd steps occur at times L or later. If K_L(z) counts the
odd steps in the first L shortcut steps, then

    g(z):=sqrt(3^(e+u)/2^(v+D))
      <= (3/2)^(3/2) sqrt(3^K_L(z)/2^L).             (1)

Every other remaining step is even and decreases this homogeneous weight.
The proposed duration overshoot bound of two is false: z=31 gives y=47,
first tail valuation 1, and second valuations (1,1,1,2,2), hence duration
8 although floor(log2 z)=4. Inequality (1) uses odd starts, not duration.

## Complete parity averaging

The P consecutive integers in [P,2P) occupy distinct residues modulo 2^L.
The parity-word bijection on a complete residue system (the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only) gives

    sum_(z=P)^(2P-1) sqrt(3^K_L(z)/2^L) <= 2^L lambda^L.

With d=L-log2 P in (0,1) and 1<2lambda<2, (1) yields

    P^-1 sum_z g(z)
      <= (3/2)^(3/2) (2lambda)^d lambda^(k log2 3)
      < 2lambda (3/2)^(3/2) lambda^(k log2 3).

Drop the survival guard only in this positive reference sum. Put

    b=sqrt(3)lambda^(log2 3), mu=(1+b)/(2sqrt(2)),
    C_0=2lambda (3/2)^(3/2) * 2b/(1+b).

The binomial identity sum_k binom(h-1,k-1)b^k=b(1+b)^(h-1)
then gives R(h)<C_0 W_0 mu^h. Exact rational comparisons are

    lambda<483/500,
    log2 3>19/12, since 3^12>2^19,
    b<41/25, since 3^6(483/500)^19<(41/25)^12,
    sqrt(2)>140/99, (3/2)^(3/2)<147/80.

Thus

    mu<3267/3500<841/900=rho^2,
    C_0<970347/220000<9/2.

This proves the stated all-height bound. The finite suffix checks support
the proof but are not an extrapolation premise.

## Corollary: a growing frequency bank

Write F(r)=F_(h,k)(P+r) and use the same Fourier sign convention for mu
and F. Positivity gives, at every frequency a modulo P,

    abs(mu_hat(a) conjugate(F_hat(a))/P)
      <= (N_k/P) sum_r F(r)=R_k.

Any bank J_(h,k) of at most h frequencies in each fibre therefore costs
at most h R(h), in total absolute contribution, including frequency zero.
For r_0=a/rho^2=29403/29435, exact integer exponentiation verifies

    9*12000*r_0^12000<1, r_0*(12001/12000)<1.

Since h*r_0^h decreases for h>=12000, the total bank cost is strictly
less than (1/2)W_0 rho^(2h) on that unbounded range.

For example set c=min(k,3), D=floor(h/216)-2, and take

    J_(h,k)={j*3^(k-c)+l*2^(h-d) mod P:
               0<=j<3^c, 0<=d<=D, -4<=l<=4}.

Its cardinality is at most 27[1+8(D+1)]=216D+243<=h. It contains zero,
the two dyadic primitive resonances, low ternary conductors, and the
specified translates. The complement remains unpaid.

## Scope and controls

The estimate holds for 3x-1 as well as 3x+1, so it cannot by itself
exclude the positive 3x-1 cycles. For multiplier 5 the analogous parity
factor (1+sqrt(5))/(2sqrt(2)) exceeds 1; the decay proof does not carry
over. The exact source/carry identities do carry over, and their retained
controls include 3x-1 sources 5 and 17 and 5x+1 sources 13,17,27.

No bound on the native signed complement, HIGH, OH, CORE2, relative
weighted iteration, D16, or convergence is asserted. The
[[research/moving_height_block_potential/source_carry_phase/reference|native reference pairing]]
states the missing input with the original source retained.
