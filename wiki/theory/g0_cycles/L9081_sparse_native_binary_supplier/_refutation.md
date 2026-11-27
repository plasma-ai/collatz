---
name: theory/g0_cycles/L9081_sparse_native_binary_supplier/_refutation
desc: "All legal dyadic divisions of three signed source contrasts, even on repeated presentations, do not uniformly supply native binary rank descent."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L9081_sparse_native_binary_supplier/_refutation

***

Use the exact binary word in
`wiki/research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/evidence/assets/binary_pair_word.json`.
This is the retained input also used by
[[theory/g0_cycles/L9077_strong_binary_pair_selector/_index|the strong pair-selector counterexample]].
Its $K=306,A=485$, $G=1$, and $\gcd(K,A)=1$. Thus it is primitive.
Its native forcing is $c=D>1$, its rank is $(179,179,m)$, and
$9452<m/c<9453$. The exact word determines every integer in this argument.

## Complete finite reduction for the original cell

Write $d_i=X_i-c$. A coefficient vector of radius at most three is
represented by a signed multiset of at most three phase indices, with
repetition allowed. Enumerating every sign partition of each size therefore
covers every vector; cancellations and duplicate seeds are harmless.
For $h=0$ all-negative nonempty forms are negative because $\min X_i>2c$.
For $h\ge1$ and nonzero $\Delta=\sum a_id_i$, positive odd integrality
requires exactly $1\le h<v_2(\Delta)$. This finite range is exhaustive.
Zero contrast gives the base point $c$ and cannot return with $A<2K$.

Every seed is decoded for the complete prescribed return: exactly $A$
shortcut steps, exactly $K$ odd steps, and equality with its initial value.
The fast decoder uses complete parity tables, not a trajectory cutoff.
Every accepted return is independently decoded in odd steps and its
primitive rank is computed with the actual forcing $c$.

The exhaustive counts, with certificate multiplicity, are:

| radius | positive at $h=0$ | closed at $h=0$ | positive at all $h\ge1$ | closed at all $h\ge1$ |
| --- | ---: | ---: | ---: | ---: |
| 1 | 306 | 306 | 792 | 0 |
| 2 | 93942 | 0 | 153264 | 306 |
| 3 | 19195491 | 93636 | 24373099 | 179 |

There are **zero strict returns** in all six domains. At $h=0$ the
closures are source phases and the $K^2$ cancellation certificates
$d_i+d_j-d_j$. At positive height the closures are the $306$ aliases
$2d_i/2$ and the $179$ source-two aliases $3d_i/4=d_{i+1}$.
The replay checks the exact counts, and the decoder also agrees with direct
odd-step decoding on $8594$ specified calibration inputs.

## Why repetitions cannot lower this original rank

For any primitive source with $\gcd(K,A)=1$, suppose a target on its
$s$-fold presentation has primitive counts $(k,a)$ and repeats $r$ times.
Then $rk=sK$ and $ra=sA$. Coprimality implies $r\mid s$, so
\[
(k,a)=h(K,A),\qquad h=s/r\ge1.
\]
Its primitive excess is $h(A-K)$. A rank below the original source's
therefore requires $h=1$. Such a target already returns in the original
$(K,A)$ cell, which has just been exhausted for these seeds.

Repeating the source does not change the seed language: its native $c$
and phases $X_i$ are unchanged. Indeed, with $D_s=2^{sA}-3^{sK}$,
\[
N(w^s)=N(w)D_s/D,\qquad G_s=GD_s/D.
\]
Thus repeated phases only duplicate the same signed coefficients.
This proves failure for every $s$, even though the displayed full gcd
$G_s$ becomes arbitrarily large.

The coprime condition is essential to this reduction. The explicit
$(34,54)$ source in the linked repair account has a genuine half-period
target and lowers primitive excess from $20$ to $10$.

## Scope

This refutes the stated **native** supplier. The actual source has $c>1$,
so it does not refute an ordinary-only selector. Larger supports, positive
dilations, other coefficient families and recurrence after a transient in
the original cell are not exhausted. The
[[theory/g0_cycles/L9082_rank_cell_conductor_filter/_index|conductor filter]]
addresses a separate change-of-cell repair at its precise native scope.
