---
name: research/moving_height_block_potential/native_phase
desc: |
  Exact source intervals, count-compressed references and signed Fourier factors for the open native two-block core.
tags: []
sources: []
created: 2026-10-29T00:50:00Z
updated: 2026-10-29T03:45:52Z
---

# research/moving_height_block_potential/native_phase

***

The target is the native CORE2 inequality in the
[[research/moving_height_block_potential/weighted_population|weighted convergence sketch]].
The fixed original is never reset at a block boundary. The
[[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|clock and first-projection reduction]]
pays two unbounded parts of this construction and leaves the signed
high-conductor estimate HIGH open. The exact native/reference distinction
is essential: no finite reference comparison proves a native mixing law.

Let E_2(h) be the odd originals in [2^h,2^(h+1)) whose first two
actual boundaries are at least the original. Put W_0=2^(h-1),
epsilon=2^-44, rho=29/30, lambda=(1+sqrt(3))/(2sqrt(2)).

## Full-carry original intervals

A leaf is a pair of finite valuation words with its two moving clocks,
first-boundary height, and both original-source survival guards. Equivalently,
build its shortcut parity path, including the odd terminal parity.
Write T,A,C for the composite affine data:

    z(s)=(3^T s+C)/2^A,   a=sqrt(3^T/2^A).

Use s only as a variable original; no boundary resets it. The original
height interval, the first endpoint's exact dyadic height, and both
inequalities B(s)>=s and B^2(s)>=s cut out an interval I. Upper endpoints
can be closed: equality must not be discarded. The exact native congruence
is

    s=r mod M, M=2^(A+1),
    r=(2^A-C)*3^(-T) mod M.

Define

    N_l = #(I_l intersect (r_l+M_l Z)),
    v_l = length(I_l)/M_l,
    eta_l=N_l-v_l.

The first block already has A_1>h, so N_l<=1. A singleton closed interval
can have N_l=1 and v_l=0; the construction keeps it. Complete leaves give

    Q_2(h)=sum_l a_l N_l,
    V_2(h)=sum_l a_l v_l,
    Q_2(h)-V_2(h)=sum_l a_l eta_l.                     (phase)

Q_2 is the native homogeneous weight on exactly the full-carry E_2 set,
not on a homogeneous replacement of that set. V_2 is an explicitly
defined real-volume reference. It is not the native count and is not
assumed to approximate it.

The construction is equivalent to the two-word CRT formula in the
weighted_population page: it composes the two congruences back into the
original coordinate. The relative endpoint and carry data are not lost.
Every native source contributes its actual unique path. There is no
choice of a new rational lift between blocks.

## The continuous reference

Let lambda=(1+sqrt(3))/(2sqrt(2)) and

    a0=sqrt(3)/(2sqrt(2)-1),   a0^2<9/10.

Then, for every h>=1,

    V_2(h) <= W_0(h) a0^2 lambda^(2h).                 (volume)

More generally the analogous surviving J-word volume is at most
W_0(a0 lambda^h)^J. This is a theorem about the stated volume reference,
not a theorem about native survivor weights.

Proof: choose an original s with density ds/2 in its height interval;
its total mass is W_0=2^(h-1). Give each subsequent shortcut bit its fair
independent value, keeping the prescribed odd initial bit. A complete
word with valuation sum A has probability 2^-A, so its contribution is
exactly ds/2^(A+1), the displayed cell volume. In this reference only,
the valuations are independent geometric variables. Stopping just above
an integer clock H gives t=1+Bin(H,1/2) and A=H+1+R, with independent
Pr(R=r)=2^(-r-1). Consequently

    E sqrt(3^t/2^A)=a0 lambda^H.

After a surviving boundary its actual real endpoint is still >=s>=2^h,
so its next height H is at least h. Removing survival indicators only
increases the nonnegative conditional half-moment. Condition successively
on the preceding reference words and integrate. This proves (volume),
with no statement of native conditional independence.

A sufficient open input for the full-carry construction is
Q_core<=3V_2 for h>=71 (PH3), with the original core restriction from
the weighted sketch. Since full-carry W_core<(1+epsilon)Q_core,
the reference bound would pay CORE2 if PH3 held. Its cellwise
strengthening and reflected-cell repair have
[[research/moving_height_block_potential/local_phase_failures|exact high-height counterexamples]].

## Signed splitting before common intervals

For a common original interval I, split a class r mod M into its two
classes modulo 2M. Label them by the next actual shortcut parity b,
using the current affine carry. Put eta_b=N_b-length(I)/(2M). Then

    eta_0+eta_1=eta_parent,
    psi=eta_1-eta_0=N_1-N_0 in {-1,0,1}.

The homogeneous weights change by 1/sqrt(2) or sqrt(3)/sqrt(2).
Hence their exact signed-error transfer is

    a0_child*eta_0+a1_child*eta_1
      = a_parent [lambda*eta_parent+kappa*psi],
    kappa=(sqrt(3)-1)/(2sqrt(2)).                       (split)

Here a0_child is a child weight, distinct from the reference constant a0.
The parity labels, and hence the sign of psi, depend on the actual
source/carry phase. These data change under the rearrangements used in
the arbitrary-rearrangement certificate class. Interval cuts imposed by a new height or survival guard give
additional boundary terms: (split) applies to a common interval only.
Those terms must be retained, not assigned fresh random signs.

This formulation asks one to bound the positive aggregate of
the signed split terms and the exact guard-cut terms over the core by the
PH3 budget. It avoids paying one independent +1 error for every formal
word pair. It is not yet an estimate of that aggregate. The exact missing
input is its uniform bound as h varies, including carry-dependent cuts;
no orthogonality, sign balance or native fresh-bit law has been proved.

## Count-compressed reference computation

This is a construction improvement, not a native estimate. For the
full-carry reference of the full-carry construction, use normalized original s=2^h v,
v in [1,2). For fixed first t,A put r1=3^t/2^A. The possible and
certain intervals for a surviving first endpoint height H>=h are

    upper: [max(1,2^(H-h)/(r1(1+epsilon))),
            min(2,2^(H+1-h)/r1)],
    lower: [max(1,2^(H-h)/r1),
            min(2,2^(H+1-h)/(r1(1+epsilon)))].

The upper uses r1(1+epsilon)>=1, and the lower uses r1>=1. For the
second count u,D, lower survival follows from r1*3^u/2^D>=1;
upper survival requires r1*3^u/2^D*(1+epsilon)^2>=1. The sharp
carry proof also applies to these positive real formal starts: its
clock, magnitude and original-survival inequalities did not require
integer values. Hence these are rigorous volume brackets.

Multiply their lengths by binom(h,t-1)binom(H,u-1), weight
sqrt(3^(t+u)/2^(A+D)), and probability 2^(-A-D). For fixed total
odd-count parity and total-valuation parity the radical is one of
1,sqrt(2),sqrt(3),sqrt(6) times a rational number. The sum over D
of each parity is geometric with ratio 1/8. Thus four rational
coefficients compute the brackets using polynomially many count groups.
For Vhat use exactly (common-I) and the relaxed guards; both coefficient
arrays then coincide, leaving only the certified radical enclosure.

The count-compressed checker implements this formula. For the original V_2/W_0,
the h=71 bracket is [0.0021108629523283935,
0.0021108629523287465]; its width is about 1.7e-13 relative.
For the exact common-interval Vhat/W_0 the values are approximately:

| h | Vhat/W_0 |
| --- | --- |
| 71 | 0.0021108629523285726 |
| 75 | 0.0017086937026167856 |
| 90 | 0.0005598325729413147 |
| 102 | 0.00025701035264258257 |
| 128 | 0.000038950479902006214 |

The checker produces exact rational coefficients and 112-bit enclosures;
these decimals are not the certificates. An independent full word tree
at h=3,...,8 has an overlapping certified interval in every case.
The separate high-height native samples
remain diagnostics without a confidence or unseen-tail bound; their
closeness to the reference is not used in a proof.

## Exact Fourier factors

For one count group, write the composite odd positions as

    p0=0; 1<=p1<...<p_(t-1)<=h;
    p_t=A; p_(t+j)=A+q_j, 1<=q1<...<q_(u-1)<=H.

All inverse powers below are taken modulo M=2^(E+1), E=A+D.
The affine congruence is exactly

    r=2^E 3^(-K) - sum_(i=0)^(K-1) 2^p_i 3^(-i-1) mod M.

Define the exponential sum

    G_(n,k)(ell) = sum_(1<=p1<...<pk<=n)
      exp[-2*pi*i*ell*sum_(j=1)^k 2^p_j 3^(-j-1)/M].

The word-pair residue sum P(ell)=sum_words exp(2*pi*i*ell*r/M)
factors exactly as

    P(ell) = exp[2*pi*i*ell*(2^E3^(-K)-3^(-1)-2^A3^(-t-1))/M]
                G_(h,t-1)(ell)
                G_(H,u-1)(ell*2^A3^(-t)).             (factors)

No carry average was taken. Its ordered sums produce these phases.
The core's first families can be split without losing the product:
absence of position h gives G_(h-1,t-1); presence gives
exp(-2*pi*i*ell*2^h3^(-t)/M) G_(h-1,t-2).
The finite DP for G is

    dp(i,p)=dp(i,p-1)
       +exp(-2*pi*i_complex*ell*2^p3^(-i-1)/M)*dp(i-1,p-1),

with dp(0,p)=1. The two uses of i in this display are distinguished:
the index i is an integer, while i_complex is sqrt(-1).

The exact residue-convolution first test checks count groups
(h,t,A,H,u,D)=(3,3,4,4,4,5), (5,4,6,6,5,7), and
(8,6,9,9,8,10), with 12,150,2016 distinct residues respectively.
Direct composite-carry residues equal the factor convolutions exactly.
The complex DP is separately checked against those sums. At the specified
height-75/90 actual sources it is only a floating diagnostic; no
high-height cancellation bound is certified by it.

## Resonances and the open high-conductor estimate

For A>=2 and ell=M/4, every second factor is constant. A first word
has r=1 mod4 when position 1 is absent and r=3 mod4 when it is present.
Therefore the normalized Fourier sum is exactly

    P(M/4)/#words = i_complex * (1-2(t-1)/h).

Its absolute value need not decay with h. For the actual height-75
count group (t,A,H,u,D)=(50,78,76,48,77) it is 23/75; for
height 90, group (59,91,93,60,94), it is 13/45. The parity character
at M/2 has absolute value one. A universal small supremum for all
nonzero characters is therefore FALSE. This does not bound a signed
interval pairing from below, nor does it close the Fourier route.

The exact first-block projection in L9782 includes these resonances.
It writes Qhat_core=Lhat_core+Rhat_core and proves
Lhat_core<(3/2)W_0 lambda^(2h). The precise remaining input is

    Rhat_core(h)<=(6/5)W_0 rho^(2h), every h>=71.         (HIGH)

Together with the paid actual clock exceptions, HIGH would prove
W_core<W_0*c_h^2/2. The high-odd-count tail is already paid. The resulting
absolute two-block bound still would not give the relative NW32
inequality, including its j=1 case. That later continuation and the
explicit ordinary finite convergence base remain separate obligations.
Neither HIGH nor NW32 has been shown necessary for Collatz; no strictly
weaker keystone classification is asserted.

An alternative sufficient input is Qhat_core<=3Vhat_all. The common
intervals have reference bound Vhat_all<=W_0*a0^2*lambda^(2h), so
(27/10)(1+epsilon)+49/2304<49/18 also proves that implication.
This input is open and is not asserted equivalent to HIGH.

The exact common-interval construction and original core split were
checked completely at heights 3 through 8; both the proposed core
residual budget and the full-inventory budget pass there. In particular
the core residuals at heights 4,6,8 are approximately 1.2642088844,
6.5708965569,-5.0311760813. All comparisons use rational radical
enclosures. These heights lie below the proposed theorem range and
certify the implementation only. Full signed residual estimates were
not substituted for the core restriction.

**Remaining link.** Bound the weighted interval pairing of characters
whose conductor exceeds the first-word modulus 2^(A+1), across exact
count groups and the two original core families. Retaining signed phases
is necessary for this attempted estimate: summing all leaf errors in
absolute value already exceeds its intended budget at height 4, while
per-cell phase and sign-pair repairs have exact high-height failures.
The factor construction and native first projection survive their first
tests; no uniform aggregate high-conductor bound has been proved.

**Verification.** All statements here are author-recorded at their
explicit scopes. The [evidence](../../theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/_index.md)
uses exact integers and Fractions for obligations; floating complex
samples are diagnostics only. No independent review or convergence proof.

The [[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_index|native reveal reduction]] writes this same guarded HIGH residual as a finite sum of actual reveal increments, preserving both first-word families. Its alternative OH inequality would imply CORE2 with the existing constants. The [[research/moving_height_block_potential/source_carry_phase/reveal|whole-population construction]] retains the local and reflected failures; neither aggregate estimate is proved.
