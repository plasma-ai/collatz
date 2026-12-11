---
name: research/kills_and_linear_floor/critical_rate_tie
title: "The critical rate for sums of states at 9/8"
desc: |
  An integer interval gives the rate log2(9/8). Packing attains it.
  The first carry changes with the digit alphabet. Thinning ties from
  the orbit of 8 at the prescribed integer start is equivalent to an
  exponential bound for the least binary follower. That bound is open.
tags: []
sources: []
created: 2026-12-11T16:32:32Z
updated: 2026-12-11T21:04:30Z
---

# The critical rate for sums of states at 9/8

[[research/kills_and_linear_floor/_index|..]]

***

**At a fixed starting integer, sums of states of linear mass have room
to grow at rate `log2(9/8)` per site. Packing reaches that rate even when
all eight digits are allowed. A gain of any fixed positive size on every
sufficiently long binary word would give exponential growth of its least
integer follower.
This page proves nothing about an orbit and moves no kill.**
[[research/kills_and_linear_floor/common_wall|The common wall identifies the two-block problem as W0]].

**Standing words.** *Proved* refers to a claim card, cited with its tier.
*Derived here* means that this page's author derived the argument from the
definitions with a working text at hand. *Reported* identifies a step
taken from a working text or a named published theorem and specifies how
far the derivation went. The working texts were written by models of the
GPT-6 family. Readers of the Claude family checked the original packing,
copied-stretch descent, spectral and determinant arguments line by line.
This page's author is of the GPT-6 family. The explicit numerical
comparisons and finite witnesses were recomputed in exact arithmetic
with programs the repository does not hold. The research
arguments on this page have no verification tier.

## The count and the critical rate

Put `f(M) = M + floor(M/8)`, `lambda = 9/8` and `h = log2(lambda)`.
A **binary follower** starts at an ordinary integer `M = M_0 >= 2` and has
`e_i = M_i mod 8` in `{0,1}` for the specified number L of steps. Thus
`M_(i+1) = f(M_i)` and `8M_(i+1) = 9M_i - e_i`. Write `E(L)` for the least
such M. It is nondecreasing, and bounded values at arbitrarily large L give
one integer that follows binary digits forever. In the shortcut Collatz map
`x = 2M-7` reads 101 at digit 0 and 110 at digit 1. Hence W0 is
`E(L) -> infinity`.
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773 (tier 0) gives the change of variable and a sufficient block-collision test]].
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open) states the exclusion of an infinite positive two-block orbit]].

Take `n = d+1` sites, numbered 0 through d, and ordinarily `L = 19d+24`.
A row u has nonnegative integer entries of total mass K. Repetitions are
allowed unless the rows are called subsets. Write

    A(u) = sum_j u_j lambda^j,        Z_t(u) = sum_j u_j M_(t+j),     Z = Z_0.

For a finite family of N rows, let m run over the sizes of the fibers
of Z. Its collision energy `sum m^2` counts ordered equal pairs. The
collision probability for two independent uniform draws is `sum m^2/N^2`.

*Derived here.* All Z are integers in `[KM, KM lambda^d]`. There are at
most `1 + KM(lambda^d-1)` values. If K grows at most linearly and the
number of values on every follower is at least `2^((h+epsilon)d)` for
some fixed `epsilon > 0`, then `M >= 2^(epsilon d)/K`. A horizon linear
in d with bounded gaps therefore gives `E(L) >= c a^L` for some `a > 1`
and `c > 0`. A lower bound of `K lambda^d b(d)` with `b(d)->infinity`
would already give qualitative escape, even if `log b(d)=o(d)`. At
sublinear mass even all `binom(d+K,K)` rows have logarithm `o(d)`.

The finite-word decomposition uses only the given digits. Set `z_L = 0`,
solve `9z_i = e_i + 8z_(i+1)` backwards, and put `xi = M-z_0`, its
real amplitude on this word. Then
`M_i = xi lambda^i + z_i`, `0 <= z_i <= 1` and `xi >= M-1 >= 1`.
For two mass-K rows put `c = u-v` and call `s = sum c_j^+ = sum c_j^-`
their reduced mass. Put `F(X) = sum c_j X^j`. In particular
`|Z(u)-Z(v)-xi F(lambda)| <= s`. There is also an exact integer test.
With the empty deposit equal to zero, iteration gives

    A_j(e) = sum_(i<j) 9^(j-1-i) 8^i e_i,         G_c = 8^d F(lambda),
    P_c(e) = sum_j c_j 8^(d-j) A_j(e),             8^d (Z(u)-Z(v)) = M G_c - P_c(e).

A tie is of the first kind if both `F(lambda)` and the state difference
vanish, and of the second kind if only the state difference vanishes.
Rows with entries at most eight, called cap-eight rows below, have
distinct homogeneous values A. After removing the lowest common power
of X, reduction of the cleared polynomial
modulo nine detects its lowest nonzero coefficient. In particular all such
rows separate on the actual states when `M > 1+K8^d`.

For unrestricted multisets, a nonzero first-kind row has reduced mass
at least 17. Indeed `F=(8X-9)Q` with Q integral by successive leading
coefficient cancellation. Since `F(1)=0`, Q has both signs. In
`c_j=8q_(j-1)-9q_j`, an entry into a positive run costs at least nine
negative units, and an exit from a negative run at least eight. The
costs add if these occur at the same index. At equal letters i and j
the identity `9M_i-8M_(i+1)=9M_j-8M_(j+1)` realizes mass 17.
Any three binary letters contain such a pair. Full multiset injectivity
therefore already fails at mass 17 for `d>=3`.

For scale, take `p=3/100`. The exponential rate of the classes remaining
after just first-kind identifications is

    g = inf_(0<x<=1) log2[(1+x+...+x^8) x^(-p)] = 0.19569047... ,
    h = 0.16992500... .

Carrying nine copies at j to eight at `j+1` preserves A, lowers the mass
by one and changes Z by `e_j`. In the final form each site before d has
at most eight copies, the last at most K. At fixed A there are at most
`K+1` possible total corrections. This gives the upper rate by weighting
the capped digits by `x^i`. For the lower rate, capped rows of mass
`pn+O(1)` give distinct A. Counts of digit frequencies approaching the
distribution proportional to `x^i` at mean p give g by the multinomial
formula. Subsets have rate `H_2(p) = 0.19439185...`, where `H_2` is
binary entropy in bits. Subsets with successive indices at least 18 apart
have `binom(9K+17,K)` choices at `n=26K`, of rate
`(9 log2 9 - 8 log2 8)/26 = 0.17420480...`. This last comparison uses
density `1/26`. With gaps of 19 the growth factor even before fixing
the mass is the positive root above one of `x^18(x-1)=1`, less than
`lambda` since `9^18 > 8^19`. Thus `g-h>0.02576` bits per site are
available at density `3/100`. A bound on loss to second-kind ties
must leave a fixed positive part of that margin.

## What reaches the critical rate

*Proved.* For block length m put `B=8^m`, `A=9^m`, `beta=A/B`.
Suppose integer states satisfy `B Y_(i+1)=A Y_i-a-g v_i`, with a constant
integer a, g odd, and integer digits v in an interval of width R at least
one. Suppose also `Y_i=sigma alpha beta^i+epsilon_i` with `sigma>0`,
`alpha>=1` and `|epsilon_i|<=sigma`. With `L>=19d+24` block transitions
and `1<=K<=(B-1)/R`, all `binom(d+K,K)` sums are distinct. At a tie, B divides
the signed digit total, whose absolute value is at most KR. Its vanishing
propagates the tie one step. The highest nonzero coefficient has magnitude
less than B, so `|F(beta)|>=B^(-d)`. At the last shift,
`beta^(L-d)>2K B^d` contradicts the bounded error.
[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (tier 0) proves the packing lemma, the first two multiplicity and loss bounds, and the fixed-cutoff pairwise ceiling]].

In the binary unit-step case this gives injectivity up to mass seven. At
mass eight a tie has disjoint supports. Its first split has all eight
digits zero on one side and all eight one on the other, giving a difference
of one in the next sum. For `U_j=M_j-1` one has `U_(j+1)>=lambda U_j`.
If j is the largest index in a representation of S by k terms, then
`U_j <= S-k <= k U_j`. At mass eight this allows at most 18 largest
indices, since `lambda^17 < 8 < lambda^18`. Disjointness makes the
largest indices distinct. At mass nine remove one largest term to get
multiplicity at most `19 times 18 = 342`. The respective losses from
`binom(d+K,K)` are `O(1)` and `O(d+1)`. The constants are uniform in M.
At these masses a vanishing subcollection of signed monomials in a tie
would have to be `9X^i-8X^(i+1)` up to sign, leaving a state equal to
`e_i<=1`. With such subcollections excluded, clearing denominators in
successive groups of highest terms bounds every differing index by an
absolute constant. Mass nine allows one freely placed common term.
The short word 1001 from 57 gives
`5 times 57 + 3 times 81 = 6 times 64 + 2 times 72 = 528`, then
593 and 594. Its fifth digit is 3. The long-horizon bound leaves open
whether any binary eight-sum has two representations there.

*Derived here from the packing bound.* Two sparse regimes make the
difference between recovering almost all rows and gaining a positive rate
particularly clear. Write `T_K=binom(d+K,K)` and `V_K=|{Z(u)}|`.

- For multisets, `8<=K<=(log2 n)/192` gives `V_K >= (1-2n^(-5))T_K`.
  In a tied row, start from the highest remaining exponent j. A group of
  width w ending at j, if nonzero, has absolute value at least
  `lambda^j 8^(-w)`. The other terms below a gap of length l have size at
  most `2s lambda^(j-l)`. A gap with `lambda^l>4s8^w` therefore ends
  a zero group or bounds j using `|F(lambda)|<=s`. Reading at most 2s
  terms gives width or final index at most `D_s=s(19^(2s)-1)`, using
  `lambda^18>8` and `lambda^(18s)>4s`. A zero group uses at least 17
  copies, by divisibility by nine and eight at its two ends. Hence at most
  `floor(2s/17)` group positions are free. Encoding signs, group and
  offsets costs at most `[2(2s+1)(D_s+1)]^(2s) <= 2^(24s^2)` patterns.
  Padding a reduced row costs a fraction `T_(K-s)/T_K <= (K/n)^s`.
  Summation from s=8 bounds the deficit fraction by
  `sum_(s>=8) n^(-5s/8) <= 2n^(-5)`.
- For uniform K-subsets X, each fixed `0<eta<1` and
  `8<=K<=n^(1-eta)` give `H(X|Z) <= C_eta (K/n)^8` bits. A normalized
  signed sum of at most 2t distinct powers `lambda^(-i)`, starting at
  exponent zero, is bounded away from zero for fixed t. Induct on the
  number of terms. The last term is either smaller than half the preceding
  lower bound, or its exponent is bounded and clearing the denominator
  detects it modulo nine. Choose a fixed window wide enough that the
  rest of the geometric tail is smaller than half this bound. For masks
  with at most t entries in every such window, a last difference at j
  now costs at least a constant times `lambda^j` in A and at most
  `j+1` in the shadow. Good masks in one fiber agree above a fixed J.
  Ambiguity then requires eight low entries, of probability
  `O((K/n)^8)`. The exceptional masks have probability
  `O(n(K/n)^(t+1))`. Revealing this event and then a whole exceptional
  mask costs at most a constant times n times its probability. Take
  `t=7+ceil(2/eta)`.

*Derived here, attainment at linear mass.* For the next two constructions
allow digits in `[0,R]`, `1<=R<=7`, and take `M>=R+1`. The same
backward recurrence gives `0<=z_i<=R` and `xi>=M-R>=1`. Denote the
octal reference states by `O_i=f^i(8)`. Subset sums of the powers
`1,lambda,...,lambda^d` have gaps at most one. On adding a new power,
unite the old set with its translate. The translate starts at most one
beyond the end of the old interval, by the geometric sum. Greedily keep
values more than `R(d+1)+2` apart, retain a most frequent cardinality,
and fill every row to mass `K=d+1` with copies at zero. The common padding
leaves the separations intact. This gives at least a constant times
`lambda^d/(d+2)^2` different sums for fixed R, even on the octal orbit
from 8. The integer range on that orbit has the very same exponential rate.

The same exponent is attainable at `K=ceil(n/18)`. For targets in
`[0,lambda^d)`, subtract the largest eligible power of lambda until the
remainder is below one. After subtracting `lambda^j` the remainder is
less than `lambda^j/8`, so `lambda^17<8` forces successive indices
at least 18 apart. This uses at most K terms. Space the targets by
`R(d+1)+3` and keep one cardinality before padding as above. Increasing
the required gap to 19 makes **every** fixed-cardinality subset distinct
on either alphabet. Indeed `U_j=M_j-R>0` grows by at least lambda
each step. At the highest difference j the opposing lower terms sum to
at most `U_j lambda^(-1)/(1-lambda^(-19))<U_j`, since `lambda^18>8`.
The input count with this larger gap is already subcritical.

At mass `K=4n` even the full collision probability can be computed to
exponential order. Take uniform cap-eight rows and let N be their number. The
central coefficient of `(1+x+...+x^8)^n` is maximal, by symmetry and
unimodality under convolution with an interval, so `N>=9^n/(8n+1)`.
Inside one fiber of Z the distinct integers `8^d A(u)` lie in an interval
of width at most `RK8^d/xi`. Hence the largest atom is at most
`1/N+O_R(n^2/(M lambda^d))`, since `xi>=M-R>=M/(R+1)`. The integer
range also bounds the support. Together these inequalities give

    -log2 Pr(Z(u)=Z(v)) = min(log2 N, log2(M lambda^d)) + O_R(log n)

for two independent rows, on either alphabet. In particular the octal
orbit from 8 realizes the critical exponent for actual collisions. The
fixed block sampler below reaches the same reference exponent at the much
smaller mass `3n/100`.

*Proved, a gain on words with a copied stretch.* On an integer orbit
from `M>=2`, let `k=ceil(log2((t+2)^4))` and `d=ceil(t/k)`. Suppose
the window at time t consists of `19d+25` binary blocks `uvvv`, with `|u|=13k`
and `|v|=k`. Both words may change with the block. Subtract from the
ordinary states the rational orbit with period v. After multiplying by
`9^k-8^k`, the difference at the end of the copy is divisible by
`9^(3k)`. The resulting smaller integers satisfy the block packing
hypotheses. Counting their sums gives `t/12 < log2 M + 52k + 1`,
excluding such windows at arbitrarily late t for each fixed M. The same
schedule works for all eight digits when `M>=8`. In a block of length m
with a stretch of length a and period b the packing budget divided by
`lambda^m` grows exponentially at fixed proportions precisely when
`(a-b)/m>log_9(81/64)`. The frequency of such copies in an arbitrary
binary follower is unknown.
[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776 (tier 0) gives the descent and its copied-fraction condition]].

## The twin with digits from 0 to R

*Proved.* Allow `1<=R<=7`, digits from 0 to R and an integer start
`M>=R+1`. The backwards shadow lies in `[0,R]`. For a reduced row let
`H_t=Z_t(u)-Z_t(v)`, `D_t=sum_j c_j e_(t+j)`. Then

    8H_(t+1) = 9H_t - D_t,        |D_t| <= Rs.

At `H_t=0`, eight divides `D_t`. Thus the threshold is
`k_R=1+floor(7/R)`. Below it every tie would propagate to a forbidden
terminal tie. At the threshold every split has `D_t=+8` or `-8`,
and forces opposite endpoint digits when `R k_R=8`. Replacing `M_j-1`
by `M_j-R` gives multiplicity at most `p(k_R)`, with
`p(k)=1+floor(log_lambda k)`, and at most `p(k_R+1)p(k_R)` one mass
higher. The bounded and linear loss bounds transfer at these two masses.
For all eight digits the counting bounds need only the d steps between
the sampled states.
[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (tier 0) proves the shifted threshold, multiplicities and losses]].

*Derived here.* The subset entropy argument transfers with exponent
`k_R` in place of eight, by charging ambiguity only after `k_R` low
entries. For the octal orbit this exponent two is sharp when
`2<=K<=n^(1-eta)`. Append the same `K-2` indices outside the first
four to either side of `8+11=9+10`. The resulting disjoint pairs of
masks have probability of order `(K/n)^2` under the uniform subset law,
and their posterior ambiguity costs at least a bit each.

On the orbit `O_i=f^i(8)`, which allows all
eight digits, the threshold is two and its multiplicity bound is six.
The states 14, 15, 16 give `2 times 15 = 14+16 = 30`, followed by 32
and 33. On the three-letter segment from 400 the states are
`400,450,506,569,640,720,810,911`. At threshold four,
`450+3 times 810 = 4 times 720 = 2880`, followed by 3239 and 3240.
The comparison identifies exactly where the alphabet changes the small
mass result. For ordinary binary followers, 18 is an upper bound for
mass-eight multiplicity. Attainment would require a further argument.

## The ceiling for pairwise certificates

*Derived here.* The test `|F(lambda)|>s` certifies distinct sums on a
binary follower. Give a pair test also every comparison of reduced mass
at most r, even if each of those could be settled favorably. The interval
of possible A meets at most `K lambda^d+2` unit bins. In one bin every
other member of a certified family must be within distance r of a fixed
member. Deleting and reinserting s copies gives a ball bound

    V(r) = sum_(0<=s<=min(r,K)) binom(K,s) binom(d+s,s).

For `K=O(d)` and `r=o(d)`, the factorial bound gives
`log2 V(r)=o(d)`. Even `2^o(d)` further labels per bin leave the family
of size at most `lambda^d 2^o(d)`. The linear-mass construction above
attains this exponent. The fixed-r bound is also
[[theory/g2_divergence/L13775_packing_of_sums_of_states_of_a_low_follower/_index|L13775 (tier 0), the pairwise comparison clause]].

A stronger test could demand separation on every exact real binary
trajectory of amplitude at least `B_d>=1`, with `log B_d=o(d)`.
For a close pair orient `F(lambda)>0` and set, for `k>=0`,

    w_k = (1/9) sum_(j<=k) c_j (8/9)^(k-j),       c_k = 9w_k-8w_(k-1),

with `w_(-1)=0` and c zero outside the row. The weights sum to zero.
Their negative mass W satisfies `2s<=17 sum |w_k|=34W`. The binary tape
with digit one exactly on the negative weights has shadow difference
`-W`, so amplitude `W/F(lambda)` ties the pair. At `F(lambda)=0`
the zero tape works. Bins of width `1/(17B_d)` therefore suffice. For
subsets, rebase at the first difference. The cleared numerator is prime
to six by the two endpoint coefficients. The forced root `P_c/G_c` for
the constructed segment is integral at 2 and 3, and the prefix congruence
holds there at 2. For example `(1,-1,-1,1)` ties on digits 011 at the
states `(72,81,89,98)/17`. The next digit is 2. Local integrality through
the last difference leaves the prescribed ordinary entrance and its
continuation to test.

The distinction affects what can be counted. In observable cells y of
sizes `N_y`, a **single** allowed completion with at most `b_y` values
per cell gives at least `sum N_y^2/b_y` ordered equal pairs by Cauchy's
inequality. For a pair test the tying completion may depend on the pair.
With `b_y` labels per cell, the corresponding bound for a certified
family is `sum b_y V(r)`. Separate completions provide no common set
of equal pairs. Nor does a bound on mean logarithmic fiber size control
the squared fiber sizes in a collision count.

## What each restricted argument can see

The entries specify the information allowed to the argument and a witness
for its limit. The arguments are *Derived here* except for the extensions
explicitly marked below. Some witnesses are genuine binary integer
segments. Others answer just the observations the proposed test makes.
Each witness answers one restricted test. Nothing here shows that one
tape answers two of these tests at once, and no entry bounds an argument
that combines several observations at the prescribed integer start.

**1. Propagating a carry below a mass cutoff.** With only the bound
`|D_t|<=Rs`, divisibility forces propagation through `Rs<=7`. The
octal equality at 30 and the three-letter equality at 2880 above split
at their respective thresholds. Iterating the same divisibility with only
this bound gives no new test for pairs of linear reduced mass. Carrying
that uses more of the word is not covered.

**2. Separating pairs by their real trajectories.** The negative-weight
construction in the preceding section ties every sufficiently close pair
on a permitted real trajectory, possibly a different one for every pair.
The segment through `72/17` also passes the finite-place tests at 2 and 3.
Distinguishing all these pairs requires the value or the continuation of
the particular ordinary start.

**3. Translating the digit choices.** Replace `0,1` at site i by
`b_i,b_i+1`, with `b_i` even in `[0,6]`. On each window the deposit is
linear in its letters. Translating adds a common constant to the deposits
and to each of their entrance and exit classes modulo powers of eight and
nine. All labeled differences and all absolute Fourier coefficients
survive. Choose `b_i` to be the largest even integer at most the actual
digit of `O_i`. The tree then contains the orbit from 8 at every window
simultaneously. Its `1+8K(lambda^d-1)` slots cap even a collective count
valid under these translations.

**4. Observing the real, 2-adic and 3-adic states.** Four choices of
observation have different witnesses.

- **The product formula.** A homogeneous step has product of absolute
  values `(9/8) times 8 times (1/9)=1` at these places. Perturb a lift
  of an L-word by `8^L/G`, with `G>0` prime to six. Its displacement at
  j is `9^j 8^(L-j)/G` and the product is exactly `1/G` at every step.
- **Separate observations.** At both finite places use the orbit alternating
  between `8/17` and `9/17`. At the real place add
  `(8-8/17)lambda^j` to it. The tape agrees at all three places. One
  count of odd indices fixes all finite-place sums at all shifts.
  Conditional on that count every real shifted sum is affine in the
  same A. Grids of widths `Delta_t` for shifts in T make at most
  `lambda^d 2^o(d)` joint cells if
  `|T|+sum_(t in T) lambda^t/Delta_t=2^o(d)` and K is linear.
  On a fixed ordinary denominator lattice a different test is available.
  For a reduced start `a/g>=2` at a second-kind tie, `aG_c=gP_c`.
  Hence `a|P_c` and `a<=K(9^d-8^d)`. A sufficiently large numerator
  separates capped rows. Conversely the numerator range on that lattice
  charges its actual height. With fixed denominator and an adjustable
  linear horizon these implications equate a uniform supercritical count
  with exponential growth of the least eligible numerator.
- **Moving integer centers.** A real trajectory `Y_t` from an integer has
  at time t one integer residue class compatible with `p_t` past digits
  and `q_t` future digits, of mesh `D_t=9^(p_t)8^(q_t)`. At nondecreasing
  depths the defect `8U_(t+1)-9U_t+e_t` of proposed centers is divisible
  by `D_t`. If `U_t-Y_t=o(lambda^t)` and `D_t>=c lambda^t` eventually,
  the defect vanishes on the tail. The homogeneous difference then forces
  equality there. Dyadic denominators of Y and backwards division by
  nine recover integrality at earlier times. At `D_t=o(lambda^t)` two
  nearby representatives always fit, so one can fail every join while
  meeting every individual observation. At strictly subcritical linear
  depths one can also follow exactly between geometrically spaced joins,
  by extending the window at each join. Only `O(log t)` joins then fail.
- **Matching cuts or limiting pasts.** Two integer starts of a common
  l-word differ by `8^l k`. Moving the cut s places gives the same k in
  `8^(l-s)9^s k`. A nonperiodic tape can have a branching limiting past
  without an early repeat. For independent fair bits, two specified
  length-l windows agree with probability `2^(-l)` even when they overlap,
  since the later letters are then forced. The probability of any repeat
  in the first `l^2` starts at any `l>=32` is bounded by
  `sum_(l>=32) l^4 2^(-l)/2 < 1/4`. Removing the countably many rational
  starts leaves such a nonrational 2-adic tape. On an actual growing
  integer orbit an unequal pair of endpoints of the same past differs
  by at least `9^l`. A repeat with both endpoints by `18l` would give
  `9^l<=M lambda^(18l)`, impossible for large l at fixed M. The time
  by which branching occurs matters.

**5. Eliminating the common root.** For r independent difference
polynomials, eliminating M against a row with `G_c!=0` retains an
`(r-1)`-dimensional space of combinations with homogeneous value zero.
Division by `9-8X` turns them into digit equations. Concurrence leaves
divisibility, the sign and size of the root, its continuation, and the
number of admissible row pairs at that root to check. On 010 take
`X^2-1` and `X(X^2-1)`. The cleared G's are 136 and 153, the P's 64
and 72. The determinant vanishes at the common root `8/17`.
*Reported* for the following extension. Interleaving binary tracks of
coprime periods `p_i` gives a periodic rational root of denominator
`2^o(d)` with `d-o(d)` independent eliminated equations on gap-18 rows,
no second-kind relation below any preassigned mass cutoff, and only
logarithmically long early equal or complementary copies. The
translates of `product_i(1-X^(s p_i))` annihilate the s interleaved
tracks. The joint choice of periods and bits giving both exclusions was
read in the working argument.

**6. Testing equations separately.** Two ways of separating the tests
lose the requirement that one binary word have the prescribed root.

- **The root and the Boolean digits.** Given an integer `M>=8`, divide
  the octal orbit from `7M` and its digits by seven. This gives one
  trajectory from M with real digits in `[0,1]`. Group rows within
  each reference sum by their sum on this trajectory and by their count
  on odd indices. The bounded shadows give only polynomially many extra
  labels at fixed M and linear K. Equal labels give simultaneous ties
  at M with real digits and at `8/17` with binary digits. Combining
  those two conclusions would require a binary solution at M.
- **Charging the same prefix repeatedly.** If a row ends at j, write
  `r_e` for an ordinary lift of those j letters. Integrality of its
  evaluation at M is equivalent to `8^j | (M-r_e)G_c`, with G cleared
  at j. An odd last coefficient makes G odd. Several tests then prescribe
  only the longest prefix. At 57 the two rows `(5,-6,-2,3)` and
  `(1,-3,3,-1)` even tie on exactly the same 128 of the 1024 length-ten
  words. In both cases the first three letters must be 100.

**7. Reading a split in time.** A split gives information about the
next sum. The fixed-entrance question counts ties in the initial sum.

- **Time, jump and digit histograms.** Write `[j]` for one copy of site j.
  On the orbit from 8 the two heads
  `[0]+8[15]+2[17]+2[20]+4[23]` and `8[1]+8[22]+[28]` give 792 on
  both sides, then 889 and 890. Their signed octal histogram is
  `(-8,8,0,0,0,0,0,0)`. On the binary cycle `(64,72,81)/217` their
  differences at successive shifts are `0,-1,1,0`. Append cap-eight
  tails of density `3/100`, grouping by initial octal sum, digit
  histogram and counts by the three phases. Only the sum costs an
  exponential number of values. Putting each head on tails from the
  same group leaves `2^((2g-h)n-o(n))` or more ordered cross-pairs by
  Cauchy's inequality. A first jump and an admissible binary explanation
  of the observed totals can coexist with this many reference ties.
- **Quiet digit totals, persistence and return.** Gap-18 triples
  `(0,18,61)` and `(23,42,60)` have common octal sums 6912, 7775, 8746
  and 9838 on four shifts, then give 11067 and 11066.
  *Reported* for the following extension. At the critical pair exponent
  one can also require `s>=n/10000`, `|D_t|=o(s)` at every inspected shift,
  a common first jump and no subset subrelation through
  `floor((log_19 n)/8)`. The construction discards the first
  `ceil(sqrt n)` sites and groups independent blocks by the initial sum
  and `o(n/log n)` initial totals. The simultaneous concentration and
  exclusion estimates for these tails were read. Return itself occurs
  on a binary integer segment. At M=6238152 the row
  `(6,0,-2,0,-4,0,-3,0,0,2,1)` has successive state differences
  `0,1,0`. A binary periodic control makes every off-diagonal tie of a
  family split and return. Use its p phases with numerators
  `8^(p-1-j)9^j` over `9^p-8^p`, for `0<=j<p`. On 19p sites install
  from zero to nine copies per phase by a fixed choice of positions.
  A most frequent mass layer has at least `10^p/(9p+1)` phase vectors
  and `O(p9^p)` sum numerators. Persisting at every shift would force
  every phase count difference to vanish by the single nonzero digit
  per period. The distinct vectors split and periodicity restores the tie.
  Here `9<lambda^19<10`.

**8. Bounded lists of overlapping digit queries.** Each query asks for a
retained row's digit total at one shift. The number of queries is fixed
before the length grows. A binary assignment must answer all queries in
the list, including overlaps. *Reported* for two constructions. On the
cap-eight and gap-18 families, translated octal totals pass this test
with arbitrarily small rate loss. A second witness uses a common signed
integer tape from 8,
obtained by perturbing rounded states of amplitude `15/2`. It retains
critical-size collision energy, although the full record of every eligible
nonzero difference fails a binary explanation within `ceil(12n/5)`
observations. The assignment may depend on the list. The constructions
require a large family avoiding sparse relations and enough repeated
column types to complete each overlapping list. Those selection and
integer completion estimates were read.

*Derived here, finite witness.* Use the ternary word
`1110000010010011100110001002` and the mask with entries one at
`0,2,4,5,8,9,13,15`. Its least nonnegative ordinary lift realizes all
28 letters. Of its 13 shifted mask totals, every three together admit
binary digits, including on overlapping sites. All 13 together admit
none. For each of the 286 triples, form attainable triples of totals by
including or omitting each site in their union. For the full record,
each choice of the first 15 bits forces the next bit from each new
total. The first twelve totals leave a seed and the thirteenth removes
the last one.

**9. Matching away the starting height.** Use the same law on mass-K
rows on both trajectories. Choose a shift of the octal orbit so that
its real amplitude and the binary amplitude are within a fixed factor.
After rescaling, the two scalar sums differ by `O(K)`, by their bounded
shadows. Each scalar fiber meets `O(K)` integer values of the other.
Both conditional Shannon entropies are `O(log(K+1))`. Grouping the joint
probabilities gives the same difference bound for each fixed Rényi order
greater than one. At `o(d/log d)` jointly matched shifts the total cost is
still `o(d)` for linear K. For an exact finite match, the twentieth shift
of the orbit from 8 starts at 57. The four states `57,64,72,81` give
243 ordered equal pairs of eight-multisets. The reference at **unshifted**
8 keeps the difference in entrance heights.

**10. Paying for digit totals.** Here a bound can apply to the information
recovered by a particular calculation even on a tape with injective sums.

- **Chronological residue charges.** Let X be a random row. Pay the
  entropy of any initial information, recover each exact digit total
  `D_t=sum_j X_j e_(t+j)` in order, and use the shared integer at that
  step only through `D_t mod 8`. The chain rule through m steps caps
  the certified output at `H(X|D_0,...,D_(m-1))+3m` bits. For a witness
  take `r=520`, `m=product_(i=1)^(r-1) p_i` for distinct primes
  `p_i=3 mod 4` whose minimum tends to infinity, and `n=2rm`.
  On the cyclic group of order m let `C_i` be convolution by nonzero
  squares on coordinate i in the Chinese remainder representation. Use
  two copies of each length-m binary kernel of
  `I,C_1,C_1 C_2,...,C_1 ... C_(r-1)`, then zeros through L. Give the
  row on the second copies as side data. Subtraction leaves successive
  inversions on the first copies. The square-intersection identity on a
  coordinate line is `4 C_i^* C_i=(p_i+1)I+(p_i-3)11^T`, so the inverse
  has norm at most `2/sqrt(p_i+1)`. Truncating entries above
  `min(p_i)^(1/4)` costs `o(n)` bits at linear mass. Each possible
  remaining integer tail lies in a ball of squared radius `o(m)`
  around its estimate, with `2^o(m)` possibilities. This leaves just
  the cost of the second copies and `3m+o(n)` bits. At mass
  `ceil(.03d)` this is at most
  `(.53 H_2(3/53)+3/1040)n+o(n)`, below hn. At gap 18 even
  `(log2(8/7)/2+3/1040)n+o(n)` suffices. The zero continuation
  makes `8^(L-n)|M_n` on any positive lift. This gives enough
  entrance height for all the actual subset sums to be distinct.
- **Marginal charges for short integer filters.** Charge each filtered
  total separately by `H(D_t | D_t mod 8)`. For every fixed `0<gamma<1`
  there are binary words on which every primitive integer filter of
  degree at most `gamma n` pays at least
  `(log2 n)/2-O_gamma(1)` per window for uniform subsets of density
  `3/100`. A nonzero filter modulo two maps fair independent bits to
  uniform output parities by triangularity. A union bound over their
  parity filters leaves linearly many disjoint mixed-parity pairs in
  every window. Conditional on the occupancies, linearly many pairs
  have one chosen site with high probability. Their orientations are fair.
  Orient each nonzero difference positively. The subsets giving a fixed
  total form an antichain, with largest atom `O(n^(-1/2))`. The
  residue supplies at most three bits.

  A positive case locates the restriction. Start the scan with the constant
  row and at most `floor(sqrt d)` binary templates. When a digit window
  increases their rational span, predict it with an integer vector in the
  previous span. The cost of the discrepancy is its entropy conditional
  on its residue. Dependent windows cost zero. After
  `ceil(log_lambda(8^d))` shifts the bounded shadow leaves only
  `O(K+1)` possible cleared homogeneous numerators, each decoding the
  subset by reduction modulo nine. For a discrepancy of u signed unit
  entries, the limiting cost is computed by convolving u Bernoulli
  variables of parameter `3/100` with those signs and grouping the
  totals modulo eight. Maximizing over sign counts gives a rate above h
  even if three quarters of the rank increases have width 63 and the
  rest width 62. Rank `o(d/log d)` gives the full subset entropy rate
  with arbitrary widths. For `n=m^3`, a word with one 1 per period
  `m^2` has that rank and violates every fixed width bound for large m.
  Deleting the discrepancies at all rank increases would otherwise
  leave at least `m^2-um` disjoint phase indicators in the starting
  template span, whose dimension is at most `1+sqrt d`.

**11. Fourier estimates.** The probability law and the part of its
transform observed both matter.

- **Independent windows.** Draw uniformly from all binary windows with
  a future of length a and a past of length b. The center is a class
  modulo `Q=8^a 9^b`. For K independent ordered draws, `K` of order d
  and `a+b=O(d)`, the collision probability modulo Q is
  `Q^(-1)(1+O(exp(-cd)))` for some `c>0`. Sum the character moment
  over the lifts of one character a digit at a time. The q lifts at
  a level cost at most `sum_(j<q) |cos(pi j/q)|^(2K)` for q=8 or 9,
  since the cosine power has nonnegative Fourier coefficients. The
  zero character supplies one. At `Q=2^(hd+o(d))` this gives the
  critical rate. In contrast, an ordinary high lift of the alternating
  word has just the two center residues `8/17,9/17` interpreted modulo
  Q. For equal numbers of both phases and `Q>K` its ordered collision
  mass is `binom(2K,K)/4^K`, by counting draws of the second phase.
- **Short-range digit laws.** In a random window suppose that conditioning
  on the other sites makes any group at mutual distances greater than
  `R=o(log d)` independent, with one-bit probabilities bounded away
  from zero and one. Its coefficients tend uniformly to zero in the
  band `1<=|r|<=2^(d/15)` modulo `72^floor(d/40)`. On the 2-part the
  successive nontrivial digit phases `y_j`, centered modulo one, obey
  `8y_(j+1)-9y_j` integral and `|y_j|>=8^(-j)`. Two consecutive
  magnitudes below `1/18` force the exact homogeneous step. The 2-part
  has linear depth in this band. A run of such small phases starting at j
  has length at most `1+18j`. This gives at least a constant times
  `log d` marked sites and arbitrarily many at distances greater than R.
  Their conditional factors
  contract by a fixed amount. On the actual alternating lift, multiples
  of 17 give phase differences of only `r/(17Q)` turns, hence many
  large coefficients. Decay for a law does not transfer to the empirical
  centers of a word.
- **Thin arcs for ordered draws.** Choose `K=ceil(.03d)` sites
  independently and uniformly, and integrate the normalized character
  moment of order 2K. A circular tent of height one and half-width
  `delta=1/(2KM_m)` has nonnegative Fourier coefficients, at least
  `delta/4` at every integer of magnitude at most `KM_m`. Every
  difference of two tuples drawn from the first `m+1` sites lies in
  that range. At `m=floor(xd)` those pairs contribute at least
  `M^(-1) 2^(-(hx-.06 log2 x)d-O(log d))` to the moment. Already
  `x=1/2` gives an exponent below h. Thus `2^o(d)` arcs of
  polynomial width divided by `M_d` contain an exponentially vanishing
  fraction of the moment when `M_d` is comparable to `M lambda^d`,
  including on the orbit from 8. For uniformly weighted multisets the
  prefix factor is instead `[binom(m+K,K)/binom(d+K,K)]^2`.
- **Differenced exchange phases.** At angles x,y let
  `u_j=x(O_(j+1)-O_j)+y(M_(j+1)-M_j)`. The combinations
  `9u_j-8u_(j+1)` see just the bounded digit increments times x,y.
  On a square of side of order `1/sqrt(n)` around zero all squared
  distances to integers then sum to `O(1)`. A bound that penalizes
  only these differences leaves an integral of order at least `1/n`.
  On the identical octal trajectories the line `x=-y` even has every
  phase zero.

**12. Squeezing one integer form or fixing a companion scale.**

- **One form with free unread digits.** Fix a real entrance and the
  first m letters. For a form `sum c_j M_j` the coefficient of unread
  letter i, up to sign, is `b_i=(1/8)sum_(j>i)c_j lambda^(j-i-1)`.
  The feasible diameter is `sum_(i>=m)|b_i|`. Below one, the identity
  `c_i=8b_(i-1)-9b_i` bounds the total absolute coefficient mass
  strictly beyond m by less than 17. No nonempty terminal subpolynomial
  there vanishes at `9/8`, by the eight and nine needed at opposite ends.
  Crossing a gap of zeros multiplies its surviving tail by powers of
  lambda. Clearing its denominator on the preceding cluster and using
  `lambda^18>8` bounds the last occupied index by `j<m+19^16`. The
  form `9M_j-8M_(j+1)=e_j` realizes diameter one arbitrarily far out.
- **A fixed rational multiple of the amplitude.** Two growing positive
  integer binary followers cannot have distinct amplitudes in a reduced
  ratio `a/b` with `a,b<=8`. Their difference `bN_i-aM_i` is a
  bounded integer with deposits `0,b,-a,b-a`. Except at
  `{a,b}={1,8}` the deposits are distinguished at one end by reduction
  modulo eight or nine. The resulting finite graph forces eventual
  periodicity of both tapes. A repeating binary tail has its unique
  rational periodic start in `[0,1]`, by congruence at every repetition.
  In the exceptional case `N_i-(M_i-e_i)/8` is a bit which cannot
  switch without violating the companion digit bound. The original bits
  must then be monotone. At the scale `8/17`, even a successful digit
  split `e_i=f_i+f_(i+1)` gives only the rational companion
  `(8M_i+f_i)/17`. The prefix 01100110 from 925640 has such a split
  with `f_0=0`. Its first numerator is 5 modulo 17, and later
  numerator residues alternate in sign. The ordinary denominator
  condition survives a valid split.

A related two-branch problem illustrates the dependence on the slope.
For slopes `9/8,3/4`, let `p_i` be the product of the first i slopes
and `U_d=max_(s<=t<=d) p_t/p_s`. The rounded path
`z_(i+1)=ceil((p_(i+1)/p_i)z_i)` from one is bounded by `(d+1)U_d`,
by summing its rounding errors. On an interval realizing this ratio,
successive record products, divided by the initial product, grow by
at most `9/8`. Greedily subtract the largest eligible record from
a target below `U_d`. The remainder after a subtraction is less than
one eighth of that record. Stop below one. Each resulting subset accounts
for an interval of targets of length at most one. At the highest
difference between two masks, the lower records of the mask that skipped
it sum to less than that record. This comparison persists on every
positive rounded path because `z_i/p_i` is nondecreasing. Retain one
cardinality and pad identically. The upper and lower exponential scales
for the pairwise rounded-path test at mass `d+1` are thus `U_d`. Pure
contraction has `U_d=1`. On the actual branches `(9z+1)/8` and
`3z/4` the path `84,63,71,80,60,45` has the mass-three equality
`84+84+63 = 71+80+80 = 231`. Its successors give 197 and 200.
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule (2021), Conjecture 4.14, gives the related two-branch problem]].

## Few large coefficients or a compact certificate

*Proved.* A tape w fixes a class `a_w=9^(-L)A_L(w) mod 8^L`, represented
in `[0,8^L)`. A rational follower is a pair of integers `(q,Y)`, `q>0`,
such that `8Y_(i+1)=9Y_i-qe_i` has integer numerators through L
from `Y_0=Y`. Its height is `max(q,|Y|)`. The multiplier clears the
entire path. Reducing the fraction at the entrance can lose this property.
Write `nu(w)` for the least height with `Y/q` outside `[-2,1]`.
[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777 (tier 0) proves the following equivalence and both height comparisons]].

For this statement take the **largest** d with `d+2 floor(d/40)<=L`.
Write `k=floor(d/40)`, `n=d+1`, `Q=72^k`. Let `C_j` be the center
state of the least nonnegative integer follower of the `2k` letters at
j, for `0<=j<=d`. The past and future specify the center modulo
`9^k` and `8^k`. The least window entrance is below `8^(2k)`, so
`0<=C_j<Q`. Thus `M_(k+j)>=C_j` on every nonnegative integer
follower. Define

    U(r) = (1/n) sum_(j=0)^d exp(2 pi i r C_j/Q),
    B(w) = number of integers r with 1 <= |r| <= floor(2^(d/15)) and |U(r)| > 1/2.

The proposed dichotomy says that for some `c>0` **every** sufficiently
long binary tape has `B(w)<=2^(d/16)` or has a compact certificate of
gain at least `2^(cL)`. Here are the two measurements in that statement.

- Write `D=8^L`. All paths are vectors of the lattice
  `Y = q a_w mod D`, of determinant D. A compact entrance is a vector
  `(G,P)` with `G>0` and `-2G<=P<=G`. Write `G_*` for its least G.
  For every integer follower `M>=2`, the positive multiple `GM-P` of D
  gives `M>=(D+P)/G`. Comparing a compact and an exterior vector gives
  `D<=|GY-qP|<=3G nu(w)` at the exterior minimum. Conversely a
  least-multiplier compact vector is primitive in the lattice. If
  `G_*>1`, complete it to a basis and split it into two basis vectors
  of positive first coordinates below `G_*`. Their slopes lie on
  opposite sides of the compact interval by minimality. If the vectors
  are `(g,-s),(f,t)`, their determinant is
  `gt+fs >= G_* min(s,t) >= G_* nu(w)`. For `G_*=1` the ordinary
  lifts give `nu(w)<=D` directly. Thus the best full-tape gain satisfies
  `nu(w)<=D/G_*<=3nu(w)`.
- For any follower of height S, `qC_j=Y_(k+j) mod Q` and
  `|Y_i|<=2S lambda^i`. On the first `ceil(d/2)+1` centers, frequencies
  that are small multiples of q therefore have small phase errors.
  Average the nonnegative squared geometric sum over these multiples,
  with triangular weights in frequency. The early centers constitute
  more than half the sample, giving
  `S(1+B(w)) >= 8^(2k)/(64 n^2 lambda^ceil(d/2))`. Since
  `3/20-h/2>1/16`, few large coefficients force exponential S.
  This test holds in particular at the least exterior rational height.

It follows that the proposed dichotomy is equivalent, allowing a change
of exponent, to `nu(w)>=2^(gamma L)` for some `gamma>0` on **all**
sufficiently long binary tapes. Each alternative implies that bound, and
the bound itself gives the compact alternative. The card also proves the
universal equivalence for a certificate on a subinterval `[a,a+l)` with
odd multiplier G, all numerators in `[0,G]` and gain
`8^l/(G lambda^a)`. That converse uses long subwords and their binary
complements. Large gains for these two types of certificate need not occur
on the same segment. The rational growth assertion is open. It implies
the integer growth assertion by taking `q=1`. An implication in the
other direction for this two-alternative dichotomy is unknown.

## Thinning the ties at the prescribed start

Return to `n=d+1` and `L=19d+24`. Take `b=10000` dividing n. In each
consecutive block of b sites choose uniformly a vector with entries in
`{0,...,8}` of total mass 300, independently across blocks. Thus
`K=3n/100=ceil(.03d)`. For two independent rows u,v write
`O(u)=sum_j u_j O_j` on the **fixed** reference orbit from 8. Condition on
`O(u)=O(v)`. This samples ordered pairs, so a fiber of size m has weight
proportional to `m^2`.

**The open thinning statement.** Retain pairs of reduced mass
`s>=n/10000`. Let j be the last differing site and a the last index
`a<=j` with `sum_(i<a)(u_i-v_i)O_i=0`. Require `j-a>=n/20`, so the
last return to equality crosses a linear number of sites. Is there
`epsilon>0` such that for every sufficiently large admissible n and
**every** binary follower of L digits from `2<=M<=1+K8^d`, at most a
fraction `2^(-epsilon n)` of the retained reference pairs satisfies

    P_(u-v)(e) = M G_(u-v) ?

This asks how much squared reference-fiber weight survives at the
particular integer that follows the whole word. The opposite quantifier,
allowing a new root for each pair, already has the rational witnesses above.

*Derived here, using a published interval estimate.* Write `p_O,p_Z,p_OZ`
for the probabilities of reference equality, ordinary equality and both,
including the diagonal. Let `S=[x^300](1+x+...+x^8)^b` and
`eta=(log2 S)/b=0.19514429...`. Inclusion-exclusion in
`(1-x^9)^b/(1-x)^b` gives `S times 8^b > 2^(b/50) times 9^b`. Reverse and normalize
the blocks in the homogeneous sum. This gives an equally weighted
self-similar measure on the line with S translations and contraction
`lambda^(-b)`. After m sites, a multiple of b, distinct finite
translations are separated by at least `9^(-(m-1))`, as clearing the
denominator and reducing the last differing coefficient modulo nine shows.
The similarity dimension exceeds one.

*Reported* from Shmerkin's interval theorem. For an equally weighted
homogeneous self-similar measure on the line with these two properties,
an interval I has mass at most `C_alpha |I|^alpha` for every
`0<alpha<1`. The author checked the theorem statement in the paper's
third arXiv version and verified the hypotheses above. The interval
estimate itself is the outside input.
[[../library/shmerkin_2019_furstenberg_intersection_lq_norms/_index|Shmerkin (2019), Theorem 6.2, gives the interval estimate under exponential separation]].

*Derived here.* The remaining infinite tail shifts the normalized finite
sum by `O_b(lambda^(-m))`. Hence an
interval of width `O(K+1)` in the unnormalized homogeneous sum on m
sites has probability at most `C_(alpha,b)((K+1)lambda^(-m))^alpha`.

**The size of the reference set.** Write
`O_i=gamma lambda^i+w_i`, using the infinite backwards shadow, so
`0<=w_i<=7` and `1<=gamma<=8`. A fixed octal sum puts A in an
interval of width at most `7K/gamma`. The interval estimate bounds
the largest atom, hence `p_O`. In the other direction the integer
range and Cauchy's inequality give `p_O>=1/(1+8K(lambda^d-1))`.
Letting alpha tend to one gives `p_O=2^(-hn+o(n))`.

The two restrictions on pairs discard an exponentially small fraction of
that weight. The reduced-mass ball of radius `r=n/10000` has rate
less than `1/400`. Indeed its largest upper bound from the two binomials
in V(r) is `[e^2 K(n+r)/r^2]^r`, with base less than `2^25`.
Divide by the total population `S^(n/b)` and use `eta-h>1/50`.
For j before `.95n`, round `.95n` up to a block boundary k. The suffix
from k agrees, so its contribution is at most `S^(-(n-k)/b)p_O(k)`,
where `p_O(k)` counts reference equality on the first k sites with the
same block law. Relative to `p_O` this costs
`2^(-(eta-h)(n-k)+o(n))`. Finally, on the last excursion the two state
sums agree overall. After rebasing at a, its homogeneous difference is
nonzero by the cap eight, and has magnitude at least `8^(-(j-a))`.
The octal shadow then gives `lambda^a 8^(-(j-a))<=7K`. For
`j>=.95n` this forces

    (3+h)(j-a) >= h j - log2(7K) > (3+h)n/20

for large n, since `18h>3`.

**From thinning to height.** A binary integer follower of positive length
from `M>=2` starts at least at 8. The map f is nondecreasing, so
`xi=M_L/lambda^L>=O_L/lambda^L>=gamma`. At fixed Z the integer O has
at most `8K+1` values, by subtracting `(gamma/xi)Z` and bounding the
two shadows. Thus `p_Z<=(8K+1)p_OZ` by Cauchy's inequality within
each Z-fiber. Thinning the retained pairs and discarding the exceptions
above gives `p_OZ/p_O<=2^(-c n)` for some `c>0`. At least `1/p_Z`
ordinary sums are distinct. Their integer range forces exponential M.
Above the height cutoff the capped rows already separate. Truncating a
general word to the preceding admissible horizon costs only `O(b)` digits,
so this gives exponential `E(L)` for every sufficiently large L.

**From height to thinning, with the same sampler and horizon.** If
`E(L)>=2^(delta L)` eventually, choose t a multiple of b with
`t/n -> u` for a sufficiently small fixed `0<u<1`. Then
`M-1>K8^t` and all ordinary sums on the first t sites separate.
Rebase the remaining sites at power zero. An ordinary tie requires
their homogeneous sums to differ by at most `2K`, by subtracting the
low homogeneous sums and using the binary shadow bound. Conditioning
on one high row, this event costs at most
`2^(-alpha h(n-t)+O_(alpha,b)(log n))`. For a fixed high pair the
required difference of low ordinary sums is fixed. The independent low
blocks realize it with probability at most `S^(-t/b)`, by injectivity.
Choose alpha close enough to one that `eta u+alpha h(1-u)>h`. It follows
that `p_Z<=2^(-(h+c)n)` for some `c>0` and large n. Dividing by the
retained reference weight gives the proposed exponential thinning.

**A statistic of the actual tape.** Let `T_j` count all ordered
reference pairs, **including** the diagonal and the two discarded classes,
for which `Z(u)=Z(v) mod 8^j`. Each state used in this test is given
by the digits

    M_i = sum_(k<j) 8^k 9^(-k-1) e_(i+k)   mod 8^j.

Inside one reference fiber the ordinary sums have diameter at most
`K(1+7M)`, by subtracting `(xi/gamma)O`. Take the first J with
`8^J>K(1+7M)`. Under the cutoff, `J<=d+O(log d)`, within the
available tape. Thus `T_J/T_0=p_OZ/p_O`. The cells specified by
`(O,Z mod 8^j)` split into at most eight children. Summing squares
of their sizes gives `1/8<=T_(j+1)/T_j<=1`. The logarithms telescope.
Since `-log2(1-x)` is bounded above and below by positive constant
multiples of x on `[0,7/8]`, the open statement is equivalently

    sum_(0<=j<J) (1 - T_(j+1)/T_j) >= c' n

with a uniform positive constant. The use of unfiltered pairs gives the
child-square bound. The earlier exception estimates justify returning to
the retained pairs. For a finite illustration take 32 sites, choose one
per consecutive four, and lift the 613 binary digits that give the parity
of the number of ones in the index written in base two, starting at index
zero. Direct enumeration on the least nonnegative lift gives
`T_0=40749472`, `T_1=8119960`, `T_2=1877702` and 65536 exact joint
pairs. This is a different finite sampler. On the orbit from 8 itself
`Z=O`, all ratios are one and the displayed sum is zero at every length.
Even its mass-two tie that splits in time at 30 contributes no loss of
reference weight in this statistic.

## Where the alphabet enters

*Derived here.* For one unsigned row put `U_t=sum_j u_j e_(t+j)`.
Euclidean division gives

    Z_(t+1) = f(Z_t) - floor(U_t/8).

The correction vanishes for every allowed row and word exactly when
`RK<=7`. If `RK>=8`, repeat a site carrying R to see a correction.
For a difference at an equality, the corresponding step is
`8|D_t` and `|D_t|<=Rs`. The conclusion `D_t=0` uses the **size**
of a signed total of the actual letters. This is where the two
alphabets acquire different thresholds. The bounded-mass distinction
alone has zero rate per site at sublinear mass.

Two tests apply to a proposed hypothesis for gaining rate on every
binary follower.

1. **Restrict it to a low follower.** Insert the consecutive windows of
   one proposed small ordinary integer start into the hypothesis. Their
   centers already obey `C_j<=M lambda^(k+j)`, their peaks and their
   range reflect that height, and their limits need not supply an early
   repeated window. Run the same test on the growing eight-digit orbit
   from 8. A claimed uniform saving must identify what fails there.
2. **Evaluate it on the lattice of rational followers.** Compact paths
   are lattice vectors. If a polynomial F in the shift annihilates
   the digits throughout an interval, `F(shift)Y` has homogeneous
   evolution, so its initial value divided by the appropriate power of
   eight is an integer-valued linear functional on the lattice. Two
   identical windows likewise give one center difference divisible by
   their common modulus. These divisibilities hold for both alphabets.
   To use them for a binary gain, identify a restriction on the actual
   letters or on the weight of pairs at the prescribed ordinary root
   that survives the first test. The full feasibility of one difference,
   the squared weight of all such differences, and the entropy of a
   conditional digit total are three separate quantities.

## What this page does not give

Packing gives a count at the critical rate. Copied stretches give a
height bound under their stated repetition hypothesis. The dichotomy
characterizes a lower bound for rational followers. Thinning at the
unshifted reference characterizes a lower bound for ordinary integer
followers. A uniform saving for those reference pairs is still missing.
The fixed binary starts 0 and 1, corresponding to `x=-7,-5`, lie
outside the integer question. The periodic rational cycle through
`8/17` has zero expanding amplitude. The orbit from 8 has ordinary
integrality and positive amplitude, but uses the wider alphabet. Each
of these examples accounts for a different hypothesis.

The ledger, theory and research pages, and the library were searched
on 2026-12-11 for reference ties, thinning of ties, least rational and
least binary or integer followers, and few large coefficients. Within
these sources the unrestricted integer growth assertion remains open.
Even the qualitative assertion `E(L) -> infinity` would exclude the
two-block infinite word. Neither that exclusion nor any of the open
cycle or divergence kills follows here.
[[research/kills_and_linear_floor/common_wall|The common wall gives the other forms and their standing]].
