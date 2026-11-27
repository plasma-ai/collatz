---
name: theory/g0_cycles/L8623_uniform_paired_seed_drop
desc: "An ordinary native paired family has unbounded total debt drop from crossing seeds while retaining equal initial and final grammar phases."
id: L8623
statement: |
  There is a constant C such that every finite positive-debt native paired carry path Y=2^d X+L, starting at a crossing seed with d>=3 and positive odd L satisfying 3L+1<2^d, crossing to negative carry on its first row, and ending at the same pair of grammar phases at which it started, has initial debt minus final debt at most C. Both words are fragments of the automaton B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B, and X,Y are positive ordinary odd integers.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# theory/g0_cycles/L8623_uniform_paired_seed_drop

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8623_uniform_paired_seed_drop/_refutation|_refutation]]: Exact ordinary lifts of the 1122 versus 2222 phase circuit and its saturated suffix budget.

***

**Standing.** Refuted at author tier 0. The family in
[_refutation.md](_refutation.md) drops debt by $2r$ for every $r\ge1$.
It does not reach zero debt and does not close a source cycle.

The [[research/g0_cycles/nonone_returns/seed_tail_obstructions|tail account]]
explains why this defeats a phase-only incompatibility between suffix
growth and debt repayment. It does not refute a bound restricted to the
post-free tail or the
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|seeded height repair]].

## How to verify

Read the all-parameter argument and run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/main.py
```

The shared entry point replays ordinary lifts for $1\le r\le128$.
Finite replay checks the formulas; the proof supplies the unbounded family.

## Roadmap

The refutation is complete at author standing. Arithmetic source history
remains necessary for the proposed seed-confinement proof.
