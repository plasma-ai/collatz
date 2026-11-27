---
name: theory/models_computation/L5130_no_finite_power_transport_cone
title: "L5130: finite power cones fail for burst transport"
desc: "Exact integral paths rule out bounded positive transport on finite power profiles, including profiles separated by the unit modulo five and first returns after eliminating the lowest layer."
tags: []
sources: []
id: L5130
statement: "For positive odd n define pi(n)=(k+s,v) by n+1=2^k 3^s v, gcd(v,6)=1, and define Q(j,v)=pi(oddpart(3^j v-1)). Let X={(j,v): j>=1, v>=1, gcd(v,6)=1} minus {(1,1)}, with absorption at (1,1), and let L be incoming transport on X. Let H={x in X: j>=2}, F its first subsequent return under Q to H, with absorption if (1,1) is reached first, and B the incoming transport for F. For T=L on X or T=B on H, suppose b is positive and, on every residue class c of v modulo 5, is comparable above and below by fixed positive constants to a nonempty finite sum of terms c_r 2^(-beta_r j)v^(-p_r), where c_r,beta_r,p_r>0 may depend on c. There is no finite K such that Tb<=K b pointwise."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T08:49:54Z
updated: 2026-10-26T08:49:54Z
---

# L5130: finite power cones fail for burst transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5130_no_finite_power_transport_cone/_proof|_proof]]: Two integral path families force incompatible decay exponents, including after a residue-five refinement and exact lowest-layer elimination.

***

## Statement and conventions

For positive odd n factor n+1=2^k 3^s v, with gcd(v,6)=1, and put
pi(n)=(k+s,v). Write

\[
Q(j,v)=\pi(\operatorname{oddpart}(3^jv-1)),\qquad o=(1,1).
\]

On the states X other than o, a transition into o is absorbed, and
(Lf)(x) is the sum of f(y) over y in X with Q(y)=x. On
H={(j,v) in X: j>=2}, let F(y) be the first subsequent H state, or
absorb y if o is reached first. All intervening j=1 states are traversed.
The [proof](_proof.md) shows this operation is defined without assuming
global termination. Let B be its incoming transport.

For each c in Z/5Z choose a nonempty finite profile

\[
b_c(j,v)=\sum_{r=1}^{d_c} c_{c,r}2^{-\beta_{c,r}j}v^{-p_{c,r}},
\qquad c_{c,r},\beta_{c,r},p_{c,r}>0.
\]

Suppose b is positive on the domain of T, where T is either L or B, and
for fixed constants 0<m_c<=M_c<infinity satisfies
m_c b_c(j,v)<=b(j,v)<=M_c b_c(j,v) whenever v=c modulo 5.
No finite K satisfies Tb<=K b. The profile, its number of terms, and
the comparison constants may differ between the five classes.

**Standing.** The complete elementary proof is author-recorded, tier 0.
Its witnesses are positive integral burst paths. No external theorem,
independent review, or assumption excluding cycles is used.

**Scope.** This rules out bounded transport of the whole cone 0<=f<=b,
even with finite loss K rather than contraction. It includes a single
power profile, finite positive mixtures, and bounded positive periodic
factors. It does not refute uniform occupation for the particular source
a(j,v)=2^(-j)v^(-2), nor an estimate that preserves more sparse support
information than this cone. No square-summability assumption on b is needed.

## Verification

The proof retains the full arithmetic families and their exponent
contradiction. Their finite replay, including literal shortcut bursts and
the control cycles, is in the
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/_index|sourced-transport evidence]].
From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/main.py

The replay is a finite arithmetic check, not a substitute for the proof of
the families or the limiting exponent inequalities.

## Roadmap

The stated cone obstruction is proved. The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/_index|positive occupation sketch]]
keeps the fixed-source cumulative bound open and identifies the missing
joint incidence estimate. The
[[theory/models_computation/L5131_low_layer_transport_resolvent/_index|bounded lowest-layer resolvent]]
is compatible with this obstruction: eliminating that layer leaves B
subject to the same impossibility.
