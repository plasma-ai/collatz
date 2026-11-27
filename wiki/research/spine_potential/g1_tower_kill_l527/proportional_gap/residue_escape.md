---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape
desc: Centered combinations retain positive finite margins using lower values and an odd-prime integer-escape
  certificate.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/residue_escape

***

[[theory/g1_tower/L3662_residue_escape_height/_index|L3662 replaces exact dyadic nonvanishing by a finite residue certificate for the hypothesized integer]].
It permits a centered construction to use only a proved lower value.
Thus an exact centered packet law is not a prerequisite on this route.
The cofinal ordinary norm of a short escaping vector remains open.

## Actual centered integer lattice

At order $n$ use shifts $z=c+10s$ with
$c\in\{0,-n,-2n,-3n\}$ and $0\le s\le n$.
Let $D_{n,z}=\det(y_{z+i+10j})_{i,j<n}=L f$, where $f$ is monic,
and let $P=l f$ be its complete primitive integer normalization.
For the raw tropical minimum $T(n,z)$ of
[[theory/g1_tower/L3658_proportional_gap_centered_estimate/_index|L3658's centered lower-value construction]],
use

$$w(n,z)=T(n,z)-v_2(L)+v_2(l),\qquad
v_2(L)=10n-\sum_{i<n}R_{z+11i}. \tag{1}$$

The latter formula follows from the unique homogeneous assignment.
The former includes the actual primitive leading coefficient, so it
pays original-prefix scaling, negative-center denominators and complete
content. It is a lower bound allowing cancellation or zero, with no
winning-packet assertion.
Set $K=\max_z w(n,z)$ and generate the integer lattice with
$2^{K-w(n,z)}P_{n,z}$. Exact HNF and LLL find vectors in that actual
lattice. Reduction modulo an odd prime certifies integer escape;
compatible-bank digits are used only for a later diagnostic check.

For $a=p=3$, $\eta=1$:

| $n$ | generators | $K$ | primitive lower value | norm bits | margin | coefficient residue rank |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 12 | 1614 | 1614 | 790 | 824 | 2 |
| 4 | 20 | 12066 | 12065 | 6068 | 5997 | 3 |
| 6 | 28 | 39384 | 39380 | 20189 | 19191 | 3 |
| 8 | 36 | 91594 | 91594 | 47461 | 44133 | 4 |

Each displayed polynomial is constant nonzero modulo three.
The diagnostic values are $1619,12067,39383,91597$; these are at
least the lower certificates but are not premises of the construction.
The rank column is a finite coefficient-image rank, not an all-order
index formula. Selecting one short reduced row per residue gives
minimum margins $824,5998,19192,44133$. The bounded finite-field
combination in L3662 also gives a polynomial nonzero on every residue,
without requiring a constant coefficient vector.

At $n=4$, $\eta=-1$ gives constant-residue margin $5997$;
$a=p=5$, $\eta=1$ gives $5867$, with per-class minimum $5869$.
The growing tape is the same and the multiplier-five bank chart remains
$2^dM\equiv\eta\pmod3$. These finite certificates do not establish
a cofinal multiplier-five exclusion.

On the two actual constant-depth control cycles every generated
polynomial vanishes at bank $M=1$. Their residue images have rank one
in the order-two test and cannot escape residue $1$ or contain a
nonzero constant. This is the control mechanism; it is unrelated to
whether the Newton nodes happen to be distinct.

## Exact remaining gap

For each residue $r\in\mathbb F_3$, obtain cofinally a primitive
member $Q$ of the actual lattice with $Q(r)\ne0$ modulo three and
$(K-\log_2\|Q\|_1)/\deg Q$ unbounded. Then one fixed positive integer
$M=\rho$ belongs to a class that is excluded by L3662.
Full local image or favorable volume alone is insufficient: L3662's
lattice $\{P:P(1)\equiv0\pmod{2^K}\}$ is a countermodel to that
inference. The actual source recurrence must enter an ordinary-size
construction.

The finite tests preserve surplus after replacing exact packet values
by lower values. A source-dependent norm estimate is therefore a live
continuation. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/rational_normalization|Rational normalization supplies a related rank-two affine image and a three-coefficient source normal form]],
whose finite norm tests are also positive. Neither route proves the
fixed tape exclusion, other proportional-gap families, or L527.
