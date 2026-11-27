---
name: theory/g0_cycles/L8617_binary_height_selector/_refutation
desc: "A full-conductor rational paired source defeats every strict binary-height profile but admits an explicit three-height repair."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8617_binary_height_selector/_refutation

***

## Complete source and full-conductor test

The primitive source labels011211 give

$$
e=(2,2,1,2,2,1,2,2,1,1,2,2,1,2,2,1,2,2),
$$

with $(K,A)=(18,30)$, $\Delta=686321335$,
$w_0=1936/7493$ and $x_0=42341/7493$. Its source block count is12.
Exact native replay verifies the word and primitive period. Its full
cancellation divisor is $G=\Delta/7493=91595$.

For $W_i=3^{K-1-i}2^{B_i}$ and a cyclic height profile, the prefix
identity is

$$
2^{H_0}(\rho(f)-\rho(e))
=\sum_iW_i(2^{H_i}-2^{H_0}).
$$

For binary heights, since $G\mid\sum_iW_i=\rho(e)$ and $G$ is odd,
full denominator admission is precisely $G\mid\sum_iH_iW_i$.
The legal transition condition is $e_i+H_{i+1}-H_i\ge1$.
These tests cover the full conductor, not selected prime factors.

## Complete finite refutation

The executable proof enumerates all $2^{18}$ profiles, constructs the
literal cyclic target word, retains exactly the legal profiles, and
tests the whole sum modulo91595. It independently replays every
admitted target and reduces its primitive period. There are41472 legal
profiles and precisely these four admitted profiles:

| Height profile | Target word | Target start | Primitive rank |
|---|---|---|---|
| 000000000000000000 | 221221221122122122 | 42341/7493 | (12,12) |
| 000100100110010010 | 222122122112212212 | 53957/7493 | (12,12) |
| 110110110011011011 | 212212211221221222 | 33629/7493 | (12,12) |
| 111111111111111111 | 221221221122122122 | 42341/7493 | (12,12) |

Thus none has smaller primitive rank. The finite enumeration is the
computational part of this refutation; its domain is exactly the entire
binary-profile set at this fixed rational source. It says nothing about
all heights or an ordinary source with $G=\Delta$.

## Exact repair outside the refuted domain

The profile

$$
H=(0,1,1,2,1,1,2,2,1,1,1,0,1,1,0,1,1,1)
$$

has legal target

$$
f=(3,2,2,1,2,2,2,1,1,1,1,3,1,1,3,1,2,1).
$$

Its native starting value is $91297/7493$, its primitive counts are
$(18,30)$ and its block count is9. The complete numerator is divisible
by91595. Hence this particular source has a strict same-count target
once the binary-height restriction is removed. The required witness and
full replay are retained; no fixed height bound is proposed for all
ordinary sources.
