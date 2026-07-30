---
name: spine_potential/L528_g2_prime_top_density_kill/leads/phi_aff_critical_affine_charge/evidence
desc: |
  Machine evidence for the band-narrow decision: the complete
  length-19 factor census of the mechanical word yields six exact
  return carries, uniformly bounded with positive per-return
  dispersion for every phase, so both registered comparator scores
  diverge to minus infinity on the whole mechanical stratum.
tags: []
sources: []
created: 2026-07-30T01:40:00Z
updated: 2026-07-30T01:40:48Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/phi_aff_critical_affine_charge/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/phi_aff_critical_affine_charge/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/phi_aff_critical_affine_charge/evidence/main.py|main.py]]:
stdlib only, exact `int`/`Fraction` arithmetic on every decisive path
(the mechanical word rides certified rational enclosures of log_3 2
from
[[spine_potential/L528_g2_prime_top_density_kill/leads/phi_aff_critical_affine_charge/evidence/mechanical_word.py|mechanical_word.py]];
zero ambiguous-floor fallbacks tolerated). Exits nonzero if the factor
census is incomplete (fewer or more than n+1 distinct length-n
factors), if any phase's return-word set differs from the certified
six, if any carry exceeds 6805/2048, or if any return word has
3^O = 2^L (which would zero its dispersion increment).

[[spine_potential/L528_g2_prime_top_density_kill/leads/phi_aff_critical_affine_charge/evidence/mechanical_word.py|mechanical_word.py]]:
the certified mechanical-word generator main.py loads (certified
rational enclosures of log_3 2; zero ambiguous-floor fallbacks
tolerated); also carries the comparator-run machinery whose wider flags
are quoted below.

***

**What it checks.** On the exact Beatty prefix (bare run: 10,000
letters), the complete census of length-19 factors — exactly 20, the
n+1 complexity of an irrational rotation coding, so the census exhausts
every phase's local type/next-return possibilities through the observed
maximum return gap 11 — and, per type at V ∈ {2, 3}, the exact return
words and affine carries B: six tokens total (557/256, 6805/2048, 5/8,
23/32, 7/8, 29/32), every discount pair with 3^O ≠ 2^L. An independent
rerun at prefix 100,000 matches the classification at parsed-data
level. The comparator consequence (both registered scores → −∞ for
every phase) follows by the rotation-cell argument recorded on the lead
page; the wider canonical-phase comparator run (prefix 10^6, six carry
tokens unchanged, second-half scores −14.07 and −5.66) used the same
generator with flags `--lengths 100000 1000000 --Vs 2 3`.

**What it does not check.** Nothing here touches Phi_aff's global pinch
clauses (G1–G3) or SC_HIRC: the census decides the mechanical
band-narrow stratum only.
