---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/return_blocks
desc: |
  Exact cofactor cancellation and finite interval certificates, with counterexamples to two false shortcuts.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/return_blocks

***

Use $S_w,\Delta_w$ from
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762's exact
closure interface]]. For equal-length, equal-sum blocks $A,B$ put
$X=2^n$, $Y=Q^u$, $g=X-Y$, and $M=X+Y$. Composition gives

$$M\mid S_{AB}\quad\Longleftrightarrow\quad M\mid S_B-S_A.$$

If $S_B-S_A=cM$, then

$$p_{AB}=\frac{\sigma(S_A+cX)}g.$$

Thus the new repunit factor and the old cofactor have separate conditions.
Integer closure additionally requires $g\mid S_A+cX$. The boundary
points of $AB$ and $BA$ differ by $\sigma c$. Neither block need have
an integer fixed point before composition.

## Nonperiodic rational fixtures

At $Q=3$, take

$$A=(1,1,2,1,2,2,1,3),\quad B=(4,1,1,1,2,1,1,2).$$

Here $X=8192$, $Y=6561$, $g=1631$, $M=14753$,
$S_A=10489$, $S_B=39995$, and $c=2$. The concatenation is primitive,
cancels $M$ and a further factor seven from $g$, and has
$p_{AB}=3839/233$, with minimum bank $647/233>1$.

At $Q=9$, the floor-two fixture is

$$\begin{aligned}
A&=(3,4,2,5,3,2,2,4,5,2,3),\\
B&=(4,4,3,5,5,4,2,2,2,2,2).
\end{aligned}$$

It has $X=34359738368$, $Y=31381059609$,
$S_A=52637038681$, $S_B=578563422497$, $c=8$, and

$$p_{AB}=\frac{46787849375}{425525537},\qquad
\min m_i=\frac{727743635}{425525537}>1.$$

Again the denominator is $g/7$. Every rational edge in these fixtures has
its exact valuation and banks whose numerator and denominator are coprime
to $2Q$. These counterexamples refute repetition-only cancellation even
with a real-bank lower bound and a positive valuation floor. They are not
integer cycles.

## Fixed positive equal-clock alphabets

For a finite alphabet of blocks with the same $u,n$, suppose their
individual points $p_j=\sigma S_j/g$ are positive. A concatenation of
$v$ blocks has point

$$\frac{\sum_{i=0}^{v-1}X^iY^{v-1-i}p_i}
 {\sum_{i=0}^{v-1}X^iY^{v-1-i}},$$

and the same formula applies at each block boundary. Thus every integer
boundary bank lies in $I=[\lceil\min p_j\rceil,\lfloor\max p_j\rfloor]$.
A block $B$ can start only at

$$m\equiv-\sigma S_B Y^{-1}\pmod X.$$

If no such residue lies in $I$, no ordering or repetition of the alphabet
has integer closure at any period. For the two native fixtures the
certificates are:

| $Q$ | Integer interval $I$ | Modulus | Entry residues |
| --- | --- | --- | --- |
| $3$ | $[7,24]$ | $8192$ | $8103,8101$ |
| $9$ | $[18,194]$ | $34359738368$ | $28808476095,28808476087$ |

The shared evidence includes negative-three and natural-five rational
fixtures with the same empty-entry conclusion. A positive control is
$Q=5$ with blocks $(1,4)$ and $(4,1)$, which admit banks $1,3$.

The positivity and common-clock hypotheses matter. For $Q=5$, the
single-letter blocks $(1)$ and $(4)$ have fixed points $-1/3,1/11$,
but their concatenation closes at bank one, outside that interval.
An interval argument applied to mixed-sign block points is invalid.

## What repetition and scaling do prove

Repeating one word preserves its fixed point. For fixed $Q,A,B$, with
distinct fixed points, $p_{A^rB}$ is a nonconstant fractional-linear
function of $(Q^{|A|}/2^{\sum A})^r$. It tends to a finite limit and is
eventually strictly monotone, hence is integral for only finitely many
$r$. This conclusion fixes the blocks and $Q$; it is not uniform under
depth-dependent substitutions. If the two points agree, every composition
has that same point instead.

Multiplying both the depth and all letters by $v$ does factor the new
denominator:

$$\Delta_{\rm new}=X^v-Y^v=(X-Y)\sum_{j=0}^{v-1}X^jY^{v-1-j}.$$

The numerator need not acquire the same factors. Thus denominator
factorization alone has not transported unit-toll integrality.
[[theory/g1_tower/L10764_paired_doubling_cofactor_obstruction/_index|L10764]]
and [[theory/g1_tower/L10765_elementary_substitution_cofactor/_index|L10765]]
prove the obstructions for two specified recursive repairs, without
classifying every substitution.

## Ordering and floor shortcuts

Fixed-length return maps do not preserve the order of integer sources
even when their total clocks agree. At $Q=9$,

$$455\xrightarrow{(12,1,1,4,1)}59,\qquad
469\xrightarrow{(1,3,7,5,3)}53.$$

Both words have length five and total clock nineteen. The evidence
rechecks every edge. These are finite integer trajectories, not cycles.
Only the spread-qualified cyclic order statement in
[[theory/g1_tower/L10770_bounded_spread_clock_coprimality/_index|L10770]]
is proved; unconditional primitive clock coprimality is open here.

A valuation floor is not supplied by a growing mean. For toll $+1$ it
requires every bank to satisfy $m_i\equiv-Q^{-1}\pmod{2^h}$.
At fixed $N,t$, the number of positive compositions with floor $h$ is
$\binom{N-(h-1)t-1}{t-1}$, or zero if $N<ht$. For feasible $h>1$
its ratio to the floor-one count is at most

$$\left(1-\frac{(h-1)t}{N-1}\right)^{t-1}
\le\exp\left(-\frac{(h-1)t(t-1)}{N-1}\right).$$

This is exponential thinning in $t/d$ when $N/t$ is of order $d$;
it is not a period-uniform constant penalty. No generic floor-raising
operation is established. Similarly, counting words as independent
uniform residues modulo $\Delta$ is a heuristic, not an arithmetic
distribution theorem or an absence proof.
