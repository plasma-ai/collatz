---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/binary_source_maps/native_recodings
title: Native recodings and the unchanged canonical source
desc: "Three universal smaller shortcut encodings keep the binary source unchanged; direct and grouped encodings of a smaller temporal remainder fail their exact return identities in the tested scopes."
tags: []
sources: []
created: 2026-10-27T23:45:00Z
updated: 2026-10-27T23:45:00Z
---

# Native recodings and the unchanged canonical source

***

The binary source coordinate is y=(115z+172)/36, z=x+1, with
macros1101110 and1110110 and recurrence
128z_(n+1)=243z_n+172-36s_n. A smaller original integer from
[[theory/g2_divergence/L4574_integral_temporal_binary_descent/_index|a temporal filter]]
need not have a binary future. The attempted repair is to interpret
its nonbinary innovations as other actual native shortcut returns.
All statements here have author standing and their finite scopes
are explicit.

## The first remainder fails at both switches

For R_n=2z_n-z_(n+1),

```text
128 R_(n+1)=243 R_n+172-36(2s_n-s_(n+1)).
```

Input switches01 and10 require deposits208 and100. Neither is the
deposit of any of the21 length-seven native words with five odd
steps. The exact positive-source controls are:

| Input pair | R_0 | Formal R_1 | Actual seven-step word | Actual next z |
| --- | ---: | ---: | --- | ---: |
| 01 | 47120 | 89456 | 1111000 | 29819 |
| 10 | 58100 | 110300 | 1100101 | 36768 |

Both actual words have four odd steps. Their odd-count deficits
sum to-2 around the two-state01/10 cycle, so no two-state phase
coboundary absorbs them. Constant input pairs do align, which
makes retaining the switches essential. A bounded formal remainder
therefore gives no actual variable-return alignment by itself.

## Three smaller native encodings of the same source

For an ordered pair of length-seven, five-odd words with deposits
E_0>E_1, put delta=E_0-E_1 and

```text
z'=(delta y-E_0)/115.
```

This is integral for all original y exactly when
E_0=107delta modulo115. Its branch deposits are E_0-delta s.
Among the21 native deposits there are exactly three positive
contracting encodings of the full original class:

| delta | E_0 | z' | Native words for 0 and 1 |
| ---: | ---: | --- | --- |
| 17 | 324 | (17/36)z-19/9 | 1100111,0111110 |
| 26 | 252 | (13/18)z-10/9 | 1101011,1011110 |
| 32 | 204 | (8/9)z-4/9 | 1101101,1101110 |

At the smallest original z=32 the outputs are13,22,28; positivity
and strict size reduction hold for every original source. The
affine identity proves the endpoint substitution. It also gives
actual parity legality: for any fixed parity word of length n,
its odd multiplier and affine deposit specify one initial residue
modulo2^n, and its integral endpoint congruence is that residue.
Thus every finite original prefix gives the displayed native
prefix from the same output source. An infinite original source,
if one existed, would give an infinite output.

Each block still grows with multiplier243/128, with bounded
intermediate factors and positive deposits, hence these hypothetical
outputs diverge. Their odd runs have length at most five, so
v_2(x+1)<=5 everywhere. From every tail, an attained maximum of
3v_2(T^k(x)+1)-2k is a pd time; equivalently one may take a future
maximum of the bounded depth stream. Therefore the outputs have
cofinal bounded-depth pd times in the sense of
[[theory/spine_potential/L527_g1_tower_kill/_index|the pd definition]].
The third encoding is the native110 predecessor. No same-orbit
claim is made for the other two.

This is not descent in the original binary minimum problem, since

```text
(115z'+E_0)/delta=y.
```

The canonical source remains the same integer. Minimality among
sources of the original two-word code is different from minimality
among all H2 orbits. Applying this construction to a global H2
minimum would require an extraction into a suitable code, which
is precisely the missing arbitrary-return bridge. The three
encodings do not give an endlessly decreasing canonical sequence.

The complete common-affine block test for k=1,2,3 input blocks
finds exactly these same three encodings. Here z=32+36u and
z'=m+delta u. Integrality on the full original class forces integral
delta,m, and contraction forces1<=delta<=35. The native deposit
bound(4^k-1)243^k bounds the intercept, so no guessed intercept box
is used. Each candidate is checked on every input word and its
literal7k-step output. Changing the source by36*128^k preserves
both input and output parity words, so the representative test
applies to the entire source cylinder. No all-block classification
is inferred from k<=3.

## Try to encode the smaller canonical remainder instead

The integer Y=2y-F(y) has smaller real coefficient13/128 and
innovations in{-1,0,1,2}. A common one-block encoding of these four
digits needs a four-term arithmetic progression among the21 native
deposits. None exists.

For grouped blocks, take a universal integral embedding

```text
z'=(delta Y-E)/115,       E=107delta mod115.
```

Its leading size relative to the original z is13delta/(128*36).
Thus a positive contracting integer delta lies in1,...,354.
The constant-zero formal input has k-block deposit
E(243^k-128^k)/115. The maximum native deposit bounds the entire
intercept range by

```text
0<=E<=floor(115*(4^k-1)*243^k/(243^k-128^k)).
```

For every permitted pair(delta,E), the test checks all2^(k+1)
input words, the full actual native odd count and endpoint. There
are no hits for k=1,2,3, among2244,7350,26121 candidates. These
are complete finite exclusions for constant affine embeddings
integral on the full original class and the stated common clocks.
They do not classify source-specific rational guards, state-dependent
clocks or longer blocks.

The post-mortem is precise: the temporal construction makes a
smaller canonical integer with an unproved legal future; the
universal native construction has a legal future but keeps the
canonical integer. The tested attempt to obtain both properties
fails its actual native return identity. A new clock construction
would have to prove that identity and its ordinary-source guard,
not merely bounded formal carry.

## The shifted real arc loses two-digit legality

For an original infinite source y_n=xi(243/128)^n+e_n with
e_n in[0,1], put beta=xi/115. Its fractional parts satisfy

```text
frac(beta*(243/128)^n)=(107-e_n)/115 in[106/115,107/115].
```

The interval alone permits the integer
243u_n-128u_(n+1) to be105,106,107 or108. The corresponding
innovation107-(243u_n-128u_(n+1)) is in{-1,0,1,2}.
The signed periodic tape(2,-1)^infinity has errors
358/371 and13/371, both in[0,1], and obeys the exact driven
recurrence. Positive original-class CRT lifts of lengths2,6,20,50
stay in the displayed arc but start at residue2 modulo128, so
are not binary sources. Their heights grow; no one infinite
ordinary integer is asserted. This refutes the local arc-to-binary
inference, without settling an integer-specific arc exclusion.
