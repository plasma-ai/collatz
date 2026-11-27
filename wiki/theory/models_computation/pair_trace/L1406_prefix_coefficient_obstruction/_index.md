---
name: theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction
desc: "A coefficient reading a fixed fraction of the endpoint parity bits cannot pay both an unequal-frequency shadow and expanding returns."
tags: []
sources: []
id: L1406
statement: |
  For the shortcut 3x+1 map, fix eps in (0,1), integer h(ell) between
  0 and (1-eps)ell, and a finite real-valued phi. Under the three-family
  coefficient and little-o hypotheses stated below, no finite stationary
  V and constants c>0,C_0,C_1>=0 satisfy V(Omega_t)>=c*d_t^2-C_0 and
  V(Omega_(t+1))-V(Omega_t)<=C_1 for every positive adjacent start and
  all t>=0. The coefficient may be arbitrary on its observed parity
  words; no continuity or boundedness is assumed.
status: proved
tier: 0
depends_on: [L1402]
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_proof|_proof]]: Positive shadows force a coefficient lower bound at every large bit length; expanding returns contradict it by contraction.

[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/evidence/_index|evidence/]]: Exact rational cycles, positive prefix witnesses, bounded valuation margins and full-prefix reconstruction for L1406.

[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/scope|scope]]: Scoped extensions to continuous reservoirs and fixed leading digits, with the distinction between finite prefixes and full integer information.

***

## Statement and hypotheses

Let T be the shortcut 3x+1 map. From a positive adjacent start (n,n+1),
write Omega_t=(X_t,Y_t,d_t), where d is the difference of odd counts.
Set a(x)=v_2(x+1), Q=(d+a(X)-a(Y))^2+(a(X)-a(Y))^2,
L=log((X+1)(Y+1)), and w_j(x)=(T^i(x) mod 2)_(0<=i<j).
The primitive state is s=(d,I), where I=X-3^dY if d>=0 and
I=3^(-d)X-Y otherwise. Adjacent configurations with d=0 have s=s_0=(0,-1).

Fix eps in (0,1), an integer function 0<=h(ell)<=(1-eps)ell, and a
finite real-valued function phi on the observed data. At the three
families of configurations defined below require

~~~text
V(Omega)=Q+f(Omega)L^2+g(Omega),
f(Omega)=phi(d,s,w_(h(ell))(X),w_(h(ell))(Y)),
ell=bit_length(X),
g(Omega)/L^2 -> 0 along each specified family.
~~~

The word lengths are part of the data. No continuity, monotonicity,
boundedness or sign condition is imposed on phi. The little-o assumptions
are along all sufficiently large integer ell in each named family, not
along selected subsequences and not uniformly over unrelated configurations.

Put alpha=-2124746/117733 and m=3^14/2^22. For each sufficiently large
ell, let k=ell-2, let p be the least multiple of 22 not below
(1-eps/2)k, and put M=k-p. Residues of rationals with odd denominator
are reduced to their representative in [0,2^k). The three configurations
are:

~~~text
Shadow start:
 n_sh = [alpha+2^p*3^(-14p/22)*(-18-alpha)]_(2^k)+2^(k+1),
 Omega=(n_sh,n_sh+1,0).
Return start:
 n_ret=[alpha]_(2^k)+2^(k+1), Omega=(n_ret,n_ret+1,0).
Return end:
 R=floor(eps*k/44), x=T^(22R)(n_ret), Omega=(x,x+1,0).
~~~

All are positive integer configurations on the stated original trajectories.
For large ell, M>0. The conclusion is that no stationary finite V satisfying
these hypotheses has both uniform quadratic coercivity and bounded upper
drift on every positive adjacent trajectory.

**Dependency roles.**
[[theory/models_computation/pair_trace/L1402_repeated_return_budget/_index|L1402
supplies the exact period-22 rational return and the unequal-frequency
negative cycles used to certify the finite positive prefixes]]. Its broader
common-coefficient exclusion is not substituted for the argument here.

## Standing and scope

Author-recorded proof, tier 0. [The proof](_proof.md) supplies an increasing
bit-length contraction argument. [The scope page](scope.md) establishes the
continuous fixed-discount corollary with its additional ternary congruence
and the fixed leading-bit extension with their explicit remainder
hypotheses. It also distinguishes complete parity data from a proper
fraction of that data.

This is an obstruction to a specified supplier shape for the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|fixed
original-annulus energy argument]]. It does not exclude arbitrary endpoint
functions or assert that every successful supplier needs more than the
complete input bits. A full parity word of length bit_length(x) determines
x itself.

## How to verify

Read the proof and its remainder hypotheses. From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/evidence/main.py`.
The exact finite checks cover the rational cycles, specified positive
prefixes, return identities, ternary congruence, and parity reconstruction.
They do not independently certify the limiting contraction argument.

## Roadmap

The stated obstruction and scoped corollaries have author arguments.
Full endpoint coefficients, adaptive discounts, and accumulated estimates
on the original finite annulus remain outside the theorem.
