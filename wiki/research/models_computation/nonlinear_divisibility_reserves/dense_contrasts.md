---
name: research/models_computation/nonlinear_divisibility_reserves/dense_contrasts
desc: "Squared outgoing-digit contrasts have a total lower bound, escape the additive and monotone hypotheses, and admit one exact compatible-domain repair."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T09:27:23Z
---

# research/models_computation/nonlinear_divisibility_reserves/dense_contrasts

***

For each dense transition t=(s,d), define

```text
Z_(s,d)=3 C_(s,d)-sum_e C_(s,e).
R(n)=sum c_t C_t(n)+sum lambda_t Z_t(n)^2
    +sum lambda_(q(n),t) Z_t(n)^2+Phi(q(n),H(n),b(n)),  n>1;
R(1)=0.
```

All c and lambda are nonnegative rationals and Phi is a finite
nonnegative lookup. This is a total globally nonnegative function, and
one common denominator makes it natural-valued. Expanded squares have
signed count interactions, so coordinatewise monotonicity in C is not
assumed. Their slopes are unbounded, so the uniform Lipschitz hypothesis
is not available. Full dense state histories are not replaced by counts
of patterns of width at most six.

This escape is structural, not just a feature name. On the paired domain
certified in [[theory/models_computation/L9884_joint_halving_reserve/_index|L9884]], the actual reserve difference is quadratic in
the common word-pump parameter. With the declared centers fixed, any
finite additive word readout, linear binary-length term and finite-range
offset has at most linear growth along those words: their lengths are
O(t), all three valuations are bounded, and weights are fixed. It cannot
equal the displayed quadratic drop. No unbounded signed output is used
to obtain the lower bound.

The same growth test applies to any fixed finite enlargement of the
two-adic center set. Choose an ordinary even parameter t0 for which
neither n_t0 nor m_t0 equals a center; there are only finitely many
excluded parameters. All their center valuations are then finite. The
identity v2(3^u-1)=2+v2(u) for nonzero even u shows that, for sufficiently
large K, every nonnegative integer t=t0 modulo 2^K has exactly those same
source and target center valuations. Along these arbitrarily large
integer parameters, every complete finite additive readout and linear
height/valuation expression is O(t), while the retained reserve drop is
2t^2+2t+c. Thus it cannot collapse to such a rational finite-additive
coordinate merely by naming more fixed centers. This concerns the
specific retained scalar formula; it is not a necessity theorem for all
possible rank representations.

## Periodic necessary conditions

The closed component reachable from state 41 has 20891 states and 62673
outgoing contrasts. Forward and reverse reachability check its closure
and strong connectivity. A dyadic period word with eight consecutive 2s
resets the dense machine, so its cyclic transition-count vector is
independent of the incoming state or chosen phase.

For exponents d=16,...,25, both numerator classes 1 and 5 have the checked
reset. Let z_d be a resulting vector of contrast totals over its period.
The two native families in [[theory/models_computation/L9888_guarded_pattern_energy_barrier/_index|L9888]] realize these rates on newest
tails with q=41 and b=(0,1,0). With escalating newest lengths j_i,

```text
Z(n_i)=j_i z_d/period_d+O(J_(i-1))+o(s).
```

If sum_t(lambda_t+lambda_(41,t))*z_(d,t)^2>0, the quadratic energy
increases along one actual balanced chain. At two endpoints with equal
binary height, the local term cancels. The O(s^2) positive energy
increase dominates the O(s^(5/4)) bound on the finite additive readout.
Hence every globally paying candidate in this diagonal algebra must have
lambda_t=lambda_(41,t)=0 on every contrast detected by one of these
periods. For a general PSD matrix the necessary condition is annihilation
of each rate vector; componentwise detection is not a full span theorem.

Exact recomputation detects 19771 contrasts using the first coset and
20920 using both, leaving 41753 undetected. Exponent 15 is outside this
reset-checked test. No conclusion about all larger exponents follows.
The finite diagnostic is part of L9884's default evidence run and uses no
stored detection table or rank summary.

## Native failures and the paired-domain repair

The retained coefficient lists distinguish the following exact failures:

| Algebra or candidate | Literal obstruction |
|---|---|
| Local features alone | 1097 to 1853 returns to the same f |
| Linear dense counts plus arbitrary local recovery | Positive count-balanced circulation |
| Two fixed additive pieces under a maximum | Both pieces increase on a same-f 485-step segment |
| Nonnegative raw-count quadratic candidates | 514->257, 551->827, 521->782; same-f endpoint failure survives arbitrary local offsets |
| Raw-count quadratic fitted to compressed blocks | Native interior step 1 fails |
| Uncut centered-square candidate | 536->268 and a detected positive periodic energy |
| Both-coset-restricted 944-coefficient candidate | 521->782 and the entire zero-pump halving family |
| Repaired 947-coefficient candidate | Pays that whole family, but fails 536->268 and native interior step 32 |

The exact retained ray is n_t=4*3^(t+38)+2, m_t=n_t/2. Its pump states
are 245 and 6, its terminal states 456 and 18, and its count vectors use
the same parameter t. The earlier candidate's three quadratic drop
coefficients are strictly negative. Adding sufficient positive-coefficient
constraints repairs the entire domain, with no exceptional local lookup.
[[theory/models_computation/L9884_joint_halving_reserve/_index|L9884]] supplies the exact polynomial and source/quotient proof.

The full fixed-machine bounded-degree polynomial algebra is excluded by
[[theory/models_computation/L9890_bounded_degree_count_obstruction/_index|L9890's author count-fluctuation argument]],
which allows arbitrary coefficients on the specified local fibers and
finite lexicographic tuples. The exact whole-ray certificate remains valid
as a partial-domain construction; it cannot be completed to global payment
within that algebra. This conclusion does not rest on assuming that the
finite periodic diagnostics detect every direction.

A truncated exploration of 400000 paired states is not a coverage certificate.
Nor do 1096 finite successes prove payment between or outside their checked
endpoints. The [[research/models_computation/nonlinear_divisibility_reserves/peak_reserves|replacement peak construction]]
uses growing height profiles and their maximizing-row guards, outside the
bounded-degree count hypothesis. Its lower bound and all-odd payment are
proved, while its global even-exit payment and sufficient domain cover remain
open.
