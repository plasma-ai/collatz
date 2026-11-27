---
name: theory/g2_divergence/L4729_negative_phase_forcing/evidence
title: Exact phase and original-forcing evidence
desc: Full finite spike grids, signed reference classifications, ordinary-source boundary witnesses and negative-phase forcing checks.
tags: []
sources: []
created: 2026-10-28T11:09:00Z
updated: 2026-10-28T11:18:32Z
---

# Exact phase and original-forcing evidence

[[theory/g2_divergence/L4729_negative_phase_forcing/_index|..]]

[[theory/g2_divergence/L4729_negative_phase_forcing/evidence/main.py|main.py]]: ...

***

The driver supplements
[[theory/g2_divergence/L4729_negative_phase_forcing/_index|the symbolic negative-phase bound]]
and the [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/source_phase/signed_transport/phases|source-dependent phase analysis]].
It is author evidence, not independent verification or an infinite
ordinary-source realization theorem.

From the repository root, using the prepared environment:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4729_negative_phase_forcing/evidence/main.py
```

The default is the full deterministic domain, with no reduced mode.
Runtime is about one minute on an ordinary workstation. Arithmetic uses
Python integers and Fraction. The shared tools.Checker and evidence_parser
are the only nonstandard dependencies. Every failed obligation returns
a nonzero exit, including under python -O. Disposable results go only
to ignored evidence/output/results.json and are never read as inputs.

## Inputs and checked scope

All inputs are literals or explicit constructions in util/phases.py.

- With C=64 and S=6, enumerate the ordinary parity-compatible carry
  lattices, retaining -S<=s<=S and |q|<=C. For each use all forty
  exponents above S+floor(log2(AC+1+2^S)), and construct one positive
  pair with that spike. Check actual valuations and the exact next
  scale and odd carry. There are 327400 checks for each ternary sign
  and 327560 for 5x+1. Incompatible states and mergers are separate.
- Follow each resulting signed K, for at most 2000 odd steps and a
  4096-bit size ceiling. The 3584 ternary entries reach the four known
  signed cycles; the control sign reversal preserves its positive
  cycles. Of 5120 quinary entries, 4700 remain unclassified at the
  step cutoff. No cutoff is reported as divergence. For every K,
  independently test the copied-phase identity on the actual positive
  pair x=3, y=3*2^h+K, with h=max(16,bit_length(|K|)+2).
- For x=1, K=-1 and h=3,8,32,128, check shrinking copied precision
  while the scale grows. For fixed K=-1,h=3 and x=1,3,5,7,27,
  compute distinct actual boundary exponents; x=1 and 3 give 2 and 5.
- Construct twelve complete shallow histories by inverse exponents
  a=6h+r, with h=1,3,10,40, one, two or five exponents, and r chosen
  by 2^r*m=4 modulo 9 at each inverse step. Check every forward
  exponent, depth one and the final state one.
- Complete the nine fixed positive histories from
  1,3,27,(4^8-1)/3,2^30,7291,1232715743494143,
  2465431486988287,973997624489199 to the 1,2 cycle. Their shortcut
  times to 1 are 0,5,70,16,30,105,334,335,340.
- For X=1,3,27,7291, h=8,32,128 and Y=2^h*X-1, test the forcing
  identity and finite multiplier-minimum bound with C=64 until the
  first cap exit or the declared pre-boundary horizon. At X=27,
  h=32 and 128 both leave the cap at clock 26.

The local domains and literal boundary witnesses are checked explicitly
in main.py. Counts describe coverage, not proof strength. The sources
in the finite forcing tests converge, so their finite multiplier minima
are never substituted for the positive infinite infimum in the
divergent-source corollary. Its proof consumes L4706 separately.
