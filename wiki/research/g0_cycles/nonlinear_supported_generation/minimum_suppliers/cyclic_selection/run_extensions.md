---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/run_extensions
desc: "Literal variable-run extensions, vacuous contracting languages, and corrected finite bridge tests."
tags: []
sources: []
created: 2026-10-29T11:16:16Z
updated: 2026-10-29T11:16:16Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/run_extensions

***

Write $q_w=C_w/(2^A-3^n)$ and $H_\lambda(x)=\lambda x+1-\lambda$.
For source and target words with the same clocks,

$$
T_vH_\lambda=H_\lambda T_u
\quad\Longleftrightarrow\quad
\lambda=\frac{q_v-1}{q_u-1},
$$

provided $q_u\ne1$. Thus a single free map covering several blocks is
an intersection of their literal fixed-point-ratio sets with
$\mathbb Z[1/6]_{>0}$. Because $H_\lambda$ fixes 1, it commutes with
$T_2$. Covering $2^{a_0}w$ with target $v$ therefore covers every
$2^aw$, $a\ge a_0$, with target $2^{a-a_0}v$.
The existence of a literal cover still does not locate a target dip.

## The extension of the four-two supplier

Set $H=(121x+135)/256$. At $a=4$ the literal targets for $2^a1^t$ are:

| $t$ | Target |
|---|---|
| 1 | 12141 |
| 2 | 113131 |
| 3 | 1111511 |
| 4 | 11131311 |
| 5 | 111214111 |
| 6 | 1112222111 |

They are the rotations corresponding to
$T_1^{-1}H=(121x+7)/384$ in
[[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_index|L9130]].
Commutation with $T_2$ proves the prefixed literal cover for all
$a\ge4$. The evidence additionally checks $4\le a\le40$.
Every target block ends in 1, so the target predecessor of a boundary
$H(x)$ is $T_1^{-1}H(x)$. This gives L9130's cross-block dip when
the source minimum follows exactly four twos.

For $a\ge5$, the target contains the following phases relative to the
source block minimum $m$:

| $t$ | Target phase |
|---|---|
| 1 | $(121m+45)/256$ |
| 2 | $(363m+211)/512$ |
| 3 | $(363m+91)/512$ |
| 4 | $(1089m+545)/1024$ |
| 5 | $(1089m+385)/1024$ |
| 6 | $(121m-40)/81$ |

The first three dip for $m\ge33$; the last three do not.
The full extension has no automatic minimum dip on positive native
sources. For example,

$$
U=2^5 1^4\,2^7 1^4,\qquad
\min U=\frac{170190641}{12433583},\qquad
\min V=\frac{187611241}{12433583}>\min U.
$$

On the [binary benchmark](_index.md) above 33, the extended target
minimum is $349190467/5077565>325806947/5077565$.
These native counterexamples do not by themselves refute an
ordinary-source conditional supplier.

Enumerating all 1287 positive compositions of the anchor clocks
$(n,A)=(9,14)$ gives exactly 25 positive free slopes for maps fixing 1.
Requiring the $a=5$, $t=4,5,6$ blocks leaves

$$
\left\{\frac{243}{1024},\frac{81}{256},\frac{363}{1024},
\frac{27}{64},\frac{121}{256},\frac{529}{1024},
\frac9{16},\frac34,1\right\}.
$$

None has, for each of $t=5$ and $t=6$, a fixed target phase that
is below $m$ for every $m\ge33$. This is the fixed-phase ray test,
not a classification of all possible selections among phases.
The $529/1024$ slope gives such a phase for $t=4$ but does
not repair the other two. Requiring all $t=1,\ldots,6$ removes that
slope. This is a complete finite statement for the single-map anchor
ansatz, not an obstruction to changing boundary maps.

## Feasibility and the position of a minimum

For any positive cycle,

$$
\frac{2^A}{3^n}
=\prod_i\left(1+\frac1{3x_i}\right)
\le\left(1+\frac1{3m}\right)^n.
$$

If every block in a source language has
$(2^{A_u}/3^{n_u})^{1/n_u}\ge\rho>1$, then
$m\le1/(3(\rho-1))$. This filter requires a proved uniform gap;
the statement that individual blocks contract alone is not enough.

The map $(37x+27)/64$ fixes 1 and gives exact literal covers
$2221\mapsto1141$ and $22211\mapsto12131$. It therefore covers
the corresponding $2^a1^t$ blocks for $a\ge3$, $t=1,2$.
However, every such block has $A/n\ge8/5$.
The same is true of the source language in
[[theory/g0_cycles/nonlinear_supported_generation/L9132_free_double_one_supplier/_index|L9132]].
These languages have no nontrivial positive ordinary cycle:
every odd start through 31 reaches 1, while for $m\ge33$,

$$
2^{8/5}\le 3+\frac1m\le\frac{100}{33},
\qquad 100^5<256\cdot33^5,
$$

a contradiction after taking fifth powers. Their conditional literal
identities remain valid, but covering these languages alone cannot
advance ordinary cyclic coverage.

It is also false that a positive binary cycle's global minimum must
belong to an expanding two-run/one-run block. The positive native word
$2^6 1^3\,2^4 1^4$ has minimum $380919347/5077565>33$ immediately
after its six twos, in the contracting block $2^6 1^3$.
The other block expands. The valid local restriction is the preceding
two-run condition in [minimum_charts](minimum_charts.md), not this
stronger expanding-block assertion.

The proposed test family $(2^5 1^4)(2^4 1^3)^r$ has only expanding
blocks and a negative fixed point for every $r\ge0$. It supplies no
positive source benchmark. The mixed expanding/contracting word
$1^4 2^4 1^3 2^6$ used in the actual-source graph does.

## Two-run bridges and repeated clocks

A possible all-length bridge has $H_\lambda$ fixing 1 and
$N=T_{w_2}^{-1}H_\lambda$ fixing $-1$. Then $N$ commutes with
$T_1$. If

$$
T_{w_1w_2}H_\lambda
=H_\lambda T_{2^{a_0}1^c},
$$

commutation gives the target $2^{a-a_0}w_1 1^{t-c}w_2$ for every
$a\ge a_0$, $t\ge c$. The second fixed-point condition forces
$\lambda=(1-T_{w_2}(-1))/2$.
The complete retained suffix enumeration for $1\le a_0,c\le6$
finds only rotations $H_\lambda=T_2^r$. No classification for
unbounded $a_0,c$ is claimed.

Fixed-point matching without equal clocks is false as a criterion for
an affine identity. For $U=2221$, $V=U^2$ and $H=\mathrm{id}$,
$q_U=q_V$ but $T_VH\ne HT_U$. A period-multiplied target must
instead be compared with the repeated source $U^k$.

The corrected finite test enumerates all target compositions with
clocks $k(n,A)$, retains every positive free $H_\lambda$, and tests
the $3$ by $3$ panel
$a_0\le a\le a_0+2$, $c\le t\le c+2$.
The complete scopes are $k=2$, $1\le a_0,c\le4$, and
$k=3$, $1\le a_0,c\le2$.
Every surviving panel map already covers every tested source block at
one period, and its power target is that word repeated $k$ times.
The nonrotation $175/256$ covers $a\ge4$, $t=1,2,3$ already at
one period and fails at $t=4$. It supplies no new power mechanism.

The [period-doubled actual-source path](_index.md) uses distinct
boundary maps on a mixed input and is outside this repeated-single-map
failure. The unbounded two-run bridge and universal cyclic translation
selector remain open.
