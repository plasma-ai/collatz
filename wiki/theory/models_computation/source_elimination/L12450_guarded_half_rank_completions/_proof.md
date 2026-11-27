---
name: theory/models_computation/source_elimination/L12450_guarded_half_rank_completions/_proof
title: "Proof of L12450"
desc: "Two actual nonpower half-rank entrances merge with unchanged packet sources at complete unequal original clocks."
tags: []
sources: []
created: 2026-10-30T02:00:00Z
updated: 2026-10-30T02:00:00Z
---

# Proof of L12450

***

Write D=3^23, C0=452462283127, N0=181549864782, P=188286357654,
N=N0+Pj, A=2N/3+2 and R=(2^(N+36)-C0)/D+1 for ordinary j>=0.
L12433 supplies the native packet, its canonical original and
2^(N-1)<R<2^N. The low cut is H0=2^(N+2)-4 at source clock 34;
the exit is 3^A-10 at source clock N+36.

## Native original entrances

L12449 supplies the early-cycle transport. The exact retained prefixes
for delta=-118 and -5902 satisfy its full-divisor equation. Their exits
at N+35 are respectively 3^(A-4)-10 and 3^(A-12)-10.
Both deltas are even and (2+delta) is nonzero modulo 3; positivity
and Q<R follow from 2^(N-1)<R and the fixed small offsets.

## Full suffix certificates

Let z=3^A. The retained native words have the following length and
odd-count data, and exactly equal affine constants:

| representative | exit length | source odds | donor odds | delta |
| --- | --- | --- | --- | --- |
| j=0 | 61 | 32 | 36 | -118 |
| j=j_star+2^256 | 1691 | 871 | 883 | -5902 |

The source is z-10 and the donor is respectively 3^-4 z-10 or
3^-12 z-10. Hence the coefficients agree too. Every parity letter
is checked at the unchanged source and donor. Adding their distinct
entrance clocks N+36 and N+35 gives the claimed original clocks.

The relation A(j)-A(j')=4*3^22*(j-j') gives

    v2(3^A(j)-3^A(j'))=4+v2(j-j').

Consequently a length-L word pair stays native throughout its parameter
class modulo 2^(L-4); division by 3^4 or 3^12 costs no binary precision.
The affine identities then pay every ordinary member of the two stated
classes. Full words, not success logs, are retained in the assets.

## Finite comparison and remaining scope

An optional interpretation of the complete checker is a 4096-letter
panel over thirty explicitly retained exits from fixed even offsets
between -20000 and 0. It finds twelve identities at j=0, none at j_star,
one at j_star+2^256 and none at j_star+2^1160. These misses exclude only
affine identities with those donors in that finite range. The second
positive guard matches existing L12441 coverage. No other ordinary
source is inferred to be paid or unpaid. All four control cycles are
replayed using their own letters.
