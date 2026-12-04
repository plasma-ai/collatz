---
name: theory/models_computation/source_elimination/L10001_monotone_floor_blocking
desc: "An E-sum identity makes the pure-exponent floor one monotone threshold: changing centers cannot re-block, and blocking forbids factor-18 descent."
tags: []
sources: []
id: L10001
statement: "Use the shortcut map on the 2-adic integers. For x_0 with native word b_0b_1..., let o_t be the number of odd letters among b_0,...,b_(t-1), mu_t=3^(o_t)/2^t and S_t the sum of 2^s/3^(o_s) over s<t with b_s=0. (i) 2^t(x_t+1)=3^(o_t)(x_0+1+S_t). (ii) If x_0=Y-10 and c_t=2^t*x_t-3^(o_t)*Y, then c_t=3^(o_t)(S_t-9)-2^t, so c_t>=-2^t exactly when S_t>=9; since S_t is nondecreasing, these clocks form an interval [t_b,infinity) or are empty. (iii) If S_t<9 then mu_s>1/18 for all s<=t, and for an integer Y>9 also x_s+1>(Y-9)/18. (iv) For an integer d, the companion 3^d*Y-1 with odd count p_t and E-sum S'_t has the same t-letter affine coefficient and constant as the source exactly when o_t=d+p_t and S'_t=3^d(S_t-9). (v) If x_0=Y-10 is a positive integer and S_t<9 for all t, the orbit of x_0 is not eventually periodic. (vi) For k>=4, Q=3^k-2^(k+1) and P=9Q-2^k, the source P/Q-10 has S_t increasing to 2^k/Q=9-P/Q. (vii) Every source whose word is OOOO followed by a concatenation of OOE and OOOE blocks has S_t<576/729 for all t; these sources form a set of Hausdorff dimension s, 2^(-3s)+2^(-4s)=1, s>0.2876. (viii) The set of sources whose native word begins OOOO and has S_t<9 for every t has Haar measure zero and Hausdorff dimension at most H_2(1/log2(3)), where H_2(p)=-p*log2(p)-(1-p)*log2(1-p)."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T11:05:44Z
---

# theory/models_computation/source_elimination/L10001_monotone_floor_blocking

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/_proof|_proof]]: Unrolling h=x+1, monotone E-sums, formal meeting, the no-cycle argument and a prefix-code Cantor set.

[[theory/models_computation/source_elimination/L10001_monotone_floor_blocking/evidence/_index|evidence/]]: Identity and threshold on actual orbits, the meeting criterion against direct constants, center limits and blocked counts.

***

Use the shortcut map on the 2-adic integers. For x_0 with native word
b_0b_1..., let o_t be the number of odd letters among b_0,...,b_(t-1),
mu_t=3^(o_t)/2^t and S_t the sum of 2^s/3^(o_s) over s<t with b_s=0.
(i) 2^t(x_t+1)=3^(o_t)(x_0+1+S_t). (ii) If x_0=Y-10 and
c_t=2^t*x_t-3^(o_t)*Y, then c_t=3^(o_t)(S_t-9)-2^t, so c_t>=-2^t
exactly when S_t>=9; since S_t is nondecreasing, these clocks form an
interval [t_b,infinity) or are empty. (iii) If S_t<9 then mu_s>1/18
for all s<=t, and for an integer Y>9 also x_s+1>(Y-9)/18. (iv) For an
integer d, the companion 3^d*Y-1 with odd count p_t and E-sum S'_t has
the same t-letter affine coefficient and constant as the source exactly
when o_t=d+p_t and S'_t=3^d(S_t-9). (v) If x_0=Y-10 is a positive
integer and S_t<9 for all t, the orbit of x_0 is not eventually
periodic. (vi) For k>=4, Q=3^k-2^(k+1) and P=9Q-2^k, the source
P/Q-10 has S_t increasing to 2^k/Q=9-P/Q. (vii) Every source whose
word is OOOO followed by a concatenation of OOE and OOOE blocks has
S_t<576/729 for all t; these sources form a set of Hausdorff dimension
s, 2^(-3s)+2^(-4s)=1, s>0.2876.

(viii) The set of sources whose native word begins OOOO and has S_t<9 for every t has Haar measure zero and Hausdorff dimension at most H_2(1/log2(3)), where H_2(p)=-p*log2(p)-(1-p)*log2(1-p).

The [proof](_proof.md) is elementary; the
[executable evidence](evidence/_index.md) replays every part on actual
integer orbits, random 2-adic residues and the retained meetings.
Standing is author-recorded only.

**Role.** The pure-exponent grammar floor c_t>=-2^t of the
[[research/models_computation/recursive_source_guards/_periodic_survivors|periodic-survivor analysis]]
is part (ii)'s threshold. Every negative center of every period and
height contributes to one monotone sum, so no later center re-blocks
after t_b. With
[[theory/models_computation/source_elimination/L5513_odd_companion_window/_index|L5513]],
no smaller-rank odd companion meets the source of an L5511 original at a
total clock within the window before t_b. Part (v) shows that a positive
terminal source blocked forever has a divergent orbit staying above
(Y-9)/18, so finite blocking follows from the absence of divergent
orbits. Part (vii) shows that the forever-blocked 2-adic sources are not
confined to neighbourhoods of finitely many rational centers. Nothing
here pays an original or bounds t_b.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/_index|The changing-center sketch]] records
the conditional route to original coverage and its remaining gaps.

## Roadmap

- [x] Give the scoped proof and executable author evidence.
- [ ] Obtain independent scrutiny before use in a candidate solution.

The inequalities concern the rational numbers S_t, mu_t and the integer
formal constants c_t, not an order on the 2-adic source. The dimension in
part (vii) uses the usual 2-adic metric.
