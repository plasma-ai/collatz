---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/sum_cuts
desc: "Exact S spacing, its full-valuation repair, all-proper-arc failure, ordinary local resets and the limit of a run-count transfer."
tags: []
sources: []
created: 2026-10-28T01:26:11Z
updated: 2026-10-28T01:26:11Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/phase_lattice/sum_cuts

***

Use the source coordinates of the
[[theory/g0_cycles/L2706_sum_spacing_half_target_relaxation/_index|S-spacing claim]].
All coordinates belong to one closed rational source. Ordinary unit S and
the entire integer un-oriented U are separate hypotheses; the construction
cannot replace either with local ordinary paths or a few spacing bounds.

## S-context spacing and the full-valuation repair

The S loop satisfies 2^alpha_i S_(i+1)=3S_i+1+2^H_i. If the pairs
(alpha,H) agree at i,j for l letters of total c, subtraction gives

```text
2^c*(S_(j+l)-S_(i+l))=3^l*(S_j-S_i).
```

For ordinary S, coprimality makes (S_j-S_i)/2^c an integer. A nonzero
absolute quotient below one therefore excludes ordinary S. The maximal
common context minimizes that quotient for a fixed nonzero pair. Equal
complete cyclic forcing words have equal S fixed points, since D>0.

The complete minima on the ordinary-S denominator-11, denominator-24917
and denominator-1753 controls are respectively 1,1,2. All lack full U.
The stronger [[theory/g0_cycles/L2706_sum_spacing_half_target_relaxation/_index|full-U counterexample]]
has totals (10,16), reduced denominator 6487 and min(x)=54185/6487>1.
Every context quotient is at least 699/499, yet its entire unit half cell
is empty. Thus passing this spacing test cannot replace ordinary S.

Retain every dyadic and ternary factor instead. Put

```text
Z_ij=D*(S_j-S_i),
C_ij=abs(Z_ij)/(D*2^v_2(Z_ij)*3^v_3(Z_ij)).
```

Z_ij is integral even without full U. Since D is prime to six, ordinary
S makes each nonzero C_ij a positive integer prime to six. On the same
counterexample S_4-S_1=500544/6487 and its mixed core is 869/6487<1.
This repairs the failed operation on that source, without proving a
universal strict-core inequality.

A specified finite set of 176 records consists of the sixteen native
controls, 135 retained crossing words and 25 retained empty-strip words.
There are 167 full-U records and 42 with full U and min(x)>1; all 167
have a strict S mixed core. Groups may overlap. These are exact checks on
retained inputs, not complete coverage or a theorem conditioned on ordinary
S. On an admitted source, proving such a strict inequality remains the
missing exclusion step.

## Leastness requires an ordinary shorter center

For a proper physical arc A from i to j, length l and total c, put
K_A=2^c-3^l. When K_A>0 its positive rational center is

```text
C_A=rho(A)/K_A=x_i+2^c*(x_j-x_i)/K_A.
```

On an ordinary source, C_A is integral exactly when K_A divides x_j-x_i:
K_A is odd, so the displayed dyadic factor is invertible modulo K_A.
Forward dyadic and rotated odd-denominator descriptions then make all
phases ordinary. A nonconstant arc gives a nonfixed cycle of primitive
period at most l<2t. Only after that divisibility is proved can global
leastness consume it. Every constant exponent word is fixed at any
forcing where its center is integral, not only the constant word of twos.

[[theory/g0_cycles/L2707_proper_arc_center_supplier/_index|The all-proper-arc supplier is false]]
even at the actual forcing of an occupied full-U strip. The denominator-233
corridor word has min(x)=1015/233>1. Among all rooted proper arcs, 131
have positive K_A and five are constant; none of the remaining centers
is ordinary at forcing 233. Nevertheless its 84 legal height words give
twelve actual-forcing targets, none among the nine boundary words.
Its explicit interior target is retained on the claim's refutation page.

In the 176-record set, 26 size-qualified full-U records have no ordinary
nonfixed proper-arc center even at their actual forcing. This decides
against automatic contiguous-arc selection. It does not refute selection
of changed words or the admitted ordinary-source leastness implication.

## Integer local paths retain an S reset

For the (10,16) source, split the physical word into its two ten-letter
halves of totals 19 and 13. The ordinary starts

```text
Y=88831+n*131072, (x_0,x_t)=(8Y+1,Y), n=0,1,2,
```

have every prescribed positive odd phase and exact valuation. Their entire
unit U path is unchanged, with U_t=-U_0. Every local S phase is integral.
For n=0,

```text
S_0=1421297, S_t=1280625, Delta=-140672,
2^a*Delta=F-D*S_0.
```

An initial S translation could close this word only if it equaled
2^a Delta/D=-9219080192/6487, which is not integral. The other two
resets are -348256 and -555840, with the same denominator obstruction.
Their minimum S mixed cores are 2911,9173,5027. Thus ordinary local
S/U paths and the correct U seam do not substitute for the closed S seam.
The [U remainder equation](u_carries.md) retains this same reset in the
new operation itself.

## What a global run count does not yet transfer

The four exact long sources PRE EXP^n MID C^m SUF from the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts|ordered-cut construction]]
have the following local certificates. The number 92 is only a test
threshold here; no external run-count theorem is consumed by this table.

| (n,m) | (t,a) | Physical context length | Local minima in each window | Whole-source minima | S-context length |
| --- | --- | ---: | ---: | ---: | ---: |
| (1501,303) | (3631,5755) | 7 | 3 | 3619 | 10 |
| (949,190) | (2301,3647) | 7 | 3 | 2289 | 10 |
| (397,77) | (971,1539) | 7 | 3 | 959 | 10 |
| (1628,329) | (3937,6240) | 6 | 3 | 3925 | 9 |

The S certificates use pair (13,15), with totals 15,15,15,14 respectively.
The checker reconstructs each quotient exactly. For normalized physical
values above one, local minima correspond to adjacent exponents (>1,1).
A length-seven window cannot contain 92 such minima. Survival of these
certificates under that restriction supplies no bridge from a lower bound
on the total number of runs to small diameter in a specified context class.
That bridge would need a bound on spacing, amplitude or a source-conditioned
recurrence. None is obtained by the run count alone.

All results and finite tests here are author-recorded. The
[retained evidence](evidence/_index.md) reconstructs the inputs. The complete
ordinary-source supplier and uniform cut coverage remain open.
