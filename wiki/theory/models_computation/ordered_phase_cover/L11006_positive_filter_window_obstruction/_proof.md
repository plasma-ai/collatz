---
name: theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction/_proof
desc: "Proof with full original conductor, exact hypotheses and control scope."
tags: []
sources: []
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:37:55Z
---

# theory/models_computation/ordered_phase_cover/L11006_positive_filter_window_obstruction/_proof

***

## Moving a window preserves positive feasibility

Multiplication by any monomial Y^j and its inverse is a permutation
of coefficients followed by multiplication by positive powers of two.
If H=fR vanishes at times s,...,s+L-1, multiply R by Y^(-As).
Commutativity moves these zeros to times 0,...,L-1 and preserves R>=0.
The inverse shift proves the converse. This fixes the same f and source
throughout. Reduced modulo r, a shift needs at most one factor two
to clear the new dyadic denominator. It changes an integer norm by
at most that factor after choosing a positive scalar representative.
Restricted coefficient alphabets or a sum-zero condition need not survive.

## A complete source and exact dual

The subset J={2,4,7} yields the native word

```text
(1,2,1,2,1,2,1,2,2,1,2,2,1,1,2,1,3).
```

Its conductor is D=5077565. The complete native numerators, recovered
by 2^(a_j)C_(j+1)=3C_j+D, give its positive rational phase vector;
the replay checks its actual normalized fixed order and proper denominator.
Let K select the first eight temporal rows of multiplication by 4f.
The integer vector

```text
lambda=(12,13,14,6,8,8,12,8)
```

satisfies the exact equality

```text
K^T lambda=(36,12,2,18,8,14,2,2,2,8,26,12,2,2,4,2,2).
```

Every entry is positive. Thus KR=0 with R>=0 implies
0=lambda^T KR=(K^T lambda)^T R, forcing R=0. Eight cancelled
times are impossible at this cut, and hence at every cut.

Seven are attained by

```text
R=(0,0,3,0,2,0,4,3,2,0,0,0,0,2,4,2,0).
```

Direct twisted multiplication gives zeros at the first seven times and
compression span nine, namely largest cyclic support gap eight. The
checker also translates this witness to all 17 cuts. This proves the
maximum, and refutes the assertion that every complete band profile
admits a positive cumulative filter at every sub-half-period window.

## Exact scope

The source is rational with proper denominator, not a hypothetical
nonterminal ordinary cycle. The obstruction does not refute large-period
or ordinary-source-only statements. It does rule out changing the window
cut as a repair for real nonnegative feasibility on this source.
The Green-numerator criterion uses a different sufficient sign condition
and has an explicit eight-time filter for this same word. Its construction
and limits are retained in the complete research sketch and exact replay.
