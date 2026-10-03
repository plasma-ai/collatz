---
name: theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness
desc: |
  Independent exact checks of the L315 and L568 interfaces consumed by
  the bare-spine derivation, including mutation probes and retained finite
  results. The accompanying README describes their scope and invocation.
tags: []
sources: []
created: 2026-09-05T00:54:50Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/_index|..]]

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/README|README]]: Exact reruns, frozen input, finite coverage, and negative controls for the
independent bare-spine and anchor-transport verification instruments.

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/l315_result.json|l315_result.json]]: ...

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/l568_result.json|l568_result.json]]: ...

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/mutation_audit.py|mutation_audit.py]]: ...

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/mutation_result.json|mutation_result.json]]: ...

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/verify_l315.py|verify_l315.py]]: ...

[[theory/spine_potential/L693_bare_spine_fiber_enumeration/derivation/evidence/verify/harness/verify_l568.py|verify_l568.py]]: ...

***

This harness collects independent exact checks of the L315 and L568 interfaces
used by the bare-spine derivation, together with mutation probes and retained
finite results. Its README describes the frozen input, finite coverage,
negative controls, and invocation.

`verify_l315.py` takes an extraction of the keyhole lead's driver as it
stood on 2026-07-31 (`mutation_audit.py` drives it); it is declared
historical and is not rerun.
