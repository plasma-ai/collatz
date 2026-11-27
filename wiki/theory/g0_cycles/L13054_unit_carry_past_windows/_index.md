---
name: theory/g0_cycles/L13054_unit_carry_past_windows
desc: "Exact height classes realize arbitrary finite ordinary paired pasts at unit carry, with long finite futures and a finite source-height filter."
tags: []
sources: []
id: L13054
statement: |
  Let a,b be paired exponent fragments of the same length N>=1, each
  ending in 1. Paired means a fragment of concatenations of 22,122,1122.
  Write A(w)=sum w_i, rho(w)=sum_i 3^(N-1-i)2^(sum_(j<i)w_j), and
  r_w=rho(w)*2^(-A(w)) modulo 3^N. There is exactly one class of
  h congruent to 1 modulo 4, modulo 4*3^(N-1), satisfying
  2^h*r_a+1=r_b modulo 3^N. For every J>=1 and every h in that class
  exceeding max(N,2J), arbitrarily large positive odd integers X,Y
  with Y=2^h X+1 have actual positive ordinary pasts a,b and common
  literal future consisting of J twos. All these paths use 3x+1 with
  exact odd valuations. For the common past of 2n twos followed by one, n>=1, its height
  congruence is equivalent to 2*3^(2n) dividing h+1; its minimum
  positive height is 2*3^(2n)-1. Separately, on a positive ordinary
  cycle whose cyclic odd word is paired, a relation Y=2^h X+1 between
  two states with h>=1 requires h=1 modulo 4 and h>=777. This is a
  local source-height filter, not an exclusion of all paired cycles
  or all carries.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T03:34:19Z
updated: 2026-10-30T03:34:19Z
---

# theory/g0_cycles/L13054_unit_carry_past_windows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13054_unit_carry_past_windows/_proof|_proof]]: Ordinary image cylinders and a ternary unit group give the window construction; exhaustive finite pasts give the source-height filter.

[[theory/g0_cycles/L13054_unit_carry_past_windows/evidence/_index|evidence/]]: Exact finite height classes, complete inverse graphs, literal ordinary windows, and native controls for the unit-carry theorem.

***

**Standing.** Author-recorded elementary proof and exact finite calculation,
tier 0. No independent review or Lean construction is recorded. The
[proof](_proof.md) distinguishes arbitrary finite ordinary windows from
one periodic source. It proves the height progression and the common-past
price directly; the below-777 source filter uses the declared exhaustive
calculation in the [evidence account](evidence/_index.md).

**Significance.** A fixed-depth test of actual pasts and futures cannot
exclude every unit-carry pair in the residual height class. A depth
condition depending on height, or a full-source condition, remains outside
this obstruction. The finite filter does not prove that a hypothetical
source supplies a covered carry.

The [[research/g0_cycles/source_context_carries/joint_profiles/unit_carry_pasts|source-past
argument]] records the failed bounded-lookback repair and the unproved
mixed-history height estimate. The
[[theory/g0_cycles/_index|cycle chapter]] places these local statements
within ordinary cycle exclusion, whose full source supplier remains open.

## How to verify

Read the proof and, from the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13054_unit_carry_past_windows/evidence/main.py
```

The full and quick modes both regenerate the whole declared finite domain.
No saved output is an input, and an exhausted numerical guard fails the run.

## Roadmap

The stated finite-window construction, common-history price and finite
height filter are complete at author-recorded standing. The linked research
asks for a uniform mixed-history height separation; neither this theorem
nor its finite calculation proves it.
