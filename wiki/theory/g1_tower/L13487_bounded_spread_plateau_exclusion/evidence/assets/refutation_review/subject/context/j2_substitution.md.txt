---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/j2_substitution
desc: |
  Conditional substitution of the full pole hypothesis into the
  exceptional-model width inequality, and an unconditional exclusion
  of the subclass whose poles all have one modulus.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/j2_substitution

The argument below takes the exceptional-model interface as a
hypothesis. It does not prove that an integer realizer supplies that
interface. The full substitution consumes the open
[WP statement](_index.md); the same-modulus substitution consumes only
[[theory/g1_tower/L857_binary_contact_pole_product/_index|L857]].
Both deductions are author-recorded by Plasma AI.

## Exact input

Put $\alpha=\log_2 3$, $\beta=1/10$ and

$$
C=\frac{\alpha-3/5}{13/2}>\frac9{65},\qquad
M=2^n,\quad d=n+6,\quad r=\left\lceil\frac M{Cd}\right\rceil.
$$

The displayed lower bound on $C$ follows from $3^2>2^3$.
In particular $1/8<C$ and $1/4<2C$.
Let $a\in\mathbb Z$ and $q=2^a/3^d\in(1/8,1/4)$. Suppose an integer $0\le v<r$
and a reduced integer pair $P,Q$ satisfy

$$
Q(0)\ne0,\qquad
\delta=\max(\deg P,\deg Q)\le r-v,\qquad K=M-v,
$$

and have binary-ratio contact of length $K$, with first coefficient
one. The width condition to exclude is

$$
\frac{|Q(q)|}{N(Q)}<2^{1-K-E},\qquad
N(Q)=\sum_j|Q_j|2^{-j},\qquad E\ge M-1. \tag{J}
$$

These conditions are the complete inputs used on this page. Removing
a common monomial before supplying the reduced pair must already have
been justified by its supplier. No assertion about a rank-two module,
literal nonvanishing, membership, or rational-height supply is hidden
in (J).

## Substitution conditional on full WP

For $r<M$ and $\delta\ge1$,

$$
\frac K\delta\ge\frac{M-v}{r-v}\ge\frac Mr,
\qquad \log_2\delta\le\log_2r.
$$

Moreover

$$
\frac{M/r}{\log_2r}\longrightarrow C>\frac18.
$$

Thus the required contact threshold holds uniformly in $v$ and
$\delta\le r-v$, for all sufficiently large $n$.
Assume first that $\delta$ is in the eventual range of WP, and put
$\rho=1/4+\delta^{-1/4}$. Factorization and the triangle inequality
give

$$
N(Q)\le |\operatorname{lc}(Q)|
             \prod_{Q(\zeta)=0}(1+|\zeta|).
$$

Since $(x-q)/(1+x)$ is increasing in $x\ge\rho$, WP implies

$$
\frac{|Q(q)|}{N(Q)}
\ge\left(\frac{\rho-1/4}{1+\rho}\right)^{\deg Q}
\ge\left(\frac{\rho-1/4}{1+\rho}\right)^\delta.
$$

The negative base-two logarithm of the last expression is

$$
A(\delta)=\frac\delta4\log_2\delta
 +\delta\log_2(5/4+\delta^{-1/4})
\le\frac r4\log_2r+r\log_2(9/4).
$$

This upper bound divided by $M$ tends to $1/(4C)<2$, whereas
$K+E-1\ge2M-r-2$. Therefore $A(\delta)<K+E-1$ eventually,
contradicting (J).

Bounded degrees require a separate argument. Fix $B$ containing the
degrees below WP's eventual range. A rational function of degree at
most $B$ is uniquely determined by any contact prefix of length
$2B+1$: the cross determinant of two candidates has degree at most
$2B$ and vanishes to order $2B+1$. There are only finitely many binary
prefixes of that length, hence only finitely many such rational models.
For a model with arbitrarily long binary contact, every Taylor
coefficient belongs to the compatible binary sequence and is at most
$2^i$. Its series is analytic on $|z|<1/2$, and coprimality excludes
a denominator zero there. Every other model has a finite maximum
contact. Since $K\ge M-r\to\infty$ uniformly in $v$, after the
largest of those finite thresholds only models
with pole radius at least $1/2$ remain. Their relative evaluations are
at least $6^{-B}$ by the preceding factor bound, again contradicting
(J) as $M\to\infty$. If $Q$ is constant, its relative evaluation is
one and (J) fails directly.

This proves the advertised conditional implication. The unproved
premise WP has not been discharged by this calculation.

## The same-modulus subclass is excluded without WP

Suppose instead that all poles of $Q$ have a common modulus $\rho$.
Write $h=\deg Q\ge1$, $p=\deg P$, and
$t=\max(0,p-h+1)$. The determinant parameter of L857 satisfies

$$
m=K-t-2h+1\ge K-2\delta\ge M-2r+v\ge M-2r.
$$

Because $h\le r$ and $r/M\to0$, L857 gives, uniformly in all
the allowed degrees and $v$,

$$
\rho\ge2^{-1-\eta},\qquad
\eta=\frac{h-1+\log_2h}{2m}
\le\frac{r-1+\log_2r}{2(M-2r)}\longrightarrow0.
$$

In particular $\rho\ge1/3$ eventually. Using the weighted
factor bound this time,

$$
N(Q)\le|\operatorname{lc}(Q)|\prod_j(1/2+|\zeta_j|),
$$

we obtain

$$
\frac{|Q(q)|}{N(Q)}
\ge\left(\frac{\rho-q}{1/2+\rho}\right)^h
\ge10^{-h}\ge10^{-r}.
$$

Finally $r\log_2 10<2M-r-2\le K+E-1$ eventually, because
$r=o(M)$. This contradicts (J). Constant $Q$ again gives relative
evaluation one. The argument includes bounded degree directly and
requires no source result about logarithms of algebraic numbers.

## Limit of the composition

The general case permits poles of different moduli. L857 bounds their
geometric mean and supplies no lower bound for the particular pole
nearest $q$. Consequently this page closes only the same-modulus
exceptional-model subclass. Full WP would close the exceptional-model
step, but would still supply neither arbitrary-choice discrepancy nor
the other literal and chronological inputs needed for L527.
