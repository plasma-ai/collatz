---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport
title: "Arithmetic suppliers for exact positive transport"
desc: "Complete mixed decoding, full-source admission, all-height increasing-run occupation, finite-height balanced-pair occupation and the open positive residual."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# Arithmetic suppliers for exact positive transport

***

The target is convergence of every positive integer. Exact positive transport retains an atom of mass alpha_n=4/(n+1)^2 on each original in a fixed progression; bounded source reassignment covers every global integer. Restricted arithmetic suppliers control parts of the occupation. The full positive residual remains unestimated. All results below are author-recorded at tier 0.

## Complete sketch and its exact open links

1. Use the faithful killed burst quotient and the full-support summable source c(x)=rho(x)^(-2). Sublinear squared occupation or total occupation in c0 excludes every nonterminating integer by its persistent diagonal. The converses follow from termination and finite-source approximation. These are equivalences, not constructed estimates.
2. [[theory/models_computation/sparse_transport/L8061_marked_progression_full_transport/_index|L8061 transfers every global atom to P* at Q clock 23]] with finite constants M,B independent of the observation horizon. Every P* original enters the reserve-nine initial phase. There is no separately omitted class of other originals.
3. [[theory/models_computation/sparse_transport/L8060_mixed_renewal_source_diagonal/_index|L8060 decodes the complete mixed A/B paths and all finite source progressions]]. Their original-weight energy is exactly the surviving diagonal, and their nonleast lifts have a geometric all-tail bound. [GAP 1] The least-original survival limit is unknown. Enlarging the grammar does not eliminate that limit.
4. [[theory/models_computation/sparse_transport/L8062_repeated_block_source_budget/_index|L8062 bounds repeated blocks by unchanged original height]] and excludes the Thue-Morse reserve code. A switch can recharge a new block center, and general binary words need not contain the required long repetitions. This is a restricted source-height supplier.
5. [[theory/models_computation/sparse_transport/L8063_increasing_run_occupation_bound/_index|L8063 constructs O(log R) stopped occupation for the increasing-run code at every source height]]. Its full positive stopped occupation lies in ell1, and every original weight passes to an actual exit. This controls a nonperiodic grammar that escapes the repetition test.
6. [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064 handles arbitrary balanced pair choices through an explicit finite source ceiling]]. Binary coefficients yield evaluated nonvanishing and a finite recurrence argument, giving O((log R)^2) stopped cost for R<=2^64424509334. [GAP 2] The all-height arithmetic selector is unknown. Larger sources remain untouched at entry.
7. For either stopped grammar let G be its positive occupation and c_res its exit measure, including every untouched source. Then b*-c_res=(I-L)G and ||w_N(c)||_2<=M||w_N(c_res)||_2+B_res. [GAP 3] The full positive residual has no sublinear squared norm estimate or c0 occupation proof. This gap is C-equivalent; no strictly weaker keystone classification is asserted.

Here P* has least source 101188011517965070184929521047699451 and modulus 3*2^116. Every source keeps n,R=n+1,m=(3n+11)/4, its valuation guards and alpha_n. The path splitting includes the actual arrival time of every exit; positivity bounds it by the full exit occupation with all unequal-time mergers. A signed prefix correction never deletes the remaining positive atom.

The sources a(j,v)=2^-j v^-2 and c(j,v)=(2^j v)^-2 are distinct.
Each gives the qualitative convergence criterion, but the displayed global
admission theorem is for c. On P*, j=2 and alpha_n=4/R^2 equals a(2,v).
No global equality of the two source measures is used.

The residual in step 7 follows a grammar whose full stopped occupation G
is already summable. It includes every untouched source. The raw exits of
a possibly surviving grammar are different: a survivor never exits, and
its internal diagonal still needs an estimate. An injective infinite ray
with no exits has zero exit measure and linear internal energy. Thus the
exit estimate alone cannot replace both terms of the mixed-path split.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_propagation|The propagation and gluing construction extends finite-height stopping and identifies the remaining paid source-line escape problem]].

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|The contact-kernel construction gives a conditional all-width consumer for every terminal degree D>=w and an aligned two-filter saturation repair]].
Its native filter supply, aligned degree and independent coefficient prices
remain unproved. The exact full-kernel calculations retain every original
source cost and do not supply the residual estimate in step 7.

There is also an alternative to the summable correction used in step 7.
[[theory/models_computation/sparse_transport/L8092_simple_stopped_occupation/_index|L8092 proves that pointwise finite simple stopped paths already give sublinear squared stopped occupation for a summable source]].
With their actual positive exit measure b, the exact split gives
w_N(a)<=U_N+w_N(b). Thus pointwise extinction and the full exit occupation
estimate would suffice even without a finite first moment of stopping.
Both premises remain required; a possibly surviving internal ray is not
paid by its zero exit measure.

## Mixed decoding and the least atom

For a finite mixed word with reserves r_0,...,r_k and b B returns,

    Delta_w=3*2^(89+3 sum r_i+3k+5b),
    n=n_w+Delta_w*l, l>=0, 0<n_w<Delta_w.

The extra B states are 54w-5 and (81w-7)/2. Their valuations distinguish them from internal chain states and completed-chain exits; both recover w, then 16w-1=9^r t. Initial and later marker parities distinguish their unique ancestral sections. Thus all states, not just return sections, have a unique source and time in the stopped grammar.

For p=1,2, L8060 gives 0<=S_k^(p)-H_k^(p)<=C_p s_p theta_p^k, with theta_1=1025/264241152 and theta_2=1048577/72040001851883520. The nonleast contribution weighted by the phase length r+3 is also summable. The exact source diagonal and dominated convergence give

    lim_N ||U_N||_2^2/N
      =sum_(tau_n=infinity) alpha_n^2
      =lim_k S_k^(2)=lim_k H_k^(2).

The equality is proved; whether this common value is zero remains unknown. Every fixed surviving original eventually is the least representative of its cylinder. A density, dimension or omitted-tail argument cannot erase it.

## Arithmetic suppliers and unpaid exits

L8063 uses q=2^30/3^19 and t=2^63/3^40. Its explicit Pade error has exact valuation 45N^2+81N, while the cleared finite-polynomial height costs at most 31N^2+35N plus the fixed original height. This strict quadratic margin gives the finite original bound, with no identification of real and 2-adic infinite sums. The method is a direct derivation of the Tschakaloff construction discussed in [[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|the existing short-form and nonvanishing analysis]]; no external or unproved source theorem is imported.

L8064 writes a balanced pair as B y_next=A y+c_0+d epsilon, where A=3^40, B=2^63, d=3^19, c_0=8d+2^33, epsilon in {0,1}. An actual infinite code would have a negative rational 2-adic value with height below 2^102 R. Short forms of degree 2r and contact order 3r+1 have a polynomial norm bound. While ||Q||_1<B, their first nonzero remainder term cannot cancel. A rational recurrence of degree D with enough binary outputs stays binary forever: apply the alphabet polynomial x^2-x on the symmetric-square-plus-original state space of dimension D(D+3)/2. This yields the finite-prefix bound, not just an infinite-word exclusion. The norm ceiling is why the source ceiling is part of the theorem.

Neither grammar pays its mismatch. Four increasing-run blocks followed by reserve 32 yield a complete 646-bit original, companion and 187-state Q replay whose exit rank exceeds its unchanged R. Four pairs (9,10), again followed by 32, yield a complete 469-bit original and 127 Q states with no rank below R. Both exact witnesses are reconstructed from the retained arithmetic evidence. Arbitrarily many such finite blocks can be prescribed on changing originals; this does not refute source-dependent lifetime bounds.

Resetting the grammar at an exit spends the new section height. No proof sums those new costs against the unchanged original R. L8063's all-height bound, L8064's finite-height bound and L8060's nonleast summability are distinct inputs; none pays the full residual by itself.

## Exact limits of the proposed repairs

### What compatible finite words imply

Every fixed infinite reserve/type word gives nested binary classes with
unbounded moduli and hence a unique 2-adic parameter. Every finite prefix
has positive integer originals satisfying both prime guards, by L8060.
The infinite binary limit does not itself retain an independently imposed
ternary congruence as a continuity statement. For an actual original both
guards must still hold. Distinct words have distinct binary parameters.

Uncountability follows already by allowing only two reserves. The
pure-A dimension can also be justified at its precise binary-coding scope:
for a fixed initial reserve, a child of reserve s contracts by 2^(-3(s+1)).
The dimension is the root of

    sum_(s>=2) 2^(-3d(s+1))=1,
    x^3+x=1, x=2^(-3d).                             (6.1)

For d above this root, level covers have geometric total d-volume. For
the lower bound restrict to finitely many reserves 2,...,M, give cylinders
mass equal to their contraction to the corresponding finite-alphabet root,
and use the bounded contraction lengths and disjoint ultrametric cylinders
to bound the mass of every ball. Let M increase. This proves (6.1), not
the absence or presence of positive integer points.

The conclusion that these facts rule out EVERY finite-depth or 2-adic
method is unsupported. A precise counterexample to that generic inference
is the set of 2-adic expansions whose every even-position bit is one.
It is uncountable, and every finite prefix has positive integer lifts,
but it contains no nonnegative integer: its least length-2k prefix is
sum_(j<k)4^j, which tends to infinity. An integer-size bound on the
actual least representatives can separate the integers even in this setting.

This obstructs inference from prefix existence, cylinder measure or
dimension ALONE. It does not obstruct a quantitative least-representative
bound. L8062 and L8063 construct such bounds on specified native codes.

### The exact scope of raw-prefix approximation

For an actual literal prefix with t steps and q odd steps, write
2^t x_t=3^q n+c_t and rho_t=-c_t/3^q. Then

    |n-rho_t|_2=2^(-t-v2(x_t)),
    |n-rho_t|_2 / (1/(2^t x_t)) = oddpart(x_t).      (6.2)

This proves that THESE raw approximants cannot beat the indicated
elementary integer bound. It does not rule out other rational approximants,
several linear forms, grouping with a proved height saving, or every
Diophantine method. In the phase coordinates the reduced same-prefix
identity has ratio u_k; its unboundedness does not follow merely from
unbounded 8^r_k u_k. An assertion that u_k must be unbounded is unproved.
No assertion about all linear-forms or Subspace-Theorem methods is retained.

The compressed approximants in L8062 and L8063 have height depending on a
template or Padé degree instead of the full raw prefix. They lie outside the raw-prefix obstruction.

### Switching centers and sparse repetitions

An active one-letter center budget does not prevent recharge at a switch.
Construct a whole original with later reserves 9,10,10,...,10. At the
9-to-10 switch, the old centered valuation is exactly 57 before the
step and 27 after it. If k subsequent 10 phases are prescribed, the new
10-center valuation is at least 33k+30, although z+2 grows by less than
one bit at the switch. This is an unbounded actual-source counterfamily
to a no-recharge rule; it does not refute an initial-source-dependent bound.
The exact tests used k=2,4,8,16,32 and kept n,R,m throughout.

Nor does an arbitrary bounded alphabet force the repetition condition
89m-j to be unbounded. In

    9^1 10, 9^2 10, 9^3 10, ...                    (IR)

the gaps between 10s strictly increase. A square with two or more 10s
per copy would repeat an internal gap, which is impossible. A square
with one 10 per copy has period equal to one such gap; a square with no
10 lies inside a single run. In either case m=O(sqrt(j+1))+O(1).
Thus 89m-j is bounded above. Every finite prefix still has complete
positive originals. This refutes a grammar-only repetition supplier,
not the existence or absence of an integer with the infinite code (IR).
L8063 excludes that actual code by a different arithmetic construction.

### Coefficients and integral kernels

[[theory/models_computation/sparse_transport/L8066_bounded_norm_binary_contact_obstruction/_index|L8066 refutes a fixed denominator norm as a supplier for all binary words]]. For fixed H the proportion of length-(3r+1) prefixes admitting degree-2r contact with ||Q||_1<=H is at most (4r+3)^H 2^(-r). This gives infinite counterwords, but no positive original realizing any one such infinite word. The 25-bit finite witness has a complete original.

A second repair tried to obtain an odd first remainder coefficient from
linear algebra modulo 2 and then lift the denominator to an exact integral
kernel. The convolution matrix for the binary periodic prefix 011011...,
degree D=6 and contact indices 7,8,9, is

    [1 0 1 1 0 1 1]
    [1 1 0 1 1 0 1]
    [0 1 1 0 1 1 0].                             (14.1)

The vector (1,1,1,0,0,0,0) is in its kernel modulo 2. Its first three
columns have determinant 2. Because columns repeat with period three,
an integral kernel vector must have all three residue-class coordinate
sums zero. The displayed parity vector has all three sums odd; no integral
kernel vector reduces to it. This is an exact failure of the automatic
lifting step. The same ten-bit prefix was realized by the complete
positive original construction and replayed.

This does not rule out choosing a different parity class, using a saturated
integral kernel, or exploiting the original arithmetic. It also does not
claim that the periodic infinite code has a positive integer realizer.

[[theory/models_computation/sparse_transport/L8065_primitive_order_height_nonvanishing/_index|L8065 refutes generic primitive bounded-alphabet evaluated nonvanishing]]. At the same ratio q=B/A, the recurrence h_next=ceil(Ah/B), h_0=1, gives digits e=(-Ah) mod B and E(q)=-A in Q_2. A coprime degree-16 pair has formal order 25 and a 420-bit conservative order-height surplus while its evaluated remainder is zero. The larger digit alphabet is essential: this control does not refute the binary small-coefficient lemma. Removing common factors or finding one short lattice vector does not certify escape from the rational evaluation relation.

### The live arithmetic question

For each of three varying binary patterns (a fixed pseudorandom word,
Thue--Morse, and increasing runs), exact forms were built at
r=1,2,3,4,6,8,12,16. All 24 had a nonzero first remainder coefficient
of valuation at most 3, a positive arithmetic margin, and an explicitly
constructed complete original prefix. The nonzero integer form and its
valuation were checked on that very original, not on a free rational
seed. The largest source in the basic pair tests has 4,177 bits.

These tests leave a credible but unproved selector question: for a
fixed unresolved ORIGINAL continuation, can one find, at arbitrarily large
orders, a short integral-kernel vector outside its rational evaluation
relation, with enough order/height margin? A finite parity test alone
does not supply the lift; a generic bounded-coefficient statement is false;
and a fixed norm bound misses some binary words. A successful supplier
must use more of the binary alphabet and the unchanged original arithmetic.
No claim that this question is strictly weaker than C is made.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The source-dependent selection argument proves exact transfer under differencing and constructs positive-sign forms at arbitrarily large orders]]. Sign nonvanishing avoids the fixed coefficient ceiling, but the required coefficient growth bound remains open (L8071). The same-base enlarged-alphabet control forces exponential cone norms, and equal-slope two-word families have unbounded normalized digits. None supplies the full positive exit occupation. The live quantitative test is simultaneous short norm and relative denominator evaluation on the integral kernels of one fixed actual source, with every original guard and source height retained.

## Controls, integrality and evidence

Literal 3,+1 gives the translations 1/8 and 43/256, the two-prime marker signatures and the exact real/2-adic parameters. Positivity and integer endpoints are used in the compressed divisibility bound and the nonzero cleared linear forms. The finite recurrence proof uses exact rational equations and the binary identity x^2=x, not linear algebra modulo two.

Native 3x-1 cycles through 5 and 17,41 and 5x+1 cycles through 13 and 17,27 retain quadratic occupation for positive atoms; an infinite ray retains linear energy. None of the stopped grammar estimates asserts that these controls enter or remain in its literal 3,+1 language. The bounded-alphabet arithmetic control additionally prevents a false generic extension of the binary proof.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/_index|The retained exact evidence reconstructs all original witnesses, companions, clocks, Q paths and arithmetic forms]]. Infinite statements use the complete author proofs of L8060--L8066. The full residual estimate, all-height binary selector and least-source extinction remain open.
