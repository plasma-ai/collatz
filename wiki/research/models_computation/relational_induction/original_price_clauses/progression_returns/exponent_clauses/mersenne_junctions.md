---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/mersenne_junctions
desc: "A uniform twelve-letter Mersenne junction and exact fixed-suffix charge obstructions, with larger-head payment still open."
created: 2026-10-29T15:57:23Z
updated: 2026-10-29T15:57:23Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/mersenne_junctions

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

## Successful repair beyond the bounded phases

The finite charge diagnostic below is not a convergence theorem.

A short meeting at N=2471 compiles into a genuine uniform clause. Define

    F = EOEEEOEOEEEO,       (A_F,C_F,D_F) = (81,2774,4096),
    G = EEEOOEOEOOEE,       (A_G,C_G,D_G) = (243,2936,4096).

For every positive integer z=2905 mod4096, both words are native and

    T_F(3z-1) = T_G(z-1) = (243z+2693)/4096.

The least joint-guard representative is (8714,2904), and both endpoints are 173. Shifting z by 4096 preserves both complete parity words. This proves the guard without numerical extrapolation.

Since the order of 3 modulo4096 is1024 and `3^422=2905 mod4096`, put z=3^(N-1). On

    N=423 mod1024, N>1,

M_N follows O^N to3^N-1, and the smaller original M_(N-1) follows O^(N-1) to z-1. Appending F and G proves the uniform co-orbit relation. For the actual source family the complete paths are

    n_b --F_a EE O^(N-1) F--> common endpoint, clock N+21;
    p=2^(N-1)-1 --O^(N-1) G--> common endpoint, clock N+11.

The payment is exact:

    n_b-p = [295*(2^(N-1)-1)-3c]/729 > 0

throughout these original families. No later state is repriced. Strong induction is called at the actual p<n_b.

The original exponent subfamilies closed are

    N=2471 mod248832  in the c=35 family,
    N=74151 mod248832 in the c=19 family.

All earlier return rules and prices are retained. This is an infinite-family clause with unbounded native O macros and a fixed twelve-letter junction; it is not just a sample merger. It lies outside the finite-phase obstruction because its target is after the moving ladder top followed by F. It restores a long ternary shadow through the companion top. A finite low-bit exponent condition is enough on this subfamily, so “every repair must inspect linearly many fresh digits” is not a supported conclusion.

The exact input collection `evidence/assets/suffix_words.json` retains eleven native word pairs, including longer examples, with their full exponent guards. The entry point checks their native words and zero affine defects. These are clauses on their own guards, not a complete cover.

## Exact failure of a complete Mersenne-only fixed-suffix bank

The finite test at N=527 is not merely a failure among the nearest64 heads. Here S_527 reaches1 after3880 shortcut steps,1921 of them odd. No S_K for1<=K<527 has the same first-arrival time. Thus there is no noncanonical meeting at equal post-ladder clocks with any smaller Mersenne exponent.

Canonical-cycle padding must also be tested: unequal first-arrival times do not exclude later equal-clock meetings at1 or2. The correct invariant for the fixed affine identity is

    Q_N = 2N + 2*o_N - t_N,

where t_N,o_N count the actual finite trajectory from S_N to its first1. Padding by a full1→2→1 cycle preserves Q.

Suppose fixed post-ladder words U,V give a native uniform identity with head M_(N-d), where d>0 is fixed. Equality of the coefficients of3^(N-d) forces

    |U|=|V|,   #O(V)-#O(U)=d.

Any literal meeting with these equalities, including a padded canonical-cycle meeting, therefore forces Q_N=Q_(N-d). Conversely, when both stopping certificates exist and the charges agree, padding to a common clock at1 constructs such a zero-defect identity. This is a classification conditional on the finite certificates, not a way of proving their existence.

The complete finite check gives

    Q_527=1016,
    Q_K !=1016 for every1<=K<527.

Therefore no fixed-offset, fixed-post-suffix uniform identity using an actual smaller Mersenne head covers the integer exponent527. `evidence/util/charges.py` computes the times and odd counts from the actual integers, with a cap that errors rather than classifying an uncompleted orbit. All its runs completed. Twelve of the thirteen target exponents <=3000 have earlier matching charges;527 is the exception in that finite set.

The witness is not a Collatz counterexample. S_527 and S_526 meet at8 at respective post-ladder clocks3877 and3939. That is a permitted unequal-clock, literal paid merger for this one original. It does not have zero affine defect and cannot be promoted to an identity on an infinite exponent class with those fixed words.

A first repair was to allow arbitrary cycle padding; the charge test rules it out for the same actual exponent. A second was to widen the initial long-O heads to

    H_N=q*2^(N-d)-1,

with fixed positive odd q and the original inequality `q/2^d<512/729`. Their long-O endpoints are q*3^(N-d)-1. Coefficient equality for fixed suffixes forces q=3^e and equal post clocks. Then H_N already co-orbits with M_(N-d+e), which is cheaper than H_N; payment forces d>e. Thus this enlargement supplies no new zero-defect class at527. Non-power-of-three q cannot satisfy the coefficient identity. This is an exact algebraic failure of that repair, not a search cutoff.

What survives is the unrestricted asynchronous mechanism: words or head structure may depend nontrivially on N, and arithmetic equality at one ordinary input need not be a fixed affine identity. The displayed unequal-clock merger is the first test for that distinction. A universal rule constructing such certificates and controlling their recursion is not proved here.


## Larger exponents with discounted predecessors

The smaller-Mersenne obstruction does not forbid a larger M_K having an ancestor below the original n_526. The required charge is still Q_K=1016. This alternative has a finite candidate list, without assuming convergence for all K.

Before a first arrival at1, an even step halves x and an odd step is at most2x. If the finite certificate for S_K has t steps and o odd steps, then

    1 <= (3^K-1)*2^(2o-t),
    4^K <= 2^Q_K*(3^K-1).

The ratio (3^K-1)/4^K decreases strictly for K>=2. Exact integer comparison first violates the necessary inequality for Q_K=1016 at K=2448. The complete check of 527<=K<2448 therefore gives all possible larger matching exponents:

    528, 541, 542, 543, 544, 551, 552, 559, 560.

The seed527 also matches. All ten finite certificates have first-arrival time3880. A hypothetical fixed-suffix join to the seed would itself give a finite certificate, so a nonconvergent K cannot evade this reduction by leaving Q_K undefined. `evidence/util/future_heads.py` checks the bound and the entire finite interval.

For even K, M_K is divisible by3, and every positive predecessor is obtained by doubling: no odd inverse is integral even after any number of doublings. These heads are all above n_526. Thus the only new incoming-head candidates are the actual integers M_541, M_543, M_551 and M_559.

The bounded inverse first test was run at those four roots and at M_527, then enlarged from a state ceiling16M_K to16384M_K, with at most128 odd inverse steps and200000 visited states. No paid head was found. The enlarged runs visited respectively9451,12562,7713,30184,14131 states in K-order527,541,543,551,559. The best visited predecessor at527 and551 is (8M_K-5)/9, obtained by OOE; at the other roots it is M_K itself. All exceed the unchanged original n_526.

The program `evidence/util/incoming_search.py` reproduces this bounded search miss, not a theorem that no discounted ancestor exists. The implementation coalesces repeated integer states and imposes an odd-depth bound; its emptied queue does not certify an unrestricted inverse tree. Its numerical ceiling is on the odd-predecessor states. No argument has been found that bounds every possible paid predecessor by these limits. **Standing: the charge-list reduction is proved; unrestricted payment at its four odd larger roots remains open.**
