---
name: theory/models_computation/L9618_native_doubled_height_selector/_refutation
title: "Argument for L9618"
desc: "native source size does not force doubled-signature descent."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:05:08Z
---

# Argument for L9618

***

Take d=233 and the cycle through 1907 with word1101101101010. Its
complete phases are

    1907,2977,4582,2291,3553,5446,2723,4201,6418,3209,4930,2465,3814.

Here p=13,k=8,Q=8192,A=6561,D=1631=7*233,H=14753,
S=13349=7*1907, and gcd(1907,233)=1. Thus233 is the primitive
conductor, not a common scaling of all labels. Its maximum 6418 is below
8192 and p<2k. It is nonterminal and has least period 13.

By [[theory/models_computation/L9617_source_derived_doubled_splice/_index|L9617]], every doubled-signature cycle has a balanced half cut.
Enumerate all binomial(13,8)=1287 half words. Join equal numerator
residues modulo 14753, then require their sum divisible by 7. Include
identical halves. The complete204 paid unordered pairs give18 necklaces:

| Minimum | Maximum | Least period |
| --- | --- | --- |
| 1907 | 6418 | 13 |
| 1663 | 7228 | 13 |
| 1535 | 7876 | 13 |
| 1651 | 8650 | 13 |
| 1079 | 9730 | 13 |
| 1223 | 9784 | 13 |
| 1555 | 10540 | 13 |
| 1439 | 11512 | 13 |
| 1159 | 12052 | 13 |
| 983 | 13618 | 13 |
| 1655 | 14104 | 13 |
| 1111 | 15076 | 13 |
| 647 | 15490 | 26 |
| 1015 | 16624 | 26 |
| 1367 | 17992 | 13 |
| 919 | 19450 | 13 |
| 1175 | 23824 | 13 |
| 727 | 28036 | 26 |

The evidence constructs every row from its exact parity word and checks
all phases. No maximum is below 6418. This refutes the stated native
supplier even with the unit-style size bound and with smaller least
periods allowed. Consequently no subfamily of these doubled words can
supply a descent for this source.

It does not refute an implication requiring literal full unit source
integrality D|S at offset 1: this source pays only 7 in its numerator.
It also does not say that the source is minimal over other signatures,
or that unrestricted proper-arc selection at this offset is impossible.
The remaining unit-source implication must use more than native closure,
a size bound and the geometric construction.
