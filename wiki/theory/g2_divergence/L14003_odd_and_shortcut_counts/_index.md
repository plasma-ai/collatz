---
name: theory/g2_divergence/L14003_odd_and_shortcut_counts
desc: |
  Compare visits to the same odd site at two depths. On any
  escape the difference approaches its limit from below
  outside one exceptional set of clock offsets.
tags: []
sources: []
id: L14003
statement: |
  For positive shortcut T and odd return S put L=log_2 3.
  At odd nonperiodic y let R_n,Q_h sum 1/v over odd v with
  S^n v=y and all v with T^h v=y respectively, zero at
  negative indices. For real b put B_y(b)=sum over integer n of
  R_n-Q_ceil(Ln-log_2 y-b). Absolute .98 powers of the summands
  have sum O(1+|b|) uniformly. For w=Sy nonperiodic, removing
  visitors via y subtracts exactly B_y(b+log_2(1+1/(3y))).
  The remainder is (ln(4/3)/(2L))r(b+u), with r>0 the density
  of new visitors and u=u_{y,w}(b) satisfying
  log_2(1/r)-O(1)<=u<=50 log_2(1/r)+O(1).
  The length L average increases strictly on every such edge
  at sufficiently large fixed b. Choose one odd x per escaping
  component. Count first visits to S^i x on this list by sums
  of reciprocal starts at each shortcut depth. Absolute p powers
  of consecutive differences sum to O_p(1) across components,
  i and depths for .90679804<p<1. On every odd escape B_(S^i x)(b)
  has a limit for every b. Outside one set of b of Hausdorff
  dimension at most .90679804 the remaining gap is eventually
  positive of order R log_2(1/R), where R is the density in
  the component still missing S^i x forever. The gaps for any
  two such b have ratio tending to one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13778, L13814, L13886, L13889]
created: 2026-12-16T14:29:39Z
updated: 2026-12-16T14:29:39Z
---

# theory/g2_divergence/L14003_odd_and_shortcut_counts

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|_proof]]: Compare strict arrivals at each duration. Remove the old
visitors before estimating the new ones.

[[theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence/_index|evidence/]]: Compare first visits, cuts and a signed change of row
by exact integer enumeration.

***

**Removing the visitors through one odd parent leaves a
difference controlled by the density of new visitors.**

## Statement

Use the positive shortcut $T(2v)=v$, $T(2v+1)=3v+2$ without
stopping at one. For odd $v$ write $Sv$ for the odd part of
$3v+1$. All logs are binary except $\ln$. Put
$\theta=\log 3$, $\nu=2-\theta$ and $c=\ln(4/3)/2$.

For an odd site $y$ off cycles put
$$
 R_n(y)=\sum_{v\ {\rm odd},\ S^n v=y}1/v,\qquad
 Q_h(y)=\sum_{T^h v=y}1/v
$$
with both rows zero at negative indices. All starts are
positive, with multiples of three included. For real $b$ put
$$
 D_n(y,b)=R_n(y)-Q_{\lceil\theta n-\log y-b\rceil}(y),
 \qquad B_y(b)=\sum_{n\in\mathbb Z}D_n(y,b).
$$
Uniformly over the targets and offsets,
$$
            \sum_{n\in\mathbb Z}|D_n(y,b)|^{.98}\ll1+|b|.         \tag{1}
$$

**One odd step.** Let $\lambda_y$ be the natural density of all
positive starts ever visiting $y$. It exists. Set
$$
 A_y(b)=\theta^{-1}\int_b^{b+\theta}B_y(t)\,dt,\qquad
 \epsilon_y=\log(1+1/(3y)).
$$
For $w=Sy$ off cycles the visitors through $y$ contribute
exactly $B_y(b+\epsilon_y)$ to $B_w(b)$. For the averages,
$$
 \begin{aligned}
 A_y(b+s)-A_y(b)&=c\lambda_y s/\theta,\\
 \theta A_w(b)&=\sum_{Sv=w}(\theta A_v(b)+c\lambda_v\epsilon_v)
                              -\nu/w .                          \tag{2}
 \end{aligned}
$$
Put $r=\lambda_w-\lambda_y$. Then $r\gg1/w$. For $P=B$ or
$P=A$ we have
$$
 b+\log(1/r)-O(1)
 \le\frac{\theta(P_w(b)-P_y(b+\epsilon_y))}{cr}
 \le b+50\log(1/r)+O(1) .                                      \tag{3}
$$
The constants are absolute. In particular $A_w(b)>A_y(b)$
on every such step for any sufficiently large fixed $b$.

**First visits.** Escape means tending to infinity. A component
consists of the positive starts whose paths intersect a given
path, allowing different times. Choose one odd $x$ in each
escaping component. Put $y_i=S^i x$ for $i\ge0$. Let $U_{x,i}(h)$
sum $1/v$ over starts $v$ whose first visit to the list of
odd sites $y_0,y_1,\ldots$ occurs at $y_i$ at shortcut time $h$.
Set $U_{x,i}(-1)=0$. For $a=.90679804$ and $a<p<1$,
$$
 \sum_x\sum_{i,h\ge0}|U_{x,i}(h)-U_{x,i}(h-1)|^p\ll_p1
$$
uniformly in the choice of representatives.

**A fixed offset.** For any escaping odd $x$ take the same list.
Write $B_I(b)=B_{y_I}(b)$ on this list and let
$R(I)=\rho_x-\lambda_{y_I}$, where $\rho_x$ is the natural
density of the component. Then $R(I)$ is positive and tends
to zero. For every $b$ the limit $B_\infty(b)=\lim_I B_I(b)$
exists. Outside one set of real $b$ of Hausdorff dimension at
most $a$, simultaneously for every such $x$, we have
$$
 \begin{aligned}
 0<B_\infty(b)-B_I(b)&\asymp R(I)\log(1/R(I))\quad(I\text{ large}),\\
 \sum_{i\ge I}(B_i(b)-B_{i+1}(b))_+
              &=o\left(\sum_{i\ge I}\epsilon_{y_i}\right).       \tag{4}
 \end{aligned}
$$
Here $u_+=\max(u,0)$. For two offsets outside the exceptional
set the gaps in the first line have ratio tending to one on
the same list. The onset may depend on $x$ and $b$.

## What it says

The two inverse counts end at the same site. A common final
step translates the offset by the logarithm of the correction
from the added one. In the average (2) this translation has
an exact cost. The error in (3) is proportional to new visitor
density even when the old visitors have much larger density.

## What it does not give

The exceptional set can have measure zero and still contain
a prescribed offset such as zero. The approach from below
allows individual decreases. Positive increments can have
finite sum. No escape or cycle is excluded.

## What was on file and what is new

[[theory/g2_divergence/L14002_counts_at_one_fixed_start/_index|L14002]]
counts matches at equal time and odd count for a delayed input.
Here one row fixes only the odd count and the other only time.
The weight is the reciprocal of the actual starting integer.
The estimate on successive differences keeps the date and site
of first contact. Its application to a single offset uses both
the size and location of jumps.

## Standing

Author-recorded at tier 0.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
supplies the limiting law of the first tilted minimum.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
supplies the strict arrival constants and its proof (6) controls
one extra ternary digit at a fixed duration.
[[theory/g2_divergence/L13886_descent_with_adaptive_corrections/_index|L13886]]
supplies (D) and proof (E) for counting cuts and path sites.
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]]
bounds the product on distinct odd departures.

## How to verify

Check the strict duration estimate with the reciprocal weight.
In the last step keep the entire gap to the next odd site even
when the minimum is taken only through its parent. Check the
open end at the limiting offset. Run the
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/evidence/_index|finite comparisons]]
of first visits, cuts and a negative row.

## Roadmap

- [ ] Control the negative changes at the prescribed offset
  zero for a fixed escaping input.
