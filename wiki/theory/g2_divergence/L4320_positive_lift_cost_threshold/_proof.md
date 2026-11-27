---
name: theory/g2_divergence/L4320_positive_lift_cost_threshold/_proof
title: 'A sharp fixed-budget threshold on a positive lift family: proof'
desc: |
  A fully specified convergent lift family retains one genuine pd bank; below an exact coefficient threshold all its normalized ratios are uniformly bounded, and the threshold attains an unbounded ratio.
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# A sharp fixed-budget threshold on a positive lift family: proof

***

All rows use the original source prefix, with only the output's full
content removed when computing $Q$. The branch convention is even
$z\mapsto3z/2$ and odd $z\mapsto(z+1)/2$.

## Positivity, integrality and global pd

The first $53$ steps from $704$ have $37$ even branches, deposit
$E_T=314752798008263616$ and endpoint $35229$. These are replayed
exactly by the retained evidence. Modular lifting gives

$$
2^{91889544775706953}\equiv35228\pmod{3^{37}},\qquad
\operatorname{ord}_{3^{37}}(2)=2\cdot3^{36}=300189270593998242.
$$

For completeness, $v_3(4^h-1)=1+v_3(h)$: when $3\nmid h$,
the geometric sum has valuation zero after its factor $4-1$;
cubing a number congruent to $1$ modulo $3$ raises the valuation
of its difference from $1$ by exactly one. An odd exponent of $2$
is not $1$ modulo $3$, so this proves the order formula. The displayed
residue is checked by modular exponentiation, without constructing $2^{k_j}$.

Thus $z_j$ is an integer. It is positive, and subtracting the original
prefix identity $3^{37}\cdot704+E_T=2^{53}\cdot35229$ shows
$z_j\equiv704\pmod{2^{53}}$. This congruence fixes the first
$53$ branch bits; induction on the branch formula proves that fact.
Its endpoint is $2^{k_j}+1$. It then takes $k_j$ odd branches to $2$
and enters the cycle $2,3$. Every depth from time $53$ onward is at
most one. Because both time-$53$ endpoints are odd, no earlier depth
straddles that endpoint, and the depths before $53$ equal those of $704$.

For $a\in\{13,14,22,23,46,47\}$ the evidence checks
$3d_t-2(t-a)\le3d_a$ for every $a\le t<53$, and
$3-2(53-a)\le3d_a$. The depth bound on the remaining infinite tail
proves these are global pd times. The same fixed prefix proves
$d=1,r=2,s=5,M=48$ and fixes $U,V$ and the internal branch data.

## Uniform bound when completion is nonzero

For each source put $g=\gcd(\delta_E,\delta_O)$ and
$K=\kappa(1,-z)$. Since $U(z)=2^M\delta_E$ and
$V(z)=2^M\delta_O$, direct elimination gives

$$
\bar\kappa:=g\kappa=\frac{\det(U,V)}{2^M}
=211934202803326116,\qquad v_2(\bar\kappa)=2.
$$

Here
$V=(-30532033418663835,-28151092464260544)$ and
$v_2(\delta_O)=s-1=4$. Canceling the common factor $g$ in
$\alpha=\delta_O/g$ and $\kappa=\bar\kappa/g$ gives

$$
\mu=\frac{\operatorname{odd}(\delta_O)}
 {\gcd(\operatorname{odd}(\delta_O),\operatorname{odd}(\bar\kappa))}
\ge\frac{|V_A|z}{2^{M+s-1}\operatorname{odd}(\bar\kappa)}.
$$

The inequality uses that both entries of $V$ are negative and $z>0$.
[[theory/g2_divergence/L4319_odd_completion_cost/_index|L4319 bounds a nonzero completion]]
with $B=3$: at any fixed raw budget $C$ and $\Gamma\ne0$,

$$
Q\le\frac{CB\,2^{M+s-1}\operatorname{odd}(\bar\kappa)}{|V_A|}.
$$

This constant is uniform over all sources in the family, including
coefficients chosen separately for each source.

## The zero-completion part and the exact threshold

[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316 supplies the row identity]]
with $B=3,n=0$. For $\Gamma=0$ remove the common content of
$F-K$ and $G-3K$ together. Up to a common sign, the resulting fixed
pair is

$$
F'=(12813633,5344576),\qquad G'=(-90699264,-18579456),
$$

with cost $|u|+|v|+|u+3v|$. The two-adic limit of the sources is

$$
\zeta=\frac{2^{53}-E_T}{3^{37}}
=-\frac{305745598753522624}{450283905890997363}.
$$

For any fixed primitive row $f$ not vanishing at $\zeta$,
$v_2(f(z_j))$ is eventually constant, since
$z_j-\zeta=2^{53+k_j}/3^{37}$. Each such direction therefore
has bounded $Q$. The sole primitive annihilator, up to sign, is

$$
f_*=(450283905890997363,305745598753522624).
$$

For independent rows $F',G'$ the coefficient vector for a multiple of
$f=(a,b)$ is proportional to
$(aG'_B-bG'_A,F'_Ab-F'_Ba)$. Dividing by the gcd gives its unique
primitive integer weights, up to sign. Applying this adjugate to $f_*$
gives $(u,v)=(19547092124187,1525354959106)$, hence
$t=-u-3v=-24123157001505$ and $C_*=45195604084798$.
Every other integer representation of this direction in the zero class
is a nonzero integer multiple and has at least this cost.

At a fixed budget there are finitely many pairs $(u,v)$. Below $C_*$
none gives $f_*$, so the zero-completion ratios are uniformly bounded.
Combining this with the nonzero-completion bound proves the lower-threshold
assertion. At $C_*$ the displayed weights give $f_*$ and

$$
f_*(z_j)=2^{53+k_j},\qquad
\frac{Q(f_*)}{z_j}\longrightarrow
\frac{450283905890997363}{756029504644519987}<1.
$$

Thus the ratios are unbounded at exactly the stated least fixed budget.
They respect the positive-integer consumer, since the source itself varies.

## Scope and the failed prefix-only shortcut

The separate lift $704+2^{53}$ has the same $53$ bits but time $47$
is not globally pd: time $52$ violates its inequality. It is retained
as a failed control beside complete positive replays of
$704+2^{53}j$ for $j=2,3,4,7$. The all-odd tail construction above
proves global pd for the infinite family; parity preservation alone
would not do so.

Contacts remain fixed here. The theorem excludes a uniform cheap-completion
inference from these finite depths and contacts alone. It does not exclude
deeper contacts, moving banks, growing budgets, or any selector conditioned
on divergence of one ordinary positive source.
