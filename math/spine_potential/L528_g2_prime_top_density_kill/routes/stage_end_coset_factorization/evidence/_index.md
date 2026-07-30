---
name: spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/evidence
desc: |
  Machine evidence for the route's identity layer and escape profiles:
  every identity of the layer holds exhaustively at word length 12 with
  the coasting control and the count-bank exchange (mutation-convicted),
  and the (xi - Gamma)/A = n_min profiles escape on every designed
  saturated-dip and mechanical family while genuine controls stay
  fixed-realizer-bounded.
tags: []
sources: []
created: 2026-07-30T01:30:00Z
updated: 2026-07-30T01:40:48Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/evidence/escape_profiles.py|escape_profiles.py]]:
same arithmetic law; exits nonzero if any designed family fails the
registered word-H2/CT/carry conditions, if the exact identity
(xi − Gamma)/A = n_min fails on any table row, if a designed family
fails to escape, or if a genuine control violates the fixed-realizer
bound n_min ≤ seed.

[[spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/evidence/main.py|main.py]]:
stdlib only, exact `int`/`Fraction` arithmetic on every decisive path.
Exits nonzero on any identity failure, on a missed exchange point, or if
the duplicate-value mutation fails to be convicted.

[[spine_potential/L528_g2_prime_top_density_kill/routes/stage_end_coset_factorization/evidence/mechanical_word.py|mechanical_word.py]]:
the certified mechanical-word generator the escape leg loads (certified
rational enclosures of log_3 2; zero ambiguous-floor fallbacks on every
run recorded here).

***

**What `main.py` checks.** The identity layer on all 4,096 binary words
of length 12 — affine carry, Terras residue, least-realizer
factorization n_min = D + (xi − 1)/A, xi-coset floor, saturation
identity, climb-necessity dip cap, coasting-trap law — whenever each
identity's hypotheses apply, with zero tolerated failures; the (10)^∞
coasting control (least realizer stays 1 through 32 blocks); and the
count–bank exchange inequality at every distinct-prefix point of the
four registered long-climb orbits (seeds 27, 703, 26623, 77031: 593
points, max nu 33/44/36/47), together with the duplicate-value mutation
that removes the distinctness premise and must violate the inequality
(it does: the return word [1,1,3] supplies three counted values below
target 5 against cap 2) — distinctness is load-bearing.

**What `escape_profiles.py` checks.** Exact (xi − Gamma)/A = n_min on
every profiled checkpoint (the identity, then the least-coset-above-floor
characterization), and the escape/boundedness dichotomy on both sides of
the realizer equivalence: three saturated-dip designed variants
(word-H2 depth-2 anchors, tame visits, growing carry) escape at
log2 n_min ≈ N, the certified critical mechanical word escapes with
growing carry, and the four genuine controls stay
fixed-realizer-bounded (n_min ≤ seed at every checkpoint). Bare-run
profile: saturated steps 1,600, mechanical prefix 10,000. A wider
deterministic run of the same script
(`--saturated-steps 5000 --mechanical-max 100000`) is clean and reaches
log2 n_min = 99,998.87 at N = 100,000 with displayed carry growth
+10.15 bits from N = 100.

**What this does not check.** No finite run bears on the route's open
content — the clause-(ii)-side forcing of non-realizability — or on
SC_HIRC itself; the escape leg's designed families are fence sanity
(per the realizer equivalence on the route page, a bounded designed
enemy would have to construct the fixed divergent orbit the door
excludes).
