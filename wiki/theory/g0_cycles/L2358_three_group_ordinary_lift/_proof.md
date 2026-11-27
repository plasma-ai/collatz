---
name: theory/g0_cycles/L2358_three_group_ordinary_lift/_proof
desc: "Any hypothetical doubled high seed event with a prescribed root of minus one admits three neighboring groups and two positive ordinary finite rows. Exact argument and scope."
tags: []
sources: []
created: 2026-10-27T15:44:50Z
updated: 2026-10-27T15:44:50Z
---

# theory/g0_cycles/L2358_three_group_ordinary_lift/_proof

***

Put $B=2^H$, $C=f(B-1)$ and $g=C/d$. Work first with normalized
difference rows, whose recurrence has forcing $d$; multiply them by the
odd integer $g$ at the end. Let the input seed be $v$, the terminal
valuation $\ell$ and the odd terminal magnitude $s$.

## An exact ternary predecessor

If $3\nmid v$, choose any $J\ge1$. There exists $a\ge1$ such that

$$
V=(2^a v+d)/3,\qquad \nu_3(V)=J.
\tag{1}
$$

Indeed two generates the units modulo $3^{J+1}$. Solve
$2^a v=-d$ modulo that modulus. Among its three exponent lifts modulo
$3^{J+2}$, two have exact numerator valuation $J+1$. Add periods to
make $a$ positive or as large as desired. Then $V$ is positive odd,
and its normal step has exact exponent $a$ and output $v$.
If $3\mid v$, take instead $V=v$ and $J=\nu_3(v)$ with no preload.
In both cases $u_-=V/3^J$ is an odd ternary unit and a unit modulo $d$.

Set

$$
\alpha=H+1,\qquad A_+=\ell-\alpha\ge H+1,\qquad A_{++}=H+1.
$$

The central group consists of the preload if used, the given normal
prefix and the final letter $\alpha$ in place of $\ell$. Let its
length and total be $N,A$. Its provisional mean output is
$-2^{A_+}s$. Choose the preceding group
$(1^{J-1},H+1)$, of length $J$, total $A_-$ and positive numerator
$\rho_-$. Choose the following one-letter group $(A_+)$.

## Both neighboring groups

Fix $L\ge1$. Choose a sufficiently large positive $u$ by the three
coprime congruences

$$
\begin{aligned}
2^{A_-+A}u+d\rho_-&\equiv3^{J+L}\pmod {3^{J+L+1}},\\
3^{N+1}u-d&\equiv2^{A_++A_{++}}\pmod {2^{A_++A_{++}+1}},\\
u&\equiv-r2^{-A}V\pmod d.
\end{aligned}
\tag{2}
$$

The moduli are coprime. The first residue makes $u$ a ternary unit;
the second makes it odd, and the third makes it a unit modulo $d$.
Define

$$
V_-=(2^{A_-+A}u+d\rho_-)/3^J,\qquad
u_+=(3^{N+1}u-d)/2^{A_++A_{++}}.
$$

Both are positive odd for large $u$, with $\nu_3(V_-)=L$ and
$3\nmid u_+$. The four cut states, written as
$(\text{mean},\text{half difference})$, are

$$
\begin{array}{c|c}
 V_-&2^{A_-}u_-\\
 V&2^A u\\
 3^N u&-2^{A_+}s\\
 -3s&2^{A_{++}}u_+.
\end{array}
\tag{3}
$$

For each group take normal flags on row zero and a reversal at its last
letter on row one. Compose the two affine maps: their final signs differ,
so their mean and half difference exchange roles. Equations (1)--(3)
are exactly the resulting three group identities. All intermediate
binary divisions have the prescribed exact valuations. This can also
be checked backwards from the odd row endpoints: the full affine
congruence determines the dyadic cylinder, and an earlier excess
valuation would make a later odd forcing step inconsistent with it.
Every reversal letter exceeds $H$.

At the central cut the two rows reduce to $V(1-r)$ and $V(1+r)$
modulo $d$. Both are units: $1\pm r$ have no common odd prime with
$d$ when $r^2=-1$. Affine propagation preserves their actual
denominator $d$. A common column preserves the row ratio modulo $d$;
a differing end negates it. Their mean and cut unit also retain exact
denominator $d$. The central mean is positive at entry and its half
difference becomes negative at exit, while the exit mean $3^N u$ is
positive. Thus the central product changes sign as required.

Multiplying (3) and every intervening row state by $g$ restores forcing
$C$. At each cut the half difference has exact valuation equal to the
next total; at every interior phase the unused suffix still contains
a reversal letter greater than $H$. Hence both physical rows agree
modulo $4B$. The incoming ternary lengths at the four cuts are exactly
$L,J,N,1$, plus $\nu_3(g)$ on the physical means.

## One ordinary sum for the whole window

Let the entire finite word have length $T$, total $E$ and positive
numerator $\rho$. Put $F_+=f(B+1)$. Choose $S_0$ with

$$
3^T S_0\equiv2^E(W_T^{(0)}+2B)-F_+\rho
       \pmod {2^{E+H+2}}.
\tag{4}
$$

This yields an odd sum path with exact divisions and the terminal grid
$S_T-W_T^{(0)}\equiv2B\pmod {4B}$. The grid propagates backwards:
for a normal letter use the recurrence for $S-W$; for a reversal use
$S+W$ on the next phase and $\alpha>H$. In both cases the forcing
contribution is $-2fB\equiv2B\pmod {4B}$. Both rows share the grid
because their difference is a multiple of $4B$.

Increase $S_0$ by its modulus until every inverse phase satisfies

$$
l=(S+W)/2,\qquad \sigma=(S-W)/(2B),\qquad
0<\sigma<l<B^2\sigma.
$$

There are finitely many phases and every sum slope is positive, so this
is possible. All these inverse values are odd integers. Their exact
ordinary $3x+f$ steps follow from the two plane recurrences. At a
reversal their original exponents are $\alpha+H$ and $\alpha-H$;
at a normal letter both exponents are $\alpha$. The entire construction
uses one common sum path, not separately chosen sum values at the cuts.

## Scope and controls

The evidence checks 28 windows and 822 ordinary pair phases from 14
inputs. Twelve inputs are normal mean events from complete changed-forcing
sources; the other two are $(H,f,d,v)=(1,25,25,1)$ with path
$(1,1,4)$ and root seven, and $(2,85,85,1)$ with its first valuation-six
event and root 47. Unit seeds test $J=1,\ldots,8$; nonunit seeds keep
their exact $J$. All windows are positive and ordinary and none closes
its sum. This verifies the construction without asserting any
forcing-one high event.

The proof is conditional and equally applies when $f=1$. It neither
extends to arbitrarily many neighboring groups nor supplies the complete
cyclic $U$ system, primitivity, leastness or a closed ordinary source.
