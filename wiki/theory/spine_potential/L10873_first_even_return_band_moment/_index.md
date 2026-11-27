---
name: theory/spine_potential/L10873_first_even_return_band_moment
desc: "The complete first even return has a uniformly bounded weighted source-band moment by an exact CRT count."
tags: []
sources: []
id: L10873
statement: |
  For S,b,sigma as explicitly defined in L10870, put
  I_H=sum_(2^H<=E<2^(H+1), E even)sigma(E)(E+1)^(1/4), H>=1.
  There are constants c,C>0 independent of H such that
  c 2^(-H/4)<=I_H<=C 2^(-H/4) and
  sum_(2^H<=E<2^(H+1), E even)sigma(E)b(E)(S(E)+1)^(1/4)
  <=C 2^(-H/4).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10873_first_even_return_band_moment

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10873_first_even_return_band_moment/_proof|_proof]]: Author argument for L10873 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
