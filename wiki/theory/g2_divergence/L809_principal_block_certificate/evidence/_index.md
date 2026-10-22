---
name: theory/g2_divergence/L809_principal_block_certificate/evidence
title: Exact pulse-window evidence
desc: |
  Reconstruct all signs, certify the whole convolution interval and moment cofactor,
  and scan the complete signed-collision domain before checking the finite-block margin.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T10:00:23Z
---

# Exact pulse-window evidence

[[theory/g2_divergence/L809_principal_block_certificate/_index|..]]

[[theory/g2_divergence/L809_principal_block_certificate/evidence/main.py|main.py]]: ...

***

This is author evidence by Plasma AI for [the claim](../_index.md), with
the exact rank reduction proved in [the moment-rank proof](../moment_certificate.md). It grants
no independent tier or unbounded occurrence statement.

From the repository root, run the full check:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L809_principal_block_certificate/evidence/main.py
```

Dependencies are the repository Python environment, python-flint
(one thread), `tools.Checker` and `tools.evidence_parser`, plus the local
`util/signed_score.py` helper. Input is the literal period list and phase
in `assets/pulse_window.json`; no discovery script, external file or
cached output is consumed. Both default and `--quick` run all seven
groups. A fresh complete run took about nine seconds. The driver
writes no files and all mathematical checks remain active under `-O`.

The entry point reconstructs all 560751 signs a_0 through a_(N+1),
builds C, G and the exact numerator P by integer sliding sums,
and checks every coefficient of GF through N+1 by bounded CRT. It verifies
the displayed short family by its full exact zero interval, degree and
height, and by the complete-space dimension proof after the same-prime
rank certificate. It does not materialize a quadratic array containing
every shifted vector or a giant dense Hankel matrix.

The moment certificate checks 128 polynomial inverse identities over
F_23 and obtains the nonzero adjacent cofactor 5. The root-weight
proof gives the full moment rank; the cofactor gives the actual jump;
column differences then give both ranks r,r+1 of the actual window.
Eighteen dense small controls test those identities and conventions.

The resulting values are r=186916, N=560749, jump index 373830,
complexities 186915 and 186916, and ranks 186916 and 186917. G has
degree 186917, height of 1316 bits and weight of 1330 bits. The
first discrepancies are 256 and 32512. The two-term numerator is
4223744 with valuation eight, below the omitted-tail threshold 15.
The direct size margin is 2428577 bits in the rational-value inequality.

## Every integer convolution coefficient, within the memory ceiling

Multiplication of a coefficient list by Q_l=1+...+X^(l-1) is a
sliding sum of l entries. The driver simultaneously maintains C and
S=sum_i X^(t_i) C/Q_(l_i), then forms G=(1-X)C and P=C-2S.
This computes the full integer polynomials without large FFT scratch.

The two discrepancies at N and N+1 are recomputed by direct integer
dot products. For the other coefficients the proposed target is P,
with zeros beyond its degree through N-1. Every coefficient of GF
has absolute value at most W, because the input is a sign word. Hence
the difference from the proposed target, through N+1, is bounded by

    W+max(||P||_infinity, |[GF]_N|, |[GF]_(N+1)|).

The driver checks the ENTIRE truncated polynomial product against that
target modulo distinct 31-bit primes, each verified by trial division.
It continues until their product exceeds twice the displayed bound.
Every integer difference coefficient is then zero. No sampled
coefficient, probabilistic identity test, floating point arithmetic,
or cached residue substitutes for this uniqueness argument.

## Why the signed scan is complete

For fixed starts i<j, the score 7R-beta j increases with R. It
therefore suffices to consider the full longest agreeing prefix for
each pair, including a prefix ending at the boundary 3r. A signed
comparison is an ordinary equality comparison between suffixes of the
word and its complement: equal orientations encode sigma=+1, and
opposite orientations encode sigma=-1.

The helper concatenates the binary word, a unique separator, its
complement, and a second unique separator. No common prefix of two
distinct suffixes can cross a separator. Prefix doubling sorts all
suffixes exactly, and the standard adjacent common-prefix construction
is implemented directly by character equality. There are no hashes or
floating-point comparisons.

Process adjacent suffix-array edges in decreasing order of their
common-prefix lengths. At depth d the connected components are exactly
the intervals of suffixes sharing a prefix of length at least d.
Each component keeps its two smallest DISTINCT original positions.
At positive depth, a position and its own complemented position cannot
belong to the same component, since their first bits differ.

When two components join at depth d, the two smallest original
positions i<j give the largest value of 1750d-231j among all
pairs now in that component. This is an attained valid signed
comparison. Conversely, any pair joins at its actual longest common
prefix depth; the component's two smallest positions give a later
position no larger than that pair's. Thus the greatest recorded value
is exactly the maximum of 1750R-231(i+k) over the COMPLETE domain.
Different pairs may attain the same maximum; only one is retained.

The full result is 23912 at (i,k,R,sigma)=(19,29,20,+1), and
the largest signed agreement length anywhere is 1007. The driver
checks the attaining interval directly. Since 243^250>2^1981,
this proves 250E_r<23912<25r. Both signs, overlapping intervals,
all lags, interior starts and boundary-truncated runs are included.

For implementation controls, every binary word of lengths 2 through
8 is checked against direct enumeration of all starts and both signs.
Thirty deterministic longer words are checked the same way. These
controls test the implementation; the interval argument above supplies
the exhaustive reduction for the large input.

## Scope of the exact checks

The finite input itself is the witness. Its algebraic construction and
all-domain scan prove the qualified failure; none of the exploratory
scratch scripts is needed to replay it. The checker also tests the
other choice of a_(N+1), whose two-term numerator has valuation nine.
It checks the numerical constants of [the bounded-score extension](../bounded_score_extension.md), but
the infinite extension and its termination argument are mathematical
proofs, not claims of simulated coverage.

This is one source prefix and one supplied level. No universal
two-term assertion, source-uniform short-space supplier, unbounded
bad-level assertion, unbounded good-level assertion, or full-target
conclusion is tested or implied. No PDF or source acquisition is needed.
