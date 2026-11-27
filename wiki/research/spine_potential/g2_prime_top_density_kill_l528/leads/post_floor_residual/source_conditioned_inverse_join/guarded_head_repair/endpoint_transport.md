---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/endpoint_transport
desc: "Whole binary cylinders admit early changed heads, but arbitrary incoming prefixes cannot always transport their gain."
tags: []
sources: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:50:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/endpoint_transport

***

## An actual smaller-source join on a whole cylinder

For every integer `l>=0`, put

\[
 n=1627+2048l,\qquad y=1159+1458l,\qquad x=1739+2187l.
\]

The actual original word is `w=11011101100`, of length eleven,
odd count seven and carry 3223. At `l=0` its orbit is

```text
1627,2441,3662,1831,2747,4121,6182,3091,4637,6956,3478,1739
```

Adding `2^11 l` preserves this complete parity word. Its affine
identity gives the stated endpoint for every `l`. The new word
is a single odd letter: the entire guard is `3y=2x-1`. Its
relative clock and source difference are

\[
 \gamma=\frac{3/2}{3^7/2^{11}}=\frac{1024}{729}>1,
 \qquad n-y=468+590l>0.
\]

All original prefix clocks through eleven are at least one,
as their fixed prefix counts show. Both length and odd count
change. No rational source or suffix-only congruence substitutes
for the positive integer source `y`.

For the coherent packet `n_j=1203195+16*3^13 j`, this cylinder
contains exactly the binary parameter class `j=2 mod 128`.
At `j=2` it gives `n=52221531`, `x=55765865` and `y=37177243`.
Every odd `j` instead has the word `11010` and first value
descent `T^5(n_j)=(27n_j+23)/32<n_j`.

The finite-source induction from [clearing examples](clearing_examples.md)
certifies the first gains of three individual packet members:

| `j` | Original source | First gain time | Endpoint | One maximizing source and word counts |
| --- | --- | --- | --- | --- |
| 0 | 1203195 | 4 | 2030393 | 900511, length 86, count 55 |
| 1 | 26712363 | 5 | 22538557 | empty head |
| 2 | 52221531 | 11 | 55765865 | 37177243, word `1` |

The first row has relative gain `3^52/2^82`; its full guard is
`n=1203195 mod 3^52`. The word is reconstructed by following its
retained source for 86 steps, with the full affine guard checked
by the evidence. This stronger clock has a narrower ternary
guard than the 56-letter word. Neither the table nor these
parameter classes establishes coverage of the whole packet.

## Different incoming words: the missing clock can be unavailable

Put, for `j>=0`,

\[
 u_j=3815+4096j,\quad a_j=T(u_j)=5723+6144j,
 \quad b_j=4075+4374j,\quad x_j=6113+6561j.
\]

The value `a_j` belongs to the preceding cylinder at `l=2+3j`.
The original word from `u_j` is `111011101100`, of length twelve,
count eight and carry 8633. The one-odd head from `b_j` to `x_j`
has relative clock only `2048/2187`. Retaining that last edge
requires an incoming head into `b_j` with clock greater than
`2187/2048`. All its incoming conductor must be satisfied.

At `j=0`, source `3175` reaches `4075` by

```text
1110111101111111100100000
```

of length 25 and count sixteen. Appending the final odd edge
gives relative gain `3^9/2^14`. The entire incoming guard
extends this particular word exactly to

\[
 j=3^9 k,\quad u=3815+4096\cdot3^9 k,
 \quad y=3175+2^{26}k,\quad x=6113+3^{17}k,
 \qquad k\geq0.
\]

This family is already excluded by tightness at time zero:
`u=8 mod 9`, and the two-odd head from `(4u-5)/9` reaches `u`
with clock `9/4`. It is a calibration of the full guard, not
a construction on a minimum-completion representative.

At `j=1`, the original source `u=7911` is divisible by three
and initially tight. At time twelve `x=12674`, `A=6561/4096`
and `b=8449`. The all-length computation gives `kappa(8449)=1`.
Consequently no incoming prefix can pay the required clock;
[[theory/models_computation/pair_trace/L6025_prefix_transport_supplier/_index|L6025]]
records the precise failed transport proposition. The original
is tight through twelve and first gains at thirteen, at `6337`.

For every odd `j`, the next bit gives a whole descent cylinder:

\[
 u=7911+8192k,\qquad T^{13}(u)=6337+6561k<u,
 \quad k\geq0.
\]

Earlier prefix clocks are at least one, so this is its first
value descent. At `j=2`, source `12007` instead first gains
at sixteen. Thus even the incoming-prefix rule plus its next-bit
repair does not cover this entire parameter family.

## Controls and remaining obligation

The literal eleven-symbol word has a legitimate minus-map
example, `421` and `299` joining at `448`; that finite local
identity says nothing about all starts of the minus map. On
the five map the least source for the word is `1545`, with
endpoint `58952`. A one-odd replacement would start at
`117903/5`, and its formal relative clock is `1024/15625<1`.
Both its full guard and gain test fail.

These examples leave a specific open input: an endpoint-and-word
selector for one fixed bounded-height positive source, with
full guards and forced gain or a smaller equal-clock tie.
The static failures do not refute an adaptive selector. The
positive cylinders do not supply an all-source coverage or a
decreasing rank. No classification of stems is assumed.
