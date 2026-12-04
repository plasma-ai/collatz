---
name: theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/_refutation
desc: "A complete positive-source pool at the naturally lifted endpoint 5024 certifies minimum excess count 42 against the proposed digit cutoff seven."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# theory/models_computation/pair_trace/L6041_terminal_digit_cutoff/_refutation

For the shortcut positive $3x+1$ map, the actual eleven-symbol
prefix of 1567 ends at 5024 with eight odd symbols. Thus

\[
 A=\frac{6561}{2048},\quad L_t=\frac{10289152}{6561},\quad
 1567<2^{11},\quad5024<3^8,\quad3^6<L_t<3^7.
\]

The proposed terminal digit bound is $e_B=7$. Any incoming head with
clock $k>A$ has positive source $m$ and nonnegative carry, so
$m\leq5024/k<L_t$. Hence every candidate starts at one of
$1,\ldots,1568$. This finite source bound is not an incoming count
or length bound.

The [executable evidence](evidence/_index.md) follows each of these
sources until its first hit of 5024 or its first repeated state.
All paths close; the gaining first hits are exactly:

| Source $m$ | Length $M$ | Odd count $P$ | Excess $P-8$ |
| --- | --- | --- | --- |
| 703 | 78 | 51 | 43 |
| 937 | 80 | 52 | 44 |
| 1055 | 77 | 50 | 42 |
| 1249 | 82 | 53 | 45 |
| 1406 | 79 | 51 | 43 |
| 1407 | 79 | 51 | 43 |

Every row satisfies the whole equation $2^M5024-C_v=3^Pm$ and
the strict clock comparison. A positive cycle of length $h$ and count
$q$ satisfies $(2^h-3^q)y=C>0$, hence has clock below one.
A cycle with no odd symbols cannot return a positive integer.
Therefore later hits cannot improve the first-hit clock, and cannot
reduce its odd count. The minimum excess is 42, contradicting seven.

At time twelve the same minimum persists. At time thirteen the
original clock contracts, and new short heads include the empty head
and a one-odd head from 837. This endpoint adaptation is a real repair
of the example, not a universal supplier.

The proof uses one fixed positive integer at both ends of every
incoming path; a formal word majorant would not supply the finite
source pool. The positive-cycle clock argument applies to positive
$5x+1$ as well but proves only attenuation, not convergence. For
$3x-1$ the sign of the carry reverses, so its cycle $5,7,10$ has
clock $9/8$ instead. No control-map convergence follows.

This is an author-recorded refutation with complete finite evidence,
not a refutation of all-start JOIN or an independent verification tier.
