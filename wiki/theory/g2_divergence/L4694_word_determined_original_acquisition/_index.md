---
name: theory/g2_divergence/L4694_word_determined_original_acquisition
title: Word-determined original acquisition on the full entrance cylinder
desc: An inverse integrality horizon and a fixed depth-five source pay every original on the P I^6 binary cylinder without a ternary restriction.
tags: []
sources: []
id: L4694
statement: |
  Use T(n)=(3n+1)/2 for odd n and n/2 for even n, d(n)=v2(n+1), J9(n)=(n+1)^9/2^(8d(n)), and D(n)=sup_{s>=0}(3d(T^s n)-2s). Let F_w be the affine branch composition of a binary word w and O(w) its number of odd letters. (A) Let u have length t and o odd letters, let g(x)+1=(A/2^k)(x+1)+beta with A positive odd and beta dyadic, and let C be a binary cylinder of positive n with word u on which g(T^t n) is a positive integer. For any word v with O(v)<=o+v3(A), either all intermediate inverse points of F_v^(-1)(g(T^t n)) are integers for every n in C, or this holds for none. In the former case these points are positive, the inverse source m has literal word v, and m+1=(A/2^k)3^(o-O(v))2^(|v|-t)(n+1)+c_v for a constant c_v. (B) Put I=110 and P=11110110111011011110. Every positive n beginning P I^6 admits the fixed positive source m=(1379997n+696813)/2^20 with d(n)=4, d(m)=5, J9(m)<(463/10000)J9(n), source word 1111101110 and T^10(m)=631(T^20(n)+5)/1024-5. No ternary restriction is imposed. If the entire input future after P concatenates U(r,e)=I^r 1^e 0 with r>=6 and e in {0,4}, then D(T^(10+t)(m))<=15 for all t>=0, and m diverges if n does. No arbitrary-H2 coverage is asserted.
status: proved
tier: 0
depends_on: [L4689]
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:51:40Z
---

# Word-determined original acquisition on the full entrance cylinder

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4694_word_determined_original_acquisition/_proof|_proof]]: The coefficient's ternary valuation fixes inverse integrality, while a decreasing exact size ratio proves payment on the complete entrance cylinder.

[[theory/g2_divergence/L4694_word_determined_original_acquisition/evidence/_index|evidence/]]: Reconstruct the binary cylinder, inverse-word identity, original price, all 81 residue classes and the unchanged Q continuation.

***

The [proof](_proof.md) is author-recorded, tier 0. Payment is at the
unchanged original, including every class modulo three. The generic
integrality lemma does not by itself prove a price inequality.

**Dependency.** [[theory/g2_divergence/L4689_paid_excursion_atlases/_index|L4689 supplies the complete excursion-language continuation of the actual graph endpoint]].
The inverse word, cylinder, positivity and original price are proved here.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter separates actual original sources from formal word continuations]].

## How to verify

Read the proof and run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4694_word_determined_original_acquisition/evidence/main.py
```

The evidence checks the entire binary-cylinder progression, both affine
coefficients, all 81 ternary classes, exact depths, price, the unchanged
source through Q=P W8 W8, and finite inverse-integrality patterns below
the horizon. The acquisition identity fails the signed and quinary
substitutions. The infinite integrality dichotomy is proved algebraically.

## Roadmap

[[research/g2_original_source_carry/adaptive_original_charge/_index|The supplier sketch retains arbitrary-input acquisition and full-future output control as separate open inputs]].
This closes the ternary-coverage gap at P/Q, but does not place an
arbitrary hypothetical minimum in that entrance language.
