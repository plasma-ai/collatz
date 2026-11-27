---
name: research/spine_potential/g1_tower_kill_l527/coherent_carry/native_interfaces
desc: Canonical dual carries recover the original binary digits, and fixed-run relay contraction leaves an explicit growing-complexity gap.
tags: []
sources: []
created: 2026-10-29T19:37:44Z
updated: 2026-10-29T21:40:10Z
---

# research/spine_potential/g1_tower_kill_l527/coherent_carry/native_interfaces

***

## Canonical ternary remainders

Use the [complete prefix coefficients](_index.md), with no shallow
letter omitted. For each clock set

$$
a_N=[T_N2^{-N}]_{3^{S_N}},\qquad
R_N=[-T_N3^{-S_N}]_{2^N},
$$

where brackets mean least nonnegative residues and residues modulo
1 are zero. Put $c_N=(a_N+w_N)\bmod2$. Then

$$
2a_{N+1}=3^{w_N}a_N+w_N+3^{S_{N+1}}c_N,
$$

$$
R_{N+1}=R_N+2^Nc_N,\qquad2^Na_N=3^{S_N}R_N+T_N. \tag{1}
$$

The first numerator is even by the choice of $c_N$. The range
$0\le a_N<3^{S_N}$ implies $0\le a_{N+1}<3^{S_{N+1}}$;
reducing modulo $3^{S_{N+1}}$ identifies the next canonical residue.
Substitution gives the update of $R$, whose range identifies the
binary residue. This proves (1) inductively at every clock, including
before an integer source's height threshold.

Thus the $c_N$ are exactly the binary digits of the original 2-adic
source. At the odd banks of the native sketch,

$$
b_j=a_{N_j}+3^{S_{N_j}}c_{N_j},\qquad
e_j=\sum_{h=0}^{K_j-1}2^h c_{N_j+1+h}.
$$

For one nonnegative integer $M<2^B$, $R_N=M$ and $a_N=x_N$ already
for $N\ge B$. Eventual vanishing of the canonical $c_N$ characterizes
a nonnegative integer **original** source, not entry into an integer
tail. For example $25/9$ enters $4,2,1$ at clock 3, but
$a_3=2$, $R_3=1$ and its original-source digits continue. Resetting
the canonical remainder to 4 would lose the prefix.

This dual interface is the same original-digit resource, not an
independent lower supplier. Likewise source stabilization makes the
bank equations actual orbit equations; it does not prove that all
inequalities derived from them must be equalities. Positivity,
integrality and simultaneous source compatibility can still be used.

## Saturated relays with bounded run count

For consecutive pd run heads $x=2^du-1$ and $x'=2^{d'}u'-1$, let
$v$ be the complete gap after the first $d$ odd letters, of length
$a$ and odd count $q$. It begins and ends with zero. If $\rho$ is
its number of maximal odd runs, the complete run depths through the
next head are $d,k_1,\ldots,k_\rho,d'$, with
$\sum k_i=q$. Thus there are $\rho+2$ runs.

Conditional on
[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196's fixed-number-of-runs arithmetic estimate]],
applied with $r=\rho+2$, the exact interface is

$$
q+d'\le\varepsilon d+(1+\varepsilon)\log_2u
+C_{\rho+2,\varepsilon}. \tag{2}
$$

The substitution uses $\log_2(x+1)=d+\log_2u$ and retains every
intervening run. Its consumed premise is not a statement uniform in
$\rho$. In the premise's fixed-dimensional argument, the finite-place
form product is bounded by $2^{\log_2(x+1)-\sum k_i}$; increasing
valuation gaps eliminate a fixed exceptional hyperplane, and fixed
gaps are grouped. None of these operations supplies constants uniform
in growing dimension. Equation (2) is used only with that qualification
and at the premise's recorded standing.

If $\rho$ is bounded and $\log_2u\le\kappa d$ with $0\le\kappa<1$,
choose $\varepsilon=(1-\kappa)/(2(1+\kappa))$. Taking the maximum
of the finitely many constants in (2) gives
$d'\le\theta d+C$, $\theta=(1+\kappa)/2<1$.
A tail of such relays has bounded depths and cannot satisfy H1.
For $\kappa<\eta$ and $d'\ge\eta d$, choosing
$\varepsilon=(\eta-\kappa)/(2(1+\kappa))$ instead yields
$d\le2C/(\eta-\kappa)$.

**[GAP 2]** Uniformly exclude the eligible saturated cells when the
gap run count is unbounded. The admitted cell
$d=d'=9,u=73,u'=37,v=01001100000$ and carry correction 2119
remains a useful control. A proof for all saturated cells would still
leave the unsaturated part of the [main payment gap](depth_payment.md).

Growing term counts do not by themselves identify this gap with a
separate S-unit alignment theorem. A transfer needing a fixed original
coefficient, a global few-run bound, cofinal valuation-height demand
and nondegeneracy must supply those hypotheses; local changing
$u,u'$ and unrestricted $\rho$ do not do so.

## Exact finite growing-run tests

The evidence pairs consecutive **pd run heads**, using the full
future envelope reconstructed after each tested orbit reaches 1.
Pairing all odd-run heads instead would force $q=0$ and would
not test shallow intervening runs.

Among odd sources $M<2^{17}$ there are 65024 distinct head-state
relays, of which 7732 have $q>0$. The exact saturation condition
$u^5\le2^{4d}$ selects 311 with $d\ge3$, of maximum depth 17;
none has $\rho\ge3$ in this panel.

A directed panel uses every $3\le d\le20$ and every positive odd
$u$ with $u^5\le2^{4d}$, starting from $M=2^du-1$.
All 76980 tested traces reach 1 and have a pd initial head.
Counts for $\rho=0,1,2,3,4,5$ are respectively
66693, 8009, 1794, 376, 89 and 19.
For $\varepsilon=1/4$ the constant required in (2) is at least
$q+d'-d/4-(5/4)\log_2u$. Comparisons use the exact ratio
$2^{4q+4d'-d}/u^5$. Some maximizing cells are:

| $\rho$ | Original $M$ | $(d,u,d')$ | Full gap | Exact excess ratio |
|---:|---:|---|---|---|
| 3 | 912785407 | $(19,1741,15)$ | 011110101100 | $590295810358705651712/15995353981724701$ |
| 4 | 7833387007 | $(19,14941,22)$ | 0111010110001110 | $40564819207303340847894502572032/744557647555337150701$ |
| 5 | 13238271 | $(17,101,15)$ | 011100101010110 | $37778931862957161709568/10510100501$ |

These are actual complete cells with their original sources.
They supply no estimate for unbounded $\rho$ or for unsaturated
relays. Maxima in the finite panel need not be monotone in $\rho$.
The [evidence](evidence/_index.md) reconstructs both panels and
fails if any trace does not close within its declared cap.

## A conditional radical calculation

Write the exact relay as
$2^{a+d'}u'=3^{q+d}u+H$, with positive $H$.
Let $g$ be the common gcd of the three terms. It is odd and
divides both $u'$ and $H$. After division by $g$, the primitive
radical is at most $6uHu'/g^2$.

**Assuming an abc inequality**, apply it to this primitive
equation. Drop the nonpositive remaining logarithmic $g$ term
and use $H\le2^a(1+(3/2)^q)$ to obtain

$$
d'\le(1+\varepsilon)\log_2u
 +(1+\varepsilon)q\log_2(3/2)
 +\varepsilon(a+\log_2u')+C_\varepsilon.
$$

This is a conditional algebraic consequence, not an invocation
of an established abc theorem. The unsaturated height terms
remain, so it does not close the source-payment gap.
