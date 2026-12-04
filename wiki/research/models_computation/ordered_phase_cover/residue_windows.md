---
name: research/models_computation/ordered_phase_cover/residue_windows
desc: Native binary and ternary covers of one integer phase, their exact correlations, count obstructions and an open quantitative consumer.
tags: []
sources: []
created: 2026-10-29T11:04:00Z
updated: 2026-10-29T11:04:00Z
---

# research/models_computation/ordered_phase_cover/residue_windows

***

## The native object and its consumer

The complete target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|exclusion of every nonterminal positive ordinary cycle]].
For a hypothetical source retain its native word, every cyclic numerator
C_i, D=2^A-3^r and the original unit equations
2^(a_i)x_(i+1)=3x_i+1. In the band X<=3h+1,
[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]]
gives one coprime common-level word. Put t=A-r and

    P_j=floor(jA/r),       j_l=ceil(lr/t),       1<=l<t,
    c_l=2^(j_l+l-1)3^(r-1-j_l),
    C_*=sum_(j=0..r-1)3^(r-1-j)2^P_j,
    D h=C_*-sum_l c_l s_l,             s_l in {0,1}.

Write U=sum_l c_l, h_lo=max(3,ceil((C_*-U)/D)),
h_hi=floor(C_*/D), I=[h_lo,h_hi], W=|I| and B=3h_hi+1.
An empty I rejects the cell. Otherwise every actual phase lies in
[h_lo,B]. These bounds are computed from the full integer numerator;
one prime of D is never substituted for D.

[[theory/models_computation/ordered_phase_cover/L11020_native_two_end_cover/_index|L11020]]
constructs the two native residue covers. The numerator endpoints give
one common congruence modulo 2^P3^Q for the same h. The all-phase cover
uses M,n minimal with 2^M>B and 3^n>B, one starting rank q and one level
s_0. For these fixed choices let F_(q,s_0),G_(q,s_0) be the binary and
ternary least residues that are odd integers in [h_lo,B]. Then

    J(r,A)=union_(q,s_0)(F_(q,s_0) intersect G_(q,s_0)),
    r<=|J(r,A)|                           for every ordinary source.

The second line uses r distinct phases of ONE integer orbit. Independent
forward and backward ranks or levels would enlarge this join. Repeated
rank labels within a direction may be relaxed independently, but that
only gives a containing set. Exact cyclic completion still uses one J,
all C_i and the full conductor. Reflected endpoint coefficients satisfy
c_l*c_(t-l)=2^(A-1)3^(r-3); an exact paired decoder forces both end bits,
then divides out the next common binary and ternary valuations. The
decoder is a membership algorithm, not a uniform rejection theorem.

## Finite first tests of the complete correlations

Every entry below is recomputed by the
[[research/models_computation/ordered_phase_cover/evidence/_index|retained evidence]],
without a stored success report. These cells are already within the
finite exclusion of
[[theory/models_computation/ordered_phase_cover/L11015_finite_band_exclusion/_index|L11015]].
They test the construction and do not extend its period range.

For the full-numerator endpoint cover, the counts are the sizes of the
two sets of candidate minima and their intersection in the SAME I:

| Cell (r,A) | I | Left candidates | Right candidates | Common candidates |
| --- | --- | ---: | ---: | ---: |
| (41,65) | [593,867] | 5 | 2 | 0 |
| (306,485) | [48202,72058] | 14 | 11 | 0 |
| (15601,24727) | [137461418,206178386] | 267 | 264 | 0 |
| (190537,301994) | [473482882171,710220447737] | 3532 | 6889 | 0 |

The corresponding retained end-choice counts are (3,4),(5,6),(9,10)
and (14,14). Each separate modulus exceeds W. The complete one-level
families around the two retained long words give counts (4,3,0) on
[3250,4253] and (0,1,0) on [2015,2419]. These perturbation families
are not all arbitrary-height words.

The all-phase cover joins the two directions at one rank and one level:

| Cell | M,n | Rank classes | Forward union | Backward union | Independent join | Correlated join |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| (17,27) | 9,6 | 17 | 21 | 14 | 2 | 0 |
| (41,65) | 12,8 | 30 | 57 | 26 | 0 | 0 |
| (306,485) | 18,12 | 51 | 489 | 231 | 0 | 0 |
| (15601,24727) | 30,19 | 81 | 12346 | 7379 | 0 | 0 |
| (190537,301994) | 41,26 | 109 | 469218 | 267002 | 0 | 0 |

At (17,27), the independent join contains 107 and 281. The former needs
initial level zero forward and one backward. The latter has forward
tags (4,1),(5,1),(6,1) and backward tags (0,0),(1,0),(2,0). Neither is
a common rank/level realization. The rank classes are obtained from the
breakpoints of the signed-time signatures, not independently counted.

The forward-only repair also has an exact interval search, using two
halves of each subset sum. Its minimum counts are zero at (5,8),M=7;
(41,65),M=20; (306,485),M=29; and (15601,24727),M=52. At
(190537,301994), M=64 leaves the eight integers

    532747204919, 544419005715, 565015887865, 615208824093,
    669138864121, 669648459691, 674258181227, 702130124667.

M=72 rejects them all, over 186 signature classes, with at most 27
increments per cube. This is a finite comparison with the correlated
two-direction test, not a uniform logarithmic-depth law.

## What a quantitative count would imply

[[theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/_index|L11024 is open]]:
for every remaining coprime good cell r>q_35227, require the fixed-depth
count |J(r,A)|<=2^4096 B^(1/16). No proof of that estimate is supplied.
Its [conditional consumer](../../../theory/models_computation/ordered_phase_cover/L11024_uniform_native_joint_count/consumer.md)
checks the finite overlap. Since U<=C_*/2, an actual minimum gives
h_hi<=2h and B<=7h. With
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 at its recorded claims-checked, proof-not-verified qualification]]
and [[theory/models_computation/ordered_phase_cover/L11014_native_prefix_language_bounds/_index|L11014]],
B<2520r^(143/10). Thus the proposed count would imply
r^(17/160)<2^4097 and r<2^38560. The retained finite cutoff
q_35227>2^59000 covers this range. This is a conditional full-band
consumer with an explicit constant, not a proof of the count.

An unspecified estimate C*B^theta with theta<1/14.3 gives only eventual
exclusion until its constant and finite overlap are supplied. Similarly,
a sufficiently strong effective irrationality measure needs its own
cutoff. Neither is adopted as a replacement target or as an independently
classified weaker keystone.

The depth restriction matters.
[[theory/models_computation/ordered_phase_cover/L11021_good_cell_basin/_index|L11021]]
proves that a fixed positive odd integer surviving the forward cubes at
arbitrarily large depths in a coprime good cell eventually enters an
ordinary band cycle of primitive period r. Consequently band exclusion
itself would eventually clear every fixed finite interval. An unspecified
existential depth therefore supplies no separate quantitative gain.

## Exact failed shortcuts and their repairs

**Uncorrelated Fourier loss.** The exact Fourier product is valid, but
absolute values discard the anchored interval's cancellations. In the
exploratory low-frequency test at (306,485), M=18,24,29, the main terms
are approximately 1512.94,160.53,19.65 while the absolute contributions
already reach 154.16,616.64,1241.18. These floating diagnostics are not
certified analytic bounds and do not refute every possible L1 estimate.
The native anchored interval and two-direction joins are the tested repair.

**A truncated unweighted L2 sum counts close pairs: false.** At
Q=8,K=1 and separation four, its Dirichlet kernel is -1. Fejer weights
repair positivity but give a weighted kernel rather than a sharp pair
count. Fixing all increment bits of valuation v with 2^v<L gives the
valid upper bound 2^(number of such bits) on an L-window. This recovers
the old exponent t/A, not an exponent below 1/14.3. Exact forward tests
at (41,65),M=20; (306,485),M=29; and (15601,24727),M=43 have maximum
occupancies 2,3,10 versus valuation bounds 16,64,1024. No uniform
bootstrap from this observed gain is known here.

**Native endpoints alone are always empty: false.** At (r,A)=(13,21),
the original minimum interval [9,11], endpoint depths (0,1) and moduli
4,9 retain h=11 at both ends, even after the residual real interval test.
Exact full completion rejects it. This cell fails the good-cell
condition: 2^(rA-1)>3^(r^2) proves r(A-rlog_2(3))>1. It does not refute
the remaining-good-cell count.

**Changing the numerator anchor is harmless: false.** Replacing C_*
by D*h_0 lets the all-zero choice survive at an arbitrary prescribed
integer h_0; the retained tests use h_0=867,72059,206178387 at
r=41,306,15601 respectively. The full original unit anchor is an
essential constraint.

**Valuations, reciprocal product and native real sizes suffice: false.**
[[theory/models_computation/ordered_phase_cover/L11023_reciprocal_weight_relaxation/_index|L11023]]
constructs arbitrarily small rational perturbations preserving both
prime valuations and u_l*v_l=-1/54, yet creates at least W^(1/8)/2
joint points in one W-window. Thus that relaxation cannot give a uniform
1/16 exponent. The perturbations introduce primes other than two and
three, so they are not native source coefficients. Exact translated
CRT-window tests for r=41,306,15601 have native maxima 1,2,2; the
perturbed examples have clusters of 2,8,32. The missing native pure-prime
coefficients, full unit anchor and signed rank constraints remain live.

**Direct real multiplication invariance: false.** The inspected
published result of Han Yu,
[An improvement on Furstenberg's intersection problem](https://doi.org/10.1090/tran/8410),
Corollary 1.7 in the [author PDF](https://arxiv.org/pdf/1811.11073),
concerns fixed closed real sets invariant under multiplication by two
and three modulo one, with dimensions summing to less than one. No
version of that theorem is used as a premise. The forward least residues
are odd and leave their finite-level set under multiplication by two;
backward residues are nonzero modulo three and likewise leave under
multiplication by three. At (41,65),q=0,s_0=0,M=12,n=8, all 16 and
32 points fail the respective invariances. An enlarged invariant model
with the required dimension, parameter uniformity and effective constants
has not been constructed. This rejects only the direct identification.

## All heights, controls and the remaining consumer

The accumulated positive forcing has linear drift at fixed h; replacing
it by a bounded error around log_2(3) does not justify a uniform strip
entropy exponent. The safe all-height repair is
[[theory/models_computation/ordered_phase_cover/L11022_stopping_subset_language/_index|L11022's stopping-subset language]].
It bounds the number of residues by a binomial tail with exponent
H(15/28)<1, without a bounded alphabet, ratio or number of blocks.
The exact subset bijection is checked at M=4,8,12,16, with dense counts
4,64,1024,9949. This density deficit gives no anchored-window estimate.
Universal eventual integer avoidance of the enlarged language is
equivalent to full Collatz, not a weaker cycle consumer. The original
word, conductor and phase correlations must be restored for the present
target. The optional finite strip diagnostics are exploratory only.

The native residue identities use the actual multiplier and offset.
The complete 3x-1 cycles through 5 and 17, the 5x+1 cycles through
13 and 17, and the terminal unit cycle satisfy both native congruences
and the integer-window test. Rational 19/5 and 5/7 retain their rational
phases. Both complete 306-phase words retain all C_i and full gcds one
and 929; at their tested native depths every phase's common CRT lift
lies outside its ordinary height window. None is rounded to an integer
or replaces a hypothetical ordinary nonterminal source.

The next input is a uniform fixed-depth count or complete forbidden-digit
theorem using the exact native coefficients and original anchor. Its
first tests preserve all these correlations and have not refuted it.
Running more cells alone cannot provide it. The alternative cheap
nonzero signed-filter consumer remains open. A full L526 consumer still
needs arbitrary heights, noncoprime sources and actual nonidentity
successor order, or a strictly smaller positive ordinary unit cycle.
No such descent and no divergence exclusion follow from these results.

Full Collatz implies L526; L526 alone leaves divergence unresolved.
This is the periodic-orbit obstruction in the published
[[../library/lagarias_1985_generalizations/_index|Lagarias 1985 survey]],
pp. 4--5, [DOI](https://doi.org/10.2307/2322189). No implication from
these restricted results to another recognized open problem is known.
GE_bin and both additional positive block languages remain unexcluded.
