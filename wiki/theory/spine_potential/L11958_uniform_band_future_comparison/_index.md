---
name: theory/spine_potential/L11958_uniform_band_future_comparison
desc: "The all-band, all-future quarter-moment comparison is a quantitative sufficient nondivergence supplier and remains open."
tags: []
sources: []
id: L11958
statement: |
  For T(x)=x/2 on even positive x and (3x+1)/2 on odd positive x,
  put q=1/4, kappa=(1+3^q)/2^(1+q), B_K=[2^K,2^(K+1)),
  u_s(J)=2^(-J)sum_(y in B_J)lambda_s(y)^q,
  Y_E=T^K(E), and J(y)=floor(log_2 y).
  For every integer K>8 and s>=1,
  sum_(E in B_K)lambda_(K+s)(E)^q
   <= (9/10)kappa^(-K) sum_(E in B_K)lambda_K(E)^q u_s(J(Y_E)).
status: open
depends_on: ["L11957", "L11959", "L11960", "L11963"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11958_uniform_band_future_comparison

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No verification tier or keystone classification is claimed.

The finite base and the K=9 comparison are proved in L11960. L11959
certifies the finite windows 30<=K<=36, 1<=s<=12. The complete assertion
above is open. Together with the base, it implies L529 by L11957, with
the polynomial consequence in L11956. No converse from L529, no
necessity for the original fixed-v Green norm and no strict weakening
of the target are known here.

The exact signed formulation and the coalescence boundary lemma are
L11963. Their missing input is a signed estimate uniform in K and every
future s, or a construction of paid finite boundaries and their full
preceding windows. The positive shorter-clock construction is false
(L11961); bounded and quarter-K coalescence clocks cannot provide the
pointwise certificate universally (L11964). Those statements do not
refute this actual-future comparison. The adaptive alternative L11968
is separately open. The mathematical research page specifies the
first tests and the next construction to attempt.

**Dependencies.**

- [[theory/spine_potential/L11957_band_future_renewal_consumer/_index|L11957]]: A contracting comparison with the complete future of every destination band closes an ordinary-time induction.
- [[theory/spine_potential/L11959_dyadic_band_horizon_windows/_index|L11959]]: Exact source-bit compression preserves the horizon and certifies 84 complete finite future-band comparisons.
- [[theory/spine_potential/L11960_finite_band_renewal_certificates/_index|L11960]]: Exact radical enclosures certify the complete small-band base, FF for band 9, and three paid delayed reset boundaries.
- [[theory/spine_potential/L11963_signed_band_defect_and_coalescence/_index|L11963]]: The exact signed defect retains both complete futures; a same-time domination boundary pays every later comparison.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated infinite estimate remains open at the exact missing input above. Finite certificates are not an all-band proof.
