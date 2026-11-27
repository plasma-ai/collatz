---
name: theory/g0_cycles/L9045_complete_source_run_quotients
desc: "Exact positive run quotients retain the complete closing divisor and necessary ordinary size bounds."
tags: []
sources: []
id: L9045
statement: |
  Let w be a nonconstant binary word with D>0, G=gcd(N(w),D), and
  delta=D/G. At each valley rotate w=P 2^n, where n is the preceding
  maximal two-run and P begins with the following maximal one-run 1^r.
  Put C=N(P)-D(P), T=C/(2G), H=(N(w)+D)/(2^(r+1)G).
  Then N(w)-D=3^n C, gcd(C/2,D)=G, and T,H are positive odd integers.
  Writing r_i,n_i for consecutive one- and two-runs, they satisfy
  2^r_i H_i-3^n_(i-1) T_i=delta and
  3^r_i H_i-4^n_i T_(i+1)=delta. Conversely positive odd integral
  solutions of these equations for an odd positive delta reconstruct
  the indicated native 3x+delta cycle. For delta=1, T_i=5 mod6 and
  H_i=1 mod6 for even r_i, or 5 mod6 for odd r_i.
  All these coordinates are invariant under repeated presentation.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:25:37Z
---

# theory/g0_cycles/L9045_complete_source_run_quotients

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9045_complete_source_run_quotients/_proof|_proof]]: Exact positive run quotients retain the complete closing divisor and necessary ordinary size bounds.

***

**Standing.** Author-recorded, tier 0. No independent review or formal verification is claimed.

**Conventions.** For a positive exponent word w, let K=|w|, A=sum(w),
N(w)=sum_j 3^(K-1-j)2^(sum_(i<j)w_i), and D(w)=2^A-3^K.
Its primitive rank is (A-K,b) on its primitive root, where b counts
letters above one. Ordinary means D>0 and D divides N(w). A binary
word has letters in {1,2}; nonbinary means some letter is at least three.
Powers of a word denote concatenation. Empty words have N=0,K=A=0.

[Proof](_proof.md) gives the argument and its exact scope.

[[theory/g0_cycles/L9049_size_conditioned_pulse_supplier/_index|The open size-conditioned selector]] uses the necessary real bounds T/delta>=1 and H/delta>=1. Their sufficiency is not proved.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/recursive_denominator_targets/evidence/main.py
```

The [[research/g0_cycles/recursive_denominator_targets/evidence/_index|evidence account specifies the exact finite
domains and replay obligations]]. Replay is author evidence, not independent
verification of an infinite theorem.

## Roadmap

The stated result has no remaining mathematical gap at author standing. The general ordinary source supplier remains open.
