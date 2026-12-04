---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical
title: "Critical inverse cells and the actual endpoint profile"
desc: "Joint rank bounds and signed-shell source certificates, two closed fixed-anchor problems, scoped failed suppliers and the open uniform profile-family induction."
tags: []
sources: []
created: 2026-10-27T13:06:13Z
updated: 2026-10-27T18:14:49Z
---

# Critical inverse cells and the actual endpoint profile

The construction couples a literal reverse shell at one integer anchor
with exact forward cells of the unchanged original source.
It closes two substantial fixed-anchor problems.
The uniform family over unbounded anchors and their actual profiles
remains open.

## Exact state and proved bounds

Use [[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|the critical-support notation]].
A P16 failure has \(m\ge3080831\) and \(n_i\ge33\) through \(T\),
by the [[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|held finite core]].
Let \(s\) be the first maximizer on \([1,T]\), \(z=n_s\),
\(g=w_s-\mu_0\), and
\[
F_z(B)=\max_{A_r(z)\le B}(19r-10A_r(z)),\qquad
\lambda(z)=F_z(H(z)).
\]
This profile is finite without a convergence hypothesis.
L5724 gives
\[
4\le g\le99,\quad H(m)<A_s\le H(m)+11,\quad
m^{225}z^{15}<2^{8(\lambda(z)+g)},\quad 3s<\lambda(z)+g.
\]
Every reverse suffix is strict ballot:
\(10(A_s-A_{s-j})<19j\).

For any valid upper gain \(G\), these inequalities bound the original
source and incoming depth by
\[
M(z,G)=\left\lfloor
 \left\lfloor\frac{2^{8(\lambda(z)+G)}-1}{z^{15}}\right\rfloor^{1/225}
 \right\rfloor,\qquad
D(z,G)=\left\lfloor\frac{\lambda(z)+G-1}{3}\right\rfloor.
\]
With \(G=99\), the supports 3077, 118097, 252233, 40561298636453
and 45726845049605 have source caps 6, 19, 8, 2676 and 35.
They are excluded below the core.

The certificate state retains the original source interval and residue,
the absolute carry, the fixed integer \(z\), its actual profile,
reverse records and every original horizon/rank constraint.
[[theory/models_computation/annular_gluing/L5727_dual_source_cells/_index|The two-sided reverse endpoint operation]]
retains parity and both feasible endpoints; interval width alone does not.

## Joint reverse information

[[theory/models_computation/annular_gluing/L5729_joint_critical_bounds/_index|L5729 supplies common-gain, suffix and rank cuts]].
For \(x_j=n_{s-j}\), \(B_j=A_s-A_{s-j}\), \(c_j=19j-10B_j\),
every \(B_j\ge11\) forces \(g\le c_j\).
Keep one common gain bound across the entire reverse path.
Every positive-time profile also gives
\(3s<\lambda(x_j)-16j+10B_j+g\).
If \(Q\) is the minimum of already visited positive-time ranks, then
\[
x_j^{10}2^{c_j+3(s-j)}<Q2^G,\qquad
m^{225}x_j^{95}2^{152j-95B_j}<Q^8 2^{8G}.
\]
Test a state as a possible source before using its own rank on strict
extensions. The zero-time boundary is not a strict drift inequality.

These cuts are active but do not by themselves exhaust the large
inverse forests in the bounded tests. A beam may find useful paths,
but an empty selected beam certifies nothing about discarded states.
[[theory/models_computation/annular_gluing/L5735_greedy_reverse_dominance/_index|Greedy smallest-cost and smallest-height pruning fails at anchor 137]]:
the greedy route dies by depth seventeen while a discarded path
survives through eighteen. This only refutes the raw-tree selector,
not every relation that retains original source and rank information.

## Signed shell and complete forward source partitions

[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|L5730 retains the negative reverse-shell weights]].
Enumerate literal strict-ballot suffixes to their first valuation
\(B\ge11\). For each original overshoot \(h\in\{1,\ldots,11\}\),
the suffix restricts the same gain and specifies every weight between
the old boundary and the anchor. Combine these signed weights with
the actual \(F_z\) to obtain a nondecreasing envelope \(E_z\) satisfying
\[
\mu_t-\mu_0\le E_z(K_t-H(m)),\qquad t\le s.
\]
For an occupied forward source cell with least source \(l\) and
\(2^A n_t=Pm+C\), the exact interval guard is
\[
(P+C/l)^{10}2^{E_z(d_{\max})-19t}<1,\qquad
d_{\max}=\lfloor\log_2((P+C/l)^{16})\rfloor-15A+1.
\]
Check actual anchor hits before using a pre-support guard.
Otherwise extend every exact binary residue child, or certify an
isolated integer by its complete rank window.
No greedy state deletion is used.

[[theory/models_computation/annular_gluing/L5731_two_anchor_exclusions/_index|The complete finite certificates]]
give:

| Critical anchor | Gain ceiling | Source cap | Depth cap | Nonempty cells visited | Original odd sources covered |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32428961494589 | 22 | 16713495 | 252 | 264259 | 6816333 |
| 102328708446629 | 42 | 706002226 | 304 | 25674322 | 351460698 |

The gain ceilings come from complete short ternary trees, empty at
depths fourteen and eight for forbidden gains 23 and 43.
The larger source partitions have no pending cells.
Every singleton rank check passes.
This excludes these anchors at every possible original height.
It does not establish P16 for all sources below either numerical cap.

## Why both arithmetic ends matter

[[theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_index|Exact rational failures reach each of these same integer anchors]],
with the same integer future, seven/eight literal incoming suffix
steps and all incoming one-runs at most four.
Their source floors are 3316597 and 3488477, with reduced denominators
\(3^{230}\) and \(3^{232}\).
Their real heights, full shifted horizons and every P16 rank fail
despite these restrictions.

The original binary cell rejects each word after twenty letters,
total valuation 24, in annulus 21.
Once a denominator \(3^k\) appears in reverse construction, it cannot
cancel later. Thus the rational obstruction requires retaining
binary source integrality. The greedy obstruction requires retaining
the actual ternary continuation. Neither is a general no-go theorem
for the joint exact construction.

## Failed suppliers and surviving tests

The separated comparison \(z<m\) and \(\lambda(z)\le\mu_0\) is
[[theory/models_computation/annular_gluing/L5733_critical_height_comparison/_index|false at 2081751768559]]:
the first support is 3345097710077, larger than the source.
This is a deep nonimmediate source, but its first actual rank drop
is time 28. The proposed weighted stopping of
\(10\log_2 n_t+(19-10\log_2 3)t\) is also
[[theory/models_computation/annular_gluing/L5734_weighted_stopping_supplier/_index|false at three explicit positive integers]].
The correct one-sided necessary floor is
\(n_t^{225}2^{19t+15}>m^{225}\), proved in L5729.

Twenty selected integers with large unqualified profile caps are
ineligible as first supports: each is 0 or 1 modulo 3, whereas the
last incoming record letter must be one, forcing \(z\equiv2\pmod3\).
Replacing them by their actual valuation-one successors repairs
eligibility, but every resulting strict reverse-ballot tree dies
by depth seven, without any height or rank cut.
Their odd residue classes modulo \(2\cdot3^7\) have the same obstruction.
The complete twenty-input replay is retained; these examples do not
refute a profile estimate restricted to eligible deep anchors.

For sources with a failed first comparison, the exit-rank supplier
\[
R(n_{j_0+1})<R(m)
\]
remains open. It passes the retained hard-source tests and the two
nonimmediate sources among thirty selected glide inputs.
The separate Q32 coarse supplier passes all thirty.
There are thirteen deep inputs; twenty-eight drop at time 1, one at
time 2 and one at time 28. These are exact finite tests, not a claim
about published record status or uniform coverage.

The exact run recurrence and boundary splice remain valid under
[[theory/models_computation/annular_gluing/L5725_affine_profile_closure/_index|L5725]].
That claim rules out only its stated affine local majorant family.
Fixed lookahead is defeated by a literal delayed-burst construction,
not by a theorem forbidding adaptive profiles.
The calibrated inverse discovery probe retains paths from 1224961663
to 4607, 7219136416377236271195 to 23956240843471 and
51173735510107 to 54194779318049; its biased bounded beam supplies
tests, not tree closure.

The older L5722 rational support has smaller height but formal profile
3350 versus source profile 975. It is nonintegral and rejected by the
exact endpoint cell. This shows why height alone is not a profile bound,
separately from the literal integer counterexample in L5733.

## Exact remaining link

**Open:** prove uniform closure for the joint data consisting of the
literal ternary shell, actual anchor profile and original binary
source interval. A finite problem and a terminating exact evaluator
for each fixed \(z\) do not show that every evaluation returns
exclusion, and do not bound the family of possible \(F_z\).

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|first-crossing height-induction attempt]]
retains common gain at most 12 and a single actual anchor profile.
Its decreasing-predecessor move leaves the gain class, and native-horizon
reset loses profile and source-cap control. Carrying the exact horizon
repairs the profile identity but supplies no well-founded relation or
source-conditioned payment for the overhang. Three first-crossing anchor
partitions close, and every fixed-anchor envelope has a convergence-free
finite constructor. Uniform rejection remains the missing implication.
Neither the rational controls nor these scoped local failures rule out a
future symbolic family retaining both arithmetic ends.

Complete original-cell exclusion is P16 in these coordinates.
P16 is sufficient for convergence through
[[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|the finite decreasing-rank consumer]].
No converse or strictness designation is proved.
All new results retain author standing.
