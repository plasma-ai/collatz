---
name: research/g0_cycles/trace_integrality/selection_geometry
desc: "An ordinary-source selection sketch using the complete maximum cone, dense signed certificates, dyadic rounding and proper-window closure."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/trace_integrality/selection_geometry

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/selection_geometry/evidence/_index|evidence/]]: Rerunnable exact evidence for maximum-cone witnesses, full signed denominators, finite exceptions, minima and proper-window controls.

[[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|finite_tests]]: Complete finite domains, literal witnesses, repaired ranks and exact limitations of the discrete selection experiments.

***

The target remains L526: every positive shortcut-Collatz periodic point is
1 or 2. The missing step is an ordinary-source target selector. Finite
failures of one family do not exclude larger constructions. All results
here are author-recorded; no independent tier or narrower keystone standing
is asserted.

Choose a least nontrivial ordinary cycle by (primitive odd period K,
maximum M). Write A=sum(e), D=2^A-3^K, S_i=sum_(j<i)e_j and
rho_e(Y)=sum_i 2^S_i Y^(K-1-i). Its complete positive integer rows give
rho_e=(Y-3)G_e in the entire algebra Q[Y]/(Y^K-2^A), with coefficients
of G_e equal to 2^S_i*x_i. This one orbit, not separately soluble modes
or a family of rational words, supplies every full-D congruence.

## Proof sketch and open links

1. [[theory/g0_cycles/L2646_full_dyadic_signed_transport/_index|Full-algebra signed transport]] converts a supplied positive word image under an
   odd-denominator multiplier coprime to D into every literal integer target
   row. It covers all count gcds and every prime power. [GAP S] The ordinary
   source does not yet force such a word image.
2. [[theory/g0_cycles/L2647_near_cell_trace_descent/_index|The signed minimum-layer theorem]] proves rank for its stated family in the near
   count cell, including tied minimum layers. Outside that cell its hypotheses
   are not known to hold. [GAP N] A general rank certificate is still needed
   when the selected target is primitive.
3. [[theory/g0_cycles/L2648_complete_maximum_cone/_index|The complete maximum cone]] removes the bounded-height restriction: B*u<M*u is exactly
   strict maximum decrease. It always has a positive real point. [GAP C]
   Produce a dyadic word point satisfying the full-D integrality condition.
4. A same-count imprimitive admitted word v=w^c has
   rho_v(3)=rho_w(3)*D/D_w. Thus D|rho_v(3) implies D_w|rho_w(3),
   and its primitive period is lower. Since A<2K the target cannot be the
   fixed ordinary odd state. This is a descent from a primitive source;
   an imprimitive presentation of the source does not by itself descend.
5. [[theory/g0_cycles/L2637_bounded_height_descent/_index|Bounded height descent]] gives a sufficient cone subset with strict rank for every nonzero
   feasible profile. [GAP H] Force a second full-D zero in its feasible image.
6. [[theory/g0_cycles/L2642_complete_window_extension/_index|Complete proper windows]] retain the common inverse parameter, all closing exponents in a
   finite cap and every smaller primitive period, including targets above M.
   [GAP W] Force one nonfixed literal closing candidate from the ordinary
   source, not merely a shared prime or a solution of individual modes.
7. Any supplied positive nonfixed ordinary target of lower original rank
   contradicts the source choice. None of gaps S, C, H or W has been closed
   in full. The full-rank supplier is equivalent to the target when asserted
   universally; no independently confirmed strictly weaker K claim is made.

The existing source restrictions, residual-order reductions and arbitrary-run
gaps remain in the [[research/g0_cycles/trace_integrality/source_transport/_index|full transport sketch]] and
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|source-arithmetic sketch]].
The cone does not replace their integer-source hypotheses.

## Strata, original rank and extension ambiguity

At coprime counts every positive word is primitive. A nonempty integral
stratum has a smallest maximum; a universal same-count smaller-maximum
construction would therefore prove that stratum empty. This equivalence is
not a prohibition on finding such a construction. It also supplies no
asymptotic information about exceptional rational words.

The rule 'smaller maximum or imprimitive target' is invalid on a domain
containing imprimitive sources. At e=v=(1,2,2)^2, Q=Y^3/2^5 acts as the
identity, and (1-Q+Q^2)^(-1) has odd denominator 3, coprime to D=295.
Source and target both have original rank (3,37/5). Rank must compare the
actual primitive periods on both sides.

For a word's minimal forcing b_e=D/gcd(D,rho_e(3)), put E_e=gcd(D,rho_e(3)).
Two height admissions are H_D: rho_v(3)=rho_e(3) modulo D and
H_E: rho_v(3)=0 modulo E_e. On ordinary sources they agree exactly,
since E_e=D and rho_e(3)=0 modulo D. Off that domain they differ greatly:
the complete small census has 30098 and 419 exceptional words respectively.
Their off-domain exceptional densities cannot decide the ordinary implication.
A source-dependent larger family is not ruled out by a sparse fixed family.

## A tested enlargement and its remaining gap

Independent floor/ceiling choices for prefixes iA/K give a finite dyadic
rounding family. Strictly increasing prefixes, the exact maximum cone and
full residual divisibility are checked together. This construction repairs
three near-count height sinks. [[theory/g0_cycles/L2649_near_cell_selection_controls/_index|The full-D-unit signed witnesses and least control]] show that the enlargement
adds actual admitted trace descents, including two sources with no image in
the preceding height, single-signed and proper-window union.

Continuous feasibility does not force integral rounding. At a genuine
same-count minimum it cannot give strict rank. The next tested repair is
composition with complete proper windows. At (17,27), all three minima
with q>=5 among the six nontrivial-residual forcing classes have a nonfixed
proper-window return; the genuine least-rank control at b=14303 has q=4.
This is a finite observation, excluding E=1, not an ordinary-source theorem.
The [[research/g0_cycles/trace_integrality/selection_geometry/finite_tests|finite tests]] give all counts and exact counterexamples.

A precise next question is whether full ordinary cofactor integrality and
same-count minimality in the near cell force a proper-window closure when
q>=5. Its first test is the complete six-class minimum/window calculation.
The missing law must force the exact closing divisibility, while retaining
all source rows; a residue histogram or an interval containing a multiple
cannot supply it. The whole target still also requires a supplier outside
the near cell. No count restriction is made to the win.

The required controls are retained: 3x-1 through 5 and 17, their negative
3x+1 mirrors, 5x+1 through 13 and 17, and the changed-forcing least controls.
They show precisely where real geometry, size and individual congruences
are insufficient. Every new operation consumes full forcing and literal rows.

The [[research/g0_cycles/trace_integrality/ordinary_cofactor/_index|ordinary-cofactor continuation]] retains the exact
integer-return test. [[theory/g0_cycles/L2650_mechanical_minimum_law/_index|Globally least forcing-coprime mechanical controls]]
refute extrapolating the finite minimum/window successes to a
forcing-uniform law, including the separated-gap repair. The finite
claims and dense signed repairs above keep their stated scope.
