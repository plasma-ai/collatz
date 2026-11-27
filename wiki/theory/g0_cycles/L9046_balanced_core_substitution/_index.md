---
name: theory/g0_cycles/L9046_balanced_core_substitution
desc: "A balanced nonbinary core gives an exact conditional substitution on divisible two-runs."
tags: []
sources: []
id: L9046
statement: |
  Let Z be a positive nonbinary word of length d and sum 2d.
  Set B=4^d-3^d and reduce (N(Z)+B)/(2B)=a/q. Then q>1 and q is
  coprime to six. For any cyclic concatenation w of blocks
  1^r_i 2^(d m_i), r_i,m_i>=1, replace each two-run by Z^m_i.
  The resulting same-total nonbinary t satisfies
  qN(t)=aN(w)+(a-q)D. For an ordinary source at a block boundary,
  t is ordinary exactly when x=N(w)/D is -1 mod q; this admission
  is automatic if gcd(q,D)=1. For a primitive admitted ordinary source,
  the target has smaller primitive rank.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9046_balanced_core_substitution

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9046_balanced_core_substitution/_proof|_proof]]: A balanced nonbinary core gives an exact conditional substitution on divisible two-runs.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

The [[research/g0_cycles/recursive_denominator_targets/tail_dictionaries|tail dictionary account]] gives the exact 25-forcing first tests and their unresolved admission scope.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
