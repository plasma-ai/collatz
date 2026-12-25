---
name: theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_proof
desc: |
  Stop at a common prefix. With three or more classes the
  expected remaining distance is negligible by the triple
  bound. Apply the product law of labels on the two remaining
  classes and increase the prefix length.
tags: []
sources:
  - "H. P. Schlickewei, On products of special linear forms with algebraic coefficients (1976), p. 395, Theorem 4.1, (4.1)"
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:48:43Z
---

# theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_proof

***

For [[theory/models_computation/tao_power_rate/L14561_the_last_two_groups_of_affine_starts/_index|L14561]]
start with a common fair residue $r$ modulo $2^m$,
$0\le r<2^m$. Put $u=r+2^m v$. For every $i$ the first
$m$ branch decisions are unchanged by the choice of $v$.
The remaining input at date $m$ is

$$
 \beta_i(v)=B_i+3^{H_i(m)}v,\qquad B_i=T^m\alpha_i(r).
$$

This follows by iterating the two branches. Equal remaining
maps are precisely coalesced indices. Write $\Pi_m$ for this
partition.

## Conditional distances

Write $d_{ij}^{(m)}$ for the distance in [[theory/models_computation/tao_power_rate/L14558_coalescence_metric_on_affine_maps/_index|L14558]] between
$\beta_i$ and $\beta_j$. By its mean formula this is the
conditional expected absolute difference of adjusted counts
in the limit of a long continuation. Indeed the exponential
coefficient of the remaining map already includes its adjusted
count. Averaging over the finitely many continuations from
length $l$ to $m$ gives the distance at length $l$.
The distance at the empty prefix is $d_{ij}$.

All exponents are $O(1+m)$ and all intercepts $2^{O(1+m)}$
in absolute value, since $|Tx|+1\le(3/2)(|x|+1)$. These
orders also hold in the comparison of a pair after changing
to the smaller-exponent variable. The bound
$0\le L(d,I)-d\ll\sqrt{\ln(2+|I|/(1+3^d))}$ from Section 1
of the proof of [[theory/models_computation/tao_power_rate/L14401_two_labels_on_permanent_disagreement/_index|L14401]] gives $d_{ij}^{(m)}=O(1+m)$.

With three or more groups there is a triple with no pair
coalesced. By [[theory/models_computation/tao_power_rate/L14181_the_first_pair_to_coalesce/_index|L14181]] and a finite union bound,

$$
 \Pr_{\rm fair}(\#\Pi_m\ge3)=O(m^{-3/2}).
$$

For a split $A,A^c$ take any $i\in A,j\in A^c$ and define

$$
 w_A(m)=\mathbb E_{\rm fair}
    [\,{\bf1}_{\{\Pi_m=\{A,A^c\}\}}d_{ij}^{(m)}\,].
$$

All separating pairs give the same distance on the indicated
prefix. These expectations are nondecreasing. A split already
present persists or collapses to a single group with distance
zero. Conditional averaging preserves its contribution, and
new instances add a nonnegative amount. Thus $w_A(m)$ tends
to a limit $w_A\le d_{ij}$, positive exactly when the split
is attainable. The contribution of at least three groups to
$\mathbb E_{\rm fair} d_{ij}^{(m)}$ is $O(m^{-1/2})$. Letting
$m$ tend to infinity gives the distance formula.

## Integer arguments

Fix a finite set $F$ of positive integers containing the defects. Label a positive input
by its first visit to $F$, or by its meeting component if there
is no visit. For fixed $m$, outside $O_m(1)$ initial inputs no
defect occurs before date $m$. Thus we can evaluate the mark
at the remaining maps. It is a function of the label since
paths avoiding $F$ give the same value if they meet.

On any fixed prefix giving two groups, choose one index per
group, taking either first when the exponents agree. The
smaller-exponent site $x=\beta_i(v)$ runs through
one residue class modulo $3^{H_i(m)}$ up to
$2^{-m}3^{H_i(m)}X+O_m(1)$, apart from bounded changes at the
ends. The other is $3^d x+I$ for fixed integral $d\ge0,I$.
By the permanent disagreement and label laws of L14401, under
the finite-place rational Subspace Theorem the conditional
contribution after scaling by $\sqrt{\log_2 X}$ tends to

$$
       2\sqrt{\gamma/\pi}\,d_{ij}^{(m)}\,\mathbb E g(V_A).
$$

Indeed the failure probability has the stated coefficient
from the derivative of the error function at zero. On failure,
the two labels tend in total variation to independent copies of
their natural law. Coalescence with unequal labels has probability
$o(1/\sqrt{\log X})$. These errors are uniform in $g$. Each
prefix has limiting probability $2^{-m}$.

One group contributes only the bounded exceptions. With at
least three, bound $|g|$ by the sum over pairs of indicators
of unequal labels. Skip coincident remaining maps, whose label
difference and distance are zero. The same law bounds the limiting
upper contribution in absolute value by

$$
  2\sqrt{\gamma/\pi}\sum_{i<j}
     \mathbb E_{\rm fair}
       [\,{\bf1}_{\{\#\Pi_m\ge3\}}d_{ij}^{(m)}\,]=O(m^{-1/2}).
$$

Let $m\to\infty$ to obtain the asserted test formula.

The probability bound uses no label law. Take $m=\lfloor(\log_2 X)/2\rfloor$.
Discard $O(2^m)$ initial arguments so that all starts exceed
$2^m\max(F\cup\{1\})$. No defect can occur before date $m$.
Each residue has mass at most $2^{1-m}$. With at most two groups
the values are constant or give an attainable split. The triple
estimate gives the claimed bound.
