---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/three_cluster_ratios
desc: "All-divisor three-cluster reduction at strong separation, conditional on a specified logarithmic-form bound."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:12:38Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/three_cluster_ratios

***

Standing: conditional author argument. The global logarithmic carrier
event and quiet type bounds retain their separately stated author standing.
The logarithmic-form estimate is used at the statement level of the held
Matveev Corollary 2.3; its proof is unread and is not rederived or promoted
here. The elementary specialization below is explicit. No effective
onset, complete B-G2 theorem, or integer coverage is claimed.

[[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_index|L10887 records the all-divisor conclusion]].
An elementary constant-scale proof is given by
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/constant_transport|complete residual rigidity]],
recorded as [[theory/g0_cycles/L10890_constant_scale_three_cluster_projection/_index|L10890]].
It does not use the conditional logarithmic-form estimate below.
Sections 1-5 assume small primitive divisors; section 7 removes that restriction
for the same strongly separated three-cluster class. The complete underlying
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/quiet_clusters|cluster argument]] and
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/retained_interfaces|repunit and synchronization lemmas]] are retained.

Sections 1 to 5 are on [[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof|the proof page of L10887]], with their numbers. They fix the restricted class with (SG) and (SEP), bound both higher local slopes (LS), eliminate the leading coefficient terms (EL) and (AMP), derive the local target R with the error identity (ERR), and exclude a nonzero carry for R>0 by the logarithmic-form bound (LOG).

## 6. First tests, countertests and the exact unpaid extensions

local_ratio.py checks (EL)'s algebraic consequences, (AMP), all
three residual slopes, (WR) and (ERR) on three fixed literal BOD
fixtures, retaining actual normalizers and primitive divisors. The
fixtures are the long source, a specified four-letter-permutation/type
perturbation with its closing correction, and the retained K15601
nonperiodic source. It tests 1785 leading-matched comparisons:
1494 have delta=0; 291 have delta!=0. All 291 nonzero-carry targets
are negative in this declared test. Their exact errors and several
complete witnesses are retained in local_ratio.json.
This is an algebraic first test, not an asymptotic quietness census.

The R>0 logarithmic estimate remains a conditional analytic deduction.
The declared 1785-comparison window has no positive target, but the actual
witness in [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/constant_transport|constant-scale transport]]
has R=51/128. Thus actual leading equality alone does not imply a negative
target. Its gap is large, so it does not refute the quiet-close conclusion.
The same residual argument proves the small-divisor conclusion at constant
multiples of Theta, without any sign assumption or Matveev premise.

Sections 1-5 give one sufficient route; section 7 retains the elementary
large-divisor branch. With the terminal bound and residual rigidity, all
divisors are covered at constant-ratio separation. Other distributions,
unaligned-versus-aligned comparisons and simultaneous one-law coverage
remain open. No recognized published open-problem implication for those
residual gaps is known in either direction.

The native controls do not have the BOD quiet/type/growth events. The
response formulas retain +1; their generic shifts are x-1 for 3x-1 and
x+1/3 for 5x+1, as checked in pair_projections.py. No integer orbit is replaced
by this law. The original integral supplier remains the target-equivalent
open step.

## 7. Remove the small-divisor restriction in this three-cluster class

The opening paragraph of this section and sections 7.1 to 7.3 are on [[theory/g0_cycles/L10887_strongly_separated_three_cluster_projection/_proof|the proof page of L10887]]. They prove by exact geometric quotients, without the logarithmic-form input, that every large-divisor quiet comparison in this class has both higher whole slopes zero, and so supplies an original pair if it is distinct and close.

### 7.4 Exact checks and sign counterexamples

large_divisors.py builds actual primitive forms on the retained
K15601 source with n=1024 or 1025 and (p,q)=(1,1),(1,2),(2,1). It checks
1252 declared comparisons; all meet the numerical geometric-step
separation in the tested lemma. There are 15 small top-slope cases and
64 small middle-slope cases, including actual exact cancellations.
Four additional algebraic comparisons match the leading terms while
changing n by one: q>=2 retains a large next top term; q=1,p>=2 retains
a large middle term; p=q=1 retains the allowed small constant remainder.
No coefficient or affine offset is removed from the original form.

[[theory/g0_cycles/L10888_unit_relaxed_carry_sign/_refutation|The refutation page of L10888]] gives the exact relaxed sign counterexample on the literal K306 source. One replaced unit makes all three leading amplitudes match with R>0.
[[theory/g0_cycles/L10888_unit_relaxed_carry_sign/_index|L10888]] records
that relaxation; [[theory/g0_cycles/L10889_actual_carry_sign/_index|L10889]]
refutes the stronger bare implication with both actual normalizers retained.

Actual amplitude gives s1=s2+F-delta, which can lose the final binary
cylinder bit for positive delta. The complete residual proof avoids the
missing real-order inference: it uses rational floors for the full affine
constants, then literal {1,3}-word recovery. These elementary steps close
this particular scale gap without changing any source proof's standing.
