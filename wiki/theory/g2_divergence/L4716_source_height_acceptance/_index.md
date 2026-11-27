---
name: theory/g2_divergence/L4716_source_height_acceptance
title: Fixed-source inverse-tail acceptance has a finite nonunit-budget test
desc: Positivity and divisibility bound every extra tail with a fixed number of nonunit exponents; backwards carry closure eliminates three accepting states at every cap.
tags: []
sources: []
id: L4716
statement: >-
  Fix odd integers n>1 and z>0 and an integer q>=0. There are finitely
  many tuples (s,K,e_1,...,e_r,m), with r>=0, such that 0<m<n is odd,
  s>=0, K=0 when s=0 and K is odd with 0<K<5*2^s when s>0, and the
  positive integral inverse tail I_e(y)=(2^e*y-1)/3 sends 2^s*z+K to m,
  with at most q exponents exceeding one. They can be exhaustively
  enumerated by the integer source-height and congruence rules below.
  Writing alpha=log_2(3), every such tail has
  r <= (1+alpha+...+alpha^q)*log_2(n-1)-1.
  In the F carry system of L4715, states (1,3),(1,5),(2,5) are
  unreachable from (0,0) at every cap. Consequently, for z=n equal to
  39,16324603 or 188629308582567, no all-one extra tail after any
  realized F prefix gives a positive predecessor below n.
status: proved
tier: 0
depends_on: [L4714, L4715]
created: 2026-10-28T01:40:00Z
updated: 2026-10-28T01:50:44Z
---

# Fixed-source inverse-tail acceptance has a finite nonunit-budget test

[[theory/g2_divergence/_index|..]]

***

**Standing.** Complete author-recorded proof and finite arithmetic
certificates, tier 0. No independent examination is claimed.

## Finite source-height bound

Reverse the extra tail to obtain the forward odd orbit of one ordinary
integer m<n. At each odd state put Z=x+1. Initially Z<=H=n-1.
A run of h exponent-one steps gives Z_mid=3^h Z/2^h. Since its final
state is odd, 2^(h+1) divides the initial Z. Hence

$$0\le h\le\lfloor\log_2 H\rfloor-1,\qquad
H_{\rm mid}=\lfloor 3^hH/2^h\rfloor.$$

For a following nonunit exponent e>=2, positivity and the odd-step
formula give the finite possibilities

$$e\le\lfloor\log_2(3H_{\rm mid}-2)\rfloor,\qquad
H_{\rm next}=\lfloor(3H_{\rm mid}-2)/2^e\rfloor+1.$$

Iterating these rules for at most q nonunit exponents yields a finite
complete envelope of forward words, including the final exponent-one
run. No arbitrary total-length cutoff is used.

Let alpha=log_2 3. Since h<=log_2 H-1,
H_mid<=(2/3)H^alpha and H_next<=(H^alpha+1)/2<=H^alpha for H>=2.
For exactly j<=q nonunit steps, the j+1 run lengths therefore sum to
at most (1+alpha+...+alpha^j)log_2(n-1)-(j+1). Adding the j nonunit
steps proves the claimed bound. A zero-length tail also satisfies it.
For each tail, the finitely many m<n give finitely many endpoint y;
the inequality 2^s z<=y then bounds s, and K=y-2^s z is determined.

## Exact cylinder enumeration

For a forward exponent prefix retain

$$y=(pm+B)/2^E,\qquad m=\rho\pmod {2^{E+1}},$$

where p is odd and rho is the positive odd residue making y odd.
The ordinary smaller sources in the cylinder are exactly
m=rho+2^(E+1)k with 0<=k<=floor((n-1-rho)/2^(E+1)). A cylinder with
rho>=n is empty. Its endpoints form the progression y_min+2p k.
Intersect it with 2^s z+K in the stated carry range.

To extend by exponent e, update

$$p'=3p,\quad B'=3B+2^E,\quad E'=E+e,\quad
\rho'=(2^{E'}-B')(p')^{-1}\pmod {2^{E'+1}}.$$

It suffices to try e<=floor(log_2(3y_max+1)), and discard empty
cylinders or words with too many nonunit exponents. The source-height
proof guarantees termination. Replaying every candidate inversely
checks its integrality, positivity and endpoint. The bound is always
m<n, even when the moving anchor z is larger than n.

## Backwards-closed carry component

The [[theory/g2_divergence/L4714_fixed_odd_inverse_minimum/_index|nonnegative-excess and cost-tie theorem]]
and [[theory/g2_divergence/L4715_word_carry_saturation/_index|whole-block carry bound]]
apply at every whole F block. Reverse one relative transition by

$$s=s'+a-e,\qquad K=(3K'-2^{s'}+1)/2^e,\qquad 1\le e\le s'+a.$$

At intermediate odd states, positive s requires odd positive K and
zero s requires even K. At whole boundaries retain only (0,0) or
0<K<5*2^s with K odd. Complete enumeration gives:

| Target | Incoming state | Block | Alternate exponents |
| --- | --- | --- | --- |
| (1,3) | (1,3) | 2 | (1,2) |
| (1,5) | (1,5) | 2 | (2,1) |
| (2,5) | (1,3) | 3 | (1,2,2) |

There are no other predecessors. The finite backwards closure omits
(0,0), proving unreachability without any intermediate upper cap.

For an all-one tail, m+1=2^r(2^s n+K+1)/3^r. Its quotient by 2^r
is positive even, so 2^(r+1)<=n-1, and strict descent implies
2^(s+r)<3^r. Enumerate these finite pairs with
K=-2^s n-1 modulo 3^r. The complete accepting lists are:

| n | (s,K,r) | m |
| --- | --- | --- |
| 39 | (2,5,4) | 31 |
| 16324603 | (1,3,2), (1,3,3) | 14510759, 9673839 |
| 188629308582567 | (1,5,2) | 167670496517839 |

The closed component eliminates each candidate. This refutes the
all-one repair at these sources, not the existence of mixed tails.

## Evidence, integrality and controls

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/evidence/_index|exact evidence driver]]
recomputes the complete lists and incoming-state table. Three separate
implementations agree on the finite small-source domain: direct forward
histories, the height envelope and source cylinders. It also exhausts
all nonunit exponents with q<=3 for n=16324603: the only candidates
are the two unreachable all-one tails above. No conclusion for q>=4
is inferred. The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/word_acceptance|construction page]]
retains a successful mixed tail and an initial-prefix example.

For the map with odd multiplier a and offset b, Z=(a-2)x+b obeys
Z_next=aZ/2^e+b(1-2^(1-e)). The proof uses positive even Z=x+1
for a positive ordinary 3x+1 source. For 3x-1 the fixed point 1 has
Z=0 and arbitrarily many exponent-one steps; it is not excluded.
The cycle 5,7,10 also survives. For 5x+1 the analogous positive-height
bound uses log_2 5. Finite-tail enumeration alone excludes no divergent
quinary orbit, and the special F component is not asserted for it.

## Roadmap

The fixed-budget acceptance problem is complete at author standing.
The open step is to force an actual divergent shallow-return history
to reach some accepting state for some finite q. No uniform bound on
q, infinite exhaustion theorem, or reduction of general H2 to F is
proved here.
