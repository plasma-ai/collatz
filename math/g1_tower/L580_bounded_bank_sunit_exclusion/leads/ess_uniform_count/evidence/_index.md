---
name: g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence
desc: |
  The preserved fresh-context reproduction leg for the ESSCOUNT
  docket: 5,000 real parity-run chains for each W = 1..4 (20,000
  total), bridge/nondegeneracy/recovery checks, the exponent
  lattice compiled independently with symbolic ranks 3,5,7,9,
  constant-offset and bridge-sign mutations rejected, and the
  exact sentinel — under an exit-determining wrapper with a
  two-mutation scratch-copy audit.
tags: []
sources: []
created: 2026-07-30T13:27:09Z
updated: 2026-07-30T13:27:09Z
---

# g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/_index|..]]

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence/main.py|main.py]]: Exit-determining wrapper: fixed bounds (10,000 seeds, W ≤ 4,
step cap 1,000), output read-back, and aggregate checks — 20,000
distinct real chains, symbolic ranks 3,5,7,9, the mutation
rejections, and the exact sentinel.

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence/mutation_audit.py|mutation_audit.py]]: Scratch-copy mutation audit (ruling iv): corrupts the wrapper's
expected rank and chain count; both mutants must exit nonzero at
the intended check.

[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/ess_uniform_count/evidence/provenance.sha256|provenance.sha256]]: ...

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
the docket named, preserved byte-exact.
