# research/g0_cycles/shared_integer_values/adaptive_arity/evidence/util

Integer-only reconstruction, complete candidate partitions and exact local witnesses used by the adaptive-arity evidence entry point.

`common.py` implements checked reconstruction and full valuations.
`four_value.py` covers every balanced four-value candidate by the real
and smooth-modulus partition. `small_arity.py` covers positive pairs and
signed triples. `local_tests.py` checks the repairs, prefix alternatives,
exact zeros, controls and finite further comparisons. The encompassing
`evidence/main.py` is their single evidence entry point.
