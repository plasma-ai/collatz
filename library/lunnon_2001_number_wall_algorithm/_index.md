---
name: lunnon_2001_number_wall_algorithm
title: "Lunnon (2001): The number-wall algorithm"
desc: |
  Toeplitz determinant walls and zero-window frame identities over
  integral domains. The frame divisions require nonzero entries;
  they do not provide division or valuation recovery modulo powers of two.
tags: []
sources: []
license: reserved
created: 2026-10-21T00:35:00Z
updated: 2026-10-21T00:35:00Z
---

# Lunnon (2001): The number-wall algorithm

[[_index|..]]

***

## Source

W. F. Lunnon, *The Number-Wall Algorithm: an LFSR Cookbook*,
Journal of Integer Sequences **4** (2001), Article 01.1.1,
[journal PDF](https://cs.uwaterloo.ca/journals/JIS/VOL4/LUNNON/numbwall10.pdf).

The [journal terms](https://cs.uwaterloo.ca/journals/JIS/), read on
2026-10-21, retain authors' copyright and grant the journal a publication
license; they state no open redistribution license. The term is `reserved`.
No file of this source is held: no license on record permits its
redistribution.

## Digest and reading status

**Read status: claims checked, proofs unverified.** Definition (3.1),
page 6, and the statements (3.6)–(3.8) and (4.1)–(4.3), pages 8–11,
were inspected. The frame proofs were not verified.

The wall entry is the determinant of `(s_(n+j-i))_(0<=i,j<=m)`;
row `-1` is 1 and lower rows are zero. Identity (3.6) relates a
center square to the products of its vertical and horizontal neighbors.
Its quotient recurrence (3.7) requires a nonzero divisor. Theorem (3.8)
describes finite zero windows with nonzero frames as squares. Theorems
(4.1)–(4.3) give geometric inner frames and identities linking their
opposite sides and the outer frame.

## Use

The [[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/wall_states|wall-state
interface]] needs exact integer or valuation information. These statements
concern determinant walls over integral domains, with the displayed ratios
read in the fraction field. They do not justify division by a nonunit in
`Z/2^q`, recover lost valuations, or supply a rule between different
conductors. Each such use needs its own proof.
