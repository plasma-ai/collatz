---
name: research/g0_cycles/nonone_returns/inverse_seed_cones
desc: "An open seeded debt-height bound, false local interval and rank repairs, and a complete ternary inverse reduction for an infinite switching family."
created: 2026-10-28T09:48:51Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonone_returns/inverse_seed_cones

## A precise sufficient bound

After a [[research/g0_cycles/nonone_returns/crossing_seeds|crossing seed]], put $M=-L>0$ and
$c=2^d-1$. The carry law is
$d'=d+a-b$, $M'=(3M+c)/2^b$.
[[theory/g0_cycles/L8625_seeded_debt_height_bound/_index|The seeded bound]]
asks for $M<4^d$ along every such path while debt remains positive.
It allows unbounded $M/2^d$ and is not the refuted fixed-box method.

The consumer is exact. The final row into zero debt has
$d=1,a=1,b=2$, and $M'=(3M+1)/4$ must be positive even. Hence
$M\equiv5\pmod8$ and $M\ge5$, whereas the proposed bound gives
$M<4$. This would supply the forward half of uniform seed
confinement and hence paired order. It is a sufficient strengthening,
not an independently confirmed weaker keystone.

## Local interval induction fails

There is a native common $1122$ path

$$
(5,-793,B,B)\to(5,-1205,O1,O1)\to(5,-1823,O2,O2)
\to(5,-1375,T,T)\to(5,-1039,B,B).
$$

It crosses the height ceiling $4^5=1024$. The positive ordinary pair
$(71,1479)$ maps to $(91,1873)$ under these common native exponents.
Its initial and final full inverse components have respectively two
and 17 states and no positive carry, so it is not seed-reachable.
It does not refute the seeded bound.

Larger phase-dependent interval ceilings alone cannot repair the
local induction. Native common $R_2$ inputs satisfy
$M\equiv71c\pmod{128}$ and map to $(81M+73c)/64$.
Given any boundary ceiling $H>10368/17$, the largest such $M<H$
satisfies $M\ge H-128$, so

$$
M'\ge H+(17H-10368+73c)/64>H.
$$

Different intermediate phase ceilings merely fail earlier on the
same path. Arithmetic holes or restrictions on reachability are
therefore essential to this approach.

## Fixed-mode integer descent does not survive switching

At fixed debt the common block maps are

$$
R_0:M'=(9M+7c)/16,\quad
R_1:M'=(27M+23c)/32,\quad
R_2:M'=(81M+73c)/64.
$$

Set $U_0=M-c$, $U_1=5M-23c$, $U_2=17M+73c$.
Under the corresponding block they satisfy
$U_s'=3^{s+2}U_s/2^{s+4}$.
For nonzero integer $U$, define $S(U)=|U|/3^{v_3(U)}$.
Native integrality gives the exact descent
$S(U_s')=S(U_s)/2^{s+4}$, so $t$ repetitions require
$2^{(s+4)t}\le S(U_s)$ at entry. The zero exceptions for $R_0,R_1$
are the constant-debt shadow loops; $U_2>0$ has no zero exception.

The minimum of these three nonzero quantities is not a switch
invariant. For $r\ge0$, set $t=9+16r$, $z=3^t$, $d=4,c=15$ and
$M=(128z-1095)/17$. This is a positive odd integer, and common
$112222$ is native: $M\equiv681\pmod{2048}$, its exact cylinder
for forcing 15. After $R_2$ put $N=(162z-1095)/17$; after the next
$R_0$ put $H=(729z-4035)/136$. Exact valuations give

$$
\begin{aligned}
(S(U_0),S(U_1),S(U_2))(N)
 &=\left(\frac{2(3z-25)}{17},\frac{10(z-14)}{17},2\right),\\
(S(U_0),S(U_1),S(U_2))(H)
 &=\left(\frac{3z-25}{136},\frac{135z-2485}{136},
          \frac{459z+2975}{136}\right).
\end{aligned}
$$

Thus the minimum jumps from two to $(3z-25)/136$, an unbounded
factor. At $r=0$, $M=148137$, $N=187503$, $H=105477$, and the
minimum jumps from two to 434. The actual positive ordinary pair
$(10695,22983)$ follows the full word to $(7615,16363)$.

## Ternary history excludes the apparent obstruction

[[theory/g0_cycles/L8624_inverse_paired_r2_chain/_index|The parametric inverse theorem]]
proves that both the pre-$R_2$ and post-$R_2$ states in this entire
family have no crossing-seed predecessor. For even debt with
$v_3(2^d-1)=1$, a common-boundary state whose
$U_2=Q3^u$, $u\ge5$, has only one continuing inverse branch:

$$
(Q,u)\longmapsto(64Q,u-4).
$$

The complete proof includes all unequal phase branches and shows
that the side branches terminate. In the displayed family the chain
also terminates at a negative carry by a final modulo-nine test.
This is an all-parameter exclusion, not an extrapolation from small
components. The failed minimum rank refutes only an ungated local
potential; it does not refute the seeded bound.

## Exact tests, open faces and controls

The shared evidence exhausts all 47328 inverse components from debts
$1,2,3$, odd $4^d<M\le2000$ and all 16 phase pairs. None reaches
a crossing seed; the largest has 100 states. It checks 544 complete
one-stage inverse reductions and both full switching-family
components for $0\le r\le32$. The extended seed census verifies
the seeded cone through initial debt 14. Every completion assertion
requires every edge to be exhausted.

**Open:** exclude all first exits from the seeded cone, or replace
it with another source-conditioned bound sufficient at debt one.
The inverse reduction removes long common $R_2$ histories in its
stated range. The
[[theory/g0_cycles/L8630_inverse_paired_precision_stages/_index|odd-debt and debt-six stages]]
extend that reduction while leaving low-precision termination open.
The [[research/g0_cycles/nonone_returns/seeded_resets/_index|reset analysis]] supplies an all-phase initial
classification, uniform frozen-prefix exclusions and a first-left-one
interface for a remaining class. General terminal faces and later
mixed resets are still unresolved. A larger fixed dictionary does not
discharge those source-conditioned obligations.

The coefficients and inverse congruences use the actual positive
unit forcing. Fixed-mode descent alone has analogues for other
forcings and proves no cycle exclusion. Native $3x-1$, negative
$3x+1$ and $5x+1$ controls are preserved. Every ordinary witness here
is an open pair. No conductor closure, primitive-rank descent or
independent verification is asserted. All complete arguments are
author-recorded at their linked standing.
