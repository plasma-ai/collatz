---
name: theory/g0_cycles/L10328_three_ascent_residue_energy/_proof
desc: "A contracting residue energy and a large-source estimate reduce the three-ascent bound exactly to a tail valuation on one canonical integer source."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10328_three_ascent_residue_energy/_proof

***

## One literal source and its two incidences

Fix $a,b\ge1$, $e,f\ge2$, and define $P,B,C$ as on the claim card.
Here $C$ is positive odd and $P$ is odd. Therefore every $v_c$ exists,
is odd, and lies strictly between zero and $M_c=B2^c$.
The ordinary source $n=2^{a+1}v_c-1$ follows
$1^a,e,1^b,f,1^c$. Its positive cofactors satisfy

$$
3^{a+1}v_c+2^{e-1}-1=2^{b+e}v',\qquad
3^{b+1}v'+2^{f-1}-1=2^{c+f}w_c.                 \tag{1}
$$

To check the divisibilities without relaxing the shared vertex, reduce
$Pv_c+C\equiv0\pmod {M_c}$ first modulo $2^{b+e}$. Since
$3^{b+1}$ is odd, the first quotient in (1) is integral. Substitution
then gives the second equation with the same $v'$. In the second equation
$c+f\ge2$ implies $v'$ is odd. Both quotients are positive.

For a direct row check, the first ascent run ends at $2\cdot3^a v_c-1$.
Its affine image is $2(3^{a+1}v_c-1)$; the first equation makes this
$2^e(2^{b+1}v'-1)$, whose parenthesis is odd. Thus the first descent
has exactly exponent $e$. The same calculation gives exponent $f$ at
the second descent and then $c$ literal ascents, ending at
$2\cdot3^c w_c-1$. This proves the asserted source interpretation.

## Exact lift and contraction

Doubling the modulus gives

$$
(v_{c+1},w_{c+1})=
\begin{cases}
(v_c,w_c/2),&w_c\text{ even},\\
(v_c+M_c,(w_c+P)/2),&w_c\text{ odd}.
\end{cases}                                                   \tag{2}
$$

In the first case $J_{c+1}/J_c=3^5/2^8=243/256$.
In the second, $Pv_c+C=M_cw_c$ with $C>0$ gives

$$
\frac{v_c}{v_c+M_c}<\frac{w_c}{w_c+P}.
$$

Consequently

$$
\frac{J_{c+1}}{J_c}
=\frac{243}{256}
 \left(\frac{v_c}{v_c+M_c}\right)^{10}
 \left(\frac{w_c+P}{w_c}\right)^3
<\frac{243}{256}\left(\frac{w_c}{w_c+P}\right)^7
<\frac{243}{256}.                                             \tag{3}
$$

This is exact algebra on nested source cylinders, not a telescoped
crossing count. The implication $R_c^5\le J_c$ uses the positive
integer condition $w_c\ge1$.

## Every sufficiently large residue is safe

For any positive integer solution $Pv+C=M_cw$, whether least or not,

$$
\frac C{PB}
<\frac1{3^{a+1}2^{b+f+1}}+\frac1{2P}
\le\frac1{144}+\frac1{162}=\frac{17}{1296}.
$$

If $v\ge B/16$, then $C/(Pv)<17/81<1$ and
$w<2Pv/M_c$. Substitute this in $J=R^5w^3$ and then use
$v^{-7}\le(16/B)^7$. The result is

$$
J<\frac{3^{12}}{2^{22}}
\left(\frac{1024}{2187}\right)^{a-1}
\left(\frac{6561}{32768}\right)^{b-1}
\left(\frac{243}{256}\right)^{c-1}
2^{-10(e+f-4)}<1.                                             \tag{4}
$$

All exponents after the leading constant are nonnegative; every displayed
base is at most one and $3^{12}<2^{22}$. Since $w\ge1$, (4) also
gives $R<1$. This estimate is specific to the literal unit constant $C$.

## Equivalent tail-valuation statement

Let $r=v_0$, $W=w_0$ and $\ell=\nu_2(W)$. The source
$2^{a+1}r-1$ follows $1^a,e,1^b,f$ and ends at $2W-1$.
The number of consecutive ascent steps from an odd integer $x$ is
$\nu_2(x+1)-1$: during those steps $x+1$ is multiplied by $3/2$,
and when its valuation reaches one the next exponent is at least two.
Thus the last source has exactly $\ell$ ascents.

For $0\le c\le\ell$, (2) gives $v_c=r$ and $w_c=W/2^c$.
The next step forces a lift; then $v_c\ge B$ forever, since the least
residues never decrease under (2). Every $c>\ell$ is therefore safe
by (4). For $c\le\ell$, $R_c=(3/2)^{b+c-2a}/r^2$ increases in $c$.
It follows that the full three-ascent assertion L10318 is equivalent to

$$
\ell\ge1,\quad d=b+\ell-2a>0
\quad\Longrightarrow\quad 3^d\le2^d r^2.                     \tag{V}
$$

The forward implication takes $c=\ell$; the reverse implication uses
the terminal maximum before the first lift and (4) after it.
This equivalence does not establish (V).

Finally, a failure has $r<B/16$. If $h=\nu_3(r)$, replace
$a$ by $a+h$ and $r$ by $r/3^h$. The constants $B,C$, product $Pr$,
quotient $W$ and valuation $\ell$ stay fixed. The new positive residue
is less than $B$, so it is again least. If $R>1$, then $d>2h$;
otherwise $R\le(3/2)^{2h}/3^{2h}=4^{-h}\le1$.
The new ratio is $4^hR>1$, and the new ordinary source satisfies
$n_{\rm new}+1=(2/3)^h(n+1)$. This normalizes a source counterexample;
it is not a transformation of a closed cycle.

## Unit boundary and controls

At offset $q>0$ the two equations use $qC$ and source
$2^{a+1}v-q$. The lift contraction still holds, but the unit-specific
constant estimate in (4) and the valuation assertion change.
For $q=5$, $(a,b;e,f)=(2,3;2,3)$ has $r=1$, $W=12$, $\ell=2$,
and $R=3/2>1$. The same parameters at $q=1$ give
$r=205$, $W=1752$, $\ell=3$, $R=9/168100<1$.
Dividing the offset-five trajectory by five yields a unit rational
trajectory, not positive integer cofactors; the bound $w\ge1$ is then
unavailable in general.

For negative offset the sign of $C$ reverses the comparison in (3).
Multiplier five changes the integral shift, constants and the numerical
contractions. The trivial unit cycle has no positive ascent run.
These lemmas exclude none of the native control cycles by themselves.
