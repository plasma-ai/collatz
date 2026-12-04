---
name: research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers
title: Rational followers of small height in the log-depth family
desc: |
  A route to the hop bound of the log-depth family of L527 through
  rational followers of small height, and why it stops: positive rational
  followers of small height exist, so a proof cannot pass through
  rational followers of all signs. One proved obstruction, and reports:
  a family of positive followers at every depth, certificates against
  followers, an exact finite test for the hop bound at fixed depth,
  periodic completions, and mechanisms that act on one integer.
tags: []
sources: []
created: 2026-12-04T01:20:44Z
updated: 2026-12-04T05:14:11Z
---

# Rational followers of small height in the log-depth family

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|..]]

***

**This route to the hop bound looks for a rational follower of small
height where no certificate is cheap. It stops because such followers
can be positive.**
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family has the target, the hop bound, the notation, and what "proved obstruction" and "report" mean here]].
The sections after the first paragraph are reports: the hop bound at
one fixed depth, periodic completions of a prefix, and five mechanisms
that act on one integer.

A window with no cheap certificate was expected to have a rational
follower of small height, and that follower was expected to be a
negative periodic point, as in clause (d) of L13507.
**Proved obstruction to the second half:** positive rational followers
of small height exist. L13507's evidence has one below 2 for the word
`0101` at depth 12, where the least positive integer follower has 69
bits. So "the rational follower of least height is negative" is false,
and a proof cannot pass through rational followers of all signs.
*Report:* a census of several hundred thousand windows at depths 7 to
12 found positive rational followers below the natural cutoff at the
rate of the uniform model, and found that the converse "no cheap
certificate implies a small rational follower" fails for the word
`0^(L-1) 1`.

The sections below are reports. Each says what stands behind it. None
of the programs behind their figures is in the repository, and no
figure was rerun.

## The hop bound at fixed depth

In this section a word has N letters at one depth `d >= 7`, and every
head, the last one included, has `v_2(y_i + 1) = d` exactly. The hop
bound is taken in the form of L13513, `log2 y > 4 (N - d)`, and
`U = 2^(4(N-d))`. For a word v put `S(v) = a |v| + B(v)`, with
`B(v)` its number of ones. A **follower** may be a rational with odd
denominator, and its **height** is the larger of its denominator and
the absolute value of its numerator, in lowest terms.

*Report, not derived here.* No second reader has read the arguments of
this section. The one reading of the work they come from covered the
statements that are now
[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513]]
and nothing else.

### One follower in the box, and what the hop bound says of it

The followers `p/q` of a word w of N letters are the pairs with q odd
and

    p = q z_w     modulo P_w,     P_w = 2^(S(w)+d+1),

with `z_w` the least positive integer follower. The block law, run
backward from the last head, gives this in both directions. If `p/q`
and `p'/q'` both follow w, then `P_w` divides `p q' - p' q`. So at
most one follower has height at most H when `P_w > 2 H^2`.
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (c) has the same determinant argument for a bare word of parities]].
For `N >= d` the inequality `P_w > 2 U^2` always holds, because
`S(w) + d + 1 - (1 + 8 (N - d)) >= (a - 8) N + 9d > 0`. So for each
word the hop bound has three equal forms:

- every positive integer follower of w is above U;
- `z_w > U`;
- the box of height U holds no follower of w, or the one follower it
  holds is negative or has a denominator above 1.

The third form is the exact sense of "the rational of small height on
a long window is not a positive integer". An empty box already gives
the bound.

### Positive rational followers of small height at every depth

**Statement.** Fix `d >= 7`. For every `n >= 1` and every word V of n
letters that begins with 1, the word `0^n V` has a rational follower
x with `0 < x < 2`, with odd denominator above 1 and height at most
`c_d (2A)^n`, where `c_d` depends on d only. Since `D > 4A`, this is
below `(A D)^(n/2)` for large n. That is the cutoff `(A D)^(N/4)` for
a word of `N = 2n` letters, below which the follower of least height
had been expected to be negative. So the page's one example at depth
12 is a member of a family at every depth and every length.

*Argument.* Put `K = 2^(d+1)` and `z = -C/(D - A)`. The number z is
the fixed head of the block with letter 0. It lies in `(-2, -1)`, has
odd denominator and is `2^d - 1` modulo K. Let r be an integer
follower of V and put `m = K 2^(S(V))`. The followers of V, rational
ones included, are the numbers with odd denominator in the class of r
modulo m: a difference is multiplied by `D^n/2^(S(V))` along the word,
and it keeps every depth exactly when m divides it. The first letter
of V is 1. With `r'` the next head of r, the block law gives
`D (r - z) = A (2 r' - z)`, so `v_2(r - z) = a`. Put `L = m/A` and
choose an odd `u > 0` and an integer `w > 0` with

    6 L/A^(n+1) < u <= 6 L/A^(n+1) + 2,
    w = D^n u ((r - z)/A)^(-1)  modulo L,     A^(n+1) u/3 < w < A^(n+1) u/2.

The interval for w is longer than L, so w exists, and w is odd. Take

    x = z + A^(n+1) u/w.

Then `0 < x < 2`. After `i <= n` blocks with letter 0 the head is
`z + A^(n+1-i) D^i u/w`. It has depth exactly d, since `a >= d + 1`.
At `i = n` the congruence for w puts the head in the class of r modulo
m, so the rest of the word follows. Every head is positive, because
the first is and the block maps keep the sign. A positive integer of
depth d is at least `2^d - 1`, so x is not an integer. Write
`z = -C_0/E_0` in lowest terms. Then x has denominator dividing
`E_0 w`, and since `x < 2` its height is at most
`2 E_0 w < E_0 (6 L + 2 A^(n+1))`, with
`L = (K/A) A^n 2^(B(V))`. ∎

The same construction works after any periodic prefix. Let the first n
letters U be a prefix of a periodic word, with negative periodic heads
of common denominator `E_0`, and let V be any word whose first letter
differs from the periodic continuation. Then `U V` has a follower
`0 < x < 2` of height below `E_0 (6 K 2^(S(V))/A + 2 A 2^(S(U)))`.

An integer follower y of the same word `0^n V` still pays: its
difference from z gives `v_2(E_0 y + C_0) = a (n + 1)`, and
`E_0 y + C_0` is a positive integer, so it is at least `A^(n+1)`. For a
rational `p/s` the same number is `E_0 p + C_0 s`. A large denominator
pays the divisibility while the real value stays below 2.

**How this relates to L13560.** L13560 is about a bare word of
parities and its least positive height `h_+`. The statement above is
an upper bound for `h_+` on the parity words of `0^n V` at depth d.
It does not contradict the floor of L13560 (b): that floor is
`delta_M L - M - 1` for a word of L parities with M letters 0, and
here M is of order `n (a - d)`, so the floor is below 0. L13560 (e)
has the least case of the same thing in bare parities: one letter 0
after `1^m` brings the least positive height from `2^(2m-1)` to below
`2^m`. And L13560 (d) turns the upper bound into a lower bound for
integers: when `h_+` is below the least integer follower, their
product exceeds `2^L`. With `h_+ <= c_d (2A)^n` and `L >= 2 a n` this
gives an integer follower above `A^n/(c_d 2^n)`. That agrees with the
bound of the last paragraph up to the factor `2^n` and a constant that
depends on d.

### Certificates on interior heads, and what their absence gives

Fix `r >= 1` and a word of `N >= 2r` letters. Its **interior heads**
are `y_r, ..., y_(N-r)`, and there are `n = N - 2r + 1` of them. Put
`m = (A D)^r`. For an integer follower, the r letters before a head
fix it modulo `D^r` and the r letters after it fix it modulo `A^r`.
So each interior head has a residue `rho_i` modulo m that depends on
the letters only. A **certificate** of weight `Gamma` is a non-zero
vector `kappa` of non-negative integers with
`sum_i kappa_i rho_i = 0` modulo m and `sum_i kappa_i <= Gamma`.

**Statement.** (i) A certificate of weight `Gamma` gives
`max_i y_i >= m/Gamma` for every positive integer follower. (ii) If no
certificate of weight `Gamma` exists, there are an integer t and
integers `Y_i = t rho_i` modulo m, not all 0 modulo m, with
`max_i |Y_i| <= C_n m/Gamma`, where `C_n = n (n + 1)(2n + 1)/6`.
(iii) No function of n alone turns (ii) into a rational follower of
height at most that function times `m/Gamma`, uniformly in d. At a
fixed depth the best factor for the interior heads grows like
`(2A)^(n-1)`. If the follower must also pass the r letters on each
side, the factor is unbounded with d and n both fixed.

*Argument for (i).* `sum_i kappa_i y_i` is a positive multiple of m and
is at most `Gamma max_i y_i`.

*Argument for (ii), in outline.* The vectors `kappa` with
`kappa . rho = 0` modulo m form a lattice, and its dual is
`Z^n + Z rho/m`. The simplex `x >= 0`, `sum x_i <= Gamma` holds an
open ball of radius `Gamma/(n + sqrt(n))`, and by hypothesis the ball
has no point of the lattice. So the covering radius is at least that.
For a lattice of rank n the product of the covering radius and the
least length of the dual is at most `(1/2) sqrt(C_n)`: project off a
shortest vector, use that in rank j the product of the least lengths
of a lattice and its dual is at most j, and induct. So the dual has a
non-zero vector u with `Gamma ||u|| <= C_n`, and `Y = m u` serves. For
`Gamma <= C_n` take `t = 1` and centred residues.

*Argument for (iii).* On a constant word `beta^N` every `rho_i` is the
fixed head `f = -C/(D - A 2^beta)` modulo m, a unit. So the least
weight of a certificate is m at every r, and `t = f^(-1)` gives
`Y_i = 1`. Write `f = -u_0/v_0` in lowest terms. If `p/s` follows
`beta^j (1 - beta)`, then at the last block the two terms of
`D (y_j - f) = A 2^(1-beta) y_(j+1) - A 2^beta f` have valuations a
and `a + 1` in some order, and each earlier block adds `a + beta`. So

    v_2(p v_0 + s u_0) = (a + beta) j + a,     height(p/s) >= 2^((a+beta) j + a)/(u_0 + v_0).

For the word `beta^(N-1) (1 - beta)` the residues `rho_i` are those of
`beta^N`: the one window that reaches the changed letter has it as its
last letter, which does not enter the residue. So the least weight is
still m, while every rational follower has height at least
`2^((a+beta)(N-1)+a)/(u_0 + v_0)`. With d and n fixed and r growing,
no bound of the kind in (iii) holds. For the interior heads alone the
word `1^r 1^(n-2) 0 1^r` gives the factor `(2A)^(n-1)` from below, and
half of the modulus `P_w` of the interior word gives it from above. ∎

So the absence of a cheap certificate gives small signed residues and
does not give a rational follower of small height. This is the
statement behind the word `0^(L-1) 1` in the first paragraph of this
page.

At large weights the converse does hold, by the same source. If no
certificate of weight `Gamma` exists and
`Gamma > C_n max(2 (D + 2A), 2^d D^r)`, there is a rational follower
of the interior word whose height at every interior head is at most
`(D + 2A) C_n m/Gamma`. As the source argues it, the first bound
makes the differences `A 2^(b_i) Y_(i+1) - D Y_i` of the residues of
(ii) one non-zero integer, so that a fixed rational multiple of the
`Y_i` satisfies every block equation of the interior word, and the
second bound gives the test of depth at the last interior head. The
example of (iii) for the interior heads is at the weight
`(D^r - 1)/2`, which is below that threshold.

Computed at depth 7 with `r = 1`, where `m = 1119744`:

| Word | Interior word | Least weight of a certificate | Least height on the interior word | Least height on the word | Follower of least height |
| --- | --- | --- | --- | --- | --- |
| `000` | `0` | 1119744 | 345 | 2059 | `-2059/1675` |
| `001` | `0` | 1119744 | 345 | 188167 | `-151175/188167` |
| `0000` | `00` | 1119744 | 2059 | 2059 | `-2059/1675` |
| `0010` | `01` | 1536 | 9869 | 3412753 | `3412753/3025263` |
| `00010` | `001` | 1536 | 188167 | 95417345 | `87840639/95417345` |
| `11101` | `110` | 1536 | 206471 | 262197043 | `8505677/262197043` |

On `001` both interior heads have the residue 642431 modulo 1119744.
The last three rows have positive followers of least height.

### An exact finite test for the hop bound, and one open inequality

**Normalized heads.** A head of depth d is `y = 2^d - 1 + 2^(d+1) x`
with an integer `x >= 0`. In this coordinate the block law reads

    A 2^b x' = D x + j_b,     j_b = (D - 1)/2 - 2^(a+b-d-1) (2^d - 1),     0 < j_b < D - A 2^b.

A head has at most one predecessor: the two letters ask for different
classes of `x'` modulo 3. For a word v let `x(v)` be the least
normalized head that follows v. The followers of v are the class of
`x(v)` modulo `2^(S(v))`.

**The carry field.** Fix `r >= 1`. At a place of a word with r letters
u before it and r letters v after it, put `m = D^r 2^(S(v))` and let
`0 <= R < m` be the residue that the letters u fix modulo `D^r` and
the letters v fix modulo `2^(S(v))`. Every follower has its normalized
head at that place in the class of R modulo m. Its **upper quotient**
is `k = floor(x/m)`. Move one letter to the right: let b be the letter
at the place, s the new letter on the right, and `R', m', k'` the new
values. Then

    e = (D R + j_b - A 2^b R')/m   is an integer,     A 2^s k' = D k + e,     -A 2^s < e < D.

The first statement follows from the block law and
`A 2^b m' = A 2^s m`. The integer e depends on the `2r + 1` letters
only. Call the step a **zero edge** when `e = 0`. A path of l zero
edges that ends at the `2r` letters v exists exactly when `x(v)` has l
predecessors in a row.

**The test.** Let `N > d` and put

    r = ceil((7N - 5d)/(2 (a + 3))),     t_0 = N - 2r.

If a positive integer `y <= U` follows N letters, its normalized head
after `t_0` letters is below `(y + 2) 8^(t_0)/2^(d+1)`, which is at
most `2^(2ar)`. So it is `x(v)` for v the last `2r` letters. Hence,
for each word v of `2r` letters, go back from `x(v)` for `t_0` blocks.
If a step has no predecessor, no word that ends with v has a follower
`y <= U`. If all `t_0` steps exist and end at a normalized head
`x_0`, exactly one word that ends with v has such a follower when
`2^d - 1 + 2^(d+1) x_0 <= U`, and none otherwise. This decides the hop
bound for every word of N letters at depth d by going back from
`4^r` heads.

**One open inequality.** For a path of l zero edges at radius r that
starts at a word u of `2r` letters and appends the letters
`s_1, ..., s_l`, put

    P = prod_(i=1..l) (16 D/(A 2^(s_i))) / ((A/16)^(2r) 2^(B(u))).

The report states two things. Every follower `y <= U` of a word of N
letters gives a zero path with `P > 2^(5d)/D^2`, at the radius
`r = ceil((4N - 5d + Lambda)/(2h))` with
`Lambda = (h - a) N - B(w)`. And every zero path with
`P >= 2^(5d+1)` gives a follower `y < U` of the word of its
`l + 2r` letters. The two thresholds differ by the factor `2 D^2` at
every radius and every length. So the open statement

> for some `d_0`, every `d >= d_0`, every `r >= 1` and every zero path
> at radius r: `P <= 2^(5d)/D^2`

would give the hop bound at 4 bits a letter for every N at every depth
from `d_0`. That is more than Theorem A needs: it would exclude a
positive integer on every word of two blocks at one depth.
No bound uniform in r is known at this threshold.

*Why the first half holds.* With `y + 2 < 2U`, the normalized head
after `l = N - 2r` letters is below
`2^(4N-5d) D^l/2^(S of the first l letters)`, and the choice of r
makes that at most `2^(S(v))`. So the head is `x(v)` and the l steps
are zero edges. The strict inequality
`2h (r - 1) < 4N - 5d + Lambda`, written out, is `P > 2^(5d)/D^2`.

**Computed.** At depths 7, 8 and 9 the least follower was found for
every length from 1 to 55.

| Depth | Bits of the least follower at 14, 32, 40, 50, 55 letters | The hop bound holds for every word through |
| --- | --- | --- |
| 7 | 127, 279, 346, 430, 471 | 124 letters |
| 8 | 143, 308, 386, 475, 527 | 139 letters |
| 9 | 169, 378, 468, 577, 636 | 167 letters |

The last column uses that a follower of more letters is at least the
least follower of 55. Each of the 165 least followers fails at its
next block. The longest path of zero edges was found for every radius
through 23 at depth 7 and through 22 at depths 8 and 9: at radius 22
it has 4, 3 and 3 edges.

A census of the box of uniqueness, with `H = floor(sqrt((P_w - 1)/2))`,
for every word of 26 letters:

| Depth | Words with a positive follower in the box | With a negative one | Empty | Bits of the least positive height | Positive at or below U |
| --- | --- | --- | --- | --- | --- |
| 7 | 13,574,742 | 13,598,292 | 39,935,830 | 114 | 0 |
| 8 | 13,584,197 | 13,591,450 | 39,933,217 | 128 | 0 |
| 9 | 13,564,649 | 13,594,692 | 39,949,523 | 154 | 0 |

So about a fifth of the words have a positive rational in the box, as
many as have a negative one. The negative ones are not all periodic
points. At 23 letters and depth 7, of the negative followers whose
last head lies between the two fixed heads, 1,901 are periodic from
the start, 6,094 become periodic later, 70 leave the interval and 75
fail a later block. The word `0001101001010100` at depth 7 has the
negative follower `-357009765968409530904771/289107122475192203801411`,
whose last head is in the interval and whose next block fails for both
letters.

**The same test on the October pages.**
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/height_search|The page on the join of two prefixes has the forward form: it lists every integer below a height on a short prefix, for a fixed odd denominator and both signs, and follows each through its forced letters]].
The test above goes backward from the last letters and is for positive
integers.
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/parity_cylinder_separation/finite_results|Its evidence excludes every such number of absolute value at most 2^(floor(25M/8)) on the plateaus of M = 2 to 128 letters, at the denominators 1, 3, 5 and 7]].
That is the plateau length at depths 7 to 13. The table above is for
longer words at depths 7 to 9 and for 4 bits a letter.

## Periodic completions of an observed prefix

A rational with a periodic parity word that agrees with the word of
the family for a long time is a rational follower. If it agreed for
longer than its height allows, no positive integer could have the
word. This section reports that for almost every word it does not.

*Report, not derived here.* No second reader has read this argument.

**Setting.** Let w be a word of the family, read as raw parities, and
`xi` the 2-adic integer with that parity word. For raw times
`0 <= s < t` let X be the first s parities and V the parities from s
to t. Let j be the number of whole blocks before t and d the depth of
the next block. Let Y run over the strings of at most
`floor(j/(4096 d^2))` further blocks of depth d, with either letter,
the empty string included. Let `rho` be the rational whose parity word
is `X (V Y)^infinity`. If a positive integer n has the word w, then
for `rho = p/q` in lowest terms the integer `n q - p` is not 0 and

    2^(v_2(n - rho)) <= |n q - p| <= (n + 1) height(rho).

So the word would be excluded if
`max over s and Y of (v_2(xi - rho) - log2 height(rho))` were
unbounded above as t grows.

**Statement.** Give the letters independent fair values. Then almost
surely, for all large j, every t with j whole blocks before it, every
`s < t` and every allowed Y,

    v_2(xi - rho) - log2 (the denominator of rho) <= -j/2.

The cuts may lie inside a block, and the period may cross a change of
depth. So on almost every word no periodic completion, even with
`j/(4096 d^2)` blocks chosen freely at its end, comes within `j/2`
bits of excluding an integer.

*Argument, in outline.* For a finite string W of parities with `k(W)`
ones, following W from y gives `(3^(k(W)) y + c_W)/2^|W|`. Put
`W = V Y`, `Delta = 3^(k(W)) - 2^|W|`, and `G = gcd(|Delta|, c_W)`.
The periodic part starts at `z = -c_W/Delta`, of denominator
`|Delta|/G`. With `y_X` the value that X gives from 0 and
`mu = min(k(X), v_3(z - y_X))`, the reduced denominator of `rho` is
exactly `3^(k(X)-mu) |Delta|/G`. Let L be the number of parities after
t on which w agrees with `Y (V Y)^infinity`, so that
`v_2(xi - rho) = t + L`. With `E(t) = alpha K(t) - t`, `K(t)` the
number of ones before t, and `E_W = alpha k(W) - |W|`,

    v_2(xi - rho) - log2 (denominator) = -E(t) - alpha k(Y) + L + alpha mu + log2 G - log2 |1 - 2^(-E_W)|.

Here `E(t) >= j`, since each block adds more than 1 to E. The four
corrections are bounded with `R = 2g + ceil(32 log2(2j))`, g the
largest number of blocks allowed in Y.

- *L.* Agreement through R further blocks fixes R letters, so L
  exceeds a constant times `d R` with probability at most `2^(-R)`.
- *mu.* Vary the R blocks before s. The two letters of a block give
  different residues modulo 3, so the `2^R` choices give different
  classes modulo the power of 3 of those blocks. At most one agrees
  with z, so `mu` exceeds a constant times `d R` with probability at
  most `2^(-R)`.
- *G.* Vary R blocks inside the period, keeping their number of ones.
  Then `Delta` is fixed and the numerators differ by a common unit
  times an integer below `2^(1+2dR)`. So two of the divisors G have a
  common part of at most `1 + 2dR` bits, and for any k of them
  `sum log2 G <= log2 |Delta| + (k (k - 1)/2)(1 + 2dR)`, because
  their product divides their least common multiple times the product
  of their common parts. So in each class fewer than k choices have
  `log2 G` above `log2 |Delta|/k + (k - 1)(1 + 2dR)/2`. With
  `k = 32 d` this bound is below `j/4`.
- *The last term* is at most 1 in absolute value once the period has
  R whole blocks, and `O(d R)` otherwise.

The number of triples of two cuts and a string Y is
`O(j d^2) 2^(g+1)`, and the sum of the failure probabilities over j
converges. ∎

**What it leaves.** A positive integer with the word could choose
letters that are not typical, so this excludes nothing. It closes the
expectation that a periodic rational of small height shadows a
typical word of the family. The report leaves one question open:
whether, with about `M/d` free blocks at the end of the period, some
choice makes the denominator `Delta/gcd(Delta, c_W)` smaller than
`2^t` by an unbounded factor, at unbounded depths, for every word.

## Mechanisms that act on one integer

The next statements are about one positive integer s and the set E of
the 2-adic integers whose parity word is a word of the family. E is
compact, and Theorem A says that E has no positive integer. Here hop
i of the word has depth `f_i = floor(log2(i + 1)) + 6`, and
`a_i = floor(alpha f_i) - 2`.

*Report, not derived here.* No second reader has read these arguments.
Their author checked them against exact computations at small sizes.

### Polynomial 2-adic certificates on the set of followers

A **certificate** for s is an integer polynomial P with
`0 < |P(s)| < 2^(h_E(P))`, where `h_E(P)` is the least `v_2(P(x))`
over x in E. It excludes s from E, since `P(s)` would be a non-zero
multiple of `2^(h_E(P))`.

**Statement.** Define `R_i` as the limit of the backward recursion
`R_i = a_i + R_(i+1)(R_(i+1) + 1)/(2 R_(i+1) + 1)`, and give letter 0
at hop i the probability `(R_(i+1) + 1)/(2 R_(i+1) + 1)`,
independently. Call the product measure `mu`. For s outside E let y be
a nearest point of E, `l = v_2(s - y)`, k the number of free letters
of y that come before the place l, `C_k` the set of the points of E
with those k letters, and `S_k = sum_(i<k) (a_i + b_i)`. Then

    sup over P with P(s) not 0 of (h_E(P) - log2 |P(s)|)/deg P = mu(C_k) (S_k + R_k - l),

and the least degree `n(s)` of a certificate satisfies
`c/mu(C_k) <= n(s) <= c'/mu(C_k)` with absolute constants, so
`log2 n(s) = k + O(k/log(k + 2))`. For s in E the supremum is 0 and
there is no certificate.

*Argument, in outline.* Two points of E whose first different letter
is letter k differ at the 2-adic place `S_k + a_k` exactly. So the
valuation of a difference is a sum over the common letters, and the
recursion makes the mean of `v_2(x - y)` over y, for the measure
`mu`, equal to `R_0` at every x in E. At s outside E that mean is
`R_0` minus the right side above. For the upper bound, interpolate a
power `P^g` at `g deg P + 1` points of E chosen as quantiles of `mu`
and bound the Lagrange coefficients at s by those means. For the lower
bound take the product of `X - z_j` over integers `z_j` close to the
same points. The least degree comes from an exact recursion for the
largest common valuation of a product of n linear factors with roots
in E.

**What it gives at a point of E: nothing.** The method gains only at
the first failure of s. If s never fails, the gain is 0 at every degree.
The missing step is that a positive integer has a first failure, which
is Theorem A. The method uses only which letters two points share. A
translate of E by `1 - y`, for a point y of E, has the same distances
and holds the integer 1. So no argument from those distances alone
excludes an integer. Two further limits are reported. A positive
integer that follows k free letters and then fails has
`alpha k log2 k + O(k)` bits and needs a certificate of degree
`2^(k+o(k))`, so the degree is not polynomial in the number of bits.
And a product of linear factors that all have one sign at s, built
from one negative rational pulled back along 32 or more prefixes,
certifies no positive integer.

### The least negative rational that follows a prefix

**Statement.** At a raw time t let `O_t` be the number of odd steps,
`D_t = 3^(O_t)`, and let `2^t x' = D_t x + c_t` be the relation between
a number x and its value `x'` after the first t steps of the word. Let
`Q_t` be the least odd `q > 0` for which integers p, u exist with

    D_t p = c_t q + 2^t u,     q <= u <= 2q.

So `-p/q` follows the first t parities and ends at `-u/q`, in
`[-2, -1]`. Let `xi` be the 2-adic integer with the word, and `zeta`
the limit of `c_t/D_t`, a real number in `(1, 2)`.

- If `xi = m/v` is rational, in lowest terms with `v > 0`, then
  `Q_t/2^t` tends to `1/|m + v zeta|`.
- If `xi` is irrational, then `Q_t <= c sqrt(D_t)` at infinitely many
  times t.
- If `xi` is a positive integer s, the least source `-p/Q_t` has
  `p + s Q_t = 2^t` at every late time.

So `log Q_t/log D_t` tends to 1 for a rational `xi`, and its lower
limit along the heads is at most 1/2 for an irrational one.

*Argument.* Rational case. The value of `m/v` after t steps is `g/v`
with `2^t g = D_t m + c_t v`. For every solution, one integer k has

    v p + m q = 2^t k,     v u + g q = D_t k.

The first is the congruence of the source, and the second follows from
the two relations. If `m + v zeta = 0`, the value at each head would
be the negative real limit of its own tail, in `(-2, -1)`, and
`g + v` would be bounded, not 0 and divisible by the power of 2 of the
depth, which grows. So `g 2^t/D_t` tends to `m + v zeta`, not 0.
Then `|g| > 2v` for large t, so k is not 0 and
`q >= D_t/max(|g + v|, |g + 2v|)`. With k the sign of g, the odd q
with `m q = 2^t k` modulo v form a progression of step `2v`, and the
interval that `q <= u <= 2q` allows has a width that exceeds every
multiple of v. So the least q is within `2v` of the lower end, and a
k with `|k| >= 2` would double it. For `xi = s` this gives `k = 1`
and `p + s q = 2^t`.

Irrational case. The pairs `(q, u)` with `c_t q + 2^t u = 0` modulo
`D_t` form a lattice of determinant `D_t`. Let `l_t` be its least
length. Then `l_t^2 <= 2 D_t/sqrt(3)`, and a reduced basis puts a
point with odd q in every ball of radius `3 l_t/2 + D_t/l_t`, so
`Q_t <= c D_t/l_t`. Pull a shortest vector back to the start as
`(q, -p)`. If its direction is the same from some time on, the
congruence `2^t | b (m - v r_t)`, with `r_t` the residue of the prefix
and `|b| <= c sqrt(D_t)`, gives `xi = m/v`, because `2^t/sqrt(D_t)`
tends to infinity. So for an irrational `xi` the direction changes
infinitely often. At a change, two independent vectors of the earlier
lattice have lengths at most `l_t` and `2 l_(t+1)`, so
`D_t <= 2 l_t l_(t+1)`, and `l_(t+1) <= c sqrt(D_t)`. Hence
`l_t >= c' sqrt(D_t)` and `Q_t <= c'' sqrt(D_t)` there. ∎

**What it gives.** It says exactly what a positive integer s would
satisfy. With `x_t` its value at time t, the pair `(1, -x_t)` is in
the lattice at every time and is far shorter than `sqrt(D_t)`, and
the least negative source is tied to s by `p + s Q_t = 2^t`. Showing
that the shortest direction must change is the open step. A word
with an irrational `xi` has the cheap sources of the second item, so
the gap is a property of a rational `xi` and does not separate
integers from other rationals.

### Three further mechanisms, with where each stops

- **Determinants of heads on one plateau.** On a plateau of M blocks
  write `y_t + 1 = 2^d m_t` and `z_t = 2^(B_t) m_t`, with `B_t` the
  number of ones before block t. For two increasing lists
  `u_1 < ... < u_r` and `v_1 < ... < v_r` with `u_r + v_r < M`, a
  non-zero determinant `det(z_(u_i+v_j))` gives
  `log2(r (m_max + 1) + 2^(-d)) >= (r - 1) d - (r/2) log2 r - (w_+ - w_-)`,
  where `m_max` is the largest entry `m_(u_i+v_j)`, and `w_+` and
  `w_-` are the largest and the least value of
  `sum_i B_(u_i+v_pi(i))` over permutations `pi`. On the legal word
  with `B_t = floor(t^2/(2M))` the right side is at most
  `O(sqrt(M) d^(3/2))` for every r and every pair of lists. A positive
  integer with the whole word has `log2 (m_max + 1) >= M - 1 - d`. So
  the estimate is far too weak on that word, at every order.
- **Ratios of two heads of one history.** For heads `i < j` of a
  positive integer with the word, put `Y = y + 1`. Then
  `log2 (Y_j/gcd(Y_i, Y_j)) > min(i + 1, log2 Y_i/(alpha (f_i + 1)))`.
  So every later head has a reduced ratio to head i of height at
  least `2^((1/alpha - o(1)) i/log2 i)`. A second trajectory in a
  fixed rational ratio to the first is excluded at deep blocks by the
  exact cost of one block. One integer supplies no second
  trajectory, so nothing follows for it.
- **A linear form with non-negative carries (open target).** On a
  plateau put `A_i = A 2^(b_i)`, `tau_i = 1 - 2^d/A_i`,
  `A_(j:M) = prod_(j<=i<M) A_i` and `Y_i = y_i + 1`. For integers
  `v_0, ..., v_M` define `H_M = v_M` and
  `H_i = v_i + (D/A_i) H_(i+1)`. Then `H_0 = t/A_(0:M)` with t an
  integer, and
  `sum_i v_i Y_i = (t/A_(0:M)) Y_0 + sum_(j=1..M) tau_(j-1) H_j`.
  Every `Y_i` is a multiple of `2^d`. If `t > 0` and every `H_j >= 0`,
  the right side is positive, so a value below `2^d` excludes the
  entry `Y_0`. For a given t the least non-negative `H_j` is
  `h_j(t) = [D^(-j) t]/A_(j:M)`, with `[ ]` the least non-negative
  residue modulo `A_(j-1:M)`. The open target is: at unbounded
  depths of every word, some `1 <= t <= A_(0:M) 8^(-M)` has
  `sum_(j=1..M) tau_(j-1) h_j(t) <= 32 M`. It would give Theorem A:
  an integer s with the word has `Y_0 < (s + 2) 8^(M-1)` at a late
  plateau, so the form would be positive and below
  `(s + 2)/8 + 32M`, which is below `64 M = 2^d`. Computed: such a t
  exists for each of the 278 plateau words at depths 6 to 9. A
  control: with the two multipliers replaced by `16/3` and `8/3` no
  such t exists, so a proof must use the true numerators.

The first four mechanisms of this section gain from a first failure
of s, or from a second object beside s, and give nothing for an s that
never fails. The fifth is an open target.
