---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/fixtures
desc: 'Fixture data for the Zone-II verifier harness: primality_certificates.json, the recursively verified complete-factorization Pocklington certificates for the conductor factors; common.py re-verifies every factorization, prime certificate, congruence, and gcd witness at run time, so the fixture''s truth does not depend on its generator.'
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/fixtures

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/evidence/verify/harness/fixtures/primality_certificates.json|primality_certificates.json]]: ...

***

One fixture: the Pocklington certificate file consumed by the
harness, carrying its records, roots, and theorem parameters. Every
certificate is independently re-verified at run time, so the file is
a cache of certified data, not trusted input.
