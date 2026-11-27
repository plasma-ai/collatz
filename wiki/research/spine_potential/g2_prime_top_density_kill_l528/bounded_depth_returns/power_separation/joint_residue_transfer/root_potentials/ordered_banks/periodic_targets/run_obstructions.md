---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/run_obstructions
title: "Run cuts, formal heights and the real-strip obstruction"
desc: "Exact cut identities survive, but formal growing runs defeat fixed-window localisation and equal-slope offset spacing defeats the narrow-strip input."
tags: []
sources: []
created: 2026-10-27T20:36:00Z
updated: 2026-10-27T20:36:00Z
---

# Run cuts, formal heights and the real-strip obstruction

***

These are supporting identities and method obstructions for
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/_index|the fully charged periodic-target route]].
The formal height sequence is not an ordinary integer counterexample.
The integer long-run charging implication remains open.

## Exact cuts and the accepted-time convention

Let D={z>=4:v2(z) in {2,3}} and f_d(z)=(3^d z+2^d)/2^(d+1).
For a maximal run of equal departing depths, possibly including the final
block that exits D,

    n_2=floor(v2(z+4)/3),  n_3=floor(v2(11z+8)/4).

These follow by iterating the two centre identities. While the centre has
valuation at least 3, respectively 4, the departure has exactly depth two,
respectively three. At the first smaller centre valuation it no longer has
that departure depth. If the next point is in D and the run changes, its
cofactor must have valuation two; write it 4 gamma with gamma positive odd.
The exact cut identities are

    after 2^n: 11z_next+8 =36(11*3^(2n-2)*gamma-1),
    after 3^n: 11(z_next+4)=36(3^(3n-2)*gamma+1).

The harmless odd factor 11 in the second identity must not be omitted from
the equality, although it does not change v2. The next maximal run length
is the corresponding valuation divided by four or three and rounded down.

The cut seesaw is conditional on
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591's Bugeaud--Laurent import]].
For the minus form, 11 gamma is not a power of three. For the plus form use
(3,-1/gamma), not the positive minus-form specialization without changing
its sign. If gamma=3^r, the plus form has valuation 2 when e+r is odd and
1 when e+r is even. The e=0 minus case is elementary and is not an instance
of the printed theorem with a positive first exponent. With these cases
separated, the following rounded bound is available at that import
standing: for e=2n-2 or 3n-2 and H=max(11 gamma,2) or max(gamma,2),

```text
c_next <= 2+228.5 ln(H) max{ln(e/ln(H)+0.91)+0.034,10}^2.
```

The elementary comparison is c_next<=2+e log_2(3)+log_2(H). It does not charge a run when its residual cofactor is large.

The checker validates 268 continuing cuts on the corrected 30-record set.
This is a finite check of the identities, not a validation of the imported
transcendence theorem.

### The record census has an exit-block error

Every one of the 30 retained witness words ends with a block whose
endpoint lies outside D. Their exit-inclusive times count that block, whereas
L4100's P5 future excludes it. After replay and removal of that one block,
only 10 of these 30 records have accepted time at least 1.4 log2(source).
The largest accepted-time ratio in this retained set is about 1.51705.
For source 136674472 the accepted time is 41, not 44. No assertion is made
that this retained list is a newly exhaustive accepted-time census.

The words remain useful witnesses and have short runs, but they do not
establish a record asymptote or its proposed match to 1/(1-s).
The Hausdorff dimension of the disjoint two-adic IFS is a separate symbolic
fact; neither that dimension nor a Borel--Cantelli heuristic gives a bound
for a fixed ordinary integer.

## Failure of height-only long-run localisation

Write L=log2 3. Consider the following formal height sequence, not integer
orbit data. Set lambda_0=4096, d_j=3 for even j and 2 for odd j,
n_j=j+1, c_j=(d_j+1)n_j, and

    lambda_(j+1)=lambda_j+(d_j L-d_j-1)n_j,
    P_(j+1)=d_j L n_j,  Q_j=lambda_j-P_j,  P_0=0.

Using the cut exponent d_j n_j-2 instead only increases Q by a bounded
amount. The rational brackets 19/12<L<8/5 give

    lambda_j >=4096+j(j+1)/12,
    P_j <=(24/5)j,
    c_j <=4(j+1)<Q_j.

Thus the next consumption is smaller even than the cofactor height. The
seesaw, whose right side is a large multiple of that height, imposes no
restriction. For every fixed H consecutive runs,

    sum_(i=j)^(j+H-1)c_i <=Q_j+C_H,
    C_H=4H^2+3(4H+24/5)^2.

This follows by maximizing a linear function minus j^2/12. It is stronger
than the local fixed-arity bounds at the scale in question. Each run length
nevertheless tends to infinity, and cumulative time is quadratic in the
number of runs. With a fixed initial source-height budget, its analogue of
T-(1/10)L O-5k tends to infinity. For each fixed B, sufficiently late
subwords all of whose maximal runs have length at most B span at most two
partial runs; their bounded-run estimates are vacuous.

Checking a period at most six cannot establish the claimed reduction,
and the example survives *every fixed* window length with its own constant.
The finite check uses 4096 runs and 49086 windows of up to twelve runs; its
certified relaxed global defect is at least 649885696/25 bits.

**Repair tested.** Restore the exact ordinary-source congruence instead of
adding more fixed windows. For the first N runs of the same length pattern,
the checker constructs the least positive source in the full terminal
cylinder and replays all its cuts from that one source. For N=2,4,8,16,32,64,
the times are 10,34,124,472,1840,7264 and the least sources have respectively
14,38,128,476,1844,7268 bits. Thus the 64-run instance cannot have the
relaxed initial height 4096. The sources vary *between* these six tests;
they are not assembled into a single certificate. A uniform lower bound on
this least-source height for arbitrary patterns remains unproved.

**Post-mortem.** Neither the seesaw nor fixed local windows localizes the
entire arithmetic problem to short runs. Both long and short switching must
retain the original-source congruence. The integer implication is unknown;
the relaxed counterexample must not be reported as a counterexample to it.

## Failure of the equal-slope narrow-strip input

For an infinite formal D-word let delta_infinity be the real limit of
E_w/3^O_w. The contractions give delta_infinity in [8/11,4]. If one
positive ordinary orbit followed that word, put xi=x+delta_infinity.
Then at every cut

    xi*3^O/2^T=z_cut+delta_tail,
    r_cut=delta_tail/4 in [2/11,1].

The real tail term cannot be dropped: doing so would incorrectly identify
the positive ordinary source with the negative real inverse attractor.
Likewise the high ones in the two-adic description are digits of the
unsigned sum, whose two-adic value is -x, not of positive x itself.

The natural way to get a *fixed* rational multiplier for a narrow-interval
test is to code by blocks with the same (T,O), setting P=3^O, Q=2^T.
Then

    P r_j-Q r_(j+1)=E_block/4.

For two different equal-slope words, the offsets differ by a nonzero
multiple of 36. Indeed an adjacent swap 23<->32 changes E by
36*2^T_prefix*3^O_suffix, and swaps connect all words of a fixed
composition. Distinct words cannot have equal E: their inverse maps
would coincide while their first different literal depth has disjoint
two-adic cylinders. Thus two distinct offset digits differ by at least 9.
If all r_j lie in a real interval of width ell and two block types occur,

    ell >=9/(P+Q)>1/P.

So the proposed interval narrower than 1/P cannot occur in this
equal-slope, nonconstant block construction. The test covers any temporal
restrictions on those blocks, not just a full shift. It does not cover a
different construction with varying slopes or extra coordinates. No
external FLP theorem is imported here; the necessary interval-width
inequality itself decides this first test.

The exact enumeration through ten blocks checks 1981 adjacent offset
pairs at base three and 1981 at base five. Their smallest gaps are 36
and 300, attained by 32 and 23. At base five the normalized gap is 75
and gives the same failure of the proposed narrow-strip input. Constant
negative-map cycles do not use two offset types and are not excluded.

**Post-mortem.** Replacing variable slopes by equal-slope blocks makes the
transfer well-defined, but the offset quantum makes the interval too wide.
A variable-slope multidimensional transfer is not supplied. Changing only the small block length cannot repair the argument: the
swap calculation applies at every length. The two-coordinate arithmetic
repair above is the surviving construction from these first tests.
