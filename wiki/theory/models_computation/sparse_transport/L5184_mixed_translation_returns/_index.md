---
name: theory/models_computation/sparse_transport/L5184_mixed_translation_returns
title: "L5184: Mixed translation returns and guarded logarithmic cost"
desc: "Exact paired return cylinders, source clocks and a logarithmic merger bound when at most four groups expand."
tags: []
sources: []
id: L5184
statement: "Write rank(x)=2^(k+s)v when x+1=2^k 3^s v with x positive odd and gcd(v,6)=1; this canonical rank is the record 2^j v of L5167 at pi(x)=(j,v). For n=2098057969659+3*2^59*l, l>=0, R=rank(n)=n+1 and m=(3n+11)/4, the actual clocks 53/51 reach (z,z+6). The D, P and E words and exact guards in the proof give two returns and a merger. A code D P^p_1 ... D P^p_r E has Q clocks 20+3r+2S+epsilon and 14+3r+2S, where S=sum p_i and epsilon is one exactly when the common endpoint is even. If at most four p_i are at least 14, its correction norm is less than 1212 ln R+2483 and rank(m)<=(8/9)R. Every finite D/P code starting with D, with any prescribed final odd binary residue, occurs on a positive original progression; this retains its coupled ternary conditions and does not imply infinite realization."
status: proved
tier: 0
lean: Collatz.L5184.claim
depends_on: ["L5150", "L5167"]
created: 2026-10-27T00:00:00Z
updated: 2026-11-23T20:33:20Z
---

# L5184: Mixed translation returns and guarded logarithmic cost

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_proof|_proof]]: Exact paired return cylinders, source clocks and a logarithmic merger bound when at most four groups expand.

***

Write rank(x)=2^(k+s)v when x+1=2^k 3^s v with x positive odd and gcd(v,6)=1; this canonical rank is the record 2^j v of L5167 at pi(x)=(j,v). For n=2098057969659+3*2^59*l, l>=0, R=rank(n)=n+1 and m=(3n+11)/4, the actual clocks 53/51 reach (z,z+6). The D, P and E words and exact guards in the proof give two returns and a merger. A code D P^p_1 ... D P^p_r E has Q clocks 20+3r+2S+epsilon and 14+3r+2S, where S=sum p_i and epsilon is one exactly when the common endpoint is even. If at most four p_i are at least 14, its correction norm is less than 1212 ln R+2483 and rank(m)<=(8/9)R. Every finite D/P code starting with D, with any prescribed final odd binary residue, occurs on a positive original progression; this retains its coupled ternary conditions and does not imply infinite realization.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150 supplies the quotient and original-source convention]]; [[theory/models_computation/sparse_transport/L5167_logarithmic_cost_transport/_index|L5167 supplies the record 2^j v used here as the canonical rank, and turns the rank decrease and logarithmic clock bound into a summable correction]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. The declaration named
in the `lean:` field, `Collatz.L5184.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide); its proof uses the Lean modules of L5150 (the burst
quotient and the pushforward) and L5167 (the record). No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that declaration
are retained, so the tier stays as recorded and no independent review is
claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
