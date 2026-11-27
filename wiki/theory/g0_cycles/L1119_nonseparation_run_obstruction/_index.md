---
name: theory/g0_cycles/L1119_nonseparation_run_obstruction
desc: "A primitive eight-run word satisfies every phase nonseparation inequality, refuting reduction of that class to one or two odd runs."
tags: []
sources: []
id: L1119
statement: |
  For the shortcut 3x+1 word w=111101111010111011010100100,
  N=27, K=17, D=5077565, the word is primitive and has eight
  cyclic odd runs. Its reduced phase denominator is 1015513.
  If rho_i is the numerator of rotation i and ell_ij its maximal
  common prefix length with rotation j, then the minimum over all
  351 unordered distinct pairs of abs(rho_i-rho_j)/(D*2^ell_ij)
  is 1021973/1015513>1. It is attained at (i,j,ell)=(0,5,6).
  Thus phase nonseparation does not force at most two odd runs.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T23:14:49Z
---

# theory/g0_cycles/L1119_nonseparation_run_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1119_nonseparation_run_obstruction/_proof|_proof]]: The literal word and exact all-pairs comparison certify eight odd runs without any separating phase pair.

[[theory/g0_cycles/L1119_nonseparation_run_obstruction/evidence/_index|evidence/]]: Reconstruct the primitive eight-run counterexample and compare every unordered pair of its phases.

***

**Standing.** Exact author-recorded counterexample, tier 0. The word
is a positive rational cyclic word, not an integer cycle. It does not
refute L526 or the possibility of a uniform phase-sensitive argument.

The [proof and executable finite check](_proof.md) refute the proposed
reduction of the nonseparated class to the calibrated one/two-block
cases. The
[[research/g0_cycles/phase_sensitive_cycle_counting/fixed_modulus|fixed-modulus
argument explains the missing structural input]].

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1119_nonseparation_run_obstruction/evidence/main.py
```

This reconstructs the literal word, proves primitivity by all rotations,
counts the runs, and checks all 351 pairs with exact arithmetic. The
witness is retained in `evidence/assets/word.json`; its discovery search
is unnecessary for verification. The check takes seconds.

## Roadmap

The stated obstruction is complete. No bound on all possible run counts
is claimed; a different uniform restriction on the nonseparated class
remains a research obligation.
