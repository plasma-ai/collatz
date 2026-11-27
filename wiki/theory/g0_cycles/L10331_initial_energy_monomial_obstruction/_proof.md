---
name: theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_proof
desc: "No fixed nonnegative cofactor monomial can both contract on all initial first-run extensions and bound every initial three-ascent state by one."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_proof

***

Use the [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|least-residue state and positive cofactor equations]].
When $b\le2a$, the initial third length is $c_0=2a-b+1$, hence $d=1$.
Increasing $a$ by one sends $P$ to $3P$, $M$ to $4M$, and leaves $C$
fixed. The unique integer $k\in\{0,\ldots,11\}$ with
$3\mid v+kM$ and $4\mid w+kP$ gives

$$
v_{\rm new}=(v+kM)/3,\qquad w_{\rm new}=(w+kP)/4,
$$
$$
v'_{\rm new}=v'+k3^{a+1}2^{c_0+f}.                         \tag{1}
$$

These satisfy the new exact equation and $0<v_{\rm new}<4M$, so
the new residue is least. The two congruences determine $k$ modulo
three and four, respectively, and hence modulo twelve.

## Exact failures and a contracting repair

The literal $k=0$ transition

$$
(a,b,c;e,f;v,v',w)=(1,1,2;2,2;63,71,40)
\longmapsto(2,1,4;2,2;21,71,10)
$$

changes the source from 251 to 167 and multiplies $J=R^5w^3$ by
$59049/64>1$. The positive branch can also increase $J$:

$$
(1,2,1;3,2;245,69,233)
\longmapsto(2,2,3;3,2;167,141,119)
$$

has $k=1$, old $M=256$, $P=243$, $C=113$, sources 979 and 1335,
and ratio

$$
\frac{1313111871892749433526943359375}
{213418702162138825764289798313}>1.
$$

All four energies remain below one, so these are failures of an
induction, not counterexamples to the open initial bound.

The heavier energy $K=R^5w^8$ contracts under every transition (1):

$$
\frac{K_{\rm new}}K
=\frac{59049}{65536}
\left(\frac v{v+kM}\right)^{10}
\left(\frac{w+kP}w\right)^8
\le\frac{59049}{65536}<1.
$$

For $k>0$, $C>0$ implies $(w+kP)/w<(v+kM)/v$; for $k=0$
the displayed inequality is equality. The same comparison gives a
$c$-extension factor at most $243/8192$. However the initial boundary

$$
(a,b,c_0;e,f;v,v',w)=(1,2,1;2,2;23,13,44)
$$

has source 91, endpoint 263, and
$K=106678698153984/41426511213649>1$.

## Obstruction for every fixed nonnegative monomial

Suppose $E=R^s v^h(v')^u w^t$ has both claimed properties.
In the displayed $k=0$ transition, $R$ multiplies by nine, $v$ divides
by three, $v'$ stays fixed and $w$ divides by four. Nonincrease requires

$$
3^{2s-h}\le4^t.                                             \tag{2}
$$

If $h\ge2s$, the boundary $(v,v',w)=(23,13,44)$ gives
$E\ge(3/2)^s>1$, already a contradiction. Otherwise set
$p=(2s-h)/s\in(0,2]$, $\beta=t/s$, $\alpha=\log_2 3$.
Equation (2) requires $\beta\ge\alpha p/2$. At the same boundary,

$$
E^{1/s}\ge\frac32\left(\frac{44^{\alpha/2}}{23}\right)^p.
$$

The logarithm of the right side is affine in $p$. It is positive
at $p=0$ and at $p=2$: the exact comparisons

$$
3^{12}>2^{19},\qquad 44^{19}3^{12}>1058^{12}
$$

imply $\alpha>19/12$ and $(3/1058)44^\alpha>1$.
It is therefore positive throughout $[0,2]$. The factor $13^{u/s}$
only increases the energy. This contradicts $E\le1$ and proves the
stated obstruction.

## What survives

For any positive branch in (1),
$v_{\rm new}\ge M_{\rm new}/12\ge B/6>B/16$.
The large-residue theorem L10328 therefore puts its new $J$ below one,
including the growing $k=1$ branch. This gives safety without
monotonicity. A possible failure of the initial estimate must come
through a zero branch or a boundary not covered by this induction.
The source-valuation formulation does not assume either boundary
estimate and remains outside this monomial obstruction.
