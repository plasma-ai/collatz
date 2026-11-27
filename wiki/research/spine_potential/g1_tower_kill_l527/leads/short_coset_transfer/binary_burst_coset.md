---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/binary_burst_coset
desc: Binary burst perturbations admit a nonvanishing parity class; explicit coordinate denominators repair finite uniform cost bounds, while a cofinal estimate remains open.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-27T22:25:00Z
updated: 2026-10-28T03:25:11Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/binary_burst_coset

***

## The link advanced and the remaining target

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/shallow_block_filter|fixed shallow-block filter]]
exposes complete boundary series at one original bank. Its affine
instance is excluded by L3472. Consider the larger family

$$
 1^{15b+3}0(110)^{7b+\delta_b},\qquad \delta_b\in\{0,1\}.
$$

Every binary sequence is allowed. These formal tapes are positional
H1 and have convergent real source, but an infinite positive integer
realization is not assumed.

[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|L3473 supplies a nonempty parity class with an exact nonzero dyadic error]]
at every contact order. This removes the nonvanishing requirement
for that specified class. Its uniform ordinary cost is still open. A uniform
cost estimate would exclude this binary family; arbitrary H1 still
requires a selection or replacement argument. Neither statement is
claimed as a referee-confirmed weaker keystone for L527.

## A cost question with every prefix retained

Use L3473's notation $K_n,w_j,t,Q,P$, with $t_{2n}$ odd. The
contact kernel depends only on the $3n$ bits
$\eta=(\delta_{2n},\ldots,\delta_{5n-1})$. Let
$r=\sum_{b=2n}^{3n-1}\delta_b$. For an earlier prefix containing
$s$ ones, put

$$
 d_s(b)=
 \begin{cases}
  \min(s,b),&b\le2n,\\
  s+\sum_{i=0}^{b-2n-1}\eta_i,&b>2n.
 \end{cases}
$$

This bounds every actual prefix count $D_b$ with that $s$;
placing the earlier ones first attains it. For nonzero
$Q_j=w_jt_j$, set $\gamma_j=v_3(Q_j)$ and define

$$
 J(t,s)=\max\left(
 0,\quad \max_j(-\gamma_j),\quad
 \max_{\substack{j,b\ge0\\j+b<4n}}
  \left[29\binom b2+32b+2d_s(b+1)+2-\gamma_j\right]
 \right),                                               \tag{1}
$$

where maxima omit zero $Q_j$. Then $3^{J(t,s)}$ clears every
coefficient of $P,Q$ for every such earlier prefix. Since
$0<H_{\mathbb R}(1)<1/4$,

$$
 C(t,s)=\frac54\,3^{J(t,s)}\sum_j|Q_j|                  \tag{2}
$$

is a full ordinary coefficient-cost upper bound. L3473's exact
error exponent is

$$
 \mathcal E_n(s)=414n^2-10n+3s+3r.                       \tag{3}
$$

The explicit finite-dimensional price is therefore

$$
 R_n(\eta)=\sup_{\substack{t\in K_n\\t_{2n}\ {\rm odd}}}
       \min_{0\le s\le2n}\frac{2^{\mathcal E_n(s)}}{C(t,s)}.
                                                               \tag{4}
$$

The open link is a cofinal unbounded lower bound on (4) along each
binary tape, or the stronger uniform bound over all $\eta$.
Equation (1) keeps coordinate divisibility by three; replacing it
with a single denominator bound before examining $t$ can lose the
gain. Additional odd content may improve (4) but is not assumed.

If the bank were one fixed rational, an unbounded ratio in (4)
would contradict the integer norm bound. Nonzero error comes from
the parity class, not from a guessed absence of a common root.
A fixed prefix uses the full affine bank transport. Changing
positive finite realizers is insufficient.

## A fully paid integral lattice

[[theory/g1_tower/L3474_binary_paid_volume/_index|The uniform paid volume theorem]] fixes the
coordinate denominators before taking the saturated integer kernel.
Its volume has a positive quadratic precision surplus. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/paid_class_geometry|class-price argument]] states a sufficient cofinal
bad-class lower bound, the direct good-class alternative, and the exact
scope of the [[theory/g1_tower/L3476_valuation_clock_price_obstruction/_index|same-clock countermodel]].
The accompanying paid-kernel evidence exhausts all 4680 tail words at
orders one through four and gives gains at least 34,94,205,369 bits.
These finite tests do not replace the cofinal bound (4).

## Certified access on constant contact windows

[[theory/g1_tower/L3477_constant_window_paid_access/_index|L3477 supplies explicit paid approximants when the contact window is constant]],
while leaving the earlier prefix and later bits arbitrary. If
$\delta_k=\epsilon$ for $2n\le k<5n$, its full coefficient gain is at least

$$
 (414-261\log_2 3)n^2+(27\log_2 3-4)n+\log_2 3-1.
$$

The quadratic coefficient is positive by $2^{46}>3^{29}$. Such windows
at unbounded orders therefore exclude a fixed rational compatible bank.
This includes tapes that need not be eventually constant. It does not
supply a constant window in every binary sequence; an alternating sequence
has none.

For the constant-zero window the last paid coordinate is odd. For the
constant-one window its valuation is $6n$, and nonvanishing uses a proved
coordinate-dependent extension of the guard. Thus the result gives a
certified supplier; it does not assert the specific odd-coordinate bound
(4) on every covered tape. Interior bit changes generally break the two
Gaussian root families. Extending the construction across those changes,
or finding short vectors in the full exact kernel, remains the arithmetic
step for general binary tapes. Arbitrary H1 requires a further selector.

## An exact edge-change obstruction and repair

[[theory/g1_tower/L3478_edge_flip_paid_repair/_index|L3478 prices a single changed edge bit exactly]].
Suppose the bit at 2n is one and the other bits through 5n-1 are zero,
with arbitrary earlier prefix and later bits. The unique pair cancelling
both components separately has primitive full coefficient content one.
Its clearing exponent is 290n^2-46n-1+2D_(2n), and its full norm
exceeds its exact dyadic precision budget for every n>=2. Thus a rank-one
matrix perturbation does not imply a small height penalty.

The same source has a successful pair of degree 2n-2, retaining the full
prefix below 4n and n-1 actual contacts. Its uniform gain is greater than

$$
 (414-261\log_2 3)n^2+(85\log_2 3-112)n-15\log_2 3-2.
$$

This tends to infinity. The repair changes the contact order and polynomial
degree; it supplies no cheap vector on the failed one-dimensional line.
The general nonconstant contact lattice still requires a price theorem.

## Exact finite tests and their scope

The maintained entry point is
`wiki/theory/g1_tower/L3473_binary_burst_nonvanishing_coset/evidence/main.py`.
It builds the saturated integer contact kernel, uses binary weighted
lattice reduction to find candidates, and checks contact, the parity
class, complete denominators and ordinary costs exactly. Finite
validity does not depend on a claimed approximation quality of the
reduction algorithm.

For $\delta_b=\operatorname{popcount}(b)\bmod2$, selected rows give:

| Order | Exact error | Full coefficient norm bits | Surplus before odd-content savings |
| ---: | ---: | ---: | ---: |
| 1 | 410 | 391 | 19 |
| 2 | 1645 | 1606 | 39 |
| 4 | 6602 | 6443 | 159 |
| 8 | 26452 | 25670 | 782 |

The exact coefficient denominator is used. The displayed rows have
odd coefficient content one. In the last row, the primitive evaluated
pair has precision 24140 and height at most 23357 bits; evaluation
height is kept separate from the full coefficient cost.

The same entry point exhausts all $2^{3n}$ tail words for
$n=1,2,3$, bounding every earlier prefix through (1). Lower bounds
on the logarithm of (4) are:

| Order | Tail words | Common denominator bound alone | Coordinate denominator bound (1) |
| ---: | ---: | ---: | ---: |
| 1 | 8 | 11 | 11 |
| 2 | 64 | -11 | 37 |
| 3 | 512 | -30 | 62 |

The negative column is a failed bound for these candidates, not a
negative optimum. Keeping their actual factors of three repairs
this finite bound. At order three the 62-bit ratio implies that a
positive integer compatible bank for any tape in the family would
be at least $2^{60}$: the integer consumer has ordinary size at most
$(3M+1)C\le4MC$. This finite exclusion is not irrationality or an
asymptotic estimate.

## Failed direct lifts

A square Padé solve can be much more expensive than a short row
in the full contact space. With degree $d$, contact beginning at
$2d$ and $d$ cancelled coefficients, the nonperiodic primitive
precision minus height is $-63,-635,-4679,-15138$ for
$d=2,4,8,12$. The same construction also fails on the affine
control, where L3472 supplies successful rows.

Restricting $Q$ to even powers loses the gain too. The direct
Cramer lift from L3473 has full coefficient margins
$18,-210,-1773,-11896$ at orders $1,2,4,8$ on popcount parity.
Its determinant is odd; oddness does not bound its ordinary size.
A product of minima likewise does not bound the specified class.

## The exact two-section recursion and its limitation

For popcount parity, set $t_b=(-1)^{\delta_b}$ and

$$
 F_{q,U}(z)=\sum_{b\ge0}q^{\binom b2}z^bU^{D_b},\quad
 T_q(z)=\sum_{b\ge0}t_bq^{\binom b2}z^b,\quad
 f_q(z)=\sum_{b\ge0}q^{\binom b2}z^b.
$$

The identities $D_{2r}=r$ and $D_{2r+1}=r+\delta_r$ give

$$
 \begin{aligned}
 F_{q,U}(z)&=f_{q^4}(qUz^2)
   +\frac{z(1+U)}2f_{q^4}(q^3Uz^2)
   +\frac{z(1-U)}2T_{q^4}(q^3Uz^2),\\
 T_q(z)&=T_{q^4}(qz^2)-zT_{q^4}(q^3z^2),\\
 H(1)&=F_{q,U}(z)-\frac{Uq}{zv}(F_{q,U}(zv/q)-1).
 \end{aligned}                                             \tag{5}
$$

These hold in both convergent places. The first expansion leaves
two signed components with arguments $a=q^3Uz^2$ and
$b=qUz^2v^2$, at base $Q=q^4$. Their ratio $(2/3)^{30}$ is
multiplicatively independent of $Q$: the valuation pairs
$(30,-30)$ and $(144,-116)$ have nonzero determinant.

For $N$ a power of two, splitting into residue classes gives

$$
 T_Q(a)=\sum_{r=0}^{N-1}t_rQ^{\binom r2}a^r
 T_{Q^{N^2}}\left(Q^{N(N-1)/2+Nr}a^N\right).          \tag{6}
$$

The two families in (6) have $2N$ distinct arguments, even modulo
multiplication by the new base. Within a family use $0\le r<N$;
across families use the valuation determinant. The signed series
at distinct arguments are independent over constant scalars as
formal series in a common argument multiplier: their coefficient
equations form a Vandermonde system after cancelling the common
nonzero signed Gaussian factor.

Thus direct value recursion does not maintain a fixed two-component
system. This does not prohibit polynomial coupling or shared factors
in another construction. It explains why an independent-component
expansion spends the known Gaussian margin. The parity-class
construction avoids expanding these descendants.

## Next mathematical step

Bound (4), retaining the coordinate valuations in (1), without an
exponential census. The finite uniform test passes after that price
correction. It supports a structured covering attempt; rank and
covolume alone remain insufficient. Arbitrary H1 still needs a
source and class construction for non-template shallow interiors.
The constant-bank controls and $\Delta(s)=9(s-7)/4096$ are unchanged.
