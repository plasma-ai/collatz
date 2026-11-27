---
name: theory/g0_cycles/L8624_inverse_paired_r2_chain/_proof
desc: "Complete inverse branching, terminal congruences and the all-parameter exclusion of the rank-reset family."
created: 2026-10-28T09:48:51Z
updated: 2026-10-28T09:48:51Z
---

# theory/g0_cycles/L8624_inverse_paired_r2_chain/_proof

Put $M=-L$ and $c=2^d-1$. An inverse row with exponents $a,b$ has

$$
d_0=d-a+b,\qquad 3M_0=2^bM-(2^{d_0}-1).
$$

If $d$ is even and $3\mid M$, reduction modulo three forces $a=b$.
This is an integrality condition, independent of a choice of real or
dyadic representative. The paired grammar then determines all inverse
branches described below.

## Complete one-stage reduction

Let $M=(Q3^u-73c)/17$, with the hypotheses on the card. The successive
common inverse values are

$$
\begin{aligned}
M_1&=(4M-c)/3=(4Q3^{u-1}-103c)/17,\\
M_2&=(16M-7c)/9=(16Q3^{u-2}-143c)/17,\\
M_3&=(32M-23c)/27=(32Q3^{u-3}-101c)/17,\\
M_4&=(64M-73c)/81=(64Q3^{u-4}-73c)/17.
\end{aligned}
$$

All are odd integers. Since $u\ge5$, the quantities $M,M_1,M_2,M_3$
are divisible by three. At $(B,B)$ the preceding symbols must both be
two, giving $M_1$ at $(T,T)$. Another common two gives $M_2$, with
all nine preceding phase pairs in $\{B,O1,O2\}^2$.

An unequal pair involving $B$ has no predecessor: equal exponents are
forced by integrality, but the two phases require different preceding
symbols. The pairs $(O1,O2)$ and $(O2,O1)$ admit one common one, giving
$M_3$ at $(B,O1)$ or $(O1,B)$, which stops for the same reason.
The equal pairs give boundary states $M_2,M_3,M_4$, respectively the
inverse common blocks $R_0,R_1,R_2$.

Since $3\mid c$ and $u\ge5$, direct reduction modulo nine gives

$$
M_2\equiv M_3\equiv-c\pmod9.
$$

At either side boundary $M_i$, the forced previous two gives
$(4M_i-c)/3$ at $(T,T)$. This is nonzero modulo three because
$v_3(c)=1$. Its mandatory previous two is therefore nonintegral.
Both side branches stop. Only the $M_4$ boundary can continue; its
formula has the original form with $Q\mapsto64Q$ and $u\mapsto u-4$.

The assumption $M_4>0$ implies $M>73c/64$. The displayed intermediate
values, and the extra previous-two values on the side branches, are
then positive as well. Thus every branch keeps negative carry and
unchanged debt until it stops or reaches $M_4$. This enumerates all
inverse branches, including unequal phases, rather than choosing a
favorable inverse word. An inverse row is native: for a common
exponent $a$, the relation $3M_0+c=2^a M$ with odd $M$ fixes its exact
valuation; a compatible native left input exists. Equivalently this
is precisely the residue test in the retained native carry automaton.

## The infinite switching family

Take $d=4,c=15$ and either $(Q,u)=(128,9+16r)$ or $(2,13+16r)$.
The initial expressions are positive odd integers. Integrality follows
modulo 17, and is preserved at each reduction because
$64\equiv81\pmod{17}$.

After $J=(u-1)/4$ reductions, both choices reach

$$
Q_J=2^{19+24r},\qquad u_J=1,\qquad
M_J=(3Q_J-1095)/17\ge92457.
$$

The product $Q_j3^{u_j}$ decreases by $64/81$ at a reduction, so all
earlier chain values are at least $M_J$. All side values are positive
by the one-stage result. Since $Q_J\equiv2\pmod9$, the terminal
$M_J$ is divisible by nine. Its forced previous two gives
$(4M_J-15)/3\equiv1\pmod3$ at $(T,T)$, where the required previous
two fails. The entire inverse component is therefore finite, keeps
debt four, and contains no positive carry. In particular it contains
no crossing seed.

For comparison with executable evidence, each positive one-stage
reduction has 18 states when expansion stops at $M_4$ and contributes
17 new states to the full component. The terminal component has two
states. The two family sizes are consequently $36+68r$ and $53+68r$.
These counts are checks of the branching description, not substitutes
for the sign and termination proof.

## Scope and verification

The result uses the exact positive unit forcing through $c=2^d-1$ and
ternary integrality of the inverse rows. It does not assert that a
finite native path is a closed ordinary source. Neither the known
signed control cycles nor the $5x+1$ cycles are excluded by it.

**Verification record.** Complete author argument, tier 0. The retained
checker exhausts 544 one-stage instances and both full family
components for $0\le r\le32$, with every native inverse edge included.
No independent review or Lean verification is claimed.
