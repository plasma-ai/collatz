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
  of targets straddling c = 1, plus the mantissa layer: the hop
  law and lifting cylinder by orbit walk, the twin lane, the
  periodic-word sign dichotomy, the seed floor to N = 6000, and
  the coset-floor identity. Every family carries a firing
  mutation.
tags: []
sources: []
created: 2026-07-30T07:00:00Z
updated: 2026-07-30T11:00:43Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/converge_claims.py|converge_claims.py]]:
Standard-library exact driver for the discharge, telescope, and
band-family legs; prints per-family counts and `OVERALL PASS`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/main.py|main.py]]:
Standard-library exact driver. The optional positional output
directory defaults beside the driver and receives `summary.json`.

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/mantissa_layer.py|mantissa_layer.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/seed_floor.py|seed_floor.py]]: ...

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
exactly. The error-upgrade mutation is verdict-bearing: at the documented
defaults it must fire exactly `240 - 8 = 232` times.

The mantissa-layer driver:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/mantissa_layer.py --output-dir /tmp/mantissa_layer
```

reads anchors off genuine Lagarias-`T` orbits, never off algebraic
surrogates. At the documented defaults the hop law and exact matching
condition cover 16,000 hops, and the lifting cylinder exhausts 1,088 words
over 6,487,200 odd seeds with two-sided modulus minimality. It also checks the
one-hop counterexample to the
one-bit-smaller modulus, the constant word's `-1` seed and prefix cap, the
`3x - 1` twin lane (flipped carry; the constant word realized by the
`5 -> 7 -> 10 -> 5` cycle), the greedy band with its induction constants, the
endpoint-coset statistics, the periodic-word sign dichotomy (1,884 words,
including the contracting nonintegral control `3/5`), the corner
cylinder-mass identities and seed count, the rationality-kill
refutation, a firing sign mutation per word, and the coset-floor identity at
every bite index. Every report field is an integer, rational pair, or string;
no float is emitted under the exact-arithmetic label. About one to two
minutes; exit 0 plus `ALL CHECKS PASSED` is the verdict.

The primary `main.py` also gates the exact floor-stall witness `r_75=r_76`
and the contracting nonintegral fixed point, so neither corrected
consequence can regress silently.

The seed-floor driver:

```sh
python3 math/spine_potential/L528_g2_prime_top_density_kill/leads/floor_forced_word_law/evidence/seed_floor.py --output-dir /tmp/seed_floor --max-n 6000
```

computes the unconditional seed floor `r_N` for the witness word to
`N = 6000` (a 16,298-bit integer), the coset-floor race (the crossover lands
on the computed depth, asserted within one index), and the floor's sharpness
control on genuine orbits. Two to four minutes; exit 0 plus
`ALL CHECKS PASSED` is the verdict.
