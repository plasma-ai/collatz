---
name: research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/fixed_odd_images
desc: "Complete fixed-odd-part decisions, clearing corrections and the precise local rank obstruction."
tags: []
sources: []
created: 2026-10-29T04:23:05Z
updated: 2026-10-29T04:23:05Z
---

# research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/closed_source_images/fixed_odd_images

***

Let C=r+QZ be the complete ordinary class of a finite window and I=[l,H]
its paid root interval. If P(C) is contained in NZ and sup_I |P|<N, then
P vanishes on C intersect I. This elementary spacing assertion is correct.
For a nonzero degree-d polynomial it also gives at most d compatible roots.
For affine F,Fplus with 2Fplus=F+2O, O=x_p-x_q, joint strictness forces
every compatible integer in I to be a root of O. For distinct lifted phases
O is nonconstant, so there is at most one such integer. These are local-zero
statements, not assertions that that integer is consistent with the full
primitive source.

### A strict pair on an inhabited interval

For the primitive minimum-rooted word (1,2,2,2,2,2),

    D=1319, S=1805,
    I=[729/1319,4096/1319], C=1+6Z.

The preceding odd label is y=(4X-1)/3. The literal phase difference and
its next shift are

    F=X-y=(1-X)/3,       Fplus=(1-X)/2.

Their complete class divisors are 2 and 3, respectively, and both normalized
endpoint bounds equal

    2777/7914 < 1.

Yet C intersect I is {1}. At the stated source the forms have values -162/1319 and -243/1319
at the source. Their common zero identifies two distinct primitive phases,
which primitivity excludes independently of an evaluation of S/D. This is
exactly the exception allowed by the local zero-set assertion. It refutes the headline that every
certificate is decided solely by class emptiness, and the proposed inference
that the source-conditioned nonvanishing repair has been defeated.
It does not refute the local vanishing lemma or prove uniform selection.

The sufficiently long-window statement remains correct. Since gcd(D,6)=1,
the complete class is Dm congruent to S modulo Q. When
Q>D(H-l), a compatible integer in I must equal S/D. Thus unrestricted
class-emptiness certificates are equivalent to nonintegrality. This is a
sufficient precision threshold, not a necessary cost or a method-impossibility
theorem. A genuinely useful new operation or estimate can still prove an
equivalent formulation. No strictly weaker K is asserted here.

The unrestricted two-form construction's two-form sufficiency construction also needs a minor qualification:
if one adjacent O-value is zero, the corresponding zero polynomial cannot be
assigned divisor zero under the definition N>=1. Assign it any positive
divisor and use the other, nonzero form. Both O-values cannot vanish because
O is a nonconstant affine polynomial.

### Literal clearing changes the complete class

For q coprime to six,

    C_q = q*r + QZ,             q*C = q*r + q*QZ.

The latter is a proper sublattice of the former when q>1. Homogeneity gives
the scaling identity on q*C, not a scaled complete integer class. In the
19/5 example with the two future rows,

    C=3+4Z, P(X)=X-3, gcd P(C)=4.

After literal clearing by five,

    C_5=3+4Z, P_h(X,5)=X-15, gcd P_h(C_5,5)=4.

The divisor 20 holds on the smaller sublattice 15+20Z only. At the actual
cleared source 19 the form equals 4 and has native norm one. The real bound
scales while the native complete divisor need not gain anything. Accordingly
The assertion that clearing simply rescales both P and its complete N is
not a valid complete-class argument. The spacing lemma itself still applies
after recomputing the correct class and divisor. Its number-field version,
with actual algebraic integrality and the product over all embeddings paid,
is likewise only a zero statement; it supplies no whole-method obstruction.

## Complete even-flow decisions and broader repair

Use adjacent class points m_-<l<H<m_+=m_-+Q and let
t=(X-m_-)/Q. A class-integral affine form is represented exactly by
f=(F(m_-),F(m_+)) in Z^2. Its full integer divisor is gcd(f_-,f_+),
and its complete native divisor is the two-three part of that gcd.
Endpoint evaluation is f_-(1-t)+f_+t. This retains the complete window,
not merely the displayed graph precision.

### Modified 306-state source: uncapped decision

The even image has one nonzero generator e. For each odd pair the full family
is f=f0+k*e, k in Z. Each of the eight determinants

    W=f0_-*e_+ - f0_+*e_-

is nonzero. If a=2^u3^v divides both coordinates of f, then a divides W.
There are therefore finitely many possible native a. For each, solve the two
congruences in k exactly and intersect the resulting progression with

    -a < f0(t_l)+k*e(t_l) < a,
    -a < f0(t_H)+k*e(t_H) < a.

Open endpoints are retained, including when an endpoint slope is zero. The
uncapped enumeration gives candidate counts

    0,1,1,2,0,0,0,0.

No single progression contains more than one candidate. For every surviving
k the shift's own complete native divisor and paid endpoint values are
recomputed. Every candidate fails joint strictness. The bounded discovery implementation's
100000 cap is therefore irrelevant on this input, but was not a justification
for a general exact solver. The determinant-zero rank-one case and arbitrary
rank-two nonexistence were not decided by that algorithm and are not claimed
here. Zero-form exceptions are absent from these enumerated candidates.

Full window: [-222,65], 270 bits in Q. The individual first form is strict
for the pairs [16,25], [17,26], and two candidates on [18,48]; the shifted form
fails in each case. The actual determinant, congruence intervals, coefficients
k, divisors and exact bounds are retained in `evidence/output/rank_one.json`.

### Long first source: actual coefficient witness

For odd pair [-604,-507] the affine even image has rank two and an exact member
has complete native divisors

    102036672, 1811939328.

Its normalized bounds are below 0.467 and 0.019. The selected circulation has
29 nonzero edge coefficients; their maximum has 12066 bits and their l1 sum
12068 bits. These costs are not replaced by a small graph rank or a floating
near-cancellation. The full window is [-629,24], with 639 bits in Q.

`evidence/output/rank_two_witness.json` contains every coefficient and row, not just a
success flag. `replay_witnesses.py` reconstructs the rows from the original
word, verifies both vertex balances, the two prescribed odd coefficients,
both complete divisors, both strict endpoint bounds and joint nonvanishing.
It also checks the literal changed-forcing clearing: the native divisors stay
the same, the height grows by q, and both nonzero cleared values have native
norm at least one. No conclusion that the first unsuccessful tested pair has
no solution is retained.

### Successful broader combinations are still a repair

The original broader family was rerun, with all source endpoints and windows:

| Source | l1 | Raw bound, rounded upward |
| --- | ---: | ---: |
| Original306 | 4 | 0.780399 |
| Modified306 | 14 | 0.179924 |
| Third306 | 6 | 0.012502 |
| Long-first | 6 | 0.100874 |
| Long-third | 12 | 0.187313 |

Long-first also retains its paid primitive-content gain of 13. The third
source has two independent strict forms. These finite successes are not
converted into a source-coverage theorem. In particular the modified306
failure only concerns its prescribed odd-pair/even-flow family.

The 31 native/cleared controls, including all 18 interleavings and offset
5077565, give 3170 adapted forms, 6340 complete-divisor checks and 6333 nonzero
ordinary forms of native norm at least one. Six first forms are zero while
their shifts are nonzero. The native 3x-1 example M=12,F=60,O=-8,Fplus=22 is
not repaired by pretending that its shift retains the three-part.

## Finite divisor geometry and the local counterexample

Use consecutive class-point coordinates t, paid endpoints t_l,t_h and
epsilon=t_h-t_l. For the prescribed odd difference O, set
Z=(|O(t_l)|+|O(t_h)|)/epsilon and
E=max(|O(t_l)|,|O(t_h)|)/gcd(O(0),O(1)). Formula (DG1) in
[[theory/g0_cycles/L2993_fixed_odd_divisor_geometry/_proof|the divisor-bound proof]]
is a<2*kappa*Z and b<kappa*Z, with kappa=(mu-1)/2.

The prescribed graphs have 2,8,4,1588,1 odd pairs. E<1 occurs only for
three pairs on third306, each with E<0.018616; their full gcd is already
native. All other pairs have E>=1. The largest bit lengths of ceil(Z)
are 57,293,290,669,94 respectively. For the retained positive long-first
pair [-604,-507], ceil(Z) has 654 bits and both actual divisors satisfy
(DG1). This is a complete finite reduction, not an assertion that every
remaining divisor pair on every long-source odd pair was enumerated.

The capped predecessor really can miss a point.

For

    f_0=(1300000,0), u=(1,-2), v=(0,10000000),
    box=(-1000000,1000000)^2,

the old radius-six method reports no point, while the exact method returns
(800001,999998). The short direction intersects a corner far from its
closest point to the box center. The new method agrees with independent
triangular-basis enumeration on 2500 small cases, and handles an additional
10^60-scale anisotropic negative case.

For the previously unsuccessful long-first odd pair [-604,-598], the same
first 200 divisor pairs still fail, all before a coefficient-box call is
needed. That failure is not attributed to the radius cap and is not a
decision on every pair below (DG1). The positive long-first witness also
passes the exact box routine. The divisor inequalities are checked on
24947 constructed jointly strict instances, with native multipliers three
and five.

### Rank two and an empty class interval are insufficient in the fixed-odd-part native problem

There is a small complete local counterexample. Take C=19+4Z,
I=[97/5,113/5], x_0=X and x_1=(3X+1)/2. Both labels are odd on C;
O=x_1-x_0=(X+1)/2 gives endpoint vector o=(10,12).
The paid t interval is [1/10,9/10] and contains no point of C.
Allow the entire even affine image f in 2Z^2, with f_plus=f/2+o.
Here Z=55/2 and E=59/10. The parallel case is impossible, and all
192 native divisor pairs a<55,b<55/2 fail the exact congruence/strip test.

Full nonnative divisors would permit f=(-20,0), f_plus=(0,12), with
divisors 20 and 12; the first native divisor is only four. Thus affine
rank and class emptiness alone do not decide the **native fixed-odd-part**
problem. This is an actual ordinary local row model and an abstract full
affine image, not a claim to realize a rank-two circulation graph on that
two-row window, and not an ordinary closed countercycle. It does not
contradict the homogeneous repair in the linked shifted-image note, which allows the odd
part to change.

The universal divisor bound and exact affine-box decision are proved in
[[theory/g0_cycles/L2993_fixed_odd_divisor_geometry/_index|L2993, which turns these fixed-input searches into finite exact decisions]].
The nonvanishing implication for the prescribed two odd phases is supplied by
[[theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_index|L2991's shifted-form identity]].
The homogeneous repair in [[theory/g0_cycles/L2992_native_saturation_affine_selector/_index|L2992]] changes the odd part and
therefore does not contradict the fixed-odd-part negative decisions.
