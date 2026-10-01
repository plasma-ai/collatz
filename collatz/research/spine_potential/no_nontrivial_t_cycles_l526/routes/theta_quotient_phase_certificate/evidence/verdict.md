---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/theta_quotient_phase_certificate/evidence/verdict
title: Tier-0 probe verdict
desc: |
  Probe verdict: Q < 1 certified at t = 0 at every scale tested;
  planted hits and the twin's actual phase return HIT.
tags: []
sources: []
created: 2026-07-31T15:11:55Z
updated: 2026-07-31T15:11:55Z
---

# Tier-0 probe verdict

***

The theta quotient survived the toy-scale phase test and was strongly
non-flat.  At all three corner-format models, the actual phase `t=0` is
avoiding and the aggregate upper interval is below 1 at every tested scale:

- `N=101`: from about `7.63e-50` (`s=1/2`) to `8.52e-4` (`s=2`);
- `N=431`: from about `3.49e-6` to `4.57e-1`;
- `N=1967`: from about `2.78e-186` to `2.53e-12`.

The chosen hit phases return lower bounds at least 1, as required.  In the
inhabited `(7,11)` twin, the literal phase `t=0` correctly returns the hit
verdict (`Q` between about 3.00 and 4.41 across the scales); an avoiding twin
phase is certified at `s=1/2,1` but not at `s=2` (`Q≈1.456`), exposing the
source-multiplicity/scale obstruction rather than a false twin kill.

The maximum omitted-tail bound is below `7.4e-55`.  These computations
corroborate that the literal-coset Gaussian consumes phase and can be an
exact finite avoidance certificate.  They do not address the 46-dimensional
exemplar, the 91-dimensional corner lattice, smoothing there, or how to
evaluate/upper-bound exponentially many actual terms.  Thus they support the
IFS/recursive-evaluation follow-up, not a corner conclusion.

## Deepening at the 46-dimensional exemplar

A bounded exact search reconstructed the 46 coefficients `beta*G^z` and all
31,939 source residues, then scanned every nonzero dual class
`1<=j<=200000`.  The shortest class found had squared norm about `1.85573`
(`j=78541`); this is only a bounded minimum.  For each of the eight shortest
classes, an exhaustive source-by-window nearest-phase computation found a
difference with exact phase numerator between 1 and 6 modulo
`P=44,835,377,399`.  Thus each individual short character takes a value
indistinguishable from 1 at some actual source/target pair; rigorously its
deficit is at most `2*pi^2*6^2/P^2 < 4e-19`.  No one-character uniform
far-witness can obtain a macroscopic gap from these classes.  Mean cosines,
however, ranged only from about `-0.0268` to `0.0280`, so the computation
does not obstruct a carefully weighted multi-frequency certificate.  This
push stops precisely at that construction problem.

## Aggregate primal certificate at the exemplar

The construction problem can be closed at `s=1/2` once the already
enumerated 31,939-residue source set is admitted as input.  Swapping the
aggregate theta and source/window sums reduces it to exact counts
`N(phi(v))`.  Enumeration of all integer vectors with squared norm 1, 2,
and 3 gave pair masses 12, 619, and 18,195.  Bounding every remaining
residue multiplicity by 31,939 and the full Gaussian tail by elementary
product/union bounds yields the fully rational inequality

`Q < 7.502431139274343e-5 < 1`.

The rational certificate uses only `pi>3` and the exact 21-term Taylor
check `e^12>160000`; a planted hit adds the zero-vector contribution 1 and
is rejected.  Thus the theta quotient supplies a sound avoidance certificate
for the exact 46-dimensional exemplar.  The price is fatal for the corner as
presently posed: producing `S` imported the existing exhaustive
32,444-configuration census.  The remaining breakthrough obligation is now
sharper—derive the low-norm pair masses (or comparable upper bounds)
recursively from the carry IFS without enumerating the source set.

## Price of the non-enumerative bridge

`scaling_reduction.py` removes every source-specific count except the total
norm-one pair mass `M_1`.  It uses only the elementary configuration bound
`|S|<=32,444` for all norm-two, norm-three, and tail vectors.  Exact rational
arithmetic shows that their combined contribution is below `0.005248`, so
the certificate follows from `M_1<=159,160`.  Equivalently, it is sufficient
to prove that each of the 92 signed coordinate translates of the target
window contains at most 1,730 source residues.  The trivial bound misses this
by only a factor 18.754, while the enumerated total is 12.  This turns the
vague recursive-evaluation gap into one concrete overlap lemma; no
source-specific norm-two control is required.

For auditability, `unit_shift_profile.py` expands the enumerated norm-one
mass: exactly 12 of the 92 signed shifts are nonempty, each has overlap one,
and the log records the target value and realizing admissible triple for all
12.  This profile is evidence for the size of the slack, not a substitute for
the demanded non-enumerative 1,730 bound.
