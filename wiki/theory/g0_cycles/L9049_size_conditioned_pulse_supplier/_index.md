---
name: theory/g0_cycles/L9049_size_conditioned_pulse_supplier
desc: "An open full-source size condition for an exact-gcd strict pulse target."
tags: []
sources: []
id: L9049
statement: |
  Let w be a primitive nonconstant binary source with D>0,
  G=gcd(N(w),D), delta=D/G. At each valley write its rotation P 2^n,
  where n is the preceding maximal two-run and 1^r starts P, and put
  t=(N(P)-D(P))/(2D), h=(N(P 2^n)+D)/(2^(r+1)D).
  Suppose t>=1 and h>=1 at every valley. Then at some rotation there
  is a zero-pulse or one-pulse profile in the signed_tails language,
  with H_0=1, giving a positive nonbinary target f with
  N(f)<N(w) and gcd(N(f),D)=G.
status: open
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:08:14Z
---

# theory/g0_cycles/L9049_size_conditioned_pulse_supplier

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. Finite tests do not prove this statement.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[[theory/g0_cycles/L9045_complete_source_run_quotients/_index|The complete-source quotient theorem]] proves that these
real bounds are necessary for an ordinary source. It does not prove
their sufficiency. All 293 eligible sources with cyclic 11 among the
1144 primitive necklaces in cell (17,27) have an exact-G target at their
minimum rotation. Thirteen also satisfy the stronger ordinary size bounds.
All seventeen weak-size sources in the declared divisor-conditioned
cell(29,46) also have exact-G zero-pulse targets. The1277-letter
deletion-bound witness satisfies the stronger bounds and has both
a full-identity target and an explicit zero-pulse target. These are
finite positive tests, not a proof of the proposal. The [[research/g0_cycles/recursive_denominator_targets/source_quotients|source
quotient account]] records that witness and the precise remaining implication.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

Derive a strict admitted profile from the coupled positive quotient equations, or refute this rational strengthening and use the full ordinary equations with complete-block targets. The general nonbinary ordinary supplier is separate.
