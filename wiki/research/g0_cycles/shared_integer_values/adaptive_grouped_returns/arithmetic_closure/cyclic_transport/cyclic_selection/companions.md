---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/companions
desc: "The affine companion equation admits literal targets but imposes no finite atlas or coefficient bound."
created: 2026-10-29T17:40:00Z
updated: 2026-10-29T17:40:00Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/companions

All statements are author-recorded. Use the source hypotheses and canonical
notation on [the owner page](_index.md). A binary word b has K ones and E
steps, with T_b(x)=(3^K x+C_b)/2^E.

## The exact companion criterion

For a nonconstant H(X)=alpha X+beta, coefficient comparison gives

    H P_w=T_b H  iff  alpha C+beta D=C_b.

If alpha,beta belong to Z[1/3] and the source is integral, D divides C
and is prime to 3. Clearing a power of 3 in this equality shows D divides
C_b, so the target fixed value C_b/D=H(C/D) is integral. It is positive
because K>0 and C_b>0. The specified parity word is literal at that value:
a first wrong parity introduces a negative 2-adic valuation, which every
subsequent branch makes more negative, contradicting the integral return.

For an ordinary source A>0: all-zero padding has fixed anchor 83/175.
Thus E<2K. A target consisting solely of the unit cycle 1,2 has ones/steps
ratio 1/2, so cannot have these totals. Its least odd period is at most K,
strictly below the original 2K. Alternatively explicit positive charts can
certify a value greater than two. This proves the strict-descent consumer,
conditional on supplying such a chart and literal target word.

For a positive rational source, put g=gcd(C,D), q=D/g. An
integral-coefficient chart exists for a prescribed target numerator iff
g divides C_b. Indeed choose

    lambda=(C_b/g)(C/g)^(-1) modulo q,
    mu=(C_b-lambda C)/D.

Choose a nonzero lift of lambda, adding a multiple of q when needed; for
q=1 choose any nonzero integer lift. Then H=lambda X+mu is nonconstant.
Conversely g divides every integer linear combination of C,D. This is a
criterion for one supplied target word, not a supplier of that word.

The equation imposes neither a uniform coefficient bound nor a fixed finite
atlas. Finite catalog failures do not refute an unbounded, multiple-state or
source-dependent construction.

## One chart's exact letters and large-letter locks

For U(X)=(301X-146)/81, put u=U(X). Direct conjugation gives

    U P_a U^(-1)(u)=[3^(a+4)u+447*3^a-454*2^a]/2^(a+8).

The self-loop letters of U are exactly {2,3,4}. The source cylinder for a
agrees with X=-1 through a+1 binary digits. The corresponding target starts
at U(-1)=-149/27 and has the exact itinerary

    -149/27, -70/9, -35/9, -16/3, -8/3, -4/3, -2/3, -1/3, 0,
    bits 10100001, then only zeros.

A self-loop needs precisely four zero bits. For a>=6 the first a+1 bits
already contain at least five. The remaining cases 0,1,5 fail direct
coefficient comparison; 2,3,4 are the retained exact identities. This is an
unbounded argument about this chart, not a universal chart classification.

There is also an exact equation for an eventual large-letter lock. Suppose
the target word is P 1^(a-c) S, where c=|P|+|S|-8 and P,S together contain
four zeros. Let o_S be the number of ones in S and set

    M=3^(o_S-c)(C_P+2^|P|),
    N=2^(|P|-c)(C_S-3^o_S).

Expanding its binary numerator and matching the coefficients of 3^a and 2^a
gives the exact conditions

    258 alpha=N+256M/81, beta=alpha-M/81.

They apply for a>=max(c,0). One must still impose alpha,beta in Z[1/3],
nonconstancy and positivity when claiming an admitted unit chart. For
H59=(59X+20)/27, P=110, S=0111001 and c=2 give
C_target=117*3^a+194*2^a. This verifies the large-letter identity directly;
it does not supply a compatible return across arbitrary intervening words.

## Exact transport restrictions and a finiteness counterexample

For aligned transport H'P_v=T_bH, slope comparison gives

    alpha'/alpha=3^(ones(b)-K_v).

With a different binary clock t it becomes
3^(ones(b)-K_v) 2^(E_v-t). Thus affine identities cannot change the
part of the slope ratio supported away from 2 and 3. Equality only at
one actual source value is a different operation and is not refuted by
this coefficient identity.

If v is repeated, X* is its fixed point, and O_n counts target odd steps
through n source laps, deterministic transport gives

    H_n(X)=alpha 3^(O_n-nK_v)(X-X*)+T^(nE_v)(H(X*)).

Consequently the chart orbit is finite exactly when the target is eventually
periodic with the same odd-step/binary-step ratio K_v/E_v. For the forward
implication, boundedness of the integer exponent forces zero drift around
its eventual period. For the reverse implication, both displayed terms are
then eventually periodic. This provides no joint finiteness theorem over
all possible source words.

A lower bound on the power of 3 in the slope is insufficient. On repeated
padding 0, X*=83/175 and H(X)=175X-84 maps X* to -1. The source has
four odd steps in eight binary steps, while the target -1 has eight odd
steps. The successive charts are exactly

    H_n(X)=175*3^(4n) X-83*3^(4n)-1.

Their slopes have unbounded positive powers of 3. This does not assert
reachability from any specified finite set of starting charts. An entropy
argument for a finite atlas still needs a finite set closed under every
allowed return, or a separate analytic bound. The adjacency matrix with
rows (3,1) and (3,0) for [the two-chart component](finite_letters.md) has growth
rate (3+sqrt(21))/2, but that is a fact about that graph alone.

The exact replay checks nine specified localized seeds on each of
01,001,011,02,002,012,0001. All 63 targets eventually repeat with the
matching ratio. The seeds are the coefficient pairs

    (472/81,52/81), (236/81,26/81), (59/27,20/27),
    (118/81,13/81), (290/81,80/81), (145/81,40/81),
    (371/81,161/81), (227/27,125/27), (454/81,223/81).

This supplies no joint finiteness theorem. Conversely, U on repeated
padding 5 has a rational target period of 4531 steps with 2253 ones,
different from 9/13. The ratio criterion proves that particular chart
orbit is infinite. A finite transport-closed graph containing U cannot
include every continuation over an alphabet containing 5. Source-dependent
choices of other components are outside this statement.

## Scope of external comparisons

A residue floor giving only 0<Lambda<=43N/1053 is compatible with the
published Rhin lower bound E^(-13.3) as N grows. A fixed residue floor
also supplies no contradiction from
[[../library/laurent_2008_two_logs_interpolation_ii/corollary_2|Laurent 2008, Corollary 2 and Table 1]].
For its admissible specialization (alpha_1,alpha_2)=(3,2),
(b_1,b_2)=(K,E), degree D=1, log(A_1)=log(3), log(A_2)=1,
the listed pairs satisfy C_2(m)m^2>=2520. Thus every lower bound
from that specialization is at most 3^(-2520), while 43N/1053 is
larger for every N>=1. Those inequalities alone exclude no N.
The source statement is consumed at its recorded statement-reading scope;
its proof and constant-table construction are not rederived here.
A source-specific cancellation, height or run estimate is still needed;
[the minimum-path analysis](minimum_paths.md) states precisely the
published Rhin premise used for its conditional polynomial height bound.

Lagarias's 1990 rational-cycle source, Section 3 and Table 3.1,
gives the forcing-43 odd cycle (1,23,7), with valuations (1,4,6).
It is not an exhaustive classification. That cycle is different from a
hypothetical dictionary source with block anchors 40X-3>=5237; eliminating
this one cycle does not eliminate all primitive forcing-43 cycles. Even
finiteness would not supply the needed list or bound. The source digest is
[[../library/lagarias_1990_rational_cycles/_index|Lagarias 1990]].

The exact replay retains this forcing-43 example and the signed/changed
forcing controls. No generic affine statement is used to exclude them.
