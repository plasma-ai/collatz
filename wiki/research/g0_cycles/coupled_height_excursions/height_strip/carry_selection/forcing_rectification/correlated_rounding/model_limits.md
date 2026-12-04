---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/model_limits
desc: "Unconditional residue counts do not estimate target existence conditioned on a closed ordinary unit source."
tags: []
sources: []
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:38:31Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/model_limits

***

For fixed $(t,a)$, ordinary unit targets are a fixed finite set of positive
words $v$ satisfying $D\mid\rho(v)$. Source existence asks whether this
set is nonempty **conditioned on** a primitive ordinary unit source of the
specified double period and total. A small unconditional expected count under
a residue model does not bound that conditional event.

For an elementary counterexample, let $z$ be uniform on $[0,1]$, let
$T=\{z<10^{-6}\}$ and $S=\{z<10^{-12}\}$. Then $T$ is rare but
$\Pr(T\mid S)=1$. Independence of source existence and target occupancy
would be an additional premise, not a conclusion of either mean count.

The literal residue data also have exact dependencies. For a positive
$t$-word $v$ of total $a$,

$$
2^{v_0}\rho(\operatorname{rot}v)=3\rho(v)+D,\qquad
\rho(vv)=M\rho(v).
$$

Thus all rotations have the same zero indicator modulo $D$, and repeated
words carry a prescribed $M$ factor. This refutes an independent assignment
of uniform full-conductor residues to all rooted words. It does not refute
every model restricted to primitive rotation classes, nor prevent computing
an expectation from chosen marginals. Such a repaired model still needs a
justified relation to actual source-conditioned existence.

The two full source equations do not lose their role because the acceptance
set is fixed. For positive paired coordinates, the half-orbit products give
$\lambda^{-1}<P_i/Q_i<\lambda$, $\lambda=2^a/3^t$, equivalently
$|U_i|/S_i<D/M$. This bound already holds for rational positive sources.
Using it without the joint ordinary lattice adds no unit-source input.
Equivalently, the source equations give
$|U_0|/S_0=(D/M)|N(r)-N(\ell)|/(N(r)+N(\ell))<D/M$,
and the same formula applies after rotation.
At fixed $g=\gcd(d,D)$ the native target-word count is determined by
$D/g\mid\rho(v)$, so varying $d$ at fixed $g$ is not a test of an
independence hypothesis about occupancy.

The signed crossing restriction also needs both modes. At an oriented
unit-source crossing with $U_i=u>0$ and $h_i=H>0$, the recurrence is
$2^{\alpha_i}U_{i+1}=3u+1-2^H<0$. Ordinary positive $u$ therefore
forces $H\ge3$. This condition and full $M$ closure are compatible:
the rational unit profiles underlying the $125$ and $251$ mirror controls
have ordinary $U$ throughout and crossings $(H,u)=(3,1)$ and $(4,3)$,
respectively. Their $S$ is nonordinary. These are first tests against
discarding the other source mode, consistent with
[[theory/g0_cycles/L7918_one_factor_source_controls/_index|the one-factor controls]],
not counterexamples to the actual joint ordinary unit source.

## An exact finite admission correction

For a positive unit cycle with minimum $m$, length $2t$ and exponent total
$2a$, multiplication of all odd-step equations gives

$$
2^a\le(3+1/m)^t.
$$

At $t=403$ the first possible positive conductor has $a=639$ because
$2^{638}<3^{403}<2^{639}$. The largest integer satisfying
$2^{639}m^{403}\le(3m+1)^{403}$ is $744$. Increasing $a$ only reduces
this bound. Every odd $m=3,5,\ldots,743$ descends below itself within
$51$ ordinary odd steps. Thus all these source cells are already excluded
by a short complete minimum check. At the representative $(403,676)$,
$2^{676}6^{403}>19^{403}$ even forces $m<6$.

This finite statement is certified by
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|exact integer evidence]].
It is not an asymptotic exclusion, a certified infinite model tail, or a
reason to identify the supplier with unconditional source nonexistence.
Such an equivalence would additionally need an empty-target premise on
every relevant cell. No such premise is established here.

Finite analogue witnesses for other integer or quadratic-ring maps certify
their displayed cycles only. An integer search that stops before a step when
$x>(2^{120}-1)/m$ does not cover all cycles whose odd entries are below
$2^{120}$: the unaccelerated numerator can exceed its guard. Period limits
must also be retained. A quadratic-ring search with an iteration guard, a
norm guard and a requirement that the canonical minimum lie in the starting
box does not exclude all cycles reachable from that box. An imaginary
quadratic ring supplies no positive order automatically. No conclusion about
all faithful unit analogues follows from those finite witnesses.
