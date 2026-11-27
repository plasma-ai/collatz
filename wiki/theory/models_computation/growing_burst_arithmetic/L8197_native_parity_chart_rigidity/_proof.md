---
name: theory/models_computation/growing_burst_arithmetic/L8197_native_parity_chart_rigidity/_proof
title: "Proof of L8197"
desc: "The native parity chart and its rigidity at its stated scope."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: "2026-10-28T00:00:00Z"
---

# Proof of L8197

***

On an odd step E stays fixed and 2n_(j+1)=3n_j+1, giving both
identities. On an even step E increases by one and 2n_(j+1)=n_j,
so 2Y_(j+1)=3Y_j and g_(j+1)=3g_j.

For the converse, induct on j. Suppose 3^E_j divides the integer Y_j,
and write n_j=Y_j/3^E_j. For epsilon_j=0, integrality of
Y_(j+1)=3^(E_j+1)n_j/2 forces n_j even and yields the required next
multiple. For epsilon_j=1, integrality of
Y_(j+1)=3^E_j(3n_j+1)/2 forces n_j odd. Positivity persists, and the
initial divisibility is automatic. This is a simultaneous ordinary integer
condition, stronger than a coherent 2-adic parity tape.

Write the original affine identities as

    2^j n_j=3^S_j n_0+B_j,
    B_0=0, B_(j+1)=3^epsilon_j B_j+epsilon_j 2^j.

All B_j are nonnegative. With b=N+1 and j=b-i define

    v_j=a_(b-j)3^E_j 2^(b-j),
    A=sum_(j=1)^b v_j 3^S_j,
    B=sum_(j=1)^b v_j B_j,       W=sum_(j=1)^b |v_j|.

Direct substitution proves

    A=sum_(i=0)^N a_i 3^(b-i)2^i,
    A n_0+B=2^b sum_i a_i Y_(b-i),
    sum_j |v_j|(3^S_j n_0+B_j)=2^b sum_i |a_i|Y_(b-i).

L8195 gives 2^M divisibility of the source evaluation. These are
integer lifts to the original bank, retaining both coefficients and
every diagonal factor. If the evaluation is zero and A!=0 then
B=-A n_0 and gcd(|A|,|B|)=|A|. The primitive image is only the root
row, up to sign. If A=B=0 there is no nonzero primitive image.

For rigidity, suppose sum_(i=0)^r c_i d_(t+i)=0 eventually, with
c_r!=0. For r=0 all eventual digits are zero. Otherwise divide by
g_(t+r). Then

    c_r epsilon_(t+r)
      =-sum_(i<r)c_i epsilon_(t+i)3^(E_(t+i)-E_(t+r)).

Every exponent on the right is minus the number of zero bits in a
known subword of the preceding r bits. Those r bits therefore
determine the next bit uniquely. A finite deterministic state space
of at most 2^r states yields eventual parity periodicity. No bound
on the digits themselves or on the recurrence coefficients is used.

On a repeated parity period of length p, with s odd steps, let
P=3^s,Q=2^p, and let B be its affine offset. Across J full periods,

    Q^J[(P-Q)n_J+B]=P^J[(P-Q)n+B].

Coprimality implies Q^J divides the fixed integer (P-Q)n+B for every
J, so that integer is zero. Since P!=Q, the boundary state n_J=n.
The orbit is eventually cyclic. This reasoning allows genuine cycles
and proves no cycle exclusion.
