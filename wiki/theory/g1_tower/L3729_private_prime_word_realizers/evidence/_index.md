---
name: theory/g1_tower/L3729_private_prime_word_realizers/evidence
desc: Ordinary iteration and exact valuations verify private-prime realizers, finite anchor profiles and the additive graph-scope counterexamples.
tags: []
sources: []
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# theory/g1_tower/L3729_private_prime_word_realizers/evidence

[[theory/g1_tower/L3729_private_prime_word_realizers/_index|..]]

[[theory/g1_tower/L3729_private_prime_word_realizers/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3729_private_prime_word_realizers/evidence/main.py
```

Allow a few seconds and well under 1 GiB, one thread. Only the standard
library and repository Checker are used. Arithmetic is exact and
checks remain active under `python -O`. Default and `--quick` run the
same cases. No files are written. The general CRT theorem is proved
in prose; these finite examples do not establish an infinite source.

`assets/witnesses.json` retains the positive realizers of word
10110111011110 for (a,c)=(3,1),(3,-1),(5,1). The driver checks every
branch, all eight block marks, primality of every designated small
prime and every required private incidence.

At sources 25 and 57, it independently reconstructs the primitive
length-time-space kernels, their positive orders 61 and 137, the
original restricted Grams and the admissible boundary path. These
checks accompany the [moment comparison](../graph_scope.md); no
large numerical moment integral is used.

The six anchor profiles are the sixty-block staircase, the distinct
prefixes of sources 2^16-1,2^32-1,2^64-1 and the retained signed and
quinary cycles. Exact gcd removal counts private prime components and
primes absent from every earlier anchor-to-anchor toll. The staircase
has sixty private components despite each of 5,7,11,13,17,19,59
dividing at least three cores. This is a finite independence witness,
not a necessity theorem for hypothetical H1 sources.
