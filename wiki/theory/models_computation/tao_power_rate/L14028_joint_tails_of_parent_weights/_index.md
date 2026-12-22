---
name: theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights
desc: |
  A large value of the ternary density rarely comes from
  two large parent weights. The product admits a positive power
  moment bound and the collision count has a constant term.
tags: []
sources: []
id: L14028
statement: |
  Use Haar probability m on Z_3. Let independent positive
  gaps have probabilities 2^(-g). Put H_i=sum_(j<=i) g_j,
  Y_n=sum_(i=1)^n 3^(i-1) 2^(-H_i) and
  R_n(v)=3^n Pr(Y_n=v mod 3^n), R its limiting density.
  Write L_g f(v)=3 2^(-g) f((2^g v-1)/3) if 2^g v=1 mod 3,
  zero otherwise. Put A=sum_(g>=2) L_g R=R(2v)/2, B=L_1 R,
  C=(8/3) integral AB dm. For some constants xi,c>0 and C_0 real,
  u^(-chi) << m{A>u,B>u} << u^(-2-xi) for u>=3,
  where chi=ln(3)/ln(3/2),
  integral AB (1+R)^xi dm is finite, and
  integral R_n^2 dm = C n + C_0 + O(exp(-c (ln n)^2))
  for n>=2. [map: shortcut T, inverse odd gaps]
status: proved
tier: 0
depends_on: [L13756, L13779]
created: 2026-12-17T00:40:56Z
updated: 2026-12-17T00:40:56Z
---

# theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14028_joint_tails_of_parent_weights/_proof|_proof]]: Cut two inverse words at the same odd count.
A common terminal state forces a prediction on
matching blocks. Control the bounded remainder uniformly
to obtain a constant term in the collision count.

***

**The two parent weights have a thinner joint tail than
either marginal, and the error in the linear collision law
has a finite limit.**

## Statement

Use Haar probability $m$ on the ternary integers.
Take independent gaps with $\Pr(g=j)=2^{-j}$ for $j\ge1$.
Write
$$
 H_i=\sum_{j=1}^i g_j,\qquad Y_n=\sum_{i=1}^n3^{i-1}2^{-H_i},
 \qquad R_n(v)=3^n\Pr(Y_n\equiv v\bmod 3^n)
$$
and let $R$ be the limiting density. For $g\ge1$ set
$L_g f(v)=3\cdot2^{-g} f((2^g v-1)/3)$ if
$2^g v\equiv1\bmod3$ and zero otherwise. Put
$$
 A=\sum_{g\ge2}L_g R=\tfrac12 R(2v),\qquad B=L_1 R,\qquad
 C=\tfrac83\int AB\,dm .
$$
Put $\chi=\ln3/\ln(3/2)$. Thus $R=A+B$ almost everywhere. These are the two
contributions according as the last shortcut into the
target was even or odd. There are constants $\xi,c>0$ and
$C_0\in\mathbb R$ such that
$$
 \begin{aligned}
 u^{-\chi}\ll m\{A>u,\ B>u\}&\ll u^{-2-\xi}
                                            &&(u\ge3),\\
 \int AB(1+R)^\xi\,dm&<\infty,\\
 \int R_n^2\,dm&= Cn+C_0+O\big(\exp(-c(\ln n)^2)\big)
                                            &&(n\ge2).
 \end{aligned}
$$

## What it says

The probability of equal first $n$ ternary digits on two
independent paths is $3^{-n}\int R_n^2\,dm$. The error
after subtracting the two terms from the normalized
probability decreases faster than every inverse power of $n$.
The joint estimate saves a fixed power of $u$ beyond
the inverse square scale.

## What it does not give

The optimal exponent is open. A Haar estimate does
not apply at a prescribed ordinary label
or along a single forward orbit.

## Related results

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779, the sharp single tail and linear collision law]]
gives $m\{R>u\}\sim C/(2\gamma u^2)$ for
$\gamma=\ln3-(4/3)\ln2$ and convergence of the collision
increments to $C$. The additional estimate here concerns
the simultaneous exceedance of both parents and the rate
of convergence of those increments.

In [[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_index|L14027, unequal final letters]]
the aligned binary words need not have the same terminal
state. Here their common terminal state permits a different
argument giving exponential decay in the word length.

## Standing

Tier 0. The proof uses
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_proof|L13756, the recursion on one further ternary digit]] and
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779, the record bounds and collision decomposition]].

## How to verify

Check the cut of the longer gap word before any conditioning
on later digits. At equal depth compare the geometric mean
of the two binary word probabilities with the Haar mass of
the common cylinder. For the collision error check that the
tests removed from a suffix can be restored uniformly in
the ternary target.

## Roadmap

The binary estimate in Section 2 of the proof applies
when the independent odd probability lies above $\log_3 2$.
At the endpoint the real offsets no longer have the same
drift. Passing to ordinary labels also requires control
of the particular integer representative.
