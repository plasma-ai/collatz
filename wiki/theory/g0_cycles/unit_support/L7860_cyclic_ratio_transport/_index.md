---
name: theory/g0_cycles/unit_support/L7860_cyclic_ratio_transport
desc: |
  Natural cyclic transport requires a constant normalizer; period-twisted power reversals cannot all be accepted.
tags: []
sources: []
id: L7860
statement: |
  Let m>=3 be odd, c in {-1,1}, and m*n_i+c=2^a_i*n_(i+1) be a finite positive odd unit cycle, with indices modulo k. For h in Z^k of weight one, put X_j=product n_(i+j)^h_i, E_j=sum a_(i+j)h_i, and K_j=2^E_j X_(j+1)-m X_j.
  Whenever the generated rows are accepted, their vertices are x_j=c X_j/K_j and y_j=c X_(j+1)/K_j. They join in the natural shifted order if and only if K_j is constant.
  For q>=1 and d=kq-1>1, the period-twisted choices h=q*1-d*e_j cannot give accepted positive ordinary rows for every j on a cycle with at least one n_i>1.
status: proved
tier: 0
depends_on: [L7857]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T12:24:17Z
---

# theory/g0_cycles/unit_support/L7860_cyclic_ratio_transport

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7860_cyclic_ratio_transport/_proof|_proof]]: Self-contained author proof, with explicit domain and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed.

An accepted row separately requires positive odd integral vertices, positive exponent, and the source sign and multiplier. The displayed rational identities do not imply acceptance. Product balance of all accepted shifted rows is automatic, but it does not supply their actual successor matching.

## Roadmap

The source ratio operation is [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]]. The constant-normalizer condition concerns the natural shift order only; arbitrary rematching is not classified. The reversed-power argument uses a strict product comparison valid for both offsets and for multiplier five, so all actual control cycles remain compatible. Counting generated rows that do not join remains open in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/_index|the support-generation sketch]].

The shared [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|integer-count construction]] owns the [exact evidence](../L7856_integer_neighbor_count/evidence/_index.md). Its finite tests do not replace the universal proof or imply cycle-forced growth.
