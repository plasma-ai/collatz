---
name: theory/g2_divergence/L4737_positive_prefix_tie_family
title: A positive-prefix equal-price merger family
desc: Two ordinary sources four apart have literal equal-price words with every nonempty prefix price above one; a ternary subclass has a fully paid predecessor of relative gain 3/2.
tags: []
sources: []
id: L4737
statement: >-
  Let T(n)=(3n+1)/2 for positive odd n and T(n)=n/2 for even n,
  and price a parity word of length L with k ones by 3^k/2^L.
  For r>=1 let W_r=111111110111101(101)^r11011010101010000 and
  V_r=110110111001101(110)^r10101101110011011, with juxtaposition
  denoting concatenation. Put k_r=21+2r and L_r=32+3r. Each word
  has k_r ones and length L_r. There is one residue class n modulo
  2^L_r realizing W_r, all of whose positive representatives exceed
  four. For every such n, n-4 realizes V_r and
  T^L_r(n)=T^L_r(n-4). Both complete prices equal 3^k_r/2^L_r,
  and every nonempty prefix of either word has price strictly above
  one. If n is divisible by three, z=(2n-9)/3 is a positive odd
  integer with T(z)=n-4, and its full relative gain against n at
  this common endpoint is 3/2. At an occurrence of W_r one has
  v_2(59049n+69545)=16+3r, so a fixed positive n admits at most one r.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:16:31Z
---

# A positive-prefix equal-price merger family

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4737_positive_prefix_tie_family/_proof|_proof]]: A paired affine relation survives a repeated block and is annihilated by two fixed suffixes; binary source cylinders make every finite word ordinary.

***

**Standing.** Complete author-recorded argument, tier 0. No independent
verification or solution of GE_bin or L528 is asserted.

The [_proof.md](_proof.md) derives the identity, the literal source
classes, prefix inequalities and fixed-source restriction. In particular,
the ordinary sources 66208825087 and 66208825083 meet at the odd integer
181407355127 after 35 shortcut steps and 23 odd steps, each at price
94143178827/34359738368. This refutes a general prohibition on equal-price
mergers under positive prefix prices.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/_index|equal-price descent sketch]]
explains how occurrence at a lexicographic potential minimum would give a
contradiction, and why existence of the family does not supply occurrence.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/evidence/main.py
```

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/evidence/_index|evidence scope]]
separates the parameterized proof from finite literal history checks.

## Roadmap

The stated family is proved at author scope. Forcing its occurrence, or
that of another paid word, at every hypothetical ordinary potential minimum
remains open. Varying the representative or r is not that missing input.
