---
name: research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/evidence
desc: |
  The preserved fresh-context reproduction leg from the lead's
  independent verification pass: 5,000 real parity-run chains for
  each W = 1..4 (20,000 total), bridge/nondegeneracy/recovery
  checks, the exponent lattice compiled independently with symbolic
  ranks 3,5,7,9, constant-offset and bridge-sign mutations rejected,
  and the exact sentinel — under an exit-determining wrapper with a
  two-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/evidence

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/_index|..]]

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/evidence/main.py|main.py]]: ...

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/evidence/mutation_audit.py|mutation_audit.py]]: ...

[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/ess_uniform_count/evidence/provenance.sha256|provenance.sha256]]: ...

***

The helper `util/verify_leg.py` is a byte-exact copy of the
fresh-context verifier's disjoint implementation (it generates real
parity-run chains, checks L580(b)'s endpoint-only bridge identity,
nondegeneracy and recovery, and compiles the exponent lattice
independently of the lead's own construction); `provenance.sha256`
records the identical digest of the source and staged bytes. The wrapper
supplies the corpus evidence contract on top: deterministic fixed
bounds, a default output directory beside the driver, read-back checks,
and nonzero exit on any failed asserted content.

```sh
python3 main.py            # about a minute; exit 0 = green
python3 mutation_audit.py  # both planted mutants must die at their checks
```

Nothing here moves a tier: the lead's verdict remains conditional on
L580, read live at its row, and this directory is the reproduction leg
that verification pass named, preserved byte-exact.
