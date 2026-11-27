---
name: theory/g0_cycles/L8624_inverse_paired_r2_chain
desc: "A ternary inverse reduction leaves only one continuing paired R2 branch and excludes an infinite native switching family from crossing-seed reachability."
id: L8624
statement: |
  Use native paired carry states (d,L,p,q) for Y=2^d X+L, with d'=d+a-b and L'=(3L+1-2^d)/2^b, and grammar B--1-->O1--1-->O2, B/O1/O2--2-->T, T--2-->B. Let d>0 be even, c=2^d-1 have v3(c)=1, and M=(Q*3^u-73c)/17 be a positive odd integer for integers Q and u>=5. If M4=(64Q*3^(u-4)-73c)/17>0, every inverse path from (d,-M,B,B) through strictly positive debt either terminates with unchanged debt and negative carry, or reaches (d,-M4,B,B). For every r>=0, the states (4,-M,B,B) with M=(128*3^(9+16r)-1095)/17 or M=(2*3^(13+16r)-1095)/17 have finite inverse components with debt always 4 and carry always negative, so have no crossing-seed predecessor.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# theory/g0_cycles/L8624_inverse_paired_r2_chain

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8624_inverse_paired_r2_chain/_proof|_proof]]: Complete inverse branching, terminal congruences and the all-parameter exclusion of the rank-reset family.

[[theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/_index|evidence/]]: Native ordinary families, complete inverse branching, low-debt cone faces and optional full finite crossing-seed censuses.

***

**Standing.** Complete author proof, tier 0, in [_proof.md](_proof.md).
This is a parametric reduction of specified inverse components. It is
not a universal seed-confinement or cycle-exclusion theorem.

The [[research/g0_cycles/nonone_returns/inverse_seed_cones|debt-height account]]
uses the reduction to distinguish local rank failures from states
reachable after a crossing seed. The
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|uniform seeded bound]]
is still open; low ternary precision, other debts and other phases are
not covered by this reduction.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8624_inverse_paired_r2_chain/evidence/main.py
```

This checks all inverse edges in 544 reduction instances and both
family components for $0\le r\le32$, along with the associated
ordinary witnesses and finite cone-face tests. Runtime is normally
under a minute. The symbolic proof, not the finite sample, gives the
all-parameter conclusion.

## Roadmap

The stated reduction is complete at author standing. Its proposed use
on arbitrary first exits from the seeded height bound remains open.
