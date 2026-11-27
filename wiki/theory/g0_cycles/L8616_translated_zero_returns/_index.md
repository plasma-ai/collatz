---
name: theory/g0_cycles/L8616_translated_zero_returns
desc: "An actual Z1 source divisor supports all-length mixed returns to Q and a translated stationary Z hub."
tags: []
sources: []
id: L8616
statement: |
  Use one positive ordinary paired source with x=18w+1 and source rows
  2^(s+4)w'=3^(s+2)w+d_s, d=(0,1,5). Suppose an actual initial
  target is Z1=17w/9, with w/9 a positive odd integer. Put
  Q=(17w+1058)/2187 and B=17(w+630)/2187. For every d>=3, if the
  source follows 11 0^d 2 and then a nonzero label, the target follows
  V_d=(5,1,1,1,5,4,2,1),2^(2d-6),(3,3,2) and ends at Q. Its
  counts are (2d+5,4d+16), versus source (2d+10,4d+16).
  If the following label is zero, replace the final target two by three
  and the endpoint by Q/2. From Q, source (20)^m for m>=2, followed
  by a nonzero label, has native output alpha beta^(m-2) ending at B,
  where alpha=(1,1,3,1,2,2,4,1,1,1,2,1), beta=(1,3,1,1,1,3).
  These outputs have the exact source counts (6m,10m). In particular
  B has the native source20/target beta loop on its stated ordinary
  domain. The composite Z1-to-B still owes five target odd steps and
  does not close the original affine intercept or prove cyclic descent.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8616_translated_zero_returns

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8616_translated_zero_returns/_proof|_proof]]: An actual Z1 source divisor supports all-length mixed returns to Q and a translated stationary Z hub.

[[theory/g0_cycles/L8616_translated_zero_returns/evidence/_index|evidence/]]: Exact author checks and complete replay inputs for L8616.

***

**Standing.** Author-recorded exact identities and native-domain proof,
tier 0. The result continues the actual source-divisible state rather
than introducing independent congruence choices.

**Entry comparison.**
[[theory/g0_cycles/L8611_dual_zero_run_return/_index|L8611 constructs an entry from the original U chart]]
whose endpoint satisfies the Z1 domain assumed here. The present proof
starts directly from that explicit domain; it does not use L8611 as
a premise for its conditional identities.
The
[[research/g0_cycles/nonone_returns/coupled_returns|coupled-return account]]
gives homogeneous successors, internal cuts, further B-to-R and R-to-C
rows, and the exact failures of proposed clock repayments.


## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8616_translated_zero_returns/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The
[[research/g0_cycles/nonone_returns/_index|ordinary paired-source selection problem]]
still needs a complete strict return at its full conductor.
