---
name: research/moving_height_block_potential/source_carry_phase/absolute_completion
desc: |
  Absolute native block bounds, the pointwise tail they require, exact relative failures and limits of finite model forecasts.
tags: []
sources: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T05:45:00Z
---

# research/moving_height_block_potential/source_carry_phase/absolute_completion

***

The target is native boundary descent with the original integer retained.
The sufficient D16 statement, the high-height relative continuation, and
the absolute completion below are all open. Finite forecasts do not refute
any of them. All results here are author-recorded; no independent review
or whole-target proof is asserted.

## An absolute completion and its exact gap

Let B be the accelerated odd block, ending when accumulated valuation first
exceeds its starting binary height, or at 1, with 1 absorbing. For odd
originals of height h, let E_j(h) require B^i(x)>=x at every boundary
1<=i<=j. Set W_j=sum_Ej sqrt(B^j(x)/x), W_0=2^(h-1), rho=29/30 and
c_h=(7/3)*rho^h. Each boundary retains 2^A*y=3^T*x+C and the original x.

The form known to follow from Collatz is eventual boundary descent with
no prescribed horizon: for every odd x>1 some finite j>=1 has B^j(x)<x.
If the orbit reaches 1, finitely many odd edges and therefore finitely
many finite blocks reach that absorbing endpoint. Conversely, eventual
boundary descent proves convergence by strong induction on x. This form
is equivalent to Collatz and is not asserted to be a weaker keystone.
D16 and the bounded absolute completion below are stronger sufficient
tests; their necessity is unknown. No uniform horizon is inferred from C.

The proposed absolute inequalities are

\[
W_j(h)\le W_0c_h^j,\qquad h\ge71,\quad1\le j\le32. \tag{AW}
\]

An end-to-end sufficient argument is:

1. Blocks are finite. Eventual strict boundary descent for every odd
   original implies convergence by strong induction.
2. The [[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_index|native first-block bound]] proves AW at j=1.
3. **[GAP: two blocks.]** The
   [[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_index|extreme-count tail]] and
   [[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|clock and first-projection payments]] leave the unchanged signed core.
   HIGH, OH or the original signed residue comparison would prove the
   absolute second-block bound. None is proved.
4. **[GAP: later populations.]** Establish the absolute bounds at
   3<=j<j_0(h), where j_0(h)=min{j:W_0*c_h^j<1}. These require native
   multiblock estimates. A proved second-block bound does not iterate itself.
5. **[GAP: TAIL.]** Prove E_(j_0(h))(h) is empty for every h>=71.
   Here j_0(71)=32 and j_0(h) tends to 21. Every survivor contributes
   at least one, so AW at a subunit allowance is precisely a pointwise
   exclusion, not merely a small average.
6. **[EXTERNAL PREMISE.]** Assuming ordinary convergence for all positive
   integers below 2^71, steps 1-5 prove Collatz. That finite premise is
   not verified here and gives no prescribed block horizon.

TAIL together with the finite premise implies Collatz. The reverse
implication is unknown: convergence alone is not known to supply this
height-dependent bounded horizon. No strictly weaker keystone claim is
made. The exact inequalities 2^70*7^32*29^2272<3^32*30^2272 and
2*29^32<30^32 imply W_0*c_h^32<1 throughout h>=71.

The [[theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_index|relative alternative NW32]] requires W_(j+1)<=c_h*W_j.
It remains open on h>=71. AW avoids imposing these particular relative
inequalities, but does not supply a proof of its own last-depth exclusion.

## Native relative failures and coalescence

A fresh complete census of all 33,554,432 odd sources of height 26 gives
E_11=E_12={95592191}, E_13 empty. The exact endpoints are
B^11(x)=117383321 and B^12(x)=112942633. Integer cross multiplication gives

\[
112942633>\left[\frac73(29/30)^{26}\right]^2 117383321.
\]

Thus the relative inequality at all heights is false. The whole-height
h>=71 conjecture is not refuted. The source's first boundary descent is 13.
The shared evidence freshly recompiles and runs the complete height-26
census before using its unique survivor; it does not read cached success.

The sources 12235060455 and 14500812391 each first descend at boundary 14.
Both have boundary 11 equal to 406500138511 and boundary 12 equal to
2819257528297. These exact native witnesses refute D13 and demonstrate
coalescence of distinct originals. They do not support treating the next
state or weight of each survivor as an independent draw.

The retained census observations cover heights 3 through 34. Selected
rows give the following counts. Only the separate height-26 replay is
required by the default reference-tail evidence. The other rows are
author-recorded observations with a reproducible generator; inspecting
their stored values is not a fresh completeness check.

| h | largest first descent | a maximizing source | N_11 | N_12 | N_13 |
|---|---:|---:|---:|---:|---:|
| 25 | 13 | 63728127 | 1 | 1 | 0 |
| 26 | 13 | 95592191 | 1 | 1 | 0 |
| 30 | 12 | 1102308831 | 9 | 0 | 0 |
| 32 | 13 | 6189322407 | 9 | 1 | 0 |
| 33 | 14 | 12235060455 | 10 | 2 | 2 |
| 34 | 14 | 19334416521 | 23 | 14 | 5 |

Here N_j=|E_j|. The exact N values use guarded unsigned 128-bit arithmetic;
the auxiliary stored W sums use long double and are diagnostics. The
optional `evidence/produce.py --kind census --height H` reruns a specified
height and compares its exact counts with the retained observation.
Large heights require dedicated machine time. The D15 witness
493122600554790303 still first descends at boundary 16; D16 remains open.

## Model forecasts are not native exclusions

One diagnostic law sets N_1 to a Poisson variable with mean
2^(h-1)*0.2*2^(-I*h), I=1-H_b(1/log2(3)), and independently thins later
populations with probabilities kappa_j*2^(-I*h). Its measured finite-height
factors are replaced by chosen constants at deeper depths, with independent
weights 1+Exp(3). Large-population normal or deterministic approximations
are computational conveniences of that model. Its output cannot assign
a probability to a native counterexample or prove a constant asymptotic
prefactor for actual trajectories.

A second diagnostic law retains eta=log2(1+U) and surplus s from the
original source. At H=floor(h+eta+s), it draws independent
t-1 distributed as Bin(H,1/2) and a nonnegative geometric o, then sets
s'=s+t*log2(3)-H-1-o and kills if s'<0. An importance tilt with
p=1/log2(3), exact likelihood ratios and systematic particle resampling
estimates this specified law. It uses floating clocks and is not a
rigorous enclosure or a native conditional law.

For four repetitions of 20,000 particles, the second model gives mean
log2(E[N_16]) approximately -9.986,-9.222,-5.265,-0.497,4.889,26.662,
73.687,170.906 at h=26,34,64,96,128,256,512,1024. Replicate standard
deviations range from about 0.04 to 1.67. Its unit-mean crossing is near
height 100, whereas choices in the constant-factor model put it much lower.
Neither forecast establishes the first height, existence or nonexistence
of a native D16 counterexample. The optional producer preserves both laws.

## A false coarse-cell premise and the remaining arithmetic task

The assertion that every coarse dyadic interval contains a first-block
survivor fails on an unbounded native family. For r>=1, x=4^r+1 has

\[
B(x)=\frac{3^r+1}{2^{v_2(3^r+1)}}<x,\quad
t=r,\quad A=2r+v_2(3^r+1).
\]

Before the last odd edge its states are 3^i*4^(r-i)+1. Proper valuations
are 2; the last is 2+v2(3^r+1), exactly the first clock crossing.
The interval [2^(2r),2^(2r)+2) contains this one odd source and no survivor.
Fixing low bits gives a residue class, not a contiguous interval. This
microscopic counterfamily does not rule out a useful macroscopic density
or transversality theorem; no such theorem is supplied here.

Likewise, finite merger frequencies do not prove a universal merger exponent
or exclude later native donors. The exact one-edge donor formula remains
valid: when an incoming valuation is an odd integer a>=3, its endpoint y is
2 mod3, and p=(2y-1)/3 is an odd predecessor. The guard 2y-1<3x pays
the original source. A uniform original-price later donor is still missing.

The retained merger census at h=14,18,22,24,26 counts M_j, the original
sources with neither boundary descent nor this one-edge opportunity
through block j. At h=26 the observed M_j/N_j for j=1 through 7 are
approximately 0.47,0.35,0.31,0.29,0.27,0.23,0.22. These are finite
statistics of the specified donor, with exact count observations and a
replay generator. They give no universal opportunity count or unchanged
asymptotic exponent, and they do not refute deeper native mergers.

The retained height-33 panel lists all 51 sources reported with first
descent at least 11. Their residues across small powers of two and three
show no single shared small-modulus class; this finite observation does
not refute an unspecified structural theorem. The panel and its complete
generator are retained as observations; its full height-33 completeness
is not rechecked by the default evidence run.

The remaining task is an arithmetic bound on actual source/carry
populations, or a direct exclusion of their deep tail. Sparse support,
model forecasts and isolated local counterexamples do not show that every
structured signed comparison is impossible.
