---
name: theory/models_computation/L9238_zero_head_companions
title: "Zero heads are forced companion coincidences"
desc: "A zero-head search is exactly a comparison of two forced itineraries, with an ordinary smaller-donor consumer."
tags: []
sources: []
id: "L9238"
statement: "Let S use o(x)=(3x+1)/2 for odd x, u(x)=3x/4 for x=0 mod 4, and p(x)=(x-2)/4 for x=2 mod 4, on Z_2. A word has counts a=#o+#u, b=#o+2#u+2#p and C=2^b(T(-1)+1). For even x in Z_2, e>=1 and a nonempty literal prefix T of x, a guarded inverse word first takes T(-1) to -1 with counts (a_T+e,b_T) if and only if the forced itinerary of x_e=(x+1)/3^e-1 has a prefix W with (a_W,b_W,C_W)=(a_T+e,b_T,C_T). These prefixes have the same actual endpoint. For an ordinary odd n=2^k w-1 with w positive odd and 1<=e<=k, such a coincidence for x=3^k w-1 gives an ordinary donor m=2^(k-e)w-1<n whose S orbit meets that of n."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:05:32Z
---

# Zero heads are forced companion coincidences

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9238_zero_head_companions/_proof|_proof]]: Exact affine constants, reverse guards and the unchanged-original consumer.

***

The inverse letters are \(V(y)=(2y-1)/3\), \(U(y)=4y/3\), and
\(P(y)=4y+2\). A shadow guard requires the result to remain a dyadic
rational. Counts for inverse words are \(a_G=\#V+\#U\) and
\(b_G=\#V+2\#U+2\#P\). Words act left to right.

The equivalence compares exact affine constants and counts, not just endpoint
residues. The companion need not be an ordinary integer in the first clause.
The last clause supplies the separate ordinary-integer payment condition.

**Standing.** Author-recorded proof, tier 0; no independent review or formal proof.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/companion_dynamics/evidence/_index|companion evidence]] checks forced-path comparisons,
representation counterexamples and completed integer consumers.

From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/companion_dynamics/evidence/main.py
```

## Roadmap

The [[theory/models_computation/L9240_haar_companion_absorption/_index|Haar absorption theorem]] supplies coincidences almost
everywhere. It does not supply one on every prescribed integer trajectory.
