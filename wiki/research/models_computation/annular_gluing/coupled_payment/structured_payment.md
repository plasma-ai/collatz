---
name: research/models_computation/annular_gluing/coupled_payment/structured_payment
title: "Structured excursions, weighted carry and the unpaid clock"
desc: "Parameterized finite-excursion payments, a horizon-independent expanding-body carry bound, and exact open source-clock and overlap obligations."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T12:12:59Z
---

# Structured excursions, weighted carry and the unpaid clock

***

The target is termination of every positive integer. The new supply is a
cubic price for structured finite descents; the missing supply is still
an all-prefix bank on one actual original, including censored paths.
All proofs here are author-recorded and all numerical ranges are bounded
unless an explicit reduction below extends them.

## Full conditional argument

Keep one actual odd original m. Put 2^A_t n_t=3^t m+C_t,
x_t=2^A_t/3^t, E_t=C_t/3^t and j(n)=floor(log2 n).
For a local first-descent excursion from p to q at time sigma, write
its local coefficient x, carry E and drop d=p-q.

1. **Held:** [[theory/models_computation/annular_gluing/L9283_coupled_net_reserve/_index|L9283 lifts a solvent integer net reserve]] to compatible positive odd comparison centers and exactly matched liabilities. Pair resultants supply no extra income. This is a consumer, not a supplied reserve.
2. **Held conditionally:** [[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_index|L9288 consumes CP at each finite descent]], where CP is p^3-xq^3>=p sigma. It pays all internal prefixes, height and terminal liability at the actual scale lambda. Consecutive qualifying descents use one initial 4m^3 bank, with H_t=4m^3-t-8(j(n_t)-j(m)); neither m nor lambda is reset.
3. **Held restricted suppliers:** [[theory/models_computation/annular_gluing/L9296_simple_excursion_price/_index|few-block and single-rise payment]] and [[theory/models_computation/annular_gluing/L9299_five_run_price/_index|five expanding runs followed by a falling tail]] prove CP on their full parameterized classes. The latter also proves E<=2d-1, without bounds on lengths, repeats or valuations.
4. **[GAP F]:** [[theory/models_computation/annular_gluing/L9292_finite_cubic_price/_index|CP for arbitrary finite excursions]] remains open. [[theory/models_computation/annular_gluing/L9300_weighted_endpoint_carry/_index|WC, E<=2d-1]], is a tested repair; a sufficient duration bound is separate. No finite-only statement asserts that descent exists.
5. **[GAP C]:** [[theory/models_computation/annular_gluing/L9289_censored_cubic_price/_index|CCP]] must pay p^3-x_t min(p,n_t)^3>=pt at every prefix through first descent, or every finite prefix of an infinite excursion. Before descent it says x_t<=1-t/p^2, forcing descent before p^2. The [[theory/models_computation/annular_gluing/L9295_adaptive_cubic_horizon/_index|adaptive horizon]] pays through min(sigma,h(p)); its missing native crossing bound tau<=h(p) remains open.
6. **Held conditional conclusion:** with an all-prefix supplier, L9283 gives finite signed-debit payment, t+8j(n_t)<B(m), and bounded raw liabilities across censored charts, unfinished climbs, cycles and terminal endpoints. Then t is bounded and descent on positive odd integers proves termination; even starts reduce to odd starts. Existence of some finite B(m) is C-equivalent, not a strict keystone. None of the particular quantitative suppliers is asserted equivalent to C.

The quadratic supplier L9287 still pays qualifying nonfixed repeated mildly
contracting words; its fresh/expanding coverage gap remains. The stopped-core
supplier L9291 still pays MC/MCT endpoint liabilities; its general renewal
gap remains. The [[research/models_computation/annular_gluing/coupled_payment/return_interactions|quadratic and carry-defect analysis]] and [[research/models_computation/annular_gluing/coupled_payment/stopped_payment|stopped-payment analysis]] retain their exact hypotheses and failures.

## What the joint burst charge supplies

An expanding burst w=1^(ell-1),b has ell>=2, b>=2,
alpha=3^ell, B=2^(ell-1+b)<alpha and C=alpha-2^ell. Define
c=C/(alpha-B) and r=B/alpha. The rational c is an affine parameter;
it is not a comparison-center selection or a substituted source.
A repeated run at actual coefficient x_start contributes

    Delta E=c(x_start-x_end).

For two runs, E=c_1(1-u_1)+u_1 c_2(1-u_2). Omitting u_1
would optimize the second run independently of its actual original.
[[theory/models_computation/annular_gluing/L9298_burst_carry_packing/_index|Packing the disjoint coefficient intervals]]
proves E<=(74+gamma*p)/(1-gamma), gamma<2^-40, for any finite
number of complete expanding bursts. In particular E<75 for p<=2^31.
This controls affine mass liability, without a unit-time payment.

[[theory/models_computation/annular_gluing/L9297_burst_source_clock/_index|The repeated-run source clock]]
uses 2B^k dividing the positive integer (alpha-B)p+C. It bounds
kell by (9/4)log2(p+1), and transports the actual next source bound.
For at most five runs this gives ell<=40log2(p+1) and
sigma<=435log2(p+1)+3 after a falling tail. The
[[theory/models_computation/annular_gluing/L9299_five_run_price/_proof|five-run price proof]]
combines those estimates with the published Rhin input: it excludes
p>=2^512 and uses exact coefficient rectangles to shrink the remaining
possible WC failures through 913387962284, 1888705265 and 601607.
The last range is covered by the native check below 2^20.

Only Rhin's published 1987 Proposition, page 160, display (7), is imported:
|u_0+u_1 ln2+u_2 ln3|>=H^(-133/10), H=max(|u_1|,|u_2|)>=2.
Its [[../library/rhin_1987_pade_effective_measures/proposition|source record]]
remains claims checked, proof not verified. No asymptotic exponent with an
unspecified threshold enters the argument.

## A sharper single-period subcase

The five-run theorem includes (12)^k followed by any falling tail, but
this subcase has a useful independent close-drop argument. Let u=(8/9)^k.
Native compatibility gives 2*8^k dividing p+5, and E_body=5(1-u).
On the tail, E<=5+x-6u. Immediately before descent,
v<=1+6(1-u)/(p-1), so E_sigma<19/3+8/(p-1)<7 for p>=15.
The only smaller compatible source, 11, descends to 5 with E=23/27.
The body duration is 2k, and

    n_body-1=(9/8)^k(p+5)-6<(9/8)^k(p+5).

After k+3 falling steps the excess above 1 is less than
(27/32)^k(27/64)(p+5)<p-1 for p>=11. Hence sigma<=3k+3<=p.

A drop d=2 would imply 0<ln x<9/(p-2), with x<2 and A<=2sigma.
For k>=2, A<=9k; p>=2*8^k-5 gives

    (9k)^(-133/10)<=ln x<6/8^k.

Rhin gives the left bound. The exact comparisons
8^640>6^10(9*64)^133 and 65^133<8*64^133 exclude every k>=64.
For 1<=k<64, write s for the tail length. Enumerate 1<=s<=k+3,
t=2k+s, A=ceil(log2(3^t)), subject to A>=3k+2s and

    (2^A-3^t)(2*8^k-7)<9*3^t.

Only (k,s)=(1,1),(1,2),(2,1) remain. Each forces all tail
valuations to be 2 and would require p=87/5, 357/47, 831/13,
respectively. None is integral. Thus d>=4 and E<7<=2d-1, proving
WC and CP on this subcase. The retained certificate checks every residual
case and the two infinite-tail inequalities.

## Failures that determine the next link

Constant carry bounds do not extend through arbitrary burst changes.
At 71 to 61, sigma=32,A=51,
E=5795355226319417/1853020188851841>3.
At 63 to 61, E=48215861999407177/16677181699666569>2,
refuting the stronger E<=d. A native E>7 example has word
(1^6 5)^10 2^3 and

    p=100465341014600136021099063866456447,
    q=81731291244757971556624205542986979,
    sigma=73, A=116,
    E=530000574538264509907163370289080163
      /67585198634817523235520443624317923.

WC and CP still hold there. Thus the endpoint-dependent repair survives
these failures. Its native first test covers every odd p<2^24; there
is no failure, but arbitrary words remain open.

Reusing the expanding-body interval packing after a falling segment is
false on one actual original. For p=27 the valuations through time 10 are

    1,2,1,1,1,1,2,2,1,2.

The first two expanding bursts end at time 7. The fall at time 8 raises x;
the fresh 12 burst occupies an interval already charged:

    x_7=512/2187<x_10=16384/59049<x_8=2048/6561<1.

If V_+ and V_- are the positive and negative variations of the single-step
coefficient, then exactly V_-=1-x_t+V_+, while
E_t<=V_-+V_+=1-x_t+2V_+. At valuation 1 the negative variation
equals Delta E=x/3; at valuation >=2 the positive variation is at
least that amount. This accounts for overlap but supplies no finite
bound on its multiplicity or its clock cost. That finite original-dependent
supplier remains **[GAP O]**.

The best specified single-body continuation is
[[theory/models_computation/annular_gluing/L9301_expanding_body_clock/_index|GSC3]]:
2^T<=(p+1)^3 for every finite initial expanding body. The smaller
coefficients 2 and 9/4 fail at p=63,T=15. Coefficient 3 passes all
33554431 odd originals below 2^26 and the thirty complete-original
fixtures. Its required input is a native least-source bound through fresh
bursts: the repeated-run divisibility does not remain one fixed modulus
after a change. The proposed extension must retain exact carried affine
charges. It is **[GAP S]**, unrefuted by the stated first tests. Even a
proof would leave GAP O and the censored-path obligation.

The horizon continuation has a separate failure. H holds on positive
rationals too, including the native 3631-cycle with original
beta_3631/(2^5755-3^3631)>2^20 and h=2965. Distinct pre-descent
states satisfy sum(1/n_i^2)<1/[2(p-1)], by integrating x^-2 over
disjoint intervals [n_i-1,n_i+1]. But native late top-coefficient
prefixes at (p,t)=(7,3),(31,34),(47,33) satisfy that same bound.
It does not exclude them: even its single-term bound gives
x_t<(p+E_t)/sqrt(2(p-1))>1 already at E_t=0. Before coefficient
crossing, writing d_t=floor(log2(3^t))-A_t yields the exact residual
2^-d_t*(2^floor(log2(3^t))/3^t)<=1-t/p^2. A failure with
t<=p^2/2 requires d_t=0, but later failures may occupy lower levels.
This identity supplies no uniform native loss. Neither the reciprocal-square
estimate nor reversing horizon quantifiers closes the least-source gap.

## Integrality, controls and evidence scope

The [[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|source-clock repair analysis]] retains exact failures of a post-exhaustion allowance, all-prefix periodic comparisons and precision-based payment. Its mixed 12/1122 construction pays a stopped path under a separate source-clock premise; the finite mixed theorem does not close GSC3 or the post-exit continuation gap.

The positive rational word (12)^7 2^3 has p=141723075/1015513,
q=p-2 and E=440179919/129140163>3; it fails WC. The actual
integer source divisibility and n>=2^ell-1 used above exclude that
substitution. Separate least CRT originals test separate families and
cannot supply successive exchanges of one orbit.

After k laps of the native 3n-1 cycles through 5 and 17, unsigned
carry equals 5[1-(8/9)^k] and 17[1-(2048/2187)^k], respectively.
These bounded quantities do not pay unbounded unit time. The source
clock's positive dividend becomes zero at the control cycle. The native
5n+1 lap coefficient is 128/125, and valuation 2 need not be falling.
The four lap defects remain 4,2224,-36,-48. Native-five jumps are not
assumed skip-free. The first CCP control failures occur at times
16,266,3,3, respectively.

All necessary inputs and checks are retained in the
[[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]].
The same-bank test checks every prefix, including terminal 1, of 27,41,
n_k=(2^(6k+2)-13)/9 for 1<=k<=24, and the retained 112 residues
-19/11 modulo 2^d for d=8,16,32,64. Each uses the same original
4m^3 bank throughout. These are finite tests of successive exchanges;
no path-coverage conclusion is inferred from them.
