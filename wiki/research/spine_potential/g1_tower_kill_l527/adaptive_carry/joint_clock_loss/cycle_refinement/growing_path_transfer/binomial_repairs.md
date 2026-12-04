---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/binomial_repairs
desc: Reverse smooth parameters and nonaligned transitions expose the precise limits of an aligned integer-path construction.
tags: []
sources: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/binomial_repairs

***

The [[theory/g1_tower/L8491_aligned_binomial_path_finiteness/_index|aligned family]]
uses $m(a)=(q^a-s)/2^{v_2(q^a-s)}$ and $a'=a+D$. It gives exact
integer compatibility, but the pointwise floor lets $a$ grow at most
quadratically in accumulated binary valuation, whereas that valuation
requires exponential growth in $a$. Every fixed initial parameter is
therefore exhausted after finitely many edges.

## Reverse the smooth base

Consider instead
$$
m_i=\frac{2^{b_i}+s}{q^{r_i}},\qquad
b_i=K_i+b_{i+1},\qquad r_i=D_i+r_{i+1},\qquad
C_i=\frac{2^{K_i}-1}{q^{r_{i+1}}}.
$$
Whenever these quotients are positive integers prime to $2q$, direct
substitution yields
$$
2^{K_i}m_{i+1}=q^{D_i}m_i+sC_i.
$$
But $\sum_{i<n}K_i=b_0-b_n<b_0$ for positive $b_n$, so a fixed
initial exponent again supports only finitely many positive-clock edges.
This repair fails without using the growth envelope.

A switch between parametrizations would need the same bank in both
families and a way to renew the available parameter indefinitely. In
the complete finite intersection menu with $a\le160$, $b\le2048$,
the common banks are $1,5$ for native three, $1,5,7$ for negative
three, and $1,3$ for natural five. These observations prove no global
intersection bound and give no unbounded sequence of compatible switches.

## Allow nonaligned transitions

The edge $2^4\cdot1=3^2\cdot1+7$ obeys the floor but cannot obey
$a'=a+D$ in the native family. Thus the aligned invariant is false
for arbitrary edges between family members; family membership alone
cannot extend the finite-length theorem to L3797.

The finite menu includes all represented banks with $a,a'\le160$,
$2\le D\le100$ and $2\le K\le160$. For each $(m,D,K)$ the floor
$C<2^K$ forces at most one next bank: the integer immediately above
$q^Dm/2^K$ for $s=1$, or immediately below it for $s=-1$. Checking
that bank and all its recorded representations is therefore complete
within the stated menu. The counts of floor-admissible nonaligned edges
are 545, 564 and 315 in the three respective natural systems.

For aligned edges with $1\le a,D\le256$, the exact edge counts are
21846, 16384 and 21846. Of these, 235, 128 and 165 pass the floor;
the largest $\min(D,K)$ among them is 6, 1 and 4. These finite maxima
are not used in the infinite finite-length proof.

## Missing repair

The reverse construction spends a finite exponent. Switching requires
an actual replenishing chain, with every toll and clock charged.
Nonaligned edges discard the parameter law that made the first family
tractable. A repair would need either an explicit unbounded compatible
family or a proved bound on cumulative parameter changes across such
edges. None is established by the finite menus or by unrestricted
whole-word toll minimization. The failure concerns this construction;
it is not a barrier theorem against every nonhomogeneous integer family.
