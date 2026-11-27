---
name: theory/g2_divergence/L8777_uniform_core_excursion_lower_bound/_proof
title: "An all-attachment lower bound for original core excursions: argument"
desc: "Author-recorded argument, with exact hypotheses and controls."
tags: []
sources: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:20:09Z
---

# An all-attachment lower bound for original core excursions: argument

***

Use [[theory/g2_divergence/L8774_lossless_odd_spine_graph/_index|L8774's complete port graph]] and put $U_j=(U+1)(9/8)^j-1$ in the stated
range. Since $N\geq23$, these are odd positive integers congruent to $-1$
modulo three for $j\geq1$, and they are increasing. The literal initial
spines are $(U_j,2)$, whose forward edges go to $(U_{j+1},2)$ for
$0\leq j\leq21$. Indeed $T^3(4U_j-1)=(9U_j-1)/2=4U_{j+1}-1$,
and this next canonical point has depth exactly two.

At $j\geq1$ the top inverse port satisfies

$$8U_j-1=9U_{j-1}.$$

The factor $U_{j-1}$ is not divisible by three, including $j=1$ because
odd $N$ gives $U\equiv1\pmod3$. Thus this child is precisely
$(U_{j-1},2)$. The other two ports have depth zero and cores
$12U_j-1$ and $18U_j-1$, both greater than $K$.

At $j=0$ the top port has no ternary factor and is $(8U-1,0)$.
Its forward edge returns to $(U,2)$, since its even representative is
$8U-2$. Its only inverse child has core $16U-3>K$ (again no ternary factor).

The constants give

$$9^{21}<12\cdot8^{21},\qquad 9^{22}>12\cdot8^{22}.$$

For the first inequality with additive terms it suffices to check

$$9^{21}(2^{67})\leq8^{21}(12(2^{67}-1)-1),$$

which is an exact integer inequality at the least possible $U=2^{67}-1$;
its margin then increases with $U$. Consequently
$U_{21}\leq12U-2<U_{22}$. All displayed spines occur within the forced
$(110)^N$ prefix. Every edge of the connected displayed set has now been
checked, and every omitted edge exits the sublevel. It is exactly the
claimed component, without a word-length or attachment bound.

The 22 main spines have depth two and the side vertex depth zero. The set is
a tree with one forward exit; direct port counting gives 45 incoming
boundary edges. Every vertex in it has order at least $(U,2)$.

For a positive cheaper ordinary source $m$, its canonical spine order
$\Psi(m)$ is no greater than its ordinary order: stripping factors of three
lowers the first coordinate, or leaves both unchanged. Thus its vertex is
strictly below $(U,2)$ and is outside this component. Every connecting path
must cross an integer core at least $K+1=12U-1$. A literal join at any future
time yields such a path by L8774, establishing the all-attachment conclusion.

**Scope and controls.** The examples $N=23,25,101$ converge and their complete
initial envelope is six, checked using the eventual $1,2$ tail. They refute
payment forced just by this small core budget and local shallow geometry,
not a theorem using global divergence and the full minimum. L8776 supplies
one guarded positive-three descent and explicitly fails native commutation;
this lower bound instead uses the positive-three port constants. No control
cycle is excluded.
