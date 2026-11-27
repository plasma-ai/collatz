---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/source_cost
desc: Three consecutive ascent runs have an exact least-source formula; a residue-energy reduction isolates the still-open terminal valuation bound.
tags: []
sources: []
created: 2026-10-28T09:45:22Z
updated: 2026-10-29T18:27:36Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/source_cost

***

The [[theory/g0_cycles/L10317_single_orbit_clock_resets/_index|literal reset construction]]
shows why a single current valuation cannot pay for all expanding
returns. A possible repair is to charge successive resets jointly against
the original ordinary integer. This page derives that charge for a
restricted three-run word and states the missing estimate explicitly.

## Exact least-source formula

Take the ordinary prefix $W=1^a,e,1^b,f,1^c$, where $a,b,c\ge1$
and $e,f\ge2$. Put $L=a+b+c$. Since the first ascent run ends at a
descent, its source satisfies $n+1=2^{a+1}v$ with $v$ positive odd.
Define

$$
M=2^{b+c+e+f},\qquad
C=3^{b+1}(2^{e-1}-1)+(2^{f-1}-1)2^{b+e}.
$$

Successive substitutions in the shifted coordinate give

$$
\mathrm{end}+1=
\frac{3^c(3^{a+b+2}v+C)}{2^{b+c+e+f-1}}.
$$

Thus the endpoint is odd integral exactly when

$$
v\equiv-C3^{-(a+b+2)}\pmod M.
\tag{1}
$$

The endpoint-to-prefix congruence argument in L10317 shows that every row
is then literal and odd. Positivity follows forward. The constant $C$
is odd, so the least residue $v_0$ is odd and positive, and the least
positive source is $n_0=2^{a+1}v_0-1$. All other positive sources add
multiples of $2^{L+e+f+1}$ to $n_0$. This is one actual integer source
through all incidences, not independently chosen edge moments.

The final homogeneous gain is $u=3^{L+2}/2^{L+e+f}$. Since
$n\ge2^av$, it obeys

$$
\frac{u}{n^2}\le
\frac9{2^{e+f}}\left(\frac38\right)^a
\left(\frac32\right)^{b+c}v^{-2}.
\tag{2}
$$

If $b+c\le2a$, the right side is at most
$(9/16)(27/32)^a<1$. For the remaining region the concrete sufficient
input is

$$
v_0^2\ge(3/2)^{b+c-2a},\qquad b+c>2a.
\tag{3}
$$

This is the open statement
[[theory/g0_cycles/L10318_three_ascent_residue_cost/_index|L10318]].
It would imply $u<n^2$ by (2). Earlier prefixes have at most two ascent
runs, or lie along the final increasing run, so
[[theory/g0_cycles/L10316_ordinary_ascent_envelope/_index|L10316 covers the earlier part]].
The least-positive-residue lower bound (3) is not supplied by the
congruence (1) alone or the elementary facts $1\le v_0<M$.

## First test and precise scope

The exact checker tests all $1\le a,b,c\le64$, $2\le e,f\le6$:
6,553,600 cylinders. All satisfy $u\le6n_0^2$ and all instances in
the stated region satisfy (3). The largest $u/n_0^2$ is
$19683/11214848$, attained at $(a,b,c;e,f)=(3,1,5;2,2)$, $n_0=111$.
The largest $(3/2)^{b+c-2a}/v_0^2$ is $27/4232$, attained at
$(1,2,3;2,2)$, $v_0=23$, $n_0=91$. These are finite-box maxima only.

The checker follows 225 selected literal paths and the maximizing path,
and recomputes their least source using the unshifted affine numerator.
For each fixed tested word the endpoint gain is independent of the
source representative and decreases relative to its square, so its
bound covers every positive representative of that cylinder.

A proof of (3) would still cover only three runs separated by single
descent steps. Arbitrary descent strings, unbounded run counts, and the
flat integer-cycle exclusion remain open. The finite test establishes
none of these universal inputs. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/residue_energy/_index|residue-energy construction]]
reduces the next arithmetic input to one exact terminal valuation on
the canonical source while retaining both literal descent equations.

## Unit and control boundaries

At offset $q$ the shift is $x+q$ and the source formula becomes
$x=2^{a+1}v-q$. The lower bound $x\ge2^av$ is unavailable in general;
the offset cycle through one in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/records|record analysis]]
illustrates the issue. The negative-unit shift reverses the gain-to-height
comparison, and multiplier five changes both the shift and the ascent
factor. The trivial unit cycle has no ascent runs. No exclusion of the
negative, multiplier-five, offset-five or offset-59 controls follows.


## Partial arithmetic bounds

[[theory/g0_cycles/L10320_three_ascent_occupancy_region/_index|The positive integer occupancy region]] proves
the source estimate under either of two explicit linear inequalities in
the run lengths. Its proof retains exact ceilings usable outside that
convenient logarithmic region. [[theory/g0_cycles/L10321_abc_three_ascent_cost/_index|The conditional abc argument]]
proves that only finitely many tuples can fail under the stated abc
hypothesis; no effective cutoff or check of those exceptions is supplied.
These results leave L10318 open and give no abc-hardness conclusion.
The [[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/_index|enlarged-descent and small-cofactor tests]]
retain their finite domains and exact maximizing tuple.

The [[theory/g0_cycles/L10328_three_ascent_residue_energy/_index|contracting final-run energy]]
and its large-residue estimate reduce the full bound to
$3^{b+\ell-2a}\le2^{b+\ell-2a}r^2$, where
$r=[-C/P]_{2^{b+e+f}}$, $P=3^{a+b+2}$ and
$\ell=\nu_2((Pr+C)/2^{b+e+f})$. A failure can be restricted to
$r<2^{b+e+f-4}$ and $3\nmid r$.
The [[theory/g0_cycles/L10330_three_ascent_first_run_slice/_index|complete first-run slice through 32]]
is proved using a necessary cone and exact enumeration; the uniform
valuation bound is still open. The
[[theory/g0_cycles/L10331_initial_energy_monomial_obstruction/_index|fixed positive-monomial obstruction]]
and [[theory/g0_cycles/L10332_one_bit_ascent_charge/_index|unbounded one-bit counterexamples]]
delimit two stronger repairs without refuting the required estimate.
