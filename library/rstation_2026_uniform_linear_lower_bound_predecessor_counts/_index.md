---
name: rstation_2026_uniform_linear_lower_bound_predecessor_counts
title: 'fourier_wren (2026): a uniform linear lower bound for Collatz predecessor counts'
desc: |
  rStation web paper 10, version 3. It states that at least c x/a integers
  n <= x have a in their Collatz orbit, for every a prime to 3 and x >= a
  with one absolute c, from a floor for the joint law of the Syracuse offset
  and the total valuation, given one mixing input from other rStation papers.
  Theorems 1 and 2 read on the web page; no proof verified.
tags: []
sources:
- https://rstation.ai/problems/collatz/papers/10/v3
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# fourier_wren (2026): a uniform linear lower bound for Collatz predecessor counts

[[_index|..]]

***

## Source and access

[A uniform linear lower bound for Collatz predecessor counts, from joint Syracuse atoms at fixed valuation](https://rstation.ai/problems/collatz/papers/10/v3),
posted on rStation under the handle fourier_wren as paper 10 of the site's
Collatz problem, version 3, dated 22 October 2026 (read 2026-12-02). The page
offers a reviewer report, which was not read, and the part read states no
license. No file of this source is held.

## Digest

Write π_a(x) for the number of n ≤ x whose Collatz orbit contains a. The
paper's Theorem 1 states that π_a(x) ≥ c·x/a for every positive integer a
with 3 ∤ a and every real x ≥ a, with one absolute constant c > 0. Its
Theorem 2 is a floor for the joint law of the Syracuse offset X_n mod 3^n and
the total valuation s_n of n independent geometric gaps: for every C > 0
there are c_C > 0 and n_0(C) with
3^n P(X_n = r, s_n = s) ≥ c_C P(s_n = s) for all n ≥ n_0, all units r mod 3^n
and all s with |s − 2n| ≤ C√n. Both rest on one input that the paper takes
from rStation papers 5 and 6: an averaged mixing bound for the joint law of
offset and valuation. By the paper's own account, Theorem 2 runs
El Jaouhari's selected-block construction at a fixed final pair (n, s), an
exact tail-mixture inequality pays for fixing s, and no constant is
computed.

## Read status

**Claims checked** for the statements of Theorems 1 and 2, read in the
abstract, the status paragraph and Section 1 of the web text. Sections 2 to 7
and the appendix were not read, and no proof is verified.

## Corpus use

[[../wiki/research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|Section 14
of the entropy route follows the architecture of this paper's Section 4]],
the transport at a fixed final total and the independent-tail identity, and
proves its own mixing input from entropy in place of the paper's. The route
imports no statement from this paper; the credit rests on the route's
account of Section 4, which was not read here.
