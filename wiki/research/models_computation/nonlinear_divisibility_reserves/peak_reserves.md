---
name: research/models_computation/nonlinear_divisibility_reserves/peak_reserves
desc: "Natural complete-window peaks escape finite balances but face literal dominance witnesses; finite height exceptions require an explicit scope qualification."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T13:00:40Z
---

# research/models_computation/nonlinear_divisibility_reserves/peak_reserves

***

The complete width-two histogram N_(h,s)(n), s in {00,01,10,11}, counts
actual windows of the binary words of n,floor(n/3),floor(n/9),...,
aligned at the most significant end. A window is present only when all
its bits are present. For v in N^4 and p=0,1 define

```text
Z_(v,p)(n)=max_(h>=2) h^p (v dot N_h(n))^2,
```

with the empty maximum zero. There are finitely many nonzero rows at
every positive integer, while the number of rows grows with its height.
Let S be a finite nonnegative rational combination of these peaks,
q-guarded copies, H, optional nonnegative moments and finite nonnegative
local lookups. Override S(1)=0. Every term is a total natural quantity;
clearing one common denominator supplies a global natural lower bound.

[[theory/models_computation/L9893_complete_window_odd_lift/_index|L9893 proves exact transport and the lift R(n)=S(E(n))+k(n)]].
Here E is the actual end of the current odd run and k its exact length.
The lift pays one at every odd source. Nonnegative unguarded peaks cannot
increase at even steps because every histogram entry only decreases.
Guarded peaks require switching payment. The precise even-edge demand is

```text
S(n)-S(E(n/2)) > k(n/2),  n positive, even, and not divisible by 3.
```

This is a literal composed orbit condition, not a relation between
independently realizable source and target profiles. It may have
arbitrarily large k and maximizing height. The algebra does not fit
[[theory/models_computation/L9890_bounded_degree_count_obstruction/_index|L9890's uniformly bounded-degree polynomial hypothesis]]
merely because it has a new feature name: its observation array and
argmax selection grow with the input. No universal nonrepresentability
claim for alternative fixed automata is made. Its lower bound is the
literal nonnegative maximum, not an unrestricted signed output.

## What the first tests decide

[[theory/models_computation/L9894_window_moment_balance/_index|L9894's 21-path balance]] has positive weighted drop for the
q=33,p=0 peak v=(0,0,0,1). Thus the additive-moment obstruction does
not extend to the peak class. All 65 primitive vectors in {0,1,2}^4
were then tested with both height powers, all q-guards, the prior
moments and local terms. [[theory/models_computation/L9895_finite_peak_cone_obstruction/_index|L9895's exact 53-path certificate]]
excludes that entire cone. The q=33,p=0 direction v=(0,3,1,0)
has strictly positive weighted drop against BOTH certificates. Exact
integer-window replay establishes both gains. Neither certificate
excludes all nonnegative filters. None of these gains establishes
pointwise payment or even existence of a complete finite packet fit.

For a fixed finite certificate y, exact separation asks whether

```text
F_(q,p)(v)=sum_i y_i [1_[q(E(n_i))=q] Z_(v,p)(E(n_i))
                     -1_[q(E(m_i))=q] Z_(v,p)(E(m_i))] <= 0
for every v in R^4 with v>=0.
```

Each endpoint has finitely many actual height rows. On a fixed collection
of maximizing-row guards, F is a homogeneous quadratic form. The guards
are exact comparisons of h^p(v dot N_h)^2 for those rows. A uniform
nonpositivity certificate over every guard region, together with the
moment, clock and local balances, would exclude the full peak class on
that finite instance. A strict positive real direction also has a nearby
rational direction by continuity; clearing denominators yields an
admissible integer filter. The displayed (0,3,1,0) already supplies
such a direction for the retained weights.

## Literal composite obstruction

[[theory/models_computation/L9897_composite_profile_dominance/_index|L9897's strong literal path]]
has even endpoints of heights 1171 and 1831 with the same
(q,b0,b1,b10). Every width-one/two signed peak at p=0,1 increases
weakly, by exact symmetric-hull certificates. Its declared count and PSD
energies also increase. Thus the peak family just defined cannot pay
globally if its finite local correction vanishes at both endpoints.
This covers the tested H<=64 lookup convention. Arbitrary finite
supports at larger heights require a witness above their support; no
cofinal family has been proved. The separate deep-residue witness does
not carry the strong witness's signed hull and cannot be substituted.

This obstruction compares entire literal profiles, so it applies to all
filter directions in the stated widths, not only a finite scan. The
finite separation gains remain valid but do not defeat that different
path. The [joint-energy construction](joint_energies/_index.md) uses
mixed positive parts that need not be monotone in the dominated
coordinates. Its lower bound and exact finite fits are held; its global
common-trunk inequality remains open.

## A tested signed variant

The optional finite direction scan also tests primitive signed filters
whose four coordinates sum to zero. Squaring their height maxima still
produces natural quantities, and the actual odd-run lift still pays every
odd edge. The nonnegative-coordinate deletion argument for even-edge
monotonicity no longer applies. The retained finite scan finds 71 positive
filter/power terms among 97 such directions against the 53-path balance.
The strong path also obstructs these signed width-two square peaks with
the same finite-exception qualification. The square argument does not
extend to arbitrary height-weighted even convex functions; L9897 records
an explicit counterexample to that overextension.
