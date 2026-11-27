---
name: theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_proof
desc: "Order words, signed clipping, separate identity lanes, and explicit floor transfer give the stated obstruction."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_proof

***

## Statement

Write the three counters as (a,b,c), with a the readout. The zero readout has
only its self argument. The one readout is a minimum over any two or all three
arguments. For each digit, each auxiliary row is a maximum over exactly one
auxiliary argument, and optionally the readout. The two auxiliary arguments
form a permutation of (b,c); thus the auxiliary permutation for each digit is
either the identity or the transposition. All enabled weights are arbitrary
finite reals. An outer max with zero is applied to each row. The initial vector
is any finite nonnegative vector.

No such maps give W(n)=floor(log2(n))+a(n) weakly decreasing on every actual
shortcut Collatz edge n>=2. The zero self guard >=-1 is not needed for this
exclusion. This covers 210 of the retained 385 labelled profiles: 180 have a
swapping auxiliary permutation, and 30 have two identity permutations and
readout minimum involving both auxiliaries. The other identity cases project
onto two counters and were not in the retained residual list.

The arithmetic premise is the author-recorded finite-integer
sandwich in [[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_proof|L5347, Section 1]]. No part of L5342 is used. The present
proof supplies the missing weighted estimates for this stated class only.

## 1. Notation and elementary word bounds

H_b is the unfloored map and G_b=max(0,H_b). Take B>=1 larger than every
absolute enabled weight. Both maps are monotone and nonexpansive in sup norm.
H is additively homogeneous. G obeys the upper translation inequality for a
nonnegative upward shift, and G(x-d*1)>=G(x)-d*1 for d>=0, wherever the displayed
formula is evaluated. G is well defined on all real vectors for this comparison.

Let F_b be the zero-weight map. A weighted product of length k differs from its
zero-weight counterpart on the same input by at most kB in sup norm. For G and
nonnegative inputs the zero-weight map is just the corresponding lattice map.
The spread of the whole vector increases by at most 2B in one step.

All probabilistic estimates below concern an independent fair binary sequence
and finite fixed starting vectors. They are used to determine expected rates of
sub/superadditive word envelopes, not to replace an ordinary integer orbit by
a random or 2-adic one. A fixed nonempty word has maximum absence length
O(log N) in the first N digits almost surely: test disjoint blocks, use the
geometric bound, then a summable union bound. An o(t) prefix error has maximum
over t<=N equal to o(N).

## 2. A low readout, even with unequal injections

First suppose an auxiliary transposition occurs. If the odd readout omits a,
it is min(b+u,c+v). After a one digit, a-min(b,c)<=2B. Zero digits increase that
excess by at most 2B per step.

If the odd readout includes a, the zero-weight readout never increases. A one
digit puts it below at least one auxiliary. A known bound a<=auxiliary is carried
along the auxiliary permutation; an auxiliary readout injection also preserves
that bound, since the old a is at least the new a. If the one permutation swaps,
11 therefore puts a below both auxiliaries. If only the zero permutation swaps,
101 does so. The finite Boolean check verifies these order words on all eight
Boolean inputs; lattice thresholding proves the assertion for all real inputs.

After a weighted order word of length k, a-min(b,c)<=2kB. Between occurrences,
the excess increases by at most 2B per step: the readout has its self argument
in the minimum, and each auxiliary retains an auxiliary argument in its maximum.
The same bounds hold with zero floors. Consequently

    E_N = max_(t<=N) (a_t-min(b_t,c_t))_+ = O(log N) + O(initial spread)

almost surely, for H and G. With two identity permutations and an odd minimum
involving both auxiliaries, the single word 1 gives exactly the same conclusion.

Unequal readout injections cannot be discarded without this step. At zero
weights, supports ((1,2,4),(3,5,2)) send (100,0,0) under digit one to (0,100,0):
the auxiliary spread jumps from zero to 100. The low-readout bound is what
repairs that false constant-band inference on actual fair trajectories.

## 3. The exact clipping inequality

Let D=b-c. Denote the two auxiliary self/permutation-edge weights for digit d
by u_d,v_d, and the permutation sign by sigma_d in {+1,-1}. Set e_d=u_d-v_d.
For an input with (a-min(b,c))_+<=E, direct comparison of the two maxima gives

    D' in conv({sigma_d D+e_d} union [-E-4B,E+4B]).                 (1)

Here conv is the closed interval spanned by its entries. This is not an
additive O(E) error at each step. To check (1), the permutation terms are
at least min(b,c)-B. Every extra readout term is at most min(b,c)+E+B. For
nonnegative inputs the floor zero has that same upper bound. If one permutation
term exceeds the other by more than E+4B, the larger output is unchanged and
the lower output can only move toward it; otherwise both outputs have difference
at most E+4B. The unfloored argument simply omits the zero terms.

Suppose at least one sigma is -1. Put epsilon_t=product_(j<=t) sigma_(digit_j),
Z_t=epsilon_t D_t, and S_t=sum_(j<=t) epsilon_j e_(digit_j). Equation (1) says
that Z_t lies between Z_(t-1)+(S_t-S_(t-1)) and a point of [-K_N,K_N], with
K_N=E_N+4B. Iterating upper and lower maxima/minima gives

    |D_N| <= |D_0|+K_N+2 max_(t<=N)|S_t|.                         (2)

If both digits swap, epsilon_t=(-1)^t and paired independent increments have
mean zero. If exactly one digit swaps, epsilon_t, t>=1, are independent fair
signs. Each increment is a bounded function of two consecutive signs and has
mean zero by simultaneous sign reversal. Splitting into even and odd indices
gives two ordinary independent-block strong laws. In either case S_N=o(N),
uniformly over prefixes after taking maxima. Equations (1)-(2) prove

    |b_N-c_N|=o(N)                                               (3)

for H and G, for every finite initial vector. There is no parameter bound,
generic-weight assumption, or discarded order-N translation.

The auxiliary system with all readout injections and floors removed is a
permuted pair of scalar walks. Its common rate is

    lambda=(u_0+v_0+u_1+v_1)/4.

Its coordinate sums are the ordinary digit-weight sum, and its coordinate
difference is the preceding centered signed sum. Its increments on every
interval [s,t] within [0,N] are lambda(t-s)+o(N), uniformly in s,t. One may
also obtain this from the exact permutation-product identity by subtracting
the appropriate scalar prefix value at s from that at t.

## 4. From synchronized auxiliaries to word envelopes

If the odd readout omits a, its value after a one digit is within B of the
previous auxiliary minimum. Auxiliary outputs are between the old minimum-B
and the old maximum+E_N+B. Together with (3), a one therefore makes the entire
spread o(N). The longest final run of zeros is O(log N), so the entire H and
G spreads are o(N).

If the odd readout includes a, let r=(r_0+r_1)/2 be the mean of the two readout
self weights. For H, a is bounded above by its scalar self walk; the auxiliaries
are bounded below by their permutation-only walks. If lambda>r, H eventually
has both auxiliaries linearly above a. All readout minima then choose the self
argument, so min H_(first N digits)(0)/N -> r. For G, the readout is bounded
above by the zero-reflected scalar self walk, whose rate is r_+=max(r,0).

If lambda<=r, the full H and G spreads are o(N). Indeed, (3) and Section 2
already bound a above the auxiliary minimum by o(N). During an excursion with
min(b,c)-a>4B, the readout follows its scalar self walk (with a possible floor)
and both auxiliaries follow the permutation-only walks. Auxiliary floors are
inactive in G because the auxiliaries then exceed 4B. At the last entrance to
such an excursion the whole spread is o(N), by (3) and the low-readout bound.
Uniform interval estimates give the final gap at most

    o(N)+(lambda-r)(N-s)+o(N)=o(N).

For G the reflected scalar readout dominates the unreflected walk, which is
the direction needed for this upper bound. This proves the assertion without
assuming a stationary phase chosen by the actual weighted trajectory.

For later use, the same two-counter argument applies to one readout a and one
auxiliary c with a zero self row, auxiliary self edges with optional a inputs,
and odd readout either c+weight or min(a+weight,c+weight). In the copy case,
11 bounds the whole spread independently of the input; in the self-min case,
the preceding r versus lambda_c excursion argument applies. If r>=lambda_c,
the two-counter H and G spreads are o(N).

## 5. Identity permutations: sorting the two lanes by their base rates

Now both auxiliary permutations are identities and the odd minimum involves
both auxiliaries. Write lambda_b=(u_0+u_1)/2 and lambda_c=(v_0+v_1)/2 and relabel
the auxiliaries so lambda_b>=lambda_c. The clipping inequality (1) now has
sigma=+1 and an uncentered scalar walk of mean lambda_b-lambda_c>=0. Its
negative interval excursions are o(N), uniformly. The lower half of the
clipping bound gives

    b_t >= c_t-o(N) uniformly for t<=N.                           (4)

The low-readout bound still holds. If the odd readout has its self argument
and r<lambda_c, both H auxiliaries eventually lie above a, so min H has rate r
and the scalar reflected walk bounds G's readout at rate r_+. This is already
the same scalar sandwich as in Section 4.

In the other cases, the low pair (a,c) has spread o(N), even in the full
three-counter system. Without an odd self argument this follows at each one
digit from (4), then between ones by bounded one-step spread growth. With a
self argument, r>=lambda_c. Whenever c-a exceeds the o(N) error in (4) plus
4B, both auxiliary caps are inactive at the readout, and the c injection from
a is inactive. The gap then follows lambda_c-r<=0, with uniform scalar interval
errors. At its last entrance the pair gap is o(N). This proves the assertion
by the same last-excursion estimate as in Section 4. At an entrance, a one-step
cap by b can drop a by at most the error in (4), plus the existing pair spread
and 2B; it cannot create an unaccounted order-N gap.

Remove b from the odd minimum to form the autonomous two-counter low system A.
Section 4 gives a common unfloored rate gamma and floored rate gamma_+ for A.
Its unfloored increments over all intervals in [0,N], when started from a
constant vector, equal gamma times the interval length plus o(N), uniformly.
This follows directly by sandwiching its prefix state at s between its minimum
and maximum constant vectors; its prefix spread is o(N).

If gamma<=lambda_b, the full low pair has the same rates as A. It is bounded
above by A. For a lower bound, let y_t be the autonomous A trajectory and let
z_t be the scalar base trajectory of b, using the corresponding floors or no
floors. The full b is at least z. On [0,N] put

    C_N=max(0, max_(one steps t<=N) {y_a(t)-z_b(t-1)-w_(1,0,b)}).

For H, gamma<=lambda_b implies C_N=o(N). For G, gamma_+<=lambda_b_+ gives the
same conclusion. Induction using monotonicity and the downward translation
inequality proves that the full low pair is at least y_t-C_N*1: the extra
b cap is above this lower comparison by definition of C_N. Thus both low
coordinates have rates gamma for H and gamma_+ for G. The full minimum for H
also has rate gamma, since b's base rate is at least gamma.

If gamma>lambda_b, the whole three-counter spread is o(N). The low-pair spread
is already o(N), and (4) leaves only a possible positive gap b-c. On a large
positive-gap excursion, b ignores a and follows its scalar self walk; the low
pair ignores b and follows A. At the last entrance all three coordinates are
within o(N). Homogeneity and the uniform A interval estimate give

    b_N-c_N <= o(N)+(lambda_b-gamma)(N-s)+o(N)=o(N).

For G, b's floor is inactive on this excursion and the low pair dominates its
unfloored A comparison, again giving the needed inequality. This proves the
common-spread alternative.

If both permutations are identities but the odd minimum involves only a and
one auxiliary, those two coordinates are an autonomous subsystem. Section 4
alone applies; the unselected auxiliary is irrelevant to the readout. In
this case all envelopes below are taken on this projected two-coordinate
system, not on the unused coordinate.

## 6. Floor transfer and the arithmetic contradiction

Here are the rate interfaces used above, to make the floor handling explicit.
For any unfloored topical system with spread o(N) under fair input, let

    U(w)=max H_w(0),    V(w)=min H_w(0).

U is subadditive, V superadditive, and both have absolute value at most B|w|.
Expected width o(N), by bounded convergence, identifies their common expected
rate gamma. Applying the ordinary strong law to disjoint blocks of any fixed
length gives the same almost-sure prefix rate gamma in every coordinate.

If the matching floored system also has spread o(N), its rate is gamma_+.
For the upper bound take the last k before N with min G_k<=B. At k+1,
max G_(k+1)<=2B+spread G_k. All later floors are inactive. Comparison with
the unfloored prefix trajectory gives

    max G_N <= 2B+spread G_k+max H_N-min H_(k+1)
             =gamma(N-k-1)+o(N)<=gamma_+ N+o(N).

If k=N the spread bound directly gives the upper estimate. The lower bound
uses G>=H and G>=0. All errors are uniform over k<=N. The same argument
proves the scalar reflected-walk rate used in the separated cases.

In every case proved above, there are word envelopes F^+,F^- with F^+
subadditive and F^- superadditive, linearly bounded, and a finite initial
constant C such that

    L(n)+max(0,F^-(b(n))) <= W(n) <= L(n)+C+F^+(b(n)),

and their expected rates are theta_+ and theta for some real theta.
In the common-spread cases take F^+=max G_w(0), F^-=min H_w(0). In the
separated-self cases take the scalar reflected upper envelope and the full
unfloored minimum. In the identity-lane capped case use the autonomous low
pair's floored maximum above and the full unfloored minimum below.

L5347 Section 1 constructs actual positive integer Collatz segments with fair
binary endpoints and length ratio tending to q=2 log2(3)/(1+log2(3))>1. Its
block estimates apply to these envelopes and would require

    1+theta_+ >= q(1+max(theta,0)),

which is impossible. Hence at least one actual Collatz edge increases W.
This is an exclusion of the stated interpretation format, not an unbounded
native orbit, and not a proof or refutation of L529.

## 7. Controls and retained gap

All weights -1 and initial state (3,3,3) give W(n)=max(3,L(n)) in every support
pattern above. This value is constant on the native 3x-1 cycle 5,7,10 and the
native 5x+1 cycle 1,3,8,4,2. It fails the actual 3x+1 edge 15->23. The format
and the proof do not mistake those bounded control cycles for divergence.
The arithmetic consumer uses its specific positive 3x+1 finite segments;
the random-word estimates are not statements about an actual orbit's digits.

The original 87-comparison formula remains UNKNOWN where the solver timed out;
this universal exclusion does not establish the truth value of that finite
formula. It rules out completing its models to universal certificates on these
210 supports. The 175 other retained profiles are not covered: 91 have an
auxiliary row lacking any auxiliary argument, 36 fail the low-readout order
word test, and 48 have auxiliary inputs at the zero readout. These exact
conditions identify where this proof stops. No general RSC, all-counter TCB,
or finite real/algebraic interpretation barrier has been proved.
