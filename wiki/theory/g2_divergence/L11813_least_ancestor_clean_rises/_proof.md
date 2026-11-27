---
name: theory/g2_divergence/L11813_least_ancestor_clean_rises/_proof
title: "Proof of unbounded clean rises"
desc: "Least-target minimality, an exact odd-run family, full pd endpoints and the changing-source limit."
tags: []
sources: []
created: "2026-10-29T13:11:24Z"
updated: 2026-10-29T13:17:59Z
---

# Proof of unbounded clean rises

***

Use T(x)=(3x+1)/2 for odd x and T(x)=x/2 for even x, with d(x)=v2(x+1) and D(x)=sup_{j>=0}(3d(T^j(x))-2j).

## Least-target ancestors

Let

    nu(r)=min {m>=1 : T^L(m)=r for some L>=0},

and let t be its first hitting time of r. No smaller positive integer reaches
any T^s(nu(r)) for 0<=s<=t; otherwise it also reaches r. The prefix stays
at least nu(r), since a smaller intermediate value would itself reach r.

This is all inverse lengths and all odd/run counts. It holds for any
deterministic positive integer map. nu(r) is an ordinary integer defined
by well-ordering; an effective procedure deciding the least ancestor is not
claimed. There is always a witness ancestor r itself, and below we give a
much smaller upper bound.

## The positive-three family

For a>=2 set

    e_a=3^(a-1),  r_a=2^e_a,
    U_a=(r_a+1)/3^a,  u_a=2^a U_a-1.

The exact valuation v3(2^(3^(a-1))+1)=a makes U_a an odd integer. An
elementary induction proves it: if z=-1+3^a h with 3 not dividing h, then

    z^3+1=3^(a+1) h (1-3^a h+3^(2a-1)h^2),

and the last factor is a unit. Start with z=2 at a=1.

Every step in the following identity is literal:

    T^j(u_a)=3^j 2^(a-j) U_a-1,   0<=j<=a.

The inputs for j<a are odd, and T^a(u_a)=r_a. Moreover

    0<u_a=(2/3)^a r_a-(1-(2/3)^a)<(2/3)^a r_a.

Put n_a=nu(r_a). Then n_a<=u_a and r_a/n_a>(3/2)^a. Its prefix to
r_a has no smaller-original ancestor at any clock and never descends
below n_a, by the least-target-ancestor lemma.

The future of r_a is a power-of-two chain to the (1,2) cycle. Its current
depth is zero. Until one, all depths are zero; the first positive-depth
term is 3-2e_a<=0, and later copies only decrease. Hence D(r_a)=0:
this is genuine full-future pd. Every n_a converges because it reaches r_a.

For any b choose a with (3/2)^a>2^b. The first crossing of 2^b n_a occurs
before or at r_a and is clean through its crossing clock. Therefore
**For every fixed b, reaching 2^b*n before descent need not acquire a smaller join.** The stronger claim that a
non-descending prefix reaching a full shallow pd point at sufficiently large
fixed relative height must have paid is false too, already at depth zero.

Crucial limit: n_a tends to infinity. For a fixed N, consider only the
sources m<=N that actually converge to one; each has a bounded trajectory,
and their finite union has a finite maximum. Any n_a<=N is one of these
sources and cannot reach arbitrarily large r_a. This uses no assertion
that every m<=N converges. Thus the construction gives no unchanged source
with unbounded clean rises and does not refute an n-dependent stopping bound.
The first target hit need not be after the binary source-identification
clock; that stronger variant is not settled by this family.

Small complete tests recover nu(8)=3 (3,5,8) and nu(512)=151
(151,227,341,512), after closing every smaller source's orbit. The boundary
a=1 is a deliberate negative check: r=2 has D=1 and is not pd at depth
zero. The theorem uses a>=2.

## Native controls

For 3x-1 use e=2*3^(a-1), r=2^e and

    u=2^a(r-1)/3^a+1.

Its a odd steps reach r and then the fixed point one. The guards are
3 | 2y+1. Its gain is unbounded with a; minimum ancestors therefore give
arbitrary clean rises. Exact small roots are 3 to 4 and 29 to 64. The native
cycles based at 5 and 17 remain disjoint from the full orbits of all smaller
sources; their inverse bookkeeping is tested separately.

For 5x+1 use

    u=(2^a(3*2^e+1)/5^a-1)/3,

lifting 2^e=-1/3 mod 5^a from e=3 mod 4. The five lifts with step
4*5^(a-1) cover the next digit because v5(2^(4*5^(a-1))-1)=a.
Integrality modulo three follows from 2^a/5^a=1 mod 3. The odd identity
is 3*T^a(u)+1=(5/2)^a(3u+1); the positive integer u reaches 2^e and
the cycle 1,3,8,4,2, with gain greater than (5/2)^a. Four lifted cases are
checked with every odd guard. Source 5 and its cycle beginning at 13 are
disjoint from all smaller sources' complete orbits. No completeness claim
for all positive-five originals below 17 is made.

These are controls on the construction, not positive-three acquisition.
Native cycles do not refute a divergence-only assertion; they expose a step
that silently drops divergence. No divergent positive-five orbit is asserted.

The common retained evidence reconstructs the exact finite native cases and small least roots; the all-height assertion is the argument above.
