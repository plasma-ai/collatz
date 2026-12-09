---
name: research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/evidence
desc: |
  chain_probe.py: exhaustive cell battery (--cells 5:8,7:12,12:20
  --max-a 20 --json-out <path>, the JSON report written to the
  required output path) verifying the collision law, composition,
  the consecutive-chain generation, the v_3(L) formula, and the
  signed twin control.
  moment_bridge_audit.py: the exact prime-power and cross-prime
  controls bounding the reduction's scope. moment_bridge_audit.md:
  the audit prose. Integer-only; both scripts exit 0 from this
  location.
tags: []
sources: []
created: 2026-08-01T01:47:30Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/evidence/chain_probe.py|chain_probe.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/evidence/moment_bridge_audit|moment_bridge_audit]]: Scope audit for the consecutive-chain reduction: it makes the
within-prime repeat-hit component exact and one-dimensional but does
not identify the lcm negative moment with a second moment — prime
powers and cross-prime coupling are independent layers, each with an
exact counterexample, so a usable bridge still needs the chain law
at every p^e, a first-hit law, and a joint-prime assembly under the
survivor conditioning.

[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/consecutive_chain_conductor_recycling/evidence/moment_bridge_audit.py|moment_bridge_audit.py]]: ...

***

- `chain_probe.py` — the exhaustive three-cell battery.
- `moment_bridge_audit.py`, `moment_bridge_audit.md` — scope controls.

The Python scripts in this folder are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
