---
name: spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence
desc: |
  Exact-integer evidence for the FLOOR-forced word-law lead: the
  target-2 greedy band's certificates and 10,000-block replay, the
  H2 score law, anchor factorisation and carry comparisons on honest
  orbit prefixes, L325's finite odd-clock identities, an algebraic
  model separating finite factor mass from unbounded mantissas, the
  L325(e) tame-ledger identities and W-tame/R_p dictionary, the
  telescope's exact product bound, and the band family on a ladder
  of targets straddling c = 1. Every family carries a firing
  mutation.
tags: []
sources: []
created: 2026-07-30T07:00:00Z
updated: 2026-07-30T08:30:46Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/converge_claims.py|converge_claims.py]]:
Standard-library exact driver for the discharge, telescope, and
band-family legs; prints per-family counts and `OVERALL PASS`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/main.py|main.py]]:
Standard-library exact driver. The optional positional output
directory defaults beside the driver and receives `summary.json`.

***

From the repository root:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/main.py /tmp/floor_forced_word_law
```

The driver uses only integers and `Fraction`. Exit 0 plus the final
`OVERALL PASS` is the finite evidence verdict. It checks:

1. the four integer certificates in the all-step band proof;
2. 10,000 exact greedy blocks, with both sides of the band read as integer
   power comparisons;
3. the suffix-score drop and `Q in {1,4}` on every checked block;
4. the exact anchor factorisation, L379 bracket, carry comparison, and
   anchor/odd-run reciprocal comparison on honest orbit prefixes;
5. L325's two renormalisation identities on independent odd-clock prefixes;
6. a non-orbit algebraic model with unbounded odd mantissas and total factor
   mass strictly below `1/3`, separating the two meanings of “bank”.

The reverse-greedy mutation must break the band, and dropping or sign-flipping
the bank factor must break every honest-hop factorisation. The computation
cannot prove FLOOR, infinite convergence, divergence, or infinite orbit
realization; those are proof/import obligations on the parent page.

The second driver:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/converge_claims.py
```

covers the discharge, telescope, and family legs: the `L325`(e) ledger
identity and tame-value bound on honest prefixes, the `W`-tame/`R_p`
dictionary, `L379`'s per-hop bracket with the exact product bound
`P_N <= 1/(1 - sum u)`, and the greedy band on a ladder of targets straddling
`c = 1`. Standard library only; every family carries a firing mutation, and
the certificate-redundancy identity `alpha + beta = log_2(3/2)` is checked
exactly.
