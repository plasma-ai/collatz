---
name: theory/spine_potential/L1565_shifted_mersenne_shadow_join
desc: An original-height-paid shifted Mersenne joins the negative-five exponential family on the exponent class thirteen modulo thirty-two.
tags: []
sources: []
id: L1565
statement: |
  Let T be shortcut 3x+1 and J(x)=2^d q^9, where x+1=2^d q with q odd.
  For every positive integer r congruent to 13 modulo 32, put
  n=8^r-5 and m=2^(2r+2)-1. Then J(m)<J(n), the chronological
  words (110)^r 00101101 at n and 1^(2r+2) 00001100 at m are
  literal, and T^(3r+8)(n)=T^(2r+10)(m)=(81*9^r+71)/256.
  If additionally r is congruent to 13 modulo 256 and r>=80,
  every original state T^t(n), 0<=t<=3r+8, has J at least J(n).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:40:00Z
updated: 2026-10-28T06:57:49Z
---

# theory/spine_potential/L1565_shifted_mersenne_shadow_join

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/_proof|_proof]]: Literal affine words, original payment and an infinite subfamily with no forward height saving through the join.

[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/evidence/_index|evidence/]]: Exact complete suffix residues, positive joining words, original-height floors and finite-shadow exponent lifts for the shifted Mersenne family.

***

The donor is paid at the unchanged original source. Its extra two initial
odd steps repair the exponent class that supports arbitrarily long
separation of the earlier adjacent companion in
[[theory/spine_potential/L1564_negative_five_exit_companion/_index|L1564]].
The theorem changes that companion; it asserts no bounded joining time
for the old pair.

The stronger subfamily is infinite: \(r=13+256h\), \(h\ge1\).
Here the original orbit has made no height saving even when it joins the
paid donor. Thus this is an original-budget construction, not a transfer
of an unpriced later saving.

## Verification

Author-recorded, tier 0. The proof is self-contained. The
[evidence entry point](evidence/main.py) checks the exact affine carries,
literal complete words, payment, no-prefix-saving samples, exponent
lifts and the stated native-map controls. Run from the repository root:

```sh
uv run --no-sync python wiki/theory/spine_potential/L1565_shifted_mersenne_shadow_join/evidence/main.py
```

The integer calculation takes a few seconds. Finite replay calibrates
the proof and does not establish the infinite quantifier. No independent
examination or formalization is claimed.

## Roadmap

The stated family is proved. The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|proper-height JOIN argument]]
still needs a donor for an arbitrary minimum bad source.
[[theory/spine_potential/L1566_finite_mersenne_catalogue_barrier/_index|L1566 excludes a finite catalogue of fixed shifted-Mersenne suffix identities]]
as coverage even of all odd exponents in this restricted family.
