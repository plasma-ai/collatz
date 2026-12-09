---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources
title: Growing sources and the prescribed integer direction
desc: Complete coefficient kernels give paid nonzero images under critical orbit growth; the remaining H1 obligation is a cheap direction that misses the original bank.
tags: []
sources: []
created: 2026-10-27T12:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Growing sources and the prescribed integer direction

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|evidence/]]: Portable full-source witnesses, prescribed sign guards, content and cost checks, specialization deflation, structural controls and two regenerated finite failures.

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/prescribed_directions|prescribed_directions]]: Exact low-degree prescriptions pass finite sign and paid-gain tests; the uniform H1 integer lifting estimate is open and a generic version is false.

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/scope_and_failures|scope_and_failures]]: Pairwise formal independence, a distinct filler identity, an H1 tail counterexample and finite circuit failures leave the prescribed integer direction open.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]:
no divergent positive shortcut orbit has checkpoint depths tending to
infinity along pd times. The complete source-cost supplier below is proved
at author standing. Root separation on arbitrary H1 prefixes remains open.
The strict Thue-Morse tape is a separate calibration, not the target.

## The whole-target argument

Keep one original positive integer $x_0$. For an odd-starting run-gap word
$\prod_{j\ge0}1^{d_j}0^{g_j}$, put

$$S_j=\sum_{i<j}d_i,\qquad G_j=\sum_{i<j}g_i,\qquad
f(x)=1+\sum_{j\ge1}2^{G_{j-1}}(2^{g_{j-1}}-1)x^{S_j}.$$

The [[theory/g1_tower/L3506_linear_shallow_burst_exclusion/_proof|signed telescoping identity]] gives
$f(2/p)=-e(p-2)x_0$ in $\mathbb Q_2$, for odd multiplier $p$ and
offset $e\in\{1,-1\}$. An initial even prefix multiplies the series
by its exact power of two and retains the original $x_0$. The older
$N=x_0+1$ convention uses $f-1$; this is a fixed affine translation.
For the strict calibration, $f=(K+1)/2$, $K(2/3)=1-8M$ and
$x_0=4M-1$. No separate value of a shifted phase is identified with $M$.

The links are:

1. **Proved conditional identity.** Assume a divergent integer H1 orbit
   and retain this same bank at every prefix. The hypothesis is depths
   tending to infinity along pd times, not merely unbounded depths.
2. **Proved coefficient bound.** The actual orbit's odd-step logarithmic
   errors sum to $o(S)$, so positivity gives
   $G_j\le\log_2(p/2)S_j+o(S_j)$. Thus
   $E(N)=\log_2\max_{n\le N}\max(1,|f_n|(2/p)^n)=o(N)$.
   This requires neither real convergence nor a limiting coefficient slope.
3. **Proved nonzero-image cost.**
   [[theory/g1_tower/L3509_critical_height_source_cost/_index|L3509]]
   constructs complete integer sources of degree at most twenty in the
   bank variable at $p=3$, with contact $2L+1$ and literal cost at most
   $2^{59L/30+o(L)}$. Exact
   [[theory/g1_tower/L3508_paid_specialization_deflation/_index|specialization deflation]]
   makes their evaluated polynomials nonzero without losing that surplus.
4. **Open H1-specific supplier.** Force a source at sufficient paid gain
   whose polynomial does not vanish at the same positive original bank,
   or a family of such sources with no common admissible root. A complete
   coefficient kernel can have many cheap nonzero polynomials while all
   of them vanish at that bank. No automatic block occurrence is assumed.
5. **Proved closing implication.** A nonzero ordinary integer bank value
   cannot have absolute value below its certified dyadic divisor. Hence
   the supplier in step 4 would contradict $x_0$ and establish L527.

The nonzero-image theorem does not use H1 beyond the assumed divergence.
The missing direction estimate must use structure not shared by arbitrary
critical-growth series. Its classification as weaker than or equivalent to
L527 is unknown; no independently confirmed keystone classification is asserted.

## What is charged

Choose all integer coefficients of $A_1,\ldots,A_D$, of degree at most
$L$, and solve

$$[\sum_{k=1}^DA_kf^k]_n=0\quad(L<n\le N),\qquad
B=[\sum A_kf^k]_{\le L},\qquad P=\sum A_kz^k-B.$$

At $q=2/p$ the original-bank image is
$C(Z)=p^LP(q,-eZ)$, $Z=(p-2)x_0$. Charge the entire source:

$$W_{L,b}(P)=\sum_{i,k}|P_{ik}|2^ip^{L-i}b^k.$$

With complete image gcd $g>0$ and certified order $T$, its paid gain is
$\mathcal G_b=2^Tg_{\rm odd}/W_{L,b}(P)$. By the
[[theory/g1_tower/L3498_graded_source_ceiling/_index|literal coefficient ceiling]],
$\mathcal G_b>1$ forces every realizing integer $Z\le b$ to be a
root of $C$. The
[[theory/g1_tower/L3501_paid_covering_families/_index|paid-covering principle]]
then excludes an interval if the good rows have no common admissible root.
All old blocks remain in the coefficients of $f$ and the numerator $B$.
No evaluated norm, image quotient or changing least residue substitutes
for this cost or this bank.

The elementary counting proof produces one short coefficient-kernel
vector. A factor $(px-2)^m$ may make its image zero; removing the
maximal common power costs at most
$\binom Lm/(2p)^m$ in the literal norm. Its multiplicity is controlled
by the height of a nonzero $A_k$. This is the reason the counting
argument supplies a nonzero image. It removes no factor in $Z$.

For regular rational slopes,
[[theory/g1_tower/L3510_graded_source_cost/_index|L3510]]
uses $A_k(x)=u_k(2^ax^s)$ and exact row-content removal. If both
height and valuation of $f_n$ equal $\lambda n+o(n)$, with
$\lambda=a/s$ and $2^{1+\lambda}<p$, then
$1<c<1+D/s$ and $(1+\lambda)c>\log_2p$ give a growing margin.
Strict Thue-Morse has slope zero. The complete Thue-Morse shallow filler
has slope $1/3$, and admits $D=2,c=3/2$. These are separate
applications of a cost theorem, not value exclusions.

## The tested continuation

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/prescribed_directions|prescribed-direction construction]]
keeps a nonzero coefficient of $z$ at degree zero and places all
corrections above degree $J$. Finite real polynomial sums then bound
the correction and certify a positive-bank sign guard. Exact integer
witnesses satisfy this guard and the paid inequality on both calibrations.
The uniform integer height of the prescribed lift is still open.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/scope_and_failures|scope analysis]]
records the branch-independence theorem, the distinct filler identity,
the false uniform real-tail bound, and the failed finite circuit repairs.
They do not rule out growing sources. The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|portable evidence]]
retains complete witnesses and regenerates the finite failures.

The previously proved
[[theory/g1_tower/L3505_local_gaussian_window/_index|local Gaussian windows]]
and [[theory/g1_tower/L3506_linear_shallow_burst_exclusion/_index|linear shallow-burst exclusion]]
remain special-family suppliers. Neither the cost theorem here nor those
families provide their occurrence in arbitrary H1 words.

## Controls and integrality

For a periodic block $(d,g)$,
$f(x)=(1-x^d)/(1-2^gx^d)$. The actual banks are $1$ for the
plus-three $(1,1)$ cycle, $5$ for the minus-three $(2,1)$ cycle,
and $3=(5-2)\cdot1$ for the plus-five $(2,3)$ cycle. Cheap images
retain those roots. A zero residual is recorded only with a certified
lower order, never a fictitious finite valuation. The digit series of
[[theory/g1_tower/L3511_prescribed_direction_guard/_index|L3511]]
has bounded nonnegative coefficients and dyadic value $-7$. It satisfies
the cost theorem, yet all its good images must keep root seven. It also
forces exponential height on a prescribed root-free direction. The
admissible root of $\Delta(s)=9(s-7)/4096$ is retained.

Only the same positive integer realizing the entire tape supplies the
ordinary integer ceiling. Real series values, formal words, dyadic
integers and changing finite residues do not supply it.
