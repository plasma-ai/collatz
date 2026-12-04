---
name: theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates
desc: Exact native shell certificates increase between two consecutive upper convergents, refuting monotonic induction.
tags: []
sources: []
id: L11031
statement: |
  For the original-anchor shell certificate U defined by L11027,
  37719/10^6<U(15601,24727)<37720/10^6 and
  50383/10^6<U(79335,125743)<50384/10^6.
  The fractions 24727/15601 and 125743/79335 are consecutive
  upper continued-fraction convergents of log_2(3).
  Consequently U is not nonincreasing along the upper convergents.
  These finite cells do not refute a uniform envelope with a proved
  quantitative consumer, nor exhibit an ordinary nonterminal cycle.
status: proved
tier: 0
depends_on: ["L11027"]
created: 2026-10-29T14:25:53Z
updated: 2026-10-29T14:25:53Z
---

# theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11031_nonmonotone_shell_certificates/_proof|_proof]]: Reproducible exact shell sums and outward logarithm bounds certify the finite counterexample.

***

The [exact calculation](_proof.md) refutes monotonicity even after
discarding semiconvergents. It does not refute every possible estimate
involving partial quotients or a uniform bound allowing fluctuations.

**Verification record.** Author-recorded computational proof, tier 0.
The default executable check reconstructs both certificates and a
certified continued-fraction prefix. No independent examination or
Lean proof is claimed.

**Dependency roles.**
[[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|L11027]]
supplies the exact native cubes, original anchor and rational shell
certificate computed here.

Run the [[research/models_computation/ordered_phase_cover/evidence/_index|declared finite evidence]]:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/shell_envelope.py
```

The quick mode omits both large certificates and does not warrant this
claim. The [[research/models_computation/ordered_phase_cover/shell_envelopes|shell-envelope repair]]
keeps the uniform estimate open.

## Roadmap

The finite nonmonotonicity proposition is closed at author standing.
The full cycle target and its missing consumers remain in the
[[research/models_computation/ordered_phase_cover/sketch|complete sketch]].
