---
name: g2_divergence/zeta/L268_chi_completeness_rotation/evidence/verify
desc: |
  Second-route check for L268 from the fresh-context adversarial
  round: a fresh-c harness at eleven moduli the primary never
  touches (composite and 3-divisible c included), depths scaled to
  the widening E-window, covering 59 hit-rotations on
  gcd(|c|, |d|) > 1 cells -- forward realization of every hit by
  exact simulation, necklace closure with all rotation-value laws,
  a criterion-free converse sweep, and a sweep-miss leg. Exit 0 =
  survives.
tags: []
sources: []
created: 2026-07-24T03:18:43Z
updated: 2026-07-24T03:18:43Z
---

# g2_divergence/zeta/L268_chi_completeness_rotation/evidence/verify

[[g2_divergence/zeta/L268_chi_completeness_rotation/evidence/_index|..]]

[[g2_divergence/zeta/L268_chi_completeness_rotation/evidence/verify/main.py|main.py]]: A
fresh-c harness re-derived with no import of the claim's evidence
code, attacking eleven moduli the primary never touches (composite
and 3-divisible c included, 59 hit-rotations on gcd(|c|, |d|) > 1
cells). Per modulus it enumerates criterion hits over provably
complete word windows, realizes every hit by exact orbit simulation,
checks necklace closure with all rotation-value laws, and runs a
criterion-free converse orbit sweep plus a sweep-miss leg.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the zeta line during L268's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim. It is fully independent of the primary
[[g2_divergence/zeta/L268_chi_completeness_rotation/evidence/_index|evidence]]
harness, which exercises only c in {-1, +1, +5}.

**What it closes.** The claim quantifies over ALL odd c != 0. This
route attacks eleven fresh moduli (+-3, -5, +-7, +-11, +9, +-15,
+27 -- composite and 3-divisible c included), with depths scaled to
the widening E-window, and specifically covers 59 hit-rotations on
gcd(|c|, |d|) > 1 cells, where the divisibility runs through c --
arithmetic the twin moduli never exercise (e.g. the c = +7 cycle
{5, 11} with d = 7 dividing c alone). Checks per modulus: forward
realization of every criterion hit by exact orbit simulation,
necklace closure with positivity/oddness/integrality of every
rotation value, the converse via a criterion-free orbit sweep, and
a sweep-miss leg confirming the criterion finds everything the
sweep finds.

**Running it.** `python3 main.py` (~3 s; flags ignored -- quick and
full are identical; exit 0 = green).
