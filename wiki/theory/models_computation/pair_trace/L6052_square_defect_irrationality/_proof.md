---
name: theory/models_computation/pair_trace/L6052_square_defect_irrationality/_proof
desc: "A computable square-defect dense word has bounded repetition margin but an irrational 2-adic realizer, by an explicit classical Pad\u00e9 construction."
tags: []
sources: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-27T23:58:00Z
---

# theory/models_computation/pair_trace/L6052_square_defect_irrationality/_proof

Let T be the positive shortcut three-map. A binary word has a
unique 2-adic parity realizer because each finite word determines one
residue modulo its length's power of two. For t>=0 and ell>=1, let m>=ell
be any length over which the word agrees with its period-ell prefix at t.
Write o for that prefix's odd count and O_t for the earlier odd count;
MARGIN=m-o log2(3)-O_t log2(3)+t. Write lambda=log2(3).

## The square-defect word and its margin

Attempted implication: perhaps an ordinary computable dense word, or a word
with only a vanishing density of departures from a periodic template, must
have the repetitions required by the orbit-point bound. Neither word-level premise suffices.

At block indices i=0,1,2,... choose B=1110 exactly when i=j^2 for a
positive integer j, and choose A=110 otherwise. Call the resulting word W.
It is computable, nonperiodic, and has only O(sqrt H) B blocks among its
first H blocks. The starts of the marker 111 are exactly

    p_j = 3j^2+j-1,  p_(j+1)-p_j = 6j+4.           (4)

The consecutive marker gaps are strictly increasing. If two shifted
substrings of W agree and contain two complete consecutive markers, the
same marker gap occurs at both locations, forcing the shift to be zero.

For a repetition of period ell > 0 beginning at t, write m=ell+k. Its
overlap gives W[t:t+k]=W[t+ell:t+ell+k]. Let j be the first index with
p_j >= t. The overlap cannot include both complete markers p_j and
p_(j+1), so

    k <= p_(j+1)+2-t <= 12j+3,
    t >= 3j^2-5j+2.                                (5)

For any dense word, grouping triples gives
O_t >= 2t/3-2 and o >= 2ell/3-2. Write g_0=2 lambda/3-1.
Then

    MARGIN <= k - g_0(t+ell) + 4 lambda.

Use g_0 > 1/20, certified by 3^40 > 2^63, in (5), and ell >= 1:

    MARGIN < (-3j^2+245j+57)/20 + 4 lambda < 260.     (6)

The integer quadratic has maximum 5059 at j=41, and lambda < 8/5.
This proves the all-time bound, rather than extrapolating one from a
census. W is not asserted uniformly recurrent; the gaps between its B
markers are unbounded. It is a formal 2-adic word, not an ordinary positive
integer counterexample. Its fixed-integer exclusion is proved below by a
different arithmetic mechanism; the general fixed-integer supplier stays open.

### The sparse word has an exact arithmetic interface

In the existing coordinate x=36q-5, the two dense blocks have maps

    A: q -> 9q/8,
    B: q -> (27q-1)/16.

Their inverse translations give the 2-adic realizer

    q_* = sum_(j>=1) 2^(3j^2+j-1) / 3^(2j^2+j+2)
        = (1/18) sum_(j>=1) (8/9)^(j^2) (2/3)^j.    (7)

After the B at block index j^2, the actual length and count are

    t_j = 3j^2+j+3,  O_j = 2j^2+j+2.

Writing the first j summands as a_j/3^O_j, the original binary guard in
the integral entrance coordinate is

    2^t_j | 3^O_j q - a_j.                         (8)

This coordinate keeps the next dense entrance integral too: in the
original x coordinate its finite condition is the displayed block prefix
followed by the next two odd symbols. The original block prefix alone
would only require 2^(t_j-2) to divide that q-numerator. The infinite
word has those next two odd symbols at every cut, so (8) is the correct
necessary full condition for the proposed infinite integer realizer.

For the corresponding original word carry C_j,

    C_j = 5*3^O_j - 5*2^t_j - 36 a_j.

These identities were checked exactly for j=1,...,12, including agreement
with the original binary residues through those two next odd symbols.
A fixed positive integer realizer would require the same rational q=(x+5)/36 in every guard. The infinite entrance conditions additionally force q to be a 2-adic integer; no ordinary-integral assertion about q is needed for the irrationality proof. Reading a least residue at
each j is not that assertion. The real sum and the 2-adic sum in (7) must
not be equated; L6047 already refutes the unrestricted forward bridge.

Ordinary truncation does not exclude such q. Its denominator has logarithm
O_j lambda ~ 2 lambda j^2, while the next binary accuracy has leading term
3j^2. The coefficient 2 lambda-3 is positive, so the elementary
size-versus-divisibility estimate loses exponentially. This is the exact
failed arithmetic step, not a claim that every rational approximation
method fails.

The Padé repair of these failed direct truncations succeeds on this
instance, as follows. It keeps both the denominator prime and exact
nonvanishing after 2-adic evaluation.

### A complete Padé exclusion of the square-defect word

Put r=8/9, z=2/3 and

    f(X)=sum_(j>=0) r^(j^2) X^j,
    q_*=(f(z)-1)/18.

For each n>=1 define a polynomial B_n and coefficients b_j by

    B_n(T)=prod_(i=n+1)^(2n) (1-r^(2i) T),
    b_j=r^(-j^2) [T^j]B_n(T),
    Q_n(X)=sum_(j=0)^n b_j X^j.

Let P_n be the degree-at-most-n truncation of Q_n f. For k>=n the
coefficient of X^k in Q_n f has the exact product expression

    c_k=r^(k^2) B_n(r^(-2k))
       =r^(k^2) prod_(i=n+1)^(2n) (1-r^(2i-2k)).   (14)

It vanishes for n+1<=k<=2n. For k>=2n+1, rewriting the negative
powers gives

    c_k=(-1)^n r^[(k-n)^2+2n^2+n]
                   prod_(i=n+1)^(2n) (1-r^(2(k-i))).

Every factor in the last product is a 2-adic unit. Consequently

    v2(c_k z^k)=3[(k-n)^2+2n^2+n]+k.

These valuations strictly increase for k>=2n+1. The evaluated
remainder is therefore nonzero with its exact first-term valuation:

    v2(Q_n(z) f(z)-P_n(z))=9n^2+11n+4.             (15)

Also Q_n(z) is a 2-adic unit. This is the nonvanishing certificate;
nonvanishing as a formal power series alone would not suffice.

Denominator clearing must include all coefficients. Each b_j is an
integer polynomial in r whose least exponent is 2nj+j and whose
greatest is 4nj-2j^2+j. The term b_j r^((k-j)^2), k<=n,
has greatest exponent at most 2n^2+n too. Hence

    U_n=3^(4n^2+3n) P_n(z),
    V_n=3^(4n^2+3n) Q_n(z)

are integers. For real sizes use only these finite rational polynomials,
not an equality of the real and 2-adic values of f. The coefficient bound
|b_j| <= binom(n,j) r^((2n+1)j) gives

    |Q_n(z)| <= (5/3)^n,
    |P_n(z)| <= 3(5/3)^n,
    |V_n| <= 5^n 3^(4n^2+2n),
    |U_n| <= 3*5^n 3^(4n^2+2n).                    (16)

Suppose f(z)=A/B in Q_2 with integers A,B and B odd. By (15),
the integer A V_n-B U_n is nonzero and has valuation 9n^2+11n+4.
By (16), its absolute value is at most

    (|A|+3|B|) 5^n 3^(4n^2+2n).

This contradicts the nonzero-integer size bound for large n, since

    3^4 < 2^9.

Thus f(z), q_*, and x_*=36q_*-5 are irrational in Q_2. A finite
parity shift or a finite earlier head is an invertible rational-affine
map on the realizer, so every eventual shift or finite-prefix variant
of W also has irrational realizer. No ordinary positive integer has
this dense tail. This proves an exclusion where the ORB margin is
bounded, rather than assuming such margin must grow.

The local evidence checks (14)--(16), full denominator
clearing and an independent evaluation of the remainder for n=1,...,12.
For n=12 the certified error valuation is 1432 while the largest cleared
integer coefficient value has 971 bits. The geometric periodic control
has remainder zero, as it must; it is not declared irrational.

## Prior art and scope

The product construction is an application of classical Tschakaloff
Padé approximation; no novelty of the irrationality method is claimed.
The proof above is self-contained. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/steady_drift_return_residual/_index|pair-balanced quadratic-progression argument]]
contains the same product mechanism for a different coded source family,
and is a comparison rather than a premise. The
[[research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|ramp analysis]]
records its broader prior-art setting. The source-collapse calculation
here is specific to the displayed A/B word.

Irrationality survives a finite earlier head and a shift by the
invertible rational affine word map. This excludes every eventual
variant of this particular word, not arbitrary dense tails. Direct
truncation fails because 2log2(3)>3; the Padé repair succeeds because
3^4<2^9. The real and 2-adic sums are never equated.
