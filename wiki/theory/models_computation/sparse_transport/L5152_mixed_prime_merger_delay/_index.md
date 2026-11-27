---
name: theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay
title: "L5152: mixed-prime delay for smaller-integer mergers"
desc: "Two infinite CRT families, including a ternary unit family, escape every fixed radius of bidirectional shortcut descent."
tags: []
sources: []
id: L5152
statement: "Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd positive n, and view each directed edge n to T(n) as an undirected edge on the positive integers. For every D>=1, epsilon in {0,1}, and positive integer n satisfying n=-1 mod 2^D and n=epsilon mod 3^D, every positive integer at undirected graph distance at most D from n is at least n. Thus there is no universal finite radius for coalescence to a smaller positive integer."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:31:46Z
updated: 2026-10-26T12:31:46Z
---

# L5152: mixed-prime delay for smaller-integer mergers

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5152_mixed_prime_merger_delay/_proof|_proof]]: A shortest-path normal form and integer inverse legality keep affine images above the original source.

***

The [proof](_proof.md) concerns actual positive integer paths, with
inverse odd steps allowed only at integers congruent to 2 modulo 3.
Both CRT classes contain arbitrarily large positive integers. The
epsilon=1 class remains after multiples of three have been excluded.

This is a delay theorem. It rules out finite bounded-radius catalogues,
not variable-depth mergers, another ordering of sources, or global
positive transport. It supplies no nonterminating integer orbit.
The proof and finite checks are author-recorded, tier 0.

## Roadmap

The stated bound is proved. An adaptive merger construction must work
beyond the finite binary and ternary precision used here; that missing
input is explained in the
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/merger_methods|merger continuation analysis]].

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/main.py

The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|shared evidence]]
enumerates the literal undirected balls around the least CRT representatives
for D=1,...,18. The all-D statement rests on the proof.
