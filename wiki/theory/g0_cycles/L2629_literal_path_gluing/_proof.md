---
name: theory/g0_cycles/L2629_literal_path_gluing/_proof
desc: First-collision rank order, explicit residue rounding, inverse exponent completion and finite carry stability preserve literal anchors around one free seam.
tags: []
sources: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T06:45:00Z
---

# theory/g0_cycles/L2629_literal_path_gluing/_proof

***

Fix $m\in\{3,5\}$ and the literal unit rule
$2^e y=mx+1$ on positive odd integers. Let a forward path from $n$ have
length $N$, values $F_i(n)$ and endpoint $A=F_N(n)$. Let an inverse path
from $n$ have length $L$, values $C_j(n)$ and endpoint $C=C_L(n)$; read
towards $n$, this second path has the reversed inverse exponent list.
As affine functions of the common source $x$, write

$$
F_i(x)=F_i(n)+a_i(x-n),\qquad
C_j(x)=C_j(n)+v_j(x-n),\qquad a_i,v_j>0.
$$

The root $n$ is listed once. Assume these $N+L+1$ actual integer values are
distinct. This is a hypothesis on one connected pair of literal paths,
not independent affine edges.

## First-collision rank selection

Sort the actual values as $p_0<\cdots<p_{N+L}$ with associated slopes
$s_r$. Their entire order chamber in the displacement $d=x-n$ is given by

$$
(p_{r+1}-p_r)+(s_{r+1}-s_r)d>0\quad(0\le r<N+L).
$$

It is an open interval containing zero. Its lower endpoint is the largest
negative root of these expressions, and its upper endpoint the smallest
positive root; an absent endpoint is infinite. Adjacent comparisons suffice
because they imply all comparisons.

Assume a finite nonzero endpoint $d_*$ is attained by exactly one pair,
the two terminal functions $F_N,C_L$, and put

$$
\rho={a_N\over v_L}<1,\qquad
d_*={A-C\over v_L-a_N},\qquad y_0=n+d_*.
$$

Concatenating the forward word with the inverse word read towards $n$
gives a rational cycle with fixed point $y_0$. Every other gap in the
chamber remains positive at the boundary. Delete $F_N$ and retain $C_L$
as the phase-$N$ value. The remaining rational cycle is simple, and its
rank order equals that of the integer target

$$
p=(F_0(n),\ldots,F_{N-1}(n),C_L(n),\ldots,C_1(n)).
$$

The following construction additionally assumes all rational cycle values
are greater than one and phase zero is a homogeneous record. Positivity,
record height and capacity do not follow just from the collision condition.

## Literal anchors and the free seam

Let $K=N+L$, $H=K/[m(1-\rho)]$, $B=\lceil\log_2H\rceil+2$, and
$t=B-1$. The affine prefix is $y_i=u_i y_0+\beta_i$, with transported
interval $I_i=[\ell_i,U_i)=[u_i+\beta_i,u_iH+\beta_i)$. Its full-depth
joint class has modulus

$$
M_i=2^{1+\sum_{j=0}^{t-1}e_{i+j}}m^t.
$$

The elementary outgoing/incoming residue construction is that of
[[theory/g0_cycles/L2623_ordered_transport_capacity/_index|L2623]],
with $m$ replacing 3. Suppose $N,L\ge t$. Leave free the $2t-1$ phases

$$
J=\{N-t+1,\ldots,N+t-1\}.
$$

All other target integers are in their correct joint classes. At phase
$N-t$ its literal forward trajectory supplies the next $t$ exponents through
the odd endpoint $F_N(n)$, even though the chosen target at phase $N$ is
$C_L(n)$. This supplies its outgoing class without equating those endpoints.
Other nonseam windows use literal rows. Windows crossing phase zero join at
the same actual integer $n$, so both incidences are present.

Forward anchors have transported source coordinate $n$. Inverse anchors
have the common coordinate

$$
z_-=y_0+{n-y_0\over\rho}
    =n+{C-A\over a_N}.
$$

Thus $1\le n,z_-<H$ puts every anchor in its interval. It does not by
itself give a margin for the free phases.

## Two sufficient capacity conditions

For nearest rounding put $R_i=M_i/2$ on $J$ and $R_i=0$ otherwise.
Assume, at each free phase,

$$
p_i-\ell_i\ge R_i,\qquad U_i-p_i>R_i,
$$

and at each pair $i,j$ adjacent in the rational rank order,

$$
p_j-p_i\ge R_i+R_j+2.
$$

Choose the nearest representative of the joint residue class to each free
$p_i$, keeping anchors fixed. The change is at most $R_i$. The first two
inequalities preserve membership in the half-open interval, and the last
preserves an adjacent gap at least two. The result is an ordered assignment.
Only rows $N-t,\ldots,N+t-1$ meet a changed phase or the original seam;
every other row remains literal.

An alternative block criterion uses less local spacing information. In the
rank order, take a maximal block of $s$ free phases between fixed anchors.
Let $L_*$ be the maximum of their inclusive integer lower endpoints and
the left anchor plus two, if present. Let $U_*$ be the minimum of their
inclusive upper endpoints and the right anchor minus two, if present.
If

$$
U_*-L_*\ge\sum_{i\text{ in block}}M_i+2(s-1),
$$

greedy rounding in the common interval fills the block. The first choice
is less than $L_*+M_i$; each subsequent one adds at most its modulus plus
two. The displayed budget bounds the last value by $U_*$. Every intermediate
value lies in all block intervals, and the boundary gaps are preserved.
Applying this independently to the maximal blocks gives the same conclusion.

If $0<|d_*|<1$, the rational source $y_0=n+d_*$ is noninteger. Neither
construction asserts that its remaining seam defects vanish.

## Prescribed inverse exponent totals

For $m=3$, put $a=2$ and $e_{\min}=2$; for $m=5$, put $a=4$ and
$e_{\min}=3$. Here $a$ is the order of 2 modulo $m$. For every positive
odd $x$ not divisible by $m$, and every integer $T\ge10$ for $m=3$ or
$T\ge28$ for $m=5$, there are $e,f\ge e_{\min}$ with $e+f=T$ for which

$$
z={2^e x-1\over m},\qquad C={2^f z-1\over m}
$$

are positive odd integers and $z$ is not divisible by $m$.

Choose the unique $e_0\in[e_{\min},e_{\min}+a-1]$ with
$2^{e_0}x\equiv1\pmod m$. Write $2^a=1+mc$, where $c=1$ or $3$
for the two multipliers. For $e=e_0+ka$, $0\le k<m$, the intermediate
residues satisfy $z_k\equiv z_0+kc\pmod m$ and therefore run through
every class. Since $f=T-e\equiv T-e_0\pmod a$, exactly one $k$ makes
$z_k\equiv2^{-(T-e_0)}\pmod m$. This nonzero residue makes both inverse
rows integral. The largest possible $e$ is 7 or 22, so the stated thresholds
leave $f\ge e_{\min}$. Oddness and positivity follow from the formulas.

A canonical extendible inverse prefix chooses the least exponent at least
$e_{\min}$ giving an integral predecessor not divisible by $m$. Such an
exponent is at most 5 or 10: among two consecutive choices separated by
$a$, at most one intermediate residue is zero. After a prefix of length
$L-2$ and total $G_0$, the two-row construction supplies any total
$G\ge G_0+10$ or $G\ge G_0+28$. The terminal $C$ need not be extendible.
For instance $m=3,x=1,T=11$ gives $(e,f,z,C)=(4,7,5,213)$, with $3\mid C$.
This is allowed at a free seam endpoint; no infinite inverse path is claimed.

## Fixed-coefficient stability

Write the forward block as $f_N(x)=a_N(x+b_N)$ and the inverse block read
forwards as $g_L(x)=\gamma_Lx+\eta_L$. Holding $(K,E)$ fixed keeps
$\rho=a_N\gamma_L$ fixed, and gives the exact identities

$$
y_0={\rho b_N+\eta_L\over1-\rho},\qquad
\Delta y_0={\rho\Delta b_N+\Delta\eta_L\over1-\rho},\qquad
\Delta b_N=\sum_{j=N}^{N'-1}{1\over m a_j}
$$

when extending the same literal forward path from $N$ to $N'$. If the two
inverse paths share their first $J$ steps from $n$, their forward readings
have a common outer affine map of slope $\gamma_J$. Every inverse exponent
is at least $e_{\min}$, so each corresponding forward row sends 1 to at
most 1. Each remaining affine constant lies in $[0,1)$, whence

$$
|\Delta\eta_L|<\gamma_J,\qquad
|\Delta y_0|<
{\rho\sum_{j=N}^{N'-1}(m a_j)^{-1}+\gamma_J\over1-\rho}.
$$

If this bound is smaller than the distance to the boundary of the common
anchors' order chamber, their rank order is preserved. The free-phase
capacity inequalities still need a separate check. These are finite affine
identities, with no assumption about infinite orbit growth.

## Exact multiplier-five witnesses

Start at $n=7$ under $5x+1$. In the first construction take 1140 literal
forward shortcut steps and 99 canonical inverse steps with exponent floor
3, then reverse the inverse word. In the second take 1144 forward steps,
93 canonical inverse steps, and complete with inverse exponents 4 and 24.
These are the deterministic recipes in the retained evidence assets.

Both words have $K=1239$, $E=2877$, $B=14$ and $2852<H<2853$. Their
first collision is the unique terminal collision at a displacement in
$(-1,0)$. All proper homogeneous prefix gains exceed one, so phase zero
is the unique record phase: any other phase has an incoming prefix gain
greater than one, whereas all incoming gains at zero are less than one.

The finite checker reconstructs every rational value, interval, modulus,
residue and nearest representative. It verifies all hypotheses above,
noninteger denominator bit lengths 2871 and 2872, and respectively 24 and
25 nonliteral rows. The first construction's minimum interval and rank
radius ratios exceed $2^{204}$ and $2^{200}$; the second's exceed $2^{190}$
and $2^{186}$. The common-interval criterion also holds on all 18 maximal
free blocks of the first word, covering 25 phases; its anchored greedy
assignment has 26 nonliteral rows.

The two words share 94 inverse steps and all 1214 anchors of the second
construction. The fixed-coefficient bound is less than $2^{-324}$, while
the common anchor chamber margin exceeds $1/8$; the actual nonzero source
change is less than $2^{-328}$. These inequalities are checked as rational
inequalities, not inferred from decimal displays.

The code in `recompute.py` reconstructs closure, congruences, order, support,
first collisions and stability without the cylinder implementation used to
produce the nearest representatives. This is author evidence of the stated
finite witnesses. No divergent multiplier-five orbit is assumed, and no
multiplier-three witness or uniform existence theorem is inferred.
