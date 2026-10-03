---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness
desc: 'The runnable verifier-side harness for the Zone-II statement, written from the frozen card''s definitions rather than the author''s probe code: seven audit legs plus an author-gate attack, driven by run_all.py, with the Pocklington primality fixtures re-verified independently; the expected verdict is 15 corroborations and 1 reproduced refutation of the author''s exit-gating claim.'
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-10-03T02:46:41Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/README|README]]: Runnable verifier-side harness for the Zone-II statement frozen on 2026-07-30, adopted whole from the verifier; exact rerun command, arithmetic discipline, disjoint-route rationale, and per-module falsifiers.

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/author_gate_attack.py|author_gate_attack.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c1_coordinate.py|c1_coordinate.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c2_s1.py|c2_s1.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c3_gap.py|c3_gap.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c4_s2.py|c4_s2.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c5_deep.py|c5_deep.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c6_census_pole.py|c6_census_pole.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/c7_sibling.py|c7_sibling.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/common.py|common.py]]: ...

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/fixtures/_index|fixtures/]]: Fixture data for the Zone-II verifier harness: primality_certificates.json, the recursively verified complete-factorization Pocklington certificates for the conductor factors; common.py re-verifies every factorization, prime certificate, congruence, and gcd witness at run time, so the fixture's truth does not depend on its generator.

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/run_all.py|run_all.py]]: ...

***

The adopted verifier-side harness: seven audit legs and an
author-gate attack, all written from the frozen card's definitions
and dispatched by run_all.py. Every load-bearing decision is exact
integer arithmetic, and the fixtures' primality certificates are
re-verified by common.py, so their truth does not depend on the
generator. The expected pass line reports 15 corroborations and 1
reproduced refutation — the frozen author's false exit-gating claim,
not a harness failure.

`author_gate_attack.py` reproduces the accepted-corruption exit of the
author's aggregator as it stood on 2026-07-30 (the current aggregator
reports the corrupted probes FAIL and exits 1); it and `run_all.py`, which
requires that reproduced refutation among its sixteen outputs, are declared
historical and are not rerun.
