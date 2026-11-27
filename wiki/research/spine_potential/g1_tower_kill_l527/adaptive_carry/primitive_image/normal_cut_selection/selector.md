---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/selector
desc: Exact minimization of a rational coefficient norm over the odd-slope frontier lattice, with a single actual-root line excluded.
tags: []
sources: []
created: 2026-10-27T01:24:55Z
updated: 2026-10-27T01:24:55Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/selector

***

At a normal cut, solve the two image equations for the rational coefficient
vector of $P_z$. Clearing denominators in its two columns expresses
$h_n(z)=\|Tz\|_1/c$, where $T$ is an integral $(n+1)$-by-2 matrix of
rank two and $c>0$ is an integer. Keep the fixed complete horizon
$H=t_N+1$, not a horizon chosen from a successful row's valuation.
The original source residue is $\rho=M\bmod2^H$.

Here is an exact finite method for the frontier class

$$a\text{ odd},\qquad a\rho+b\equiv0\pmod{2^H},$$

optionally excluding $aM+b=0$ for a known actual seed. It works for
every injective rational two-column coefficient map after clearing its
denominators. At nonnormal cuts it computes only the norm in the chosen
two-row span. It does not optimize lower exact-valuation classes.

Start from the source basis $(1,-\rho),(0,2^H)$, embed it through $T$,
and perform exact Euclidean Gauss reduction while retaining the source
coordinates. Let the resulting image basis be $v_1,v_2$ and let $R$
be the norm of any allowed candidate. Put

$$Q=\|v_1\|_2^2\|v_2\|_2^2-\langle v_1,v_2\rangle^2>0.$$

The component of $k_1v_1+k_2v_2$ orthogonal to $v_1$ has squared
length $k_2^2Q/\|v_1\|_2^2$. Since $\|v\|_2\le\|v\|_1$, every
candidate of cost at most $R$ satisfies

$$|k_2|\le\left\lfloor\sqrt{
R^2\|v_1\|_2^2/Q}\right\rfloor.$$

This is an exhaustive bound, not a sample cutoff. The implementation
fails if its declared resource bound is exceeded; it never returns a
truncated search as an optimum.

For each integer $k_2$ in the bound, minimize
$\sum_j|k_1(v_1)_j+k_2(v_2)_j|$. Its real minimizing interval is the
weighted-median interval of the breakpoints
$-k_2(v_2)_j/(v_1)_j$, with weights $|(v_1)_j|$; coordinates where
$(v_1)_j=0$ contribute constants. Allowed $k_1$ are either all integers,
one parity class, or none. A root line removes either one integer or
the whole line at that $k_2$. Convexity therefore reduces the integer
minimum to the nearest allowed integers at the two endpoints, skipping
the root. Offsets from minus three through three around their floors
suffice, including the parity and one-point exclusion. When the real
minimum is an interval, the same endpoint candidates attain its value
or give the nearest admissible value outside it.

An initial candidate is obtained by checking $|k_2|\le2$ in this way.
The first coordinates of a source lattice basis have gcd one, hence
at least one is odd. At $k_2=1$ or $-1$, the parity condition either
allows a parity class or all integers for at least one of those lines.
An independent root line cannot remove both lines in their entirety.
The endpoint search thus finds an allowed candidate. Exhaustive search
over the certified bound yields the global frontier minimum.

Every minimizer is primitive: a nontrivial common divisor is odd because
$a$ is odd; division preserves the congruence, preserves nonvanishing,
and strictly reduces the norm. For a selected primitive pair, reconstruct
$P_z$, clear its denominator $L$, and check the original kernel equations,
both image coefficients, the full gcd $L$, and $D_n(LP_z)/L$.
An independent original-prefix composition checks exact valuation.

The [evidence](evidence/_index.md) compares two-coordinate searches with
90 exhaustive small cases and the general coefficient-space search with
120 controls. The general correctness argument is the finite bound and
convex minimization above. Its output on any finite prefix supplies no
cofinal-growth estimate.
