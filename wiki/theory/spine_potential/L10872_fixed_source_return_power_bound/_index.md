---
name: theory/spine_potential/L10872_fixed_source_return_power_bound
desc: "A uniform subcritical polynomial bound on the complete fixed-source even-return mass remains open."
tags: []
sources: []
id: L10872
statement: |
  For each positive even E let l(E)=v_2(E+2)-1,
  S(E)=3^l(E)(E+2)/2^(l(E)+1)-1,
  b(E)=(3^l(E)/2^(l(E)+1))^(1/4),
  B_g(E)=product_(i<g)b(S^i(E)), and
  sigma(E)=(3/2)^((7/4)v_3(E+1))/(E+1)^(3/2).
  There exist theta in {0,1/4}, 0<=eta<theta+1/8 and C<infinity
  such that for every integer g>=0,
  sum_(E>=2, even)sigma(E)B_g(E)(S^g(E)+1)^theta<=C(1+g)^eta.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10872_fixed_source_return_power_bound

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

This is a sufficient full-win estimate, not a keystone claim. [[theory/spine_potential/L10871_return_power_bound_consumer/_index|L10871]] gives
its conditional implication to [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]. The alternatives theta=0 and theta=1/4
have respective thresholds 1/8 and 3/8; no equivalence between them is
asserted. In particular, a uniform bound on the unweighted mass would suffice.

The first-return band moment is paid by [[theory/spine_potential/L10873_first_even_return_band_moment/_index|L10873]]. The kernel and finite source
accounting in [[theory/spine_potential/L10870_even_return_source_identity/_index|L10870]] are exact. The unpaid step is propagation of the actual
law P^g sigma in this global pairing. Resetting that law to sigma is invalid:
[[theory/spine_potential/L10874_even_source_profile_domination/_index|L10874]] refutes even P sigma<=C sigma for every finite C.

Complete even bands B_1 through B_14 were followed for 128 actual returns.
Both unweighted and theta=1/4 partial source masses stayed below their
respective initial masses in floating arithmetic. The missing original-source
tail at later ages is unpaid; these partial sums are lower sums, not upper
bounds for the displayed infinite-source quantity. This first test does not
refute the supplier and does not establish it. All original prices and cycle
tails remain in the definition.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
