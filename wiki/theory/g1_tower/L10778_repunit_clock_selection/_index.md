---
name: theory/g1_tower/L10778_repunit_clock_selection
desc: |
  Exact partial prime-power repunit interface, one coefficient across the admitted clock interval, and the separate full decoder.
tags: []
sources: []
id: L10778
statement: |
  Let Q=3^d>A=2^h, d,h,e>=1, s in {-1,1}, H0=2^e, H=H0^2, s1=(-1)^(e+1), s2=s*s1, k=v3(H0+s1)=1+v3(e), C=(H0+s1)/3^k, B=Q-A. For integers u>=1 with du>k put Y=Q^u, X=A^u H and M_u=3^(du-k). A positive integer v with M_u dividing F_v=2vH-sH0+s2 gives z=C F_v/M_u, Yz=s+H[2v(H0+s1)-s], and the exact valuation v2(Yz-s)=2e. Bank integrality is 2v(H0+s1)=s mod B. The signed clock window means Q^u<X<=(Q+1)^u for s=1, and (Q-1)^u<=X<Q^u for s=-1. Within it, z<=Z=(H-1)Q^(u-1)(Q+AH)/|X^2-Y^2| is equivalent to v<=V(u)=[(H0-s1)(1+AH/Q)/|(X/Y)^2-1|+sH0-s2]/(2H). Arithmetic admission means divisibility, this clock window, z<=Z and the bank congruence. On any finite nonempty clock interval I=[a,b] of positive integers with du>k, if max_I V<M_a, every admitted coefficient is v0=(sH0-s2)(2H)^(-1) mod M_a in (0,M_a), with u<=b0=min(b,floor((v3(F_v0)+k)/d)). Native arithmetic admission is a suffix of [a,b0]; negative admission is an interval. For d>=max(256,2h) the cap condition always holds, and z<=Z also forces F_v/M_u<H0. Admitted partners start at the common bank n=[2v0(H0+s1)-s]/B. A full partner still requires u exact odd-map steps, every valuation at least h, total excess 2e, and endpoint m(u)=(A^u z-s)/B. A full partner necessarily satisfies 1+v2(v0)=hr for an integer 1<=r<=u. No family or sufficiency of arithmetic admission is asserted.
status: proved
tier: 0
depends_on: [L10773, L328]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:39:56Z
---

# theory/g1_tower/L10778_repunit_clock_selection

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10778_repunit_clock_selection/_proof|_proof]]: Exact partial prime-power repunit interface, one coefficient across the admitted clock interval, and the separate full decoder.

***

The construction cuts a repunit at its **full prime valuation** $k$, which
need not be divisible by the edge depth $d$. It allows an arbitrary positive
second factor. The exact interface and clock endpoint are in the statement;
all notation and the complete proof are in [_proof.md](_proof.md).

The same local algebra holds for natural five whenever $5\mid2^e+s_1$.
Large-depth estimates here concern only the two three maps. The negative
clock interval is required finite; $Q-1\le A$ is not called an empty interval.

**Dependency roles.**
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773 supplies
the exact size endpoint and its clock-and-size estimates]];
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
published three-map clock separation]]. The proof explicitly applies those
estimates to imposed clock and size conditions, without presuming a decoded
cycle. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|repunit
selection page]] states the remaining arithmetic and decoding gaps.


**Standing.** Proved at author-recorded tier 0 by the complete argument in
[_proof.md](_proof.md), with the published premises stated there. No independent
review or Lean verification is claimed.

**How to verify.** Read the proof and its exact scope, then run from the repository root:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py
~~~

The finite checks test identities, integer anchors and specified controls.
They do not replace the infinite arguments or prove an unbounded cycle family.

## Roadmap

The stated claim has no remaining mathematical gap at author standing. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/repunit_selection|unbounded-depth arithmetic selection and full decoder]]
remain open.
