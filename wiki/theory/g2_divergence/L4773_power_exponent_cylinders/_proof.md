---
name: theory/g2_divergence/L4773_power_exponent_cylinders/_proof
title: "Proof of the exponent-cylinder transfer"
desc: "Parity cylinders, the exact order of three, CRT nesting and affine inverse conjugacy give the transfer without a separation estimate."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:00:00Z
---

# Proof of the exponent-cylinder transfer

***

**Standing.** Author argument for the [statement](_index.md).

Set F_d(z)=(3^d z+2^d)/2^(d+1), Dset={z>=4:v2(z) in {2,3}},
and Z_N=7(3^N-1)/22. In an ordinary Z-family source certificate, N is
positive and congruent to five modulo fifteen.

Use a **departure-valid** finite word w: each named block has its literal
departure depth; its final output is initially unrestricted. This differs from
an **accepted** word, whose final output is also in Dset.

For w=(d_1,...,d_r), write T=sum(d+1), O=sum d and
E(wd)=3^d E(w)+2^(T(w)+d). There is exactly one residue

    xi_w = -E(w)*3^(-O) mod 2^T                        (L1)

whose sources have these departure depths. This follows successively from
the oddness of z/2^d and invertibility of three. Conversely the terminal
integrality congruence in (L1) recovers every intermediate departure.

For Z_N the relation is

    3^N = (22 xi_w+7)/7 mod 2^(T+1).                 (L2)

A source in 4 Z_2 has the right side in 1+8 Z_2. For k>=3, the powers of
three modulo 2^k are exactly the units congruent to 1 or 3 modulo eight,
and the order is 2^(k-2). Thus (L2) has one solution

    N = nu_w mod 2^(T-1).                           (L3)

For the Z_a family N=3a+2 and integrality requires N=0 mod 5. Therefore its
admissible ordinary exponents satisfy N=5 mod 15. The combined class has
period

    P_w = 15*2^(T-1),
    N_w = min {N>0: N=nu_w mod 2^(T-1), N=5 mod 15}. (L4)

D departures force N even. Thus the least representatives in these tests are
at least 20 and automatically give a>=6. The congruence class is a set of
ordinary roots; changing representatives between cuts is not permitted in an
actual-root certificate.

**Terminal guard.** If w is required to end at literal depth f in {2,3},
apply (L1)--(L4) to the departure word wf. Its precision is T+f+1 in the
source and its exponent period is 15*2^(T+f). An accepted word without a
specified f is the union of these two guarded cylinders, not the whole
single cylinder of w. On these positive sources, F_d(z)>z>=4 supplies the
ordinary positivity at every specified block.

**Integrality and isometry.** On even two-adic exponents define

    H(N)=7(3^N-1)/22.

The binomial valuation v2(9^u-9^v)=3+v2(u-v) for distinct ordinary
u,v extends by continuity to distinct two-adic u,v. Successive lifting
therefore makes u -> 9^u a bijection from Z_2 to 1+8 Z_2.
It follows that H is a bijection from 2 Z_2 to 4 Z_2.
For distinct even exponents, the elementary valuation identity is

    v2(H(N)-H(M))=v2(N-M)+1.                          (L5)

Thus taking a logarithm changes the coordinate, but preserves its dyadic
precision up to this fixed shift. No estimate on the least ordinary
representative follows from the isometry.

## Nested representatives and one fixed source

If wd extends w, its combined CRT class is a subset of the old class.
The new modulus is 2^(d+1) P_w. The least positive representative is thus
N_(wd)=N_w+b P_w with 0<=b<2^(d+1). Both classes have nonzero residue
modulo fifteen, so the zero representative creates no exception.

For a fixed original N along its actual path, set

    a_w=(N-N_w)/P_w >= 0.

Then a_(wd)=(a_w-b_(w,d))/2^(d+1). Eventually P_w>N, so a continuing path
must have N_w=N and every later digit b=0. Conversely an infinite path whose
N_w stays bounded is eventually constant, and it is an infinite accepted
future of that one ordinary exponent. This proves the exact equivalence:

    no infinite Z-family P5 future
      <=> N_w tends to infinity on every infinite word path.             (R2)

Equivalently, the minimum N_w on the finite first-crossing frontier
T(w)>=L tends to infinity as L tends to infinity. Finite branching and the
nested congruences prove this equivalence; a bounded subsequence produces
one infinite bounded path. No rate is supplied. A uniform linear lower
bound for N_w requires additional quantitative information beyond this
reformulation.

## Analytic inverse coding

Conjugate the inverse coding by H. The two explicit maps on 2 Z_2 are

    Phi_2(N)=log_3((56*3^N-81)/63),
    Phi_3(N)=log_3((112*3^N-99)/189).                  (A1)

Here log_3 means the unique even exponent of an element of 1+8 Z_2, not
an unrestricted quotient of logarithms on all units. Direct substitution
proves

    H(Phi_d(N))=2^d*(2H(N)-1)/3^d,
    v2(Phi_d(N))=d-1,
    v2(Phi_d(N)-Phi_d(M))=d+1+v2(N-M).               (A2)

The last equality follows from (L5) and the affine inverse's slope; it does
not require differentiating a formal logarithm. The two images are disjoint;
their compact invariant set is the exact inverse-coding Cantor set in
exponent coordinates.
Membership of an admissible positive ordinary integer in that attractor is
the remaining Z-family infinite-future question. Generic two-adic points
are not excluded and cannot serve as ordinary counterexamples.
