---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs
desc: |
  Pell and varying-base norm attempts, complete fixed-kernel CRT tests,
  and the open changing-field selection beyond two scoped obstructions.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/norm_repairs

***

Norm identities can supply the exact difference one while introducing new
cofactor primes. To serve the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|one-run
complement construction]], they must also supply the integer clock, smallness
bound, bank congruence, exact binary valuation and full partner decoder.
Write $Q=q^d>A=2^h$, $Y=q^k$, $k=du$, $H=2^E$ and $N=hu+E$.

## Fixed Pell powers lose the clock

Fix $a+b\sqrt D$ with $D>0$ nonsquare and $a^2-Db^2=1$. Write its
powers $a_n+b_n\sqrt D$ and try

$$Y\mid a_n^2,\quad z=a_n^2/Y\text{ odd},\quad
E=v_2(Db_n^2),\quad Yz-2^Ew=1\text{ with }w\text{ odd}.$$

The recurrence $a_{n+2}=2aa_{n+1}-a_n$ modulo three shows that
$3\mid a_n$ if and only if $3\mid a$ and $n$ is odd. At $a=0$ its
residue sequence is $(1,0,-1,0)$ repeated; at $a=1$ it is constant one;
at $a=-1$ it alternates signs. If $a$ is even, odd $n$ makes $a_n$ even,
contradicting odd $z$. If $a,n$ are odd, then

$$\frac{b_n}{b}=\sum_j\binom n{2j+1}a^{n-2j-1}(Db^2)^j$$

is odd, since $Db^2=a^2-1$ is even. Hence $E=v_2(Db^2)$ is fixed.
The native clock requires

$$du\log_2 3<hu+E,\qquad d<(h+E)/\log_2 3.$$

Thus this fixed-unit construction cannot raise depth without bound at a
fixed floor. For five, the same residue test holds: the sequences for
$a=\pm1$ have no zeros; $a=2$ gives $(1,2,2)$ repeated, and $a=-2$
changes alternating signs. Divisibility by five therefore also forces
$5\mid a$ and odd $n$. In the negative-three square orientation,
$a_n^2-Db_n^2=-1$ gives $E=1$ whenever $a_n$ is odd.

The exact recurrence test covers $1\le n\le256$ and

$$ (D,a,b)=(2,3,2),(5,9,4),(6,5,2),(8,3,1),
(14,15,4),(20,9,2),(26,51,10),(35,6,1). $$

All 4096 prime-coordinate checks agree. The proof is the recurrence and
parity argument, not the finite sample.

## Varying the base and the square class

Allowing $a,D$ and the unit to change escapes the preceding argument.
The larger interface $Yz=a^2$ is nevertheless excluded at three-map
depth $d\ge256$ by
[[theory/g1_tower/L10775_square_inverse_complements/_index|L10775]].
Its native proof derives a polynomial-sized integer $r$ in
$a=2^{E-1}r\pm1$ and then applies a fully specified three-adic
logarithm bound. The negative sign is excluded by parity. This says
nothing about arbitrary nonsquare $Yz$.

A second repair is $Yz=ca^2$ with fixed positive odd squarefree $c$.
It allows new primes in $a$ and therefore escapes a fixed-prime alphabet.
However
[[theory/g1_tower/L10776_fixed_square_class_complements/_index|L10776]]
proves finiteness of $k$ at $d\ge256$, for either three sign and any one
fixed finite set of $c$. Its Subspace application fixes the quadratic
field and local root forms. Changing square classes remain outside it.

## Complete arithmetic test for one kernel and clock

Fix $c,s,k,E$ and put

$$j=\max(0,\lceil(k-v_q(c))/2\rceil),\qquad b=q^j.$$

Then $q^k\mid ca^2$ is equivalent to $b\mid a$. Enumerate every root
$r\pmod H$ of $cr^2\equiv s\pmod H$ by binary lifting, retaining
only those with $cr^2\equiv s+H\pmod{2H}$. For each root, the least
positive multiple of $b$ in that class is

$$a=b\ell,\qquad \ell=rb^{-1}\bmod H\quad(1\le\ell<H).$$

Every other positive lift replaces $\ell$ by $\ell+vH$, $v\ge0$, and
strictly increases $z=ca^2/q^k$. Failure of the exact numerator bound
$z\le Z$ at this minimum excludes that entire root class. Survivors
must satisfy the bank congruence and complete partner decoder. At $E\ge3$,
there are two exact-valuation classes if $c\equiv s\pmod8$, and none
otherwise; the small $E$ cases are tested directly.

The retained test uses the 112 arithmetic clock inputs with $E\le1024$
and kernels

$$1,3,5,7,11,13,17,23,31,33,41,47,55,65,73,79,89,97.$$

Of 2016 clock/kernel pairs, 1634 root branches meet the local condition.
Only six pass $Z$, and all six pass the bank congruence and full decoder:

| map | clock inputs | root branches | complete controls |
| --- | ---: | ---: | --- |
| native three | 61 | 956 | $Q=3,h=1,U=V=(2),c=3$ |
| negative three | 27 | 310 | $Q=3,h=1,U=V=(1,2),c=1$; $Q=9,U=V=(3)$ at $(h,c)=(1,3),(2,1)$ |
| natural five | 24 | 368 | $Q=5,h=1,U=V=(1,4),(1,1,5),c=1$ |

For every retained clock the exact inequality $Z<H^2$ is also checked.
Every nonminimal lift has $a\ge bH$ and hence
$z\ge(cb^2/q^k)H^2\ge H^2$. Thus no untested larger lift can enter
the interval in this finite domain, even when a minimum fails the bank
congruence. This completeness statement is restricted to the listed inputs.

The five-map sources are 1 and 13, with $(a,z,H)=(5,1,8)$ and
$(25,5,16)$. The small negative-three square controls have $a=3,z=1,H=2$.
No numerical five-map large-depth exclusion is inferred. These finite tests
do not exclude different clocks or kernels.

## The boundary at changing fields

When $c$ changes, the field $\mathbb Q(\sqrt{s/c})$ can change. The
fixed-field Subspace Theorem used in L10776 does not cover this. Nor does
the statement of
[[../library/ru_vojta_1997_subspace_moving_targets/_index|Ru--Vojta (1997),
Theorem 1.1]], by itself: that theorem also fixes a number field containing
the moving coefficients. Its small-height and nondegeneracy conditions
would be further obligations even with a fixed field. This is a hypothesis
check of a proposed repair, not a claim that every varying-field theorem
is impossible or an invocation of that source as a proof premise.

Choosing a free kernel gives no selection rule. At even $k$, put
$a=q^{k/2},c=z$; at odd $k$, put $a=q^{(k-1)/2},c=qz$. Then
$ca^2=Yz$ identically. Absorbing square factors of $c$ into $a$ merely
normalizes the squarefree kernel. The bank and exact-valuation congruences
and the bound $Z$ are exactly the original conditions on $z$.
This reparametrization is checked on all 321 retained arithmetic clock
inputs; its mathematical equivalence is the displayed identity.

The open input is a structural rule choosing changing arithmetic parameters
that passes all those conditions at unbounded depth for each fixed floor.
Even such a rule must still pass the complete partner decoder. No such
rule, or uniform exclusion of it, is established. Other seed families
are also open. The
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence]] retains the exact clocks, roots, controls and test domains;
the two all-parameter barriers rely on their written proofs and stated
published premises.
