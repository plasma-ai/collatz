---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/cycle_lifts
desc: "Two parameterized original-priced closures obtained by lifting an unequal-clock seed through native canonical-cycle runs."
created: 2026-10-29T15:57:23Z
updated: 2026-10-29T17:12:11Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/cycle_lifts

***

Write T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. E and O denote these letters with their actual parity guards. A word P has affine data (3^j,C_P,2^L), where j is its odd count and L its length. Every parameter below is an ordinary integer.

For (c,b0)=(35,40) or (19,278), take b=b0 modulo486, b>=b0, and set

    N=b+1,  theta=1024/729,
    n_b=(1024*2^b-1024-3c)/729=(512*2^N-1024-3c)/729,
    M_N=2^N-1,  S_N=3^N-1,
    T_I=2^(N-I)*3^I-1,  0<=I<=N.

The originals are positive integers. For c=35 and19, respectively, the native words F_a are OOOOEOOO and OOOOOEOO. Their data are (2187,9c+2048,256). Substitution gives

    n_b --F_a EE--> T_1 --O^(N-1)--> S_N,
    M_N ------------------O^N-----> S_N.

The first path takes N+9 steps. Integer start and integer formal endpoint force all intermediate native guards: a wrong parity introduces a denominator2 that subsequent odd-numerator affine steps cannot cancel. The displayed paths therefore prove convergence equivalence between n_b and M_N; they do not make M_N an affordable induction call.

A useful actual smaller original is p=M_(N-1). Its price is always measured against n_b:

    n_b-p=[295*(2^(N-1)-1)-3c]/729>0.

It need not equal the genuine top-bit head. A native co-orbit certificate with p closes n_b by ordinary strong induction. Later values of either trajectory may exceed n_b and are never repriced.

The h below is a binary-valuation parameter, not the genuine top-bit head of n_b. All proofs on this page remain author-recorded.

## An exact unbounded run macro

Let F be the actual3877-letter native word from S_527 to8, and G the actual3939-letter word from S_526 to8. Their odd counts are1921 and1961. Define ordinary integers

    h >= 3940,       t > 0 odd,
    Delta = 243*2^h*t,
    N = 527+Delta,
    W = (3^Delta-1)/2^(h+2).

Then N=41 mod486, so the original is still

    n_b = (512*2^N-1129)/729,       b=N-1,
    p = 2^(N-1)-1 < n_b.

The new p is a separately justified smaller original, not the genuine top-bit head renamed. The full n_b source identity is retained. Its fixed native prefix OOOOEOOOEE has data (2187,2363,1024), takes n_b to3*2^(N-1)-1, and is followed by O^(N-1) to S_N at clock N+9. The head p follows O^(N-1) to S_(N-1) at clock N-1. Both paths are paths of actual positive integers.

The order of3 modulo powers of2 shows that F and G remain native at S_N and S_(N-1): Delta is divisible by more than the powers required by their full parity guards. Their exact endpoints are

    X = 8 + 3^2448 * 2^(h-3875) * W,
    Y = 8 + 3^2487 * 2^(h-3937) * W.

The elementary lifting identity gives v2(3^Delta-1)=h+2, so W is positive odd; also3 does not divide W. Take EEE on both paths. Write

    h-3940 = 2k+epsilon,       epsilon in {0,1}.

Both paths then take (OE)^k natively, using

    T_OE(1+4a) = 1+3a.

The source alone takes31 further OE cycles. This gives equal post-top clocks3942+2k=h+2-epsilon and the pair

    X' = 1 + 2^epsilon * V,
    Y' = 1 + 2^epsilon * 3^8 * V,
    V = 3^(2479+k) * W.

Every OE guard is explicit: each application consumes two remaining powers of2 from the coefficient of W. The final source-only31 cycles consume exactly the extra62 powers. This is a native parameterized macro, with k decreasing during the shared run, not a closed cyclic proof graph.

The source has not physically descended to its original price in this macro. For every i<=h+2,

    T^i(S_N) >= (3^N-1)/2^i > 2^N > n_b.

For example, N>=2(h+4) implies the strict middle inequality since (3/2)^N>2^(h+4); our Delta is far larger than this elementary bound. Thus physical descent cannot substitute for the relational junction.

`evidence/util/lift_macro.py` checks the literal F,G input, the exact affine formulas, modular native guards on five huge lifts, and a separate small-seed analogue at actual exponents67,131,771,515. The huge lifted integers are not expanded or numerically iterated. Their universal warrant is the displayed algebra and native run guards, supplemented by exact modular tests. **Standing: proved at author scope.**

## Why a bounded incoming-word repair is inadequate here

There is an exact positive-shadow restriction. Suppose X>1 and X=1 mod3^r. Let a nonempty incoming word P with j<=r odd letters have data (3^j,C,2^L), and suppose its predecessor at X is integral. Its formal predecessor at1 is also integral because the numerator difference2^L(X-1) is divisible by3^j. An integral final value of an inverse word gives all intermediate integer/native guards. Nonpositive integers cannot reach1 under this map, so that predecessor p(1) is a positive integer.

For j>0, C>0, and

    p(1)=(2^L-C)/3^j >= 1

forces2^L>3^j. For an all-even nonempty word this strict inequality also holds. Consequently

    p(X) = (2^L/3^j)*(X-1)+p(1) > X.

At X', the exact shadow length is r=2479+k. No incoming word with at most this many odd letters can pay, even against X' itself, much less against n_b. This supplies an unbounded lower bound for that specific repair at this endpoint. It says nothing about words after further source advances and is not a Theta(N) fresh-digit necessity claim.

It also does not obstruct two forward paths. The first symbolic test already finds

    EOOEE(1+v) = EEEEO(1+3v) = (9v+19)/32,
    v=5 mod32.

The native least representative is the pair(6,16), meeting at2. Thus extending the positive-shadow restriction into a prohibition of fixed forward junctions would be false. The same type of forward junction closes the guards below.

## Two native junctions close lifted original subfamilies

Set v=2^epsilon V. Two fixed word pairs have zero affine defect for (1+v,1+6561v).

For epsilon=0 use the60-letter pair

    U0 = EEOOEOEOOEOOOEOOOOEOEEOOOEOOEOOOOOOEEOOOOEEEOEOEOEEEOEEOOOEE
    V0 = EEOOEEEEEEOOOOEOEOOEOOOOEOOEEEOEOEOEEEOEEOEOOOEEEOEEEEEEOOEO.

Their data are

    U0: (3^35, 1644928789765064924, 2^60),
    V0: (3^27, 1694952709266579644, 2^60).

They are native on exactly the common parameter guard v=427 mod2^60, and

    U0(1+v) = V0(1+6561v)
            = (3^35*v + 1694960334864064631)/2^60.

The least representative(428,2801548) meets at20. Equal slopes and constants prove the identity; the complete guard follows from this representative and the unchanged parity words under shifts by2^60.

For epsilon=1 use the46-letter pair

    U1 = OOOEEOOOOOOEEOOEEOEOOOOEEOEEOOOOOOOOEOEOEEEEEE
    V1 = OOOEEOEOOOEEEEOOOEEOEEOEEEEEOEEOEOEOEEEOEOEEEO.

Their data are

    U1: (3^27, 41467144121555, 2^46),
    V1: (3^19, 49091579345075, 2^46).

The guard is v=1590 mod2^46, and the common endpoint is

    (3^27*v + 49092741606542)/2^46.

The least representative(1591,10431991) meets at173. These are two actual native suffix identities, not identities inferred from an unguarded equality at one integer. `evidence/util/closing_macro.py` reconstructs the selected words independently of the search output and checks their affine data and guards.

The parameter guards can be written entirely at the original source. Put

    alpha = 492697098003466215 mod2^60.

For h>=59, this is the stabilized odd residue of

    alpha_h = (3^(243*2^h)-1)/2^(h+2).

Indeed alpha_(h+1)=alpha_h+2^(h+1)*alpha_h^2. For h>=3940, the binomial expansion also gives

    W = alpha*t mod2^60.

Therefore the following are two nonempty, infinite closing families, with k any nonnegative integer:

    epsilon=0:
      h=3940+2k,
      t = 427*(alpha*3^(2479+k))^(-1) mod2^60;

    epsilon=1:
      h=3941+2k,
      t = 795*(alpha*3^(2479+k))^(-1) mod2^45.

Inverses are taken in the indicated finite odd-unit ring. The residues are odd, so every positive t in either class has precisely the required valuation. For k=0, least positive choices are respectively109900225687853207 and16979406500807. These explicit integers are first tests, not substitutes for the parameter proof.

The post-top joining clocks are4002+2k and3988+2k, respectively. The complete original source and paid-head clocks differ by10: add N+9 and N-1, respectively, to the common post-top clock. Payment remains

    n_b-p = [295*(2^(N-1)-1)-105]/729 > 0.

The entire post-top closure still precedes physical descent below n_b: the previous elementary bound extends to the extra60 or46 steps, using N>=2(h+64) or N>=2(h+49). Induction is called only at the actual p<n_b. Every run in each clause is finite; k controls the native run and does not purport to rank the uncovered search. **Standing: two complete original-priced clauses, proved at author scope.**

These clauses do not contradict the seed charge obstruction. N=527 itself is closed by its literal unequal-clock certificate. On the lifted families, the new final suffixes are not native at the unlifted seed, and their preceding run length grows with v2(N-527). No single fixed-suffix identity covering527 has been asserted.


## Controls and integrality

The construction uses the3x+1 carry at a pivotal native step. For x=1 mod4, the shortcut odd images under3x-1 and5x+1 are both odd. The E in the proposed OE cycle is therefore invalid for both controls. The3x+1 identity T_OE(1+4a)=1+3a cannot be imported into them. `evidence/util/closing_macro.py` tests this failure. The original m=3 disjoint-cycle controls remain unresolved by the calculus.

This is a failure of the specific OE word. It does not say that the control maps lack contracting positive cycle macros. The [centered-return controls](centered_returns.md) exhibit the native 5x+1 macro OOEEE with multiplier25/32 and retain its disjoint-cycle obstruction to total admission.

No2-adic point is an original here. The ordinary integers N,h,k,t determine the ordinary positive n_b,p,W. Modular computations certify parity guards for those integers. They do not supply a termination premise or replace a finite integer by its completion.


## Remaining construction

These two source-conditioned t guards close by actual induction at p<n_b. Their complements, smaller h and other original histories remain open. In particular the local k decrement proves finiteness of a displayed run; it does not rank a restart, a different guard or a replacement head.

A tested continuation propagates the remaining t classes through [asymmetric centered returns](centered_returns.md), retaining the original n_b and paid p and the full updated affine carry. The initial ternary valuation of W's coefficient is not invariant under those returns. Their conditional integer-decrease trace is sound; complete arithmetic admission is missing. Merely enlarging a finite word bank would not establish it. The larger-exponent incoming repair and its finite candidate reduction remain available in [the charge analysis](mersenne_junctions.md).
