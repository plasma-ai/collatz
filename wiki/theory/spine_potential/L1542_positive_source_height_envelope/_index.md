---
name: theory/spine_potential/L1542_positive_source_height_envelope
desc: An exact Bellman height minimum equals the minimum over positive integer sources; its escape is equivalent to absence of divergent orbits.
tags: []
sources: []
id: L1542
statement: |
  Let T(n)=n/2 for even n and (3n+1)/2 for odd n, on positive integers.
  For a binary word w of length N and odd count o>=1 write
  F_w(x)=(3^o*x+C_w)/2^N and let q_w be the least positive residue of
  2^(-N)*C_w modulo 3^o. For each unit q modulo 3^o let ell_o(q)
  be the minimum length of a word with that count and residue, and put
  B_o=min_q 2^ell_o(q)*q/3^o. If t_o=t_o(n) is the time immediately
  after the oth odd step of n and H_o(n)=2^t_o*T^t_o(n)/3^o, then
  B_o=min_{n>=1} H_o(n), with attained minima and H_o(n)>n.
  For every U>=B_o the minimum may be restricted to 1<=n<=floor(U).
  One has B_1=4/3 and B_o>=B_(o-1)+2^(o-1)/3^o for o>=2.
  Moreover B_o tends to infinity if and only if no positive orbit tends
  to infinity. If divergent sources exist, lim_o B_o is the attained
  minimum of their finite normalized completions
  L(n)=lim_t 2^t*T^t(n)/3^O_t, where O_t counts odd inputs before t.
  No escape estimate or exclusion of nontrivial cycles is asserted.
status: proved
tier: 0
lean: Collatz.L1542.claim
depends_on: [L6000]
created: 2026-10-26T10:05:00Z
updated: 2026-11-25T01:24:40Z
---

# theory/spine_potential/L1542_positive_source_height_envelope

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1542_positive_source_height_envelope/_proof|_proof]]: Positive source integrality identifies the exact envelope; finite source compactness and reciprocal summability determine its strength.

***

The envelope gives a finite exact computation at each odd count. Its
coercivity remains an equivalent no-divergence problem, with cycle
exclusion still required for the full conjecture.

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L1542.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide); its
proof imports the Lean proof of L6000. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite normalized completion on each divergent positive orbit]].
The finite-source identity and Bellman increment do not need that input.

**How to verify.** Read the integer endpoint guard, the two directions of
the minimum identity, and the repeated-source argument in the proof.
From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/main.py
```

The finite comparisons support the formulas and named witnesses; they do
not prove escape. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|inverse-height attempt]]
records the failed coercive estimates and the remaining source-specific
construction.

## Roadmap

The stated identities and equivalence are proved at author standing.
The strictly increasing lower bound is summable. No coercive estimate or
weaker keystone is established.
