---
name: research/g0_cycles/source_context_carries/profile_selection/integer_closure
desc: "Least integer closure is complete for lower obstacles; legalization and residue orbits block the tested selectors."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:02:00Z
---

# research/g0_cycles/source_context_carries/profile_selection/integer_closure

***

Fix a positive odd native source $M_gX=c$, with
$D=2^A-g^K>0$, $c$ odd and $\gcd(X_i,c)=1$. For $q\bmod c$
and nonnegative integer charge $a$, the inequalities
$$
u_i\ge0,\quad u_i\equiv qX_i\pmod c,\quad M_gu\ge ca
$$
have a componentwise least integer solution. Start with the least
nonnegative representatives and repeatedly raise $u_{i+1}$ to the
least integer in its class at least
$$
\left\lceil(gu_i+ca_i)/2^{e_i}\right\rceil,
$$
retaining all previous increases. Choose $Q\ge\max a$ with
$Q\equiv q\bmod c$. The feasible upper vector $QX$ bounds every
update; indeed induction bounds each update by every feasible upper
vector. Monotone bounded integer iteration terminates, a fixed
sweep satisfies all inequalities, and the same induction proves
leastness. Carry lower obstacles are handled by choosing larger $Q$.

## The half-source certificate loses legality

For an ordinary binary source, $v=(x-1)/2$ is nonnegative integral
and $Mv=B$, where $B_i=2-e_i$. At the minimum $e_0=1$.
The raw seed $a=\delta_0$ is bounded by $B$, so its least closure
is at most $v$. A legal binary height anchored at one, however,
stays one through the initial run of ones and the following
exponent-two position. At that exit $B=0$. The half-source upper
vector no longer bounds the legalized seed.

The raw native seed in the half-source residue class closes to the
illegal complement $B$ on all five binary fixtures: $122,11222$,
$1^7 2^{10}$ and the two forty-letter words. This is a finite
outcome, not a general closure formula.

## Greedy repair and sound branching

The tested repair legalizes heights, closes charge $2^H-1$, and
promotes overshoots to the next Mersenne value. Three policies
promote all overshoots, the first, or the smallest height increase.
Initial classes are the distinct residues
$\{0,1,-1,2,-2,1/2,1/3\}\bmod c$.
At height cap 24, $122$ has six strict, six nonstrict and three
cap outcomes; $11222$ has ten strict, eight nonstrict and three
cap outcomes. Its $283\to211$ return is absent from both triple
families. Each large binary guard has three nonstrict and eighteen
cap outcomes. Each multiplier-five control has three nonstrict
outcomes. Caps do not prove divergence or nonexistence.

Irreversible promotion is not a completeness rule: at
$p=2,g=3,c=1$, $(1,3)$ has charge 3 whereas the larger pair
$(3,5)$ has charge 1. Increasing the input carry can remove an
overshoot. This is a local counterexample, not a closed cycle.

A sound branch retains both alternatives. If a row exceeds
$c(2^{h_i}-1)$, a completion either raises $h_i$, or keeps it
and raises its input to at least
$$
\left\lceil\bigl(2^{e_i}u_{i+1}-c(2^{h_i}-1)\bigr)/g\right\rceil,
$$
rounded upward in its residue class. Least closure with this
obstacle retains every completion in the second branch, but
does not prove a useful completion exists.

## Common-height reduction and its class obstruction

If all lower heights are positive, then $u\ge X$ by positive
inversion. Put
$$
\epsilon_i=(u_i-X_i)\bmod2,\quad
u'_i=(u_i-X_i+c\epsilon_i)/2,\quad
q'=(q-1)/2\pmod c,\quad H'=H-1.
$$
For an exact completion $U\ge u$, $U-X$ is even. If $\epsilon_i=1$,
then $U_i-u_i$ is a positive odd multiple of $c$, hence at least
$c$. Thus $u'\le(U-X)/2$, proving that reduction preserves the
lower-bound property in the new class. Reclosing is allowed.

With this reduction, the same three policies give twelve strict
and three periodic trials on $122$, eighteen strict and three
periodic trials on $11222$, and eighteen 1000-round-cap outcomes
and three exact periods on each large binary guard. Each
multiplier-five control has three periods. The cap outcomes
remain bounded tests.

Writing $t=q+1$, reduction sends $t\mapsto t/2\bmod c$ and
preserves its dyadic orbit and $\gcd(t,c)$. A literal target
satisfies $2^{H_i}Y_i\equiv tX_i\bmod c$, so the common divisor
of all its states is exactly $\gcd(t,c)$: every such divisor
divides the forcing, and $X_i$ and powers of two are units modulo
$c$. The class $q=-1$ therefore asks for an ordinary target after
division by $c$, not a generic native target.

Both forty-letter sources have $c=50480223258439$. The calibration
targets have $q=779700794001$ and $16578113085713$. Exact checks give
$$
\operatorname{ord}_c(2)=2239741056=2^7\cdot3\cdot7\cdot83\cdot10039.
$$
Complete baby-step/giant-step tests put neither target $t$ in any
tested initial orbit. Longer normalization cannot reach these
particular witnesses from those classes; other strict targets
are not excluded. The obstruction disappears at $c=1$.

The [global residue constructor](residue_selection.md) selects
class and height jointly. Supplying its constructed target class
to least closure reaches that target on both forty-letter sources,
$1^7 2^{10}$ and $11222$ without conflicting promotion. This is
explicitly a target-oracle diagnostic, not another source-only
construction or a proof of greedy completeness.
