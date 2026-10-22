---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence
title: Literal variable-block and weighted-form evidence
desc: |
  Exact shortcut-cylinder comparisons, event-position resummation,
  weighted Padé coefficients, integer clearing, certified 2-adic
  remainders, finite-prefix forms, and eight failure controls.
tags: []
sources: []
created: 2026-10-20T19:40:53Z
updated: 2026-10-20T19:40:53Z
---

# Literal variable-block and weighted-form evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence/main.py|main.py]]: ...

***

This is author evidence for
[[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774's
weighted arithmetic package]] and
[[theory/g2_divergence/L775_quadratic_event_block_exclusion/_index|L775's
varying-composition reduction]]. It also checks the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/finite_prefix|finite-prefix
integer forms]]. It confers no independent verification tier.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/evidence/main.py
```

The default is the full check, usually a few seconds on one thread.
It uses exact Python integers and `fractions.Fraction`, with the shared
`tools.Checker` and `evidence_parser`. It writes no files. Failed
obligations give a nonzero exit, including under `python -O`.

## Coverage and independent calculations

The full run checks all 254 binary macro prefixes of lengths one
through seven. For each it expands `222/322` into the literal shortcut
parity word, computes its residue by the stepwise carry recurrence,
and checks the macro clock `9N+S_N`, odd clock `6N+S_N`, cumulative
seed residue, finite endpoint telescope, and summation by parts with
its endpoint term. Three positive representatives of each cylinder
are followed through the actual shortcut map: 762 finite realizers.
The two constant-source rational seeds are separate controls.

For every triple `m in {1,2,3}`, `a in {0,1,3}`, `h in {0,1,2}`,
the driver generates the source literally up to, but excluding, the
ninth event. It compares the first eight event terms with the finite
cumulative-weight sum and the shortcut cylinder modulo `2^300`.
Both omitted tails have valuation at least 300, checked from their
stated increasing exponent sequences. All lag comparisons inside
these finite depth words test the structural assertion that matching
windows at distinct starts contain at most one three. This is finite
coverage of the collision argument, not a computation of its infinite
supremum.

The Padé grid consists of `m in {1,2,3}`, `a in {0,1,3}`,
`p=m+a`, and `n in {1,2,3,4,6,8}`, together with the base parameters
`(m,p)=(1,1)` at every degree `1<=n<=24`: 72 distinct pairs.
Gaussian binomials are built by their recurrence, and direct
convolution is compared with the product coefficient identity through
degree `2n+4`. Each pair is checked for the complete order window,
integer polynomial clearing, coefficient norms, odd denominator
evaluation, the leading and later coefficient valuations, and the
exact quadratic height margin.

The evaluated remainder is computed independently from the truncated
series modulo `2^(V_n+8)`, with the first omitted term's valuation
at least that precision and all later valuations increasing. Its
exact valuation must be `V_n`; it must also agree modulo that power
with the first product-remainder term. Thus a nonzero formal remainder
alone cannot make this leg pass.

For the same 27 source triples at degrees `n in {1,2,3,4,6}`, two
literal cylinder representatives each give 270 finite-prefix integer
forms. The checker verifies their exact valuation `V_n+9h+2` and the
strict height bound. Finally, for anchors `1<=z<=128` and
`z in {2^32+4,2^128+8}`, an exact power comparison finds the stopping
index of the base prescribed-prefix bound; actual depth evolution
must disagree with that prescribed word within the stated length.
This does not assert escape from P5's depth alphabet.

With `--quick`, coverage is all 30 macro prefixes of lengths one
through four and 90 literal realizers; eight schedule triples with
`m in {1,2}`, `a,h in {0,1}`; 15 distinct pairs from
`m in {1,2}`, `a in {0,1}`, `n in {1,2,3}` plus base degrees one
through six; 32 finite-prefix forms at degrees one and two; and 34
departure checks using `1<=z<=32` and the same two large anchors.
The complete retained witness and all eight controls run in both modes.

## Literal witness and failure scope

The asset `assets/four_events.json` records the source prefix
`1101001`, its events `0,1,3,6`, all 21 depth symbols and 67 parity
bits, both clocks, and the exact shortcut residue. It also records the
degree-one integer polynomials

```text
Qhat_1(Z)=1594323-524288 Z,
Phat_1(Z)=1594323+222208 Z.
```

These are directly specified rational-algebra and literal-cylinder
data, not a random seed or a cached success summary. Every field is
checked against fresh arithmetic. The first nonzero unscaled remainder
coefficient has valuation 48. Changing `q^(kn)` to `q^(k(n+1))`
must instead produce the retained nonzero degree-two coefficient.

Eight mathematical controls are required to fail their intended
identities: the changed Padé exponent; missing `3^n` in clearing;
unchanged transfer of the two-term sign relation to cumulative weights;
the shifted cumulative-count convention; omission of the finite
endpoint term; the wrong deposit sign; the changed affine seed
constant; and omission of the initial shift factor `x^h`.

The sign-relation failure is on this literal source prefix. It
refutes the unchanged weighted transfer only. No claim that this
short prefix is an actual full, untrapped, low-collision jump window
is made, and no such hypothesis from the original SM residual is
silently used. The replacement consumer's hypotheses are the direct
seed reduction and L774's formulas.

Finite runs do not prove irrationality, the infinite collision bound,
or any universal selection result. The proofs on L774 and L775 supply
those first two conclusions at their exact parameter scopes. P5 and
L528 remain open.
