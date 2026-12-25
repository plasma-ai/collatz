---
name: research/spine_potential/paid_excursion/primitive_rank/supplier_forms
desc: "Clock-free and clocked source suppliers, exact bit-exhaustion thresholds, and a bidirectional census test."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-12-24T10:51:36Z
---

# research/spine_potential/paid_excursion/primitive_rank/supplier_forms

***

The upper suppliers below remain open. Their finite tests are not a
necessity theorem for any particular method or a proof of L529.

## Removing the clock when a fixed-source bound is available

The [[theory/spine_potential/paid_excursion/L9001_bounded_coefficient_survivor_exclusion/_index|bounded-coefficient census]]
proves the following for every odd multiplier A>=3: a positive integer
orbit whose coefficient prefixes all stay at least one cannot have all
those coefficients bounded above by a constant M.

If such a bound held, the affine carry would put the first H distinct
states below X=O_(A,M,m)(H). A length q=floor(log_2 X) inverse
word has o=(log_A 2)q+O_(A,M)(1) odd letters and one endpoint class
modulo A^o. Each class contains O_(A,M)(1) states below X; the
number of words is at most O_(A,M)(2^(q h(log_A 2))). Since
h(log_A 2)<1 for odd A, this cannot hold H distinct states. Positivity,
ordinary integer height and one fixed original are used explicitly. The
lemma also holds for five, whose unbounded coefficient excursions it does
not exclude.

The [[theory/spine_potential/paid_excursion/L9002_clock_free_source_price/_index|clock-free supplier]] asks for constants
C>=1 and A>=1 such that lambda_u<=C(m+1)^A for every positive
original m and every time before its first coefficient dip. It would
give the bound M for each fixed m, so the census and the author-recorded
L6001 stopping/divergence bridge, which rests on L6000, would imply L529.
Necessity for L529, and whether this price is strictly stronger, are
unproved. In particular, no converse is assumed from eventual stopping.

[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) shows that the restriction to live times costs only a constant]]:
under the clock-free supplier, lambda_t(n)<=C C_1^A(n+1)^A for every n
and every t, with a fixed C_1<10^68 from L3924. So the supplier is
equivalent to the linear even-step floor at the constant 1-log_3 2, and
to a uniform bound T^t(n)+1<=C'(n+1)^gamma for some gamma. For gamma>=2
the exponents match as A=gamma-1.

[[theory/spine_potential/paid_excursion/L15002_uniform_prices_imply_clock_free_price/_index|L15002 (tier 0) derives this supplier from four other open prices]]:
L8989, L8995, L8996 and the rank price L9005 each imply the clock-free
supplier L9002. It derives none of the four from L9002.

## Original height and bit exhaustion

At every live time of the native-three map the exact shifted carry gives

    (m+1)lambda_u<=x_u+1<=(m+1+u)lambda_u
                            <=(m+1)(u+1)lambda_u.

These inequalities explain why a source price and a height price cannot
silently exchange a clock factor. If C>=1 and epsilon>=0, a failure of
lambda_u<=C(m+1)(u+1)^(1+epsilon) requires

    u>log(C(m+1))/log(3/2),

because lambda_u<=(3/2)^u. If K is the bit length of m and m>=4,
this is beyond the K original bits. More precisely,

    u-K>(log(2)/log(3/2)-1)(K-1)-1.

For the calibrated core supplier L8995, in the subcase
m+1=2^a d with gcd(d,6)=1, the analogous necessary threshold is
only u>a+log(C(d+1))/log(3/2), hence u>=K. It does not give an
additional fixed fraction of K after exhaustion: a long initial odd run
has already been paid by (3/2)^a.

These thresholds isolate where a future bound must use the literal
carry. They do not force eventual negative drift or equidistribution at
one fixed integer. There is no proved assertion here that every possible
arithmetic approach requires either of those properties.

## Exact checks and floating discovery

The evidence checks lambda_u<=(m+1)^2 at every live prefix, including
the full first dip, for originals 27,31,47,63 and 6631675. Their dip
times are respectively 59,56,54,54 and 222. A broader C scan through
2^24 originals is retained as an optional **floating discovery** tool,
not as an exact certificate for every inequality in that range.

For the smooth family m=2^n-1, the first n odd steps reach 3^n-1.
The original coefficient for a post-run prefix of length s and o odd
steps is (3/2)^n 3^o/2^s. A finite modular discovery scan uses
512 source bits, n from 64 to below 10^8, at most 500 post-run steps,
and an early cutoff eight natural-log units below its running score.
These stopping and floating choices do not certify an infinite tail or
all candidate exponents. The exact checker retains all live aligned
prefixes for 1<=n<64 and independently replays the selected near witness
n=18309,s=47,o=39 at its complete original admission. It does not
violate the calibrated C=1, exponent 41/40 source-core price.

All bounds here name the unchanged original. Neither 3^n-1 nor a
small modular representative is a free replacement source.

For the cofactor family, the
[[theory/spine_potential/paid_excursion/L9015_calibrated_cofactor_constant_lower_bound/_index|exact original witness]]
m=2^3988*407-1 at u=4084 has required calibrated constant between
28.977338 and 28.977339. This refutes C=1 in L8995, while leaving its
existential uniform constant open. That endpoint satisfies
lambda_u*2^600<m+1, so it does not refute the linear-source or clock-free
candidate at that original. The smooth endpoint above remains unchanged.

For any positive native-three cycle with lap coefficient ell<1,
minimum M and maximum X, an actual live segment to X can be selected
with source n+1 and terminal budget both at most (M+1)/ell. The
[[theory/spine_potential/paid_excursion/L9016_rank_price_cycle_envelope/_proof|finite-lap derivation]]
therefore gives L9002's conditional bound
X+1<=C[(M+1)/ell]^(A+1), and L8996's aligned bound
X+1<=(27/8)C[(M+1)/ell]^2 p^(41/40). Its separate use of L9005
and native integer unit counting removes the lap coefficient and period.
Under L9002,
[[theory/spine_potential/paid_excursion/L15001_clock_free_price_is_the_critical_floor/_index|L15001 (tier 0) gives an envelope without ell]]:
X+1<=(C_1^(A+1)C+1)(M+1)^(A+1), with its fixed constant C_1.
These are obligations on the suppliers, not proofs of them or of strictness.

## Bidirectional lattice census

A central state constrained by a past word of length k and o odd steps
lies in one class modulo 3^o. A future word of length ell fixes one
class modulo 2^ell. The CRT integer count below X is bounded by

    X/(3^o 2^ell)+1.

Under bounded coefficients, o=(log_3 2)k+O(1) and the future word
also has its odd count within O(1) of its critical proportion. Multiplying
the binomial word counts and retaining the +1 gives the same leading
entropy exponent as the one-sided census. The first exact finite test
uses k+ell=64 at the nine splits k=0,8,...,64; central splits improve
constants but retain a large boundary count. No pointwise height price
follows. A repair would have to exploit dependence between the **actual**
two words or cancel boundaries with a justified arithmetic mechanism;
treating them as independent density factors is insufficient.
