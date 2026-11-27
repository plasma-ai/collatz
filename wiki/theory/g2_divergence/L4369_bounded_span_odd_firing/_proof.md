---
name: theory/g2_divergence/L4369_bounded_span_odd_firing/_proof
title: "Proof: Uniform odd firing for bounded-span return banks"
desc: "Under finite deposits each fixed bank span has a uniform finite horizon for an odd aligned value, independent of coefficients and absolute location; no growth rate is asserted."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Proof: Uniform odd firing for bounded-span return banks

***

Use the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x,
on one positive integer seed. Put z_t=x_t+1, d_t=v_2(z_t), and
B_t=3d_t-2t. A time t is present-dominated (pd) when B_t>=B_u for all
u>=t. H2 means that for some fixed integer V there are cofinally many
pd times of depth at most V. These are original times and depths.

Write P_t=3^O(t), 2^t z_t=P_t z_0+E_t, c_t=E_t/P_t. When c_infinity
is finite, set rho=log_3(2), beta=log_3(1+c_infinity),
xi=z_0+c_infinity, R=xi/(1+c_infinity), and
Obar_t=ceil(t rho-beta). The canonical quotient data of L4358 are
ell_t=floor(log_3((P_t+E_t)/2^t)), r_t=z_t mod 3^ell_t,
u_t=(z_t-r_t)/3^ell_t, O'_t=O(t)-ell_t.
L4361 supplies an exceptional set E of density zero outside which
O'_t=Obar_t and u_t=floor(xi 3^Obar_t/2^t). A clean window is one
with no exceptional time at any of its specified integer positions.
Finiteness of c_infinity is an explicit hypothesis, not inferred here
from a divergent orbit. Its application through L683 keeps that
claim's recorded qualifications.

## Uniform ideal firing and actual exceptions

The full-phase modulo-two argument gives uniform finite waiting times.

Fix a span L and let f_R(b)=floor(R 3^b) modulo two on the circle.
For every nonempty mask A subset {0,...,L},

    sum_(d in A) f_R(b-d rho)

is a nonconstant step function. If it were constant, its jumps would
vanish, contradicting the nonzero polynomial product of L4368's jump-polynomial argument.
Thus its odd set contains an open interval. A finite segment of an
irrational rotation meets that interval from every starting phase: its
translates cover the compact circle, and a finite subcover suffices.
There are only finitely many masks. Hence there is a finite J_0(R,L)
such that every nonempty mask fires oddly by shift J_0, uniformly in the
starting phase. The same statement holds after adding a constant modulo
two, since both level sets of a nonconstant binary step function have
interior. This gives existence of J_0, not an asymptotic upper bound in L.

Actual shadow events do not destroy the uniform conclusion. For a bank of
n<=L+1 actual starts, put B_R=1+#{k in Z:R<k<3R}. By L4367,
every sufficiently late fixed interval of any chosen
length has at most B_R events. At most n B_R shifted indices can therefore
have an event at an endpoint of the bank. Break the first
(n B_R+1)(J_0+1) shifts into n B_R+1 blocks of length J_0+1. Each has an
ideal odd value, and at least one of these values has no exceptional
endpoint. All ternary alignment factors are odd, so it is an actual odd
aligned value too.

**Conclusion (proved, conditional on finite deposits).** For every fixed
span L there are finite J(R,L) and an onset such that EVERY primitive
integral relation on distinct starts within a sufficiently late interval
of span L has an odd aligned shifted value by J(R,L). A constant column
is allowed. If all nonconstant coefficients are even and the constant is
odd, the conclusion is immediate. The horizon is independent of the
coefficient sizes and the absolute starting time. This is stronger than
merely cofinal firing, but does not estimate growth of J as L increases.

For anchored clean banks the eventual onset can be enlarged after L and J
have been fixed. No circular demand that an L-span bank be clean through
a horizon whose cleaning would itself enlarge L is needed: the endpoint
event-count argument is what avoids that circle. Source survival is a
separate condition and is not inferred from primitive coefficients.

## Scope

All assertions concern the same fixed integer orbit. The return starts
need not be pd, and no shifted endpoint is asserted pd. Irrational
rotation alone also occurs in full-digit controls, so this is an
occurrence theorem without a height or exclusion conclusion.
