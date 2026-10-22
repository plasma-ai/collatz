---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/evidence
desc: |
  Exact controls for two-cut carry identities, full-pd terminating
  completions, the rational low-digit limit and high odd carries at
  bounded-depth qualified cuts. No asymptotic or residual theorem is
  certified by finite enumeration.
tags: []
sources: []
created: 2026-10-21T21:48:11Z
updated: 2026-10-21T21:48:11Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/evidence/main.py|main.py]]: ...

***

These are author checks by Plasma AI for the
[critical-regularity account](../_index.md). Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/evidence/main.py
```

The same command with `python -O` runs the same obligations. The entry
point uses exact integers and `fractions.Fraction`, plus `tools.Checker`
and `tools.evidence_parser` in the project environment. It accepts no
external input, reads no cached verdict, and writes no output file.
The explicit seed and completion parameters are retained in main.py.
The run takes a few seconds or less and fits within 0.5 GiB.

The finite domain is 98 complete carry rows on sources 3, 5, 13, 27 and
151. For each source, full-future pd decisions use its literal terminal
value 1 and the known 1,2 tail. Consecutive qualified times at depth at
most 3 among times 0 through 20 give 31 two-cut intervals. The checker
compares the cleared polynomial identity coefficientwise, so the finite
identity is checked at every complex z. It separately checks the shifted
and global sums at the rational parameters 3/2, 7/4 and 2, keeping the
absolute-cut powers. The named source 151 and cuts (1,4) detect an
incorrect restart at time zero and removal of an even insertion.

The six completion parameters are (M,k)=(1,8),(1,26),(1,44),(1,62),
(2,278),(3,11942). Each source is reconstructed exactly from
(16^M*(11*2^k+19)/27^M-8)/11-1. The checker follows the full (1110)^M
prefix, verifies the endpoint 2^k, and uses its proved halving/cycle tail
for all-future qualification. The prefix has respectively 4,4,4,4,6,8
qualified height records, including the required first 2M records.
These controls establish the stated finite examples, not the infinite
family by enumeration.

The low 4M bits agree with the periodic digit set {3,5,6,7,9} modulo
10, which represents -8/11 in the 2-adic integers. On the four M=1
controls, the carry at degree k-3 is present at the qualified initial
state, and 5*C_0(2)>y_0. The universal constructions and their scope are
proved in [analytic_details.md](../analytic_details.md).

Negative controls remove an even insertion, an upper carry, the
absolute-cut multiplier or the correct source polynomial; a one-hop
test at source 12 is separated from the full-future predicate; and
replacing k by k+1 breaks every completion's ternary guard. The checker
must exit nonzero if a named obligation fails, including under `-O`.

The complex domain estimates, Montel hypothesis analysis, scaling
limits and dense-mantissa argument are prose proofs. This entry point
does not certify those unbounded arguments, a fixed-source H2 supplier,
or PF-H2-minus. The terminating controls do not satisfy the residual
conjunction, and no independent review is asserted.
