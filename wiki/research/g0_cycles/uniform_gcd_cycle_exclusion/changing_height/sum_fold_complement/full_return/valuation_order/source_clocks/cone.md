---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/cone
desc: "Exact binary and ternary cylinders for a single normal two, and the failures of scalar and neighboring-height substitutes."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:03:59Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/cone

For $B=2^H,c=B-1$, consider the word
$1^{J-1},2,1^k,\ell$, with $m=J+k+1$ and normal total $P=m$.
Put $p=3^J+2^J$ and $R=3^{k+1}p-2^{m+1}$.
An odd high crossing event $v\mapsto-s$ is exactly

$$3^Jv=cp-2^{m+1}X,\qquad
2^{\ell-1}s=3^{k+1}X-c,$$

subject to

$$3^{k+1}X\equiv-1\pmod{2^H},\qquad
2^{k+2}X\equiv c\pmod{3^J},$$

$$c(2\cdot3^{J-1}+2^J)<2^{m+1}X<cp.$$

The interval is precisely $0<3v<c$ and ensures the terminal numerator
is positive. The congruences make $X$ odd. The ordinary backwards
parity-cylinder argument, or the explicit iteration in
[[theory/g0_cycles/L2337_single_two_joint_clocks/_proof|the joint-clock proof]],
gives every earlier exact exponent.

## The ternary condition needs its full interval

Set $Z=(3^{k+1}X+1)/B$ and $\Delta=2^{k+2}-3^{k+1}$.
Eliminating $X$ gives

$$2^{k+2}Z\equiv3^{k+1}+B^{-1}\Delta\pmod{3^m},\qquad
Z-1=2^{\ell-1-H}s.$$

The exact interval, in addition to this congruence, is

$$2^{m+1}+c[2\cdot3^{m-1}+3^{k+1}2^J]
 <B2^{m+1}Z
 <2^{m+1}+c3^{k+1}(3^J+2^J).$$

Its upper endpoint is below $3^m$, so only the least nonnegative
residue $Z$ is considered. The congruence also guarantees that
$X=(BZ-1)/3^{k+1}$ is integral. Recover $v$ from the first identity,
$s=\operatorname{oddpart}(Z-1)$ and
$\ell=H+1+\nu_2(Z-1)$.

The weaker inequality $Z<(3/2)^m$ is necessary, not sufficient.
For $J=1,k=0,H=6$, the residue $Z=1<9/4$ satisfies the
congruence but yields $v=49$, outside $0<3v<63$. It gives no
high event. The exact interval and direct cylinder agree on all 11891
tested choices $1\le J\le8$, $0\le k<9J+4$,
$\max(3,J+1)\le H<40$, with three events.

Exact examples include $J=2,k=0,H\equiv13\pmod{18}$, $H\ge13$:

$$v=(7\cdot2^H-23)/27,\quad X=(2^{H+1}-1)/3,
\quad s=1,\quad\ell=H+1.$$

At $H=67$ the seed is $38259913634360551499$.
These infinitely many high events have small outputs and satisfy the
seed-return comparison. A ternary small-representative condition alone is
not a reduction to a fixed-parameter omitted-digit theorem. No such
literature barrier or unbounded exclusion is proved here.

## What the joint clocks establish and what they lose

[[theory/g0_cycles/L2337_single_two_joint_clocks/_index|The exact parametrization]]
uses $L=H-J$, $v=2^Jb-1$, $a=2^L-b$ and
$0<3b\le2^L-1$, with $b$ odd. Let

$$Q=a3^J+2^H-1,\quad \eta=\nu_2(Q),\quad X=Q/2^\eta,
\quad V=3^{\eta-1}X-(2^H-1),\quad\theta=\nu_2(V).$$

The head clock forces $k=\eta-2$. Highness is exactly $\theta\ge H$.
SD holds uniformly for $L\le3$, but unbounded $L$ is open. A finite
check of every $J\le64,L\le8,b$ in its full interval finds no high
event, without a cutoff on $k$. It also checks 5270 carry transitions and
623 forced head resets.

The scalar bound $\eta\le L+\lceil\log_2(J+1)\rceil+2$ is false.
At $(J,L,b)=(5,6,5)$, $a=59,Q=16384,\eta=14>11$,
but $V=1592276$ has $\theta=2$, so the terminal event is not high.
At $(473,4,5)$, $\eta=16>15$. These exact failures were located
in the full 850000-case domain $J\le10000,L\le8,b$ in the same
interval; the evidence replays the witnesses directly. Neither refutes SD.

At fixed $(L,b)$, increasing $J$ by two gives
$(Q,c)\mapsto(9Q-5c+3,4c+3)$. On the head-three branch,
$Q_+=8V+3\cdot2^H$, so a high terminal event gives a head of
valuation $H$ next. However
[[theory/g0_cycles/L2337_single_two_joint_clocks/_proof|the neighbor formulas]]
show that a high event with $\eta\ge4$ has low terminal events on
both sides. The explicit $J=5,L=58$ witness retains the crossing
inequalities but loses the high-event premise in both directions.

For $J\ge5$, the output estimate
$s<(3/2)^{J+\eta-1}<2^J-1\le v$ already handles $\eta\le3$.
Smaller positions are included in
[[theory/g0_cycles/L2334_uniform_seed_return_families/_index|the fixed-core certificates]].
A new bad single-two event therefore has $J\ge34$ and $\eta\ge4$,
exactly where the proposed backwards induction loses highness.
Unconditional head termination is false as well:
$L=2,b=1$, odd $J\ge3$, has
$\eta=2+\nu_2(J+1)$, with infinitely many renewals.

The exact root spacing $J$ modulo $2^{e-2}$ for a head of size at
least $e$ does not rule out one isolated event. Its first test checks
4088 residue-period cases, while 27021 formal high-clock cases check the
neighbor algebra; six zero-terminal cases are excluded from that latter
count. Formal CRT cases are not crossing seeds or SD counterexamples.

For a changed odd multiplier $p$ and forcing $f$, the appropriate
single-two numerator is

$$(p-2)R_p=p^{k+1}(p^J+2^J)-2^{m+1}.$$

The split equations are
$(p-2)p^Jv=fc(p^J+2^J)-2^{m+1}X$ and
$(p-2)2^{\ell-1}s=p^{k+1}X-fc$.
The factor $p-2$ cannot be dropped when testing $5x+1$.

The precise open link is a bound on eligible outputs or a seed comparison
that survives unbounded cores and isolated joint-clock events. The
[closed-source continuation](_index.md) instead retains the full sum
conductor; it does not claim to close this cone.
