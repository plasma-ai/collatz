---
name: theory/spine_potential/L10884_aligned_language_small_representative
desc: "The three expanding aligned block languages have an open uniform prohibition on small positive representatives beyond a linear horizon."
tags: []
sources: []
id: L10884
statement: |
  For each of the pairs L={1101110,1110110}, {110,101}, and
  {11110111000,11110110100}, let q be its block length.
  There exist c>0 and an infinite set S of positive integers H such
  that no z in [2^H,2^(H+1)) has its first q*ceil(cH/q) shortcut
  parities equal to a concatenation of ceil(cH/q) blocks from L,
  for every H in S. The constants and set S may depend on L.
status: open
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-11-30T18:25:42Z
---

# theory/spine_potential/L10884_aligned_language_small_representative

[[theory/spine_potential/_index|..]]

***

**Standing.** Open. No uniform proof or refutation is supplied.

This bounded-horizon language supplier is open. An infinite aligned
realization grows at aligned endpoints, whose ratios are eventually
between one and two. Those endpoints meet every large dyadic band
and have another infinite aligned future. The stated estimate for any
one pair would therefore exclude its infinite positive-integer
realizations. [[theory/spine_potential/L10877_expanding_periodic_word_exclusion/_index|L10877]] supplies the exact block multipliers and proves
only the fixed-period exclusion; it does not constrain arbitrary switches.

The source residue for a word is built by the exact affine parity
congruence, then its positive representative z=2^H+a is followed with
all guards. The retained bounded test enumerates all aligned prefixes
of one through eight blocks of each pair and keeps a maximizing
positive original for every depth. No bounded-excess or random-word
heuristic is used as a premise. A successful [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] supplier would exclude
all three infinite languages. No implication to this uniform finite-prefix
statement is proved. The Z-number bridge L9570 is unused.

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

For the pairs `{1101110, 1110110}` and `{110, 101}` a sufficient
condition is stated on
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|the research page on the block problem of L9400]]:
infinitely many lengths j at which no end of a word of j blocks is
congruent, modulo `2^(qj)`, to the least start of a word of j blocks.
It gives the estimate with `c = 2`. It is open, and it is checked there
at every `j <= 14`.

## Roadmap

Prove or refute the stated estimate while retaining its actual source labels and quantifiers.
