---
name: g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify
desc: |
  The keeper harness of the independent verification wave whose
  adversarial pass adjudicated the pre-repair statement
  refuted-as-stated -- the promised frozen Evertse-1984 SHA-256 was
  absent from the artifact -- while both S-unit reductions,
  nondegeneracy, place sets, and exponent-word recovery survived; the
  repaired statement on the card consumed those findings.
tags: []
sources: []
created: 2026-07-29T23:30:00Z
updated: 2026-08-05T02:50:54Z
---

# g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/_index|..]]

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/README|README]]: Run sheet for the independent L580 attack harness: recreating the
frozen pre-repair root for the citation-carriage leg, the exact
rerun command, structural disjointness (backwards THEOREM U word
generation, rescaled projective recovery), the mathematical
Evertse-1984 audit, and the per-leg failing inputs.

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/main.py|main.py]]: The structurally disjoint checker: generates exponent words backward
from endpoints by solving THEOREM U for each preceding mantissa,
scans proper subsums by meet-in-the-middle, recovers exponent words
from rescaled projective `Fraction` ratios, checks the Evertse
Theorem 1 hypothesis shape (place support and both nondegeneracy
mechanisms) on every generated word, and audits the citation-carriage
claim against the frozen pre-repair root, with six mutation failing
inputs.

[[g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/results.json|results.json]]: The recorded output of the wave's keeper run (zero evidentiary
weight; re-run main.py and compare).

***

Exact rerun from the repository root. The citation-carriage leg audits
the frozen pre-repair artifact, recreated first:

```sh
mkdir -p /tmp/L580_frozen_root
git archive a5e5451d0d6605183beb2ce10b43ca6afa5ae0de | tar -x -C /tmp/L580_frozen_root
python3 math/g1_tower/L580_bounded_bank_sunit_exclusion/evidence/verify/main.py \
  --d-max 3 \
  --g-max 3 \
  --endpoint-m-max 63 \
  --source-m-cap 1000000 \
  --bridge-w-max 3 \
  --saturation-hops 6 \
  --frozen-root /tmp/L580_frozen_root \
  --output /tmp/L580_verify_results.json
```

GREEN prints the generated chain counts (139, 187, and 284 chains at
widths 1, 2, 3), the projective tuple census with zero cross-word
collisions, all twelve saturation skeletons 2^N-1, 2^N-3, 2^N-5 for
N in {32, 64, 128, 256}, the six mutation failing inputs, the
citation-carriage audit record, and ends

```text
PASS L580 reductions and primary-theorem hypothesis shape; FINDING promised frozen-source hash absent
```

with exit code 0; the fresh scratch output must match the committed
`results.json`.
