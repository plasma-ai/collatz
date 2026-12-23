---
name: theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks
desc: |
  On a fixed cyclic basin the shortcut and ordinary entrance
  times share one Gaussian fluctuation. Their phase offsets
  become independent uniforms. The joint endpoint law gives
  a limiting collision probability at most 1/24 at the two
  centers, with equality exactly under full convergence.
tags: []
sources: []
id: L14392
statement: |
  On positive integers let F_0=T and F_1=C both halve evens,
  with odd steps (3x+1)/2 and 3x+1 respectively. Continue on
  cycles. Take X uniform on 1 through N, L=log_2 N,
  lambda=log_2 3, gamma=1-lambda/2, m_r=1+r/2,
  b_r=(lambda+r)/(2 gamma^(3/2)). For each cyclic basin c let
  p_c be its natural density and ell_c,k_c the length and odd
  count of its least T lap. Number the cycle sites for F_r in
  order modulo d_(c,r)=ell_c+r k_c, with arbitrary origins.
  In c let H_r be the first entry time, allowing zero, and
  A_r the entry index minus H_r modulo d_(c,r).
  Conditional on each fixed c, as N tends to infinity the law
  of (((H_r-m_r L/gamma)/(b_r sqrt L))_(r=0,1),A_0,A_1)
  tends weakly to ((Z,Z),U_0,U_1), where Z is standard normal
  with distribution function Phi and U_r uniform modulo d_(c,r),
  the three variables independent. Fix a nonempty subset J of
  {0,1}. For each r in J take fixed real s_r and
  t_r=floor(m_r L/gamma+b_r s_r sqrt L), or s_r=+infinity and
  t_r=floor(10L). Put u=min_(r in J) s_r, Phi(+infinity)=1,
  D_c=product_(r in J) d_(c,r) and Y=(F_r^(t_r) X)_(r in J).
  Each vector of cycle sites in c has limiting mass
  Phi(u)p_c/D_c. Uniformly over vectors with a coordinate
  nonperiodic for its own map the mass is O(L^(-1/2)).
  For each fixed real beta>1, sum_y Pr(Y=y)^beta tends to
  Phi(u)^beta sum_c p_c^beta D_c^(1-beta).
  For two independent draws of X the limiting probability
  of equal Y at both centers (s_0=s_1=0) is at most 1/24,
  with equality iff every positive integer reaches 1.
  The respective single-clock ceilings are 1/8 and 1/12
  with the same equality condition. Write K_r(s) for the
  single-clock collision limit at s. Then
  8K_0(0)-12K_1(0)=2K_0(+infinity)-3K_1(+infinity)
  =sum_c p_c^2 (2k_c-ell_c)/(ell_c (ell_c+k_c))
  is positive iff there is an additional positive cycle,
  and zero otherwise. [map: shortcut T and ordinary C]
status: proved
tier: 0
depends_on: [L13778, L13897]
created: 2026-12-23T02:39:58Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14392_joint_collisions_on_two_clocks/_proof|_proof]]: Restart both clocks at one integer. One centered walk gives
both time fluctuations. Two shifts of the phase averages
remove all nontrivial characters. Binomial peaks control
individual sites even outside the cycles.

***

**At the central dates, two independent starts agree on both
clocks with limiting probability at most $1/24$, with equality
exactly when every positive orbit reaches one.**

## Statement

Both $F_0=T$ and $F_1=C$ halve positive even inputs. On odd $x$,
$T(x)=(3x+1)/2$ and $C(x)=3x+1$. Both keep running after entry
into a cycle. Draw $X$ uniformly from $1,\ldots,N$ and put
$$
 L=\log_2 N,\qquad \lambda=\log_2 3,\qquad \gamma=1-\lambda/2,
 \qquad m_r=1+r/2,\qquad b_r=\frac{\lambda+r}{2\gamma^{3/2}}.
$$

Let $c$ range over cyclic basins. Write $p_c$ for the natural
density of $c$ and $\ell_c,k_c$ for the length and odd count of
its least shortcut lap. The two maps have the same basins.
Number the cycle sites for $F_r$ in forward order modulo
$d_{c,r}=\ell_c+rk_c$, with any fixed origin on each cycle.
For $X$ in $c$ let $H_r$ be the first time on that cycle,
possibly zero, and $A_r$ the index at $H_r$ minus $H_r$ modulo
$d_{c,r}$.

**Entrance times and phases.** Conditional on any fixed $c$,
as $N\to\infty$,
$$
 \left(\left(\frac{H_r-m_r L/\gamma}{b_r\sqrt L}\right)_{r=0,1},
        A_0,A_1\right)
 \ \Longrightarrow\ ((Z,Z),U_0,U_1).                         \tag{1}
$$
Here $Z$ is standard normal and $U_r$ is uniform modulo $d_{c,r}$.
The three variables $Z,U_0,U_1$ are independent. There is no
coprimality condition on the two periods.

**Observed sites.** Fix a nonempty $J\subseteq\{0,1\}$. For
each $r\in J$ choose a fixed $s_r\in\mathbb R\cup\{+\infty\}$.
Use the dates
$$
 t_r=
 \begin{cases}
 \lfloor m_r L/\gamma+b_rs_r\sqrt L\rfloor & s_r\in\mathbb R,\\
 \lfloor10L\rfloor & s_r=+\infty .
 \end{cases}
$$
Put $u=\min_{r\in J}s_r$, $D_c=\prod_{r\in J}d_{c,r}$ and
$Y=(F_r^{t_r}X)_{r\in J}$. Write $\Phi$ for the standard normal
distribution function with $\Phi(+\infty)=1$. Each of the $D_c$
vectors $y$ of cycle sites in a fixed $c$ satisfies
$$
               \Pr(Y=y)\longrightarrow \Phi(u)p_c/D_c .       \tag{2}
$$
Uniformly over vectors $y$ with some $y_r$ nonperiodic for $F_r$,
$\Pr(Y=y)=O(L^{-1/2})$. For each fixed real $\beta>1$,
$$
 \lim_{N\to\infty}\sum_y\Pr(Y=y)^\beta
    =\Phi(u)^\beta\sum_c p_c^\beta D_c^{1-\beta}.              \tag{3}
$$

**Collisions.** For two independent starts with these same dates,
agreement means equal endpoints on each selected clock. When
$J=\{0,1\}$ and $s_0=s_1=0$ the limiting probability is at most
$1/24$. For a single clock write $K_r(s)$ for the limiting
probability with $s_r=s$. Then $K_0(0)\le1/8$ and $K_1(0)\le1/12$.
Each of the three equalities is equivalent to every positive
integer reaching one. Moreover
$$
 \begin{aligned}
 8K_0(0)-12K_1(0)&=2K_0(+\infty)-3K_1(+\infty)\\
 &=\sum_c p_c^2\frac{2k_c-\ell_c}{\ell_c(\ell_c+k_c)} .
 \end{aligned}                                                \tag{4}
$$
This is positive exactly when there is a positive cycle other
than the cycle through $1$. Otherwise it is zero.

## What it says

If all starts reach one, half the starts in the limit are on
both cycles at the central dates. Each of the six pairs of sites
has mass $1/12$. The same two independent starts therefore agree
on both clocks with limiting probability $6/12^2=1/24$.
Multiplying the two marginal limits would give $1/96$.
The shared fluctuation in (1) explains the difference.

## What it does not give

The upper bounds concern limits. The proof gives no lower bound
attaining them. It gives no uniform estimate as $\beta$ decreases
to one. The uniform phases in (1) are offsets. For instance,
converging starts outside $\{1,2,4\}$ enter the shortcut cycle
at two and the ordinary cycle at four. In either map the sole
predecessor of one is two, and in $C$ the sole predecessor of
two is four.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Sections 1 to 3]]
uses a restart retaining the shortcut count.
[[theory/models_computation/tao_power_rate/L13802_leading_trits_at_a_fixed_time/_proof|L13802, Section 3]]
averages one cycle character. L14073 has a shared normal for
first-visit time and odd count on prescribed progressions.
L14131 treats shortcut first hits and their labels. The general
clock estimate in the proof of L14172 treats a prescribed
first-visit cost. The proof of L14079 controls shortcut site
masses, and L14084 studies moving powers under harmonic sampling.
Here one start supplies both endpoints, even for different
standardized dates. The proof controls the two offsets together
and bounds every moving atom with a nonperiodic coordinate.

**The search behind "new".** The search on 2026-12-23 covered the
ledger, theory, research and library pages for joint collision,
both clocks, phase offsets, endpoint histogram, collision
probability, ordinary clock and cycle phases. The comparison
also covers the theorem on the first visit at each date in
the paper's section on arrival profiles. No outside literature
search was made.

## Standing

Proved, tier 0, recorded by Plasma AI. The single-clock formulas
come from a working note on collisions. A separate argument
extends them to the same pair on both clocks. Two Astra readers
independent of the writers and the card's author examined the
joint argument and the entrance law. Two additional independent
readers (Opus 5.6 and Fable 5.2) checked the joint calculation
from the two input statements. The card's
author derived (1) to (4) from those statements, taking their
proofs as given. No independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
removes a class modulo three while retaining the endpoint and odd
count. This allows both clocks to restart at the same integer
and supplies the equation for mixed phase characters.
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778 (a,b)]]
gives one probability for the densities of invariant sets.
Its support gives strict positivity, and countable additivity
controls the omitted cyclic basins.

## How to verify

In the [proof](_proof.md), check the elapsed ordinary time at
the common restart, the two shift multipliers of each character
and the spacing of the possible widths on a time stop. Check
the order of the cutoff limits for (2) and the separate growing
cutoff for nonperiodic sites. In (4) check the sign on each lap.

## Roadmap

The joint law and collision tests are proved. To deduce full
convergence from the joint test one would need a matching lower
bound for the same pair.
