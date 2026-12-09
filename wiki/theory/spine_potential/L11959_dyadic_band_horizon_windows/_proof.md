---
name: theory/spine_potential/L11959_dyadic_band_horizon_windows/_proof
desc: "Complete author argument for L11959 at its stated scope."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L11959_dyadic_band_horizon_windows/_proof

***

The source-bit recurrence, its guarded inverse and the binomial odd-count
law are proved in L10866. Each parity word of length t occupies one
residue modulo 2^t. A band of length 2^K contains 2^(K-t) copies when
t<=K, giving

```text
u_t(K)=2^(-t-qt) sum_(o=0..t) binom(t,o)3^(qo)=kappa^t.
```

The affine map of a fixed K-step word has slope 3^o/2^K. Hence adding
2^K to a adds 3^o to its endpoint. Nonnegative a stays nonnegative,
while a-2^K stays negative under T, proving 0<=rho<3^o. The two
next source-bit lifts differ by 3^o and have opposite parity. (This parity-vector residue bijection and affine iterate law along residue classes are [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], and [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This
proves the stated two-child recurrence, including the ordinary integer
odd predecessor guard y=2 mod 3 when it is inverted.

For compression, one next application of T consumes at most one binary
residue bit. Addition of the known 3^o and multiplication by 3 preserve
congruences. Thus knowing rho modulo 2^(M+K-j) at level j determines
the children modulo 2^(M+K-j-1). At level K add 3^o to obtain the
actual band image modulo 2^M. Its next M parities are then determined.
Merging equal states adds multiplicities; it never changes a source
weight, since that weight depends only on its accumulated odd count.

For the finite certificate let z=3^(1/4) and let P_(K,s)(z) be the
polynomial of total odd counts through time K+s, with all 2^K source
multiplicities retained. Let h be the least integer with 3^h>=2^s and

```text
H_(K,s)(z)=sum_(o=h..K) binom(K,o)z^o.
```

For those prefix counts, Y_E>=3^o>=2^s, so u_s(J(Y_E))=kappa^s.
Drop only the nonnegative right-hand contributions from smaller counts.
Keep every source on the left. On rearranging the desired comparison,
the sufficient upper bound on its coefficient A kappa^K is

```text
C_(K,s)=2^(s-K-K/4) P_(K,s)(z)(1+z)^(K-s)/H_(K,s)(z).    (W)
```

The evidence reconstructs the histograms with exact integer arithmetic
and checks (W)<9/10 by rational fourth-root intervals in all 84 cases.
For a positive integer n the interval is obtained from
r=floor((n 2^320)^(1/4)), verified by r^4<=n 2^320<(r+1)^4.
Positive coefficients permit upper evaluation in the numerator and
lower evaluation in the denominator. The largest certified bound is
less than 0.450854 at K=30,s=12.

The direct and compressed histograms agree for K=12,M=8. In the larger
computations each branching level has total count 2^j, and at the
horizon the odd-count counts equal binom(K,o). The largest intermediate
state count is 12,630,346. Counts are at most 2^36, residue storage uses
at most 48 bits plus the count-of-odds field, and every arithmetic
intermediate is below 2^64 in the stated range. The full entry point
recomputes the arrays before comparing retained inputs and evaluating
(W); stored arrays alone are not the warrant. No infinite-horizon
claim follows from these finite windows.

**Verification record.** Complete author argument, tier 0. [[research/spine_potential/late_source_green/band_renewal/evidence/_index|The evidence scope]] distinguishes exact finite certificates from floating diagnostics. Neither supplies independent standing or proves an open uniform supplier.
