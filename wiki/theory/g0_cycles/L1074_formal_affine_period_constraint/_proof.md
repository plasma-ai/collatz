---
name: theory/g0_cycles/L1074_formal_affine_period_constraint/_proof
desc: "A nonzero formally periodic affine weight forces matching average exponents; eligible shorter periods need not be half periods. Argument and scope."
tags: []
sources: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1074_formal_affine_period_constraint/_proof

***

Choose a nonzero weight. After $r$ steps its source index advances
by $r$ and its target phase returns. After
$m=K/\gcd(K,r)$ such advances, it returns to the same source index.
The multiplier accumulated by that weight is

$$
2^{(mr/K)A-mb}.
$$

Periodicity and nonvanishing force its exponent to be zero, proving
$Kb=Ar$. Write $K=gK_0,A=gA_0$ with coprime $K_0,A_0$; then
$r=jK_0,b=jA_0$. Requiring $0<r<K$ gives $1\le j<g$.
Translations change the constant equation, not this coefficient equation.

There is no general half-period dichotomy. For the primitive positive
rational source $w=(1^{11},9)$ and target $v=(1,2,2)$, take

$$
\pi=(128,64,0,32,16,0,8,4,0,2,1,0)/255.
$$

Transporting these weights for three steps with target prefix totals
$(0,1,3,5)$ gives rows of mass one, whose coefficients close after
the source-index shift. Their values are the literal target cycle
starting at $23/5$. Here $(K,A)=(12,20)$ and $(r,b)=(3,5)$.
The finite certificate checks every coefficient and row, not just
the evaluated starting value.

For an even-even source, a formal half-period map on normalized
coordinates $S_{k+t}=S_k,U_{k+t}=-U_k$ has boundary conditions
$A_t=A_0,B_t=-B_0$ for $A_kS_k+B_kU_k+\gamma_k$.
Positive coefficient transport and equal target total $a$ force
$B_0=0$. This excludes direct nonzero difference weight in that
specific map, but not choosing its parameters using difference or
integer-lift information. A twisted construction may instead give a
negative step multiplier: the word $(1,3)$ with weights $(2,-1)$
gives $z=-1/7$ and $-4z=3z+1$, not a positive literal step.

Nor do all other eligible target conductors avoid the plus factor.
At $(K,A)=(18,30)$, the eligible $(r,b)=(12,20)$ conductor has
gcd 5 with $2^{15}-3^9$ and gcd 59 with $2^{15}+3^9$.
Coprime source totals exclude this formal shortening class, not
signed, nonlinear, differently synchronized, or integer-conditioned
operations outside its hypotheses.
