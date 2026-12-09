---
name: theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_proof
desc: "Every finite family of scattered binary subsequence counts increases along arbitrarily long guarded chains. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_proof

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

## Guarded arithmetic of the rational family

For a cyclically 111-free parity block sigma of length m with k ones,
write its shortcut affine map as (a n+b)/2^m, a=3^k, and put
D=a-2^m>0. Its unique 2-adic fixed point is p=-b/D. The parity
coding of a block is the single residue -a^(-1)b modulo 2^m,
which equals p modulo 2^m; applying each prefix therefore gives
the stipulated parities at p. Repeating the block gives them at
arbitrarily high precision. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

For 0=B_0<...<B_L, s>=m+7 and odd z divisible by 3 with
2^(s+m B_L) z=b modulo D, set

    n_j=(a^B_j 2^(s+m(B_L-B_j)) z-b)/D.             (RW)

Here gcd(6,D)=1 for the specific walls used below, so CRT supplies z.
Since a=2^m modulo D, every n_j is an integer. The same formula for
each integer block index between B_j and B_(j+1) proves that the
actual map repeats sigma on each segment. At each block start the
number agrees with p in at least s low bits; after any block prefix
at least seven remain. The next seven parities contain no 111,
which is exactly avoidance of E4. A unit modulo 3 stays a unit
under every shortcut step: odd images are 2 modulo 3 and division
by 2 preserves units. In the stated walls the endpoints are 1
modulo 3. Increasing the source makes every point exceed H,
since the minimum within one block is at least its start divided
by 2^m, and successive block starts increase. Thus all points are
finite positive integers in Omega_H. The rational p only selects
their finite low residues; it is not used as a positive orbit.

## A non-heavy polynomial case: both digit counts can increase

The construction supplies positive finite chains, with no assumption about
conditional accepted support. Let C_0(n),C_1(n) count zeros and ones in the canonical binary
numeral. For every L,H there is a guarded finite chain with

    C_e(n_0)<C_e(n_1)<...<C_e(n_L),  e=0,1.       (DC)

Consequently no finite-valued U can make (U,P(C_0,C_1)) weak when P is
a nonconstant polynomial with nonnegative coefficients. More generally
the same holds for every function Psi with

    x'<x and y'<y  =>  Psi(x',y')<Psi(x,y).

This includes positive scalar digit weights a_0^C_0 a_1^C_1 with
a_0,a_1>=1 and at least one >1. It covers a specified unbounded-survivor
case too; arbitrary noncommuting survivors are not addressed.

### A balanced tail and an expanding guarded block

Use sigma=(110)^6 10, giving

    m=20, a=1594323, b=4301599, D=545747, p=-b/D.

The exact modular identity

    2^272873 = -1 modulo 545747

implies that the eventual 2-adic binary period of p is balanced, with
272873 zeros and as many ones in a period of length 545746. One may
also verify the full carry cycle directly. For completeness, once a
binary division carry c is in (-D,0), its next bit is c modulo 2 and
its next carry is (c-bit*D)/2. A half-period maps c to -D-c, hence
complements every output bit. Any initial negative numerator coprime to D enters
this interval after a bounded prefix. Thus for the low S-bit residue
r_S of p,

    C_1(r_S) = S/2 + O(K),

where the count uses all S bit positions, including leading zeros,
and K is a fixed constant (one period plus the initial prefix suffices).

Set B_j=Rj, S_j=s+mR(L-j), s=64, and use the formula n_j=(a^(Rj) 2^S_j z-b)/D.
Choose z=z_0+6D V, where z_0=3 modulo 6 and has the required residue
modulo D, and let V be uniform on [2^F,2^(F+1)). All realizations are
positive units and have the same guarded low residues. The integer
above the low S_j digits has the form

    q_j=6 a^(Rj) V+c_j,

where c_j is integral and |c_j|<=7 a^(Rj), uniformly in j,L,R.
This follows by subtracting r_(S_j) in the numerator of (RW).

### The elementary digit-count estimate

For q=M V+c with odd M, |c|<=C M, and V uniform on a dyadic interval
of length 2^F, split q into its low F bits and its remaining top bits.
The low part is exactly uniform modulo 2^F, so its one count has mean
F/2 and variance F/4. The top integer ranges over an interval of
length M+O(1), at size comparable with M; each value has probability
1/M+O(2^(-F)), up to the two endpoints.

A uniform integer in such an interval has one-count mean
(log_2 M)/2+O(1) and variance O(log M+1). An elementary proof splits
the interval into maximal dyadic subintervals: there are at most two
of each size, and the fraction at scale 2^(-r) is O(2^(-r)). Its
fixed prefix has O(r+1) digits and its free suffix has independent
fair bits. The weighted first and second moments of the prefix length
are bounded. This gives the asserted mean and variance with constants
depending only on the fixed size-comparison factor.

The discrepancy of the actual top distribution contributes at most
O(M 2^(-F) (log M+1)^2) to these bounds. It is bounded if
F>=2 log_2 M+O(1). Independence of low and high parts is unnecessary:
Var(X+Y)<=2 Var X+2 Var Y. For the even slope 6a^(Rj), remove the fixed
lowest bit first; the remaining odd slope is 3a^(Rj). The same estimates
follow, with an O(1) change.

Taking F=42RL+O(1) therefore gives, uniformly for both e=0,1,

    E C_e(n_j)
      = (F+s+mRL)/2 + gamma Rj + O(K+1),
    Var C_e(n_j) <= C(F+RL+1),
    gamma=(log_2 a-m)/2 > 0.

For zeros, use C_0=bit_length-C_1; the top bit length differs from
F+Rj log_2 a by O(1) throughout its sampling interval, and the low
S_j digits have a fixed count. The constants are independent of R
and L. The fixed cutoff H can be met by taking R larger as well.

### Simultaneous gains: PROVED

First take R sufficiently large that gamma R dominates the O(K+1)
errors. Chebyshev bounds the chance that one count differs from its
mean by gamma R/4 by O(L/R). A union bound over 2(L+1) counts is
O(L^2/R). For sufficiently large R it is less than 1. Some realization
therefore has both counts increasing at every adjacent pair, proving
(DC). No independence between endpoints is used, and no conditional
finite-state acceptance assertion is used.

Choose L larger than the number of possible strict U drops and apply
PA. For a nonconstant nonnegative-coefficient polynomial, strict growth
of both positive counts gives strict growth of its value. This proves
the stated obstruction. It is an obstruction to a specified certificate
class, not a consequence about infinite positive trajectories.

## Ordered subsequences of arbitrary fixed length

**Standing: PROVED at author standing.** For every fixed d,L,H there
is a guarded positive chain with L segments such that EVERY ordered
binary subsequence count of lengths 1,...,d strictly increases at
every segment. The endpoints use the same balanced rational wall as
L1215. This assertion concerns scattered ordered subsequences,
not contiguous substrings. There is no bound of 14 on d here.

For a word v, write N_v(w) for its number of occurrences as a scattered
subsequence, with distinct positions in increasing order. Write

    E(w) = max_(0<=t<=|w|) |C_1(w[1:t])-t/2|.

The following deterministic lemma is the useful replacement for a
separate higher-moment calculation for every degree:

    |N_v(w) - 2^(-d) binom(n,d)|
       <= (3-2^(2-d)) E(w) binom(n,d-1),       d=|v|>=1, n=|w|.   (SD)

Binomial coefficients outside their ordinary range are zero. For d=1
this is exactly the definition of E. Suppose v=u e and |u|=d-1.
The recursion is N_v(w)=sum_i 1_[w_i=e] N_u(w[1:i-1]). Substitute
the inductive estimate. Its error is at most

    c_(d-1) E sum_i binom(i-1,d-2)
       = c_(d-1) E binom(n,d-1).

For the main term use summation by parts. The partial sums of
1_[w_i=e]-1/2 have absolute value at most E, so their sum against
the increasing function binom(i-1,d-1) has absolute value at most
2 E binom(n-1,d-1). After multiplication by 2^(-(d-1)), this gives
c_d=c_(d-1)+2^(2-d), with c_1=1, proving (SD). In particular c_d<3.
This proof makes no assumption about independent digits.

### The simultaneous prefix-discrepancy estimate

Use the notation a=1594323, b=4301599, D=545747, m=20, s=64 and

    n_j = (a^(Rj) 2^S_j z - b)/D,
    S_j = s+20R(L-j), z=z0+6D V,
    V uniform in [2^F,2^(F+1)), F=224RL.

Here z0 is the unique representative in (0,6D) satisfying the required
congruence modulo D and z0=3 modulo 6. As in L1215, n_j is a
finite positive integer, n_j=1 modulo 3, and every intervening shortcut
step is guarded. A sufficiently large R puts the entire chain above H.

Writing n_j=q_j 2^S_j+r_j gives

    q_j = 6a^(Rj) V+c_j, |c_j|<=7a^(Rj),
    r_j = (-b/D) modulo 2^S_j, 0<=r_j<2^S_j.

The bound on c_j follows directly by division, since 0<z0<6D and
the remaining fractional term is bounded. The low word r_j is padded
to length S_j. Its prefix discrepancy is bounded by P+O(1), uniformly
in S_j, where P=545746. Indeed its digits, after a fixed finite low
prefix, are a periodic word with exactly P/2 ones. Reversing and
cutting such a word leaves a uniformly bounded discrepancy.

Remove the fixed low bit of q_j, leaving Q_j=M_j V+c'_j with
M_j=3a^(Rj) odd. The low F bits of Q_j are exactly uniform. Their
maximum prefix discrepancy has second moment O(F), by the elementary
maximal inequality for the partial sums of independent centered bits.
One proof is the L2 martingale maximal inequality, applied to those
partial sums; its bound is 4 times the final variance, hence at most F.
Reversal of a uniform bit word does not change this estimate.

The high part floor(Q_j/2^F) is within total variation
O(M_j 2^(-F)) of a uniform interval of M_j consecutive integers at
size comparable to M_j. Counting the parameter V in each high bin
proves the discrepancy: every full bin has 2^F/M_j+O(1) preimages,
and the endpoint bins contribute the same total error. The fixed
shift c'_j=O(M_j) changes this by O(M_j 2^(-F)) as well.

For a uniform integer in such an interval, decompose the interval
into maximal dyadic intervals. There are at most two of each length.
In each piece the leading prefix is fixed and the remaining r bits
are independent fair bits. The number of fixed leading bits has a
geometric tail, hence bounded second moment. Consequently the
maximum prefix discrepancy has second moment O(log M_j+1). The
total-variation error costs at most
O(M_j 2^(-F)(log M_j+1)^2), which is bounded for the chosen F.

Discrepancy is subadditive under concatenation. No independence of
the high and low pieces, or of distinct endpoints, is required. Thus

    E[ E(bin(n_j))^2 ] <= C (F+RL+P^2+1).                    (PM)

For fixed L and any epsilon>0, Markov's inequality and a union bound
give probability tending to 1, as R tends to infinity, that

    E(bin(n_j)) <= epsilon R       for EVERY j=0,...,L.     (GOOD)

The constants can depend on the fixed rational wall. They do not
grow with R. The proof explicitly pays for the tail discrepancy;
it does not assume that a rational tail is a random word.

### Length growth dominates every fixed subsequence error

Put delta=log_2(a)-20>0. The affine identity gives

    n_j+b/D = (a/2^20)^R (n_(j-1)+b/D).

Since b,D,n_(j-1)>0, n_j>(a/2^20)^R n_(j-1). Their bit lengths
therefore increase by at least floor(delta R). They all equal
F+s+20RL+delta Rj+O(1); in particular their ratios are bounded by 2.

For each fixed d, the increase of the main term
2^(-d) binom(|bin(n_j)|,d) is bounded below by a positive constant
times R |bin(n_(j-1))|^(d-1). By (SD), the two endpoint errors on
GOOD are O_d(epsilon R |bin(n_(j-1))|^(d-1)). Choose epsilon small
enough for all lengths up to d, then R large enough for GOOD to have
positive probability. All the subsequence counts strictly increase.

It follows that every nonconstant polynomial with nonnegative
coefficients in any finite list of N_v has arbitrarily long chains
of strict increases. It cannot be the lower value of a lexically
weak pair with ANY finite-range upper value. A nonconstant natural
automaton whose two letter matrices are upper unitriangular is a
special case: expanding its path sum expresses its scalar value as
a finite nonnegative linear combination of the N_v. The theorem
does not cover arbitrary upper triangular matrices with killed
diagonal states or general permutation blocks.

### Exact first tests and a failed sample size

`subsequence_chains.py` exhaustively checks (SD), with its
weaker constant 3, for all 2047 binary words of length at most 10
and every v of length at most 4. It separately verifies its bytewise
counting and S3 action against direct counts on every canonical word
in that test.

The numerical choice L=8,R=6000,F=224RL did NOT yield a sample
in which all six length-one and length-two counts increased at all
segments. Its three seeds had simultaneous gains at [3,7],
[1,4,6], and [3]. This refutes that proposed sample-size assertion,
not (PM) or the sufficiently-large-R theorem. It is reproducible with
`--R 6000 --F-scale 224`. The failed assumption was that the chosen
R already dominated the random prefix fluctuation; no such bound had
been proved for that numerical choice.

For the retained finite test use L=8,R=20000,F=42RL and seeds 0,1,2.
All six counts increase at every segment in all three samples. The
identity S3 mask accepts increasing endpoints [2,4,7], [7], and [5],
respectively. The smaller free-length coefficient in this finite test
is not substituted into the later uniform mixing proof, which uses
224. All values and the mask are evaluated on the actual canonical
finite integer numerals.
