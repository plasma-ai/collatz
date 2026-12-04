---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/mixed_start_rays
title: Two formal rays with different binary and ternary starts
desc: |
  Two sequences that apply the letters of a periodic binary word to a
  positive integer that does not follow the word: (110) repeated from
  93, with binary start -5, and 1 then (110) repeated from 63, with
  binary start -11/3. Neither is an orbit of T. On each the values
  grow, no history into a value has a larger multiplier, and pd times
  of depth one recur. Reports with their arguments, as a second
  reader judged them. Nothing here bounds an orbit.
tags: []
sources: []
created: 2026-12-04T03:45:07Z
updated: 2026-12-04T03:45:07Z
---

# Two formal rays with different binary and ternary starts

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|..]]

***

**This page reports two formal rays: sequences that apply the letters
of a periodic binary word to a positive integer that does not follow
that word. On each ray three properties hold together that the sketch
of this folder gives to a hypothetical divergent orbit: the values
tend to infinity, no history into any value has a larger multiplier
than the ray's own, and present-dominated times of depth one recur
for ever. Neither ray is an orbit of the shortcut map, and nothing
here bounds an orbit.**

[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528 (open) says that no divergent positive orbit has present-dominated times of bounded depth beyond every index]].
The sketch on this folder's main page takes a divergent orbit of
least completion with such times. By that choice no history from a
positive integer into a term of the orbit has a larger multiplier
than the orbit's own prefix, and the missing step of the sketch is
to find one all the same. The two rays show that growth, the absence of
such a history at every prefix, and shallow present-dominated times
do not contradict one another as long as the binary coordinate may
start at one number and the real and ternary coordinates at another.
A proof that uses the three has to use that one integer is in all
three places. The first ray also has, for every finite number of
blocks, positive integers that follow it that far and then reach 1.
The second ray is a test of a fourth property, the denominator of
the periodic point of a prefix.

**Standing of what is here.** Each statement is given in the form in
which a second reader stated it, and each argument is restated in
the notation of this folder. The two working texts were written with
the outside model `gpt-6.2-astra`. The second reader was another
session of that model, charged to assume each text wrong and to find
where. It checked each proof step by step, ran both finite checks
again with programs of its own, and judged that both statements
stand as written. That reader is independent of this page's author
by model family and not of the writers. This page's author, Claude
Fable 5.2, followed each argument as it is written here and says
below which figures it repeated. No record is filed, and nothing on
this page has a tier.

## Setting

`T` is the shortcut map on the integers: `T(x) = x/2` for even x and
`T(x) = (3x + 1)/2` for odd x. A letter 0 stands for `f_0(x) = x/2`
and a letter 1 for `f_1(x) = (3x + 1)/2`, applied to any number. For
a finite word W of length L with A ones, the letters in turn give

    F_W(x) = (3^A x + C_W) / 2^L,     P_W = 3^A / 2^L.

`C_W` is built from 0 along the word: a letter 0 leaves it, and a
letter 1 at the place i replaces C by `3C + 2^i`. `P_W` is the
**multiplier** of W.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/shadow_quota|The page on the zero shadow of the word 110110... has the same definitions]].
For an infinite word w write `W_t` for its first t letters, and
`A_t`, `C_t`, `F_t` and `P_t` for the number of ones, the constant,
the map and the multiplier of `W_t`.

**Followers.** A 2-adic integer b follows w when, for every
`t >= 0`, the parity of `F_t(b)` is the letter t of w. A rational
with an odd denominator has the parity of its numerator. At most one
2-adic integer follows an infinite word. If b and b' follow its
first t letters, then `F_t(b) - F_t(b') = P_t (b - b')` is a 2-adic
integer, so `2^t` divides `b - b'`; and two numbers that agree modulo
every power of 2 are equal.

**Rays.** A ray has a word w, the 2-adic number `beta` that follows
it, and a positive integer `sigma`. It is the sequence of the triples
`(F_t(beta), F_t(sigma), F_t(sigma))`, `t >= 0`, read in
`Z_2 x R x Z_3`. This is the orbit of `(beta, sigma, sigma)` under
the map of `Z_2 x R x Z_3` that applies `f_1` to all three
coordinates when the first is odd, and `f_0` when the first is even.
So the first coordinate chooses the letters. The numbers
`F_t(sigma)` are rationals whose denominators are powers of 2, so
each is a real number and a 3-adic integer. Call `beta` the binary
start and `sigma` the real and ternary start.

**Histories.** A history into a 3-adic integer y is a finite word V,
of length L with A ones, such that the **donor**
`m = (2^L y - C_V)/3^A`, the number with `F_V(m) = y`, is a 3-adic
integer. The empty word is a history, with the donor y and the
multiplier 1. In the words of the page on the zero shadow, V is
reversed from y by `E(x) = 2x` and `O(x) = (2x - 1)/3`, and every
division by 3 is exact. A history may have any length and any number
of ones, and nothing is asked of the binary digits of its donor.

If y is a positive integer, every history into y is a piece of an
orbit of T: its donor m is a positive integer, and V is the word of
the first L terms of the orbit of m, which ends at y. Going back from
y, each state is a 3-adic integer with a power of 3 as denominator,
so it is an integer. The state before a letter 0 is `2x'`, which is
even. The state x before a letter 1 has `3x + 1 = 2x'`, so it is odd
and positive.

**Present domination.** Put `d(b) = v_2(b + 1)`. As in
[[theory/spine_potential/L527_g1_tower_kill/_index|the definition on the card of L527]],
a time t of a sequence `b_t` is present-dominated (pd) when
`3 d(b_(t+h)) - 2h <= 3 d(b_t)` for every integer `h >= 0`, and
`d(b_t)` is its depth.

## The two rays, and what each is

| ray | word | binary start | real and ternary start | where the orbit of that start under T leaves the word |
| --- | --- | --- | --- | --- |
| first | `(110)^inf` | `-5` | 93 | at the time 1: `T(93) = 140` is even, and the letter is 1 |
| second | `1(110)^inf` | `-11/3` | 63 | at the time 3: the terms are 63, 95, 143, 215, and the letter is 0 |

The binary coordinate of the first ray is the cycle `-5, -7, -10` of
T on the negative integers. That of the second is `-11/3`, then the
same cycle from `-5`.

**Neither ray is an orbit of T.** Each is an orbit of the map on
`Z_2 x R x Z_3` of the last section, which the first coordinate
drives, and its second and third coordinates do not start where the
first does. No positive integer follows either word, because `-5` and
`-11/3` follow them and a word has at most one follower. The orbits
of 93 and of 63 under T reach 1, at the times 13 and 68.

## The first ray: the word (110) repeated, from 93

*Report.* For the word `(110)^inf`, with the binary start `-5` and
the real and ternary start 93, five statements.

1. For every `t >= 0`, `F_t(93)` is positive, and these values tend
   to infinity.
2. For every `t >= 0`, the largest multiplier of a history into
   `F_t(93)` is `P_t`, and the least donor of a history into
   `F_t(93)`, as a real number, is 93. The word `W_t`, with the donor
   93, attains both.
3. For every `p >= 0`, the time `3p + 1` of the binary coordinate is
   pd of depth one.
4. The orbit of 93 under T leaves the word at the time 1.
5. For all integers `r >= 2` and `M >= 1` there is a positive integer
   n with `n = 93 (mod 3^M)` whose orbit under T follows `(110)^r`
   and is then at a power of 2, so that it reaches 1. On that orbit
   the times `3p` and `3p + 1`, `0 <= p < r`, are pd of depths two
   and one. For every `0 <= t <= 3r`, the largest multiplier of a
   history into `T^t(n)` with at most `A_t + M` ones, of any length,
   is `P_t`.

Statement 2 has no bound on the length of a history or on its number
of ones. In statement 5 the integer n depends on r and M, and the
bound is for the times up to `3r` only: an example below has a
history with a larger multiplier at a later time.

**Already on file, with another start.**
[[theory/g2_divergence/pole_excursions/L8397_periodic_zero_shadow_optimum/_index|L8397 (tier 0) is the first half of statement 2 for the same word with the start 0 in place of 93]],
and
[[theory/g2_divergence/pole_excursions/L8398_ordinary_inverse_quota_barrier/_index|L8398 (tier 0) has the bound of statement 5 for positive integers divisible by `3^M`, in place of `n = 93 (mod 3^M)`]].
What is added here is a start that is a positive integer, the least
donor, and the second ray.
[[theory/g2_divergence/pole_excursions/L10369_signed_cycle_shortening_obstruction/_index|L10369 (tier 0) compares, on the same word, words with the same number of ones and a shorter length]];
statement 2 compares every history.

## The second ray: the word 1 then (110) repeated, from 63

*Report.* For the word `1(110)^inf`, with the binary start `-11/3`
and the real and ternary start 63, five statements. Write
`Delta_t = 3^(A_t) - 2^t`. The map `F_t` has the fixed point
`-C_t/Delta_t`, and `den_t = Delta_t / gcd(Delta_t, C_t)` is the
denominator of that point in lowest terms.

1. For every `t >= 0`, `F_t(63)` is positive, these values tend to
   infinity, and the largest multiplier of a history into `F_t(63)`
   is `P_t`, attained by `W_t` with the donor 63.
2. For every `p >= 0`, the time `3p + 2` of the binary coordinate is
   pd of depth one.
3. The orbit of 63 under T leaves the word at the time 3.
4. For every `t >= 1`, `Delta_t > 0` and
   `den_t / 2^t >= (P_t - 1)/19`, which tends to infinity. There is
   equality at `t = 3`.
5. Read from its second letter on, the word is `(110)^inf`. Its
   prefix of `3p` letters, `p >= 1`, has the fixed point `-5`, with
   the denominator 1, so that the ratio of statement 4 is `2^(-3p)`
   there.

A third statement is about orbits of T, and is the reason for
statements 4 and 5.

*Report: the same ratio on an orbit of T.* Let n be a positive
integer, and t a time at which the prefix of its word has
`P_t > 1`. Put `z = T^t(n)`, `Delta = 3^(A_t) - 2^t`,
`g = gcd(Delta, z - n)`, `den = Delta/g` and `u = (z - n)/g`. Then
den is the denominator, in lowest terms, of the fixed point
`-C_t/Delta` of `F_t`; u is a positive integer, and it is even when n
and z are both odd; and

    den / 2^t = u / (n + C_t/Delta),     n den + C_t/g = 2^t u,     z den + C_t/g = 3^(A_t) u.

If the orbit of n tends to infinity, every late prefix has
`P_t > 1`, and the lower limit of `den_t / 2^t` is at least
`1/K(n) > 0`, where `K(n)` is the limit of `T^t(n)/P_t`.

**What statements 4 and 5 are for.** On an orbit that tends to
infinity, with the prefixes read from its start, the ratio
`den_t / 2^t` has a positive lower limit. So an argument that
derived, from the properties of statements 1 and 2, times at which
this ratio tends to 0 would exclude a divergent orbit with those
properties. The second ray has the properties and its ratio tends to
infinity, so they do not give small ratios when the prefixes are
read from the start of the ray. Read from the next letter, the
ratios are as small as one likes; so a bound of this kind depends on
the letter from which the prefixes are read.

## The argument for the multipliers

This section proves statement 1 and the first half of statement 2 of
the first ray, statement 3 of the first ray, and statements 1 and 2
of the second.

**The values.** The word `(110)^inf` is followed by `-5`, with the
states `-5, -7, -10` in turn. Count the **tail times** from a state
`-5`: the tail of the first ray starts at the time 0, and that of the
second at the time 1, after `f_1(-11/3) = -5` and `f_1(63) = 95`. At
the tail time `3p + i`, `i = 0, 1, 2`, the binary state is `-a` with
`a = 5, 7, 10`, and the multiplier of the tail so far is `(9/8)^p`
times `1, 3/2, 9/4`. Both coordinates pass through the same maps, so
the difference of the real value and the binary state is multiplied
by that multiplier. At the start of the tail it is
`H = 93 + 5 = 98` on the first ray and `H = 95 + 5 = 100` on the
second. So the real value at a tail time is H times the multiplier of
the tail, less a. It is positive, and it tends to infinity.

The tail times `3p` and `3p + 1` are those before a letter 1. Give
them the **odd age** `j = 2p` and `j = 2p + 1`, the number of ones of
the tail before them, and put

    E_j = 3 floor(j/2) + (j mod 2),     B_j = 3^j / 2^(E_j),     X_j = H B_j - a_j,

with `a_j = 5` for even j and `a_j = 7` for odd j. `X_j` is the real
value at the odd age j, and `B_j >= 1` is the multiplier of the tail
there. The multiplier of the whole prefix is `B_j` on the first ray
and `(3/2) B_j` on the second.

**The pd times.** The depths of the states `-5, -7, -10` are
`2, 1, 0`. At a state `-7` the next depth is 0 and every later depth
is at most 2. So `3 d(b_(t+h)) - 2h` is `-2` at `h = 1` and at most
`6 - 2h <= 2` for `h >= 2`, while `3 d(b_t) = 3`. Every time with the
state `-7` is pd of depth one: the times `3p + 1` of the first ray
and `3p + 2` of the second.

**It is enough to treat the odd ages.** Three remarks reduce the
statement to histories into the `X_j` whose word begins with a
letter 1.

- Taking the zeros off the front of a history's word leaves a
  history, with a larger multiplier.
- A history into the value at a tail time `3p + 2`, followed by the
  ray's letter 0, is a history into `X_(2p+2)`. Its multiplier and
  the ray's are both halved.
- On the second ray, a history into 63 followed by the ray's letter 1
  is a history into `X_0 = 95`. Its multiplier and the ray's are both
  multiplied by `3/2`.

A word without a letter 1 has a multiplier of at most 1, and the
ray's multiplier at an odd age is at least 1. A word that begins
with 1 is a product of blocks `1 0^(v-1)`, `v >= 1`, and a block
takes x to `(3x + 1)/2^v`.

**Histories with at most j ones.** Let V begin with 1, have length L
and have `r <= j` ones. The number `X_j + a_j = H B_j` is divisible
by `3^j` in the 3-adic integers. So V is a history into `X_j` exactly
when it is a history into `-a_j`: the two donors differ by a multiple
of `3^(j-r)`. By the argument of the setting for an integer y, the
states of the history into `-a_j` are integers and V is their word
under T. They are negative, because T takes no integer `x >= 0`
below 0. Write the donor `-u`, and change every sign. A block now
takes x to `(3x - 1)/2^v`. Going back from the odd integer `a_j`,
the state before each block is a positive odd integer, and `2^v` is
the full power of 2 in `3x - 1`. So the history is a path
`u = u_0, u_1, ..., u_r = a_j` of the map that takes an odd x to the
odd part of `3x - 1`, and

    a_j = (3^r / 2^L) u (1 - 1/(3 u_0)) ... (1 - 1/(3 u_(r-1))).

That map has the cycle 5, 7; it fixes 1 and takes 3 to 1. One path of
r steps into `a_j` stays on the cycle. It starts at `a_(j-r)`, it is
the last r blocks of the ray's own word, and its multiplier is
`B_j / B_(j-r)`. Take another path, and let h be the first step with
`u_h = a_(j-r+h)`; then `1 <= h <= r`. Before the step h:

- no `u_i` is 5 or 7, because the path would then stay on the cycle,
  in the phase that ends at `a_j`, and agree with the first path
  there;
- no `u_i` is 1 or 3, which lead to 1 and not to `a_j`;
- no two `u_i` are equal, because a path that repeats a value is
  periodic from there, and it reaches `a_j`, so it would be on the
  cycle.

So `u_0, ..., u_(h-1)` are distinct odd integers, each at least 9.
Then u, and each factor `1 - 1/(3 u_i)` with `i < h`, is larger than
on the path that stays on the cycle, and the later factors are the
same. By the display, `3^r / 2^L` is smaller:

    L = E_j - E_(j-r) + e     with an excess e >= 1.

So a history into `X_j` with at most j ones has a multiplier of at
most `B_j / B_(j-r) <= B_j`, which is at most the ray's.

**Histories with more than j ones.** Let V begin with 1 and have
more than j ones. Cut it before its last j blocks: `V = V' V''`,
where `V''` has j ones, and is empty if `j = 0`. Let q be the value
of the history at the cut. Then `V''` is a history into `X_j` with
the donor q. By the last paragraph, with `r = j`, it is also a path
from an odd `u >= 1` to `a_j`, with an excess `e >= 0`; and `e = 0`
only for the ray's own tail, where `u = 5`. The map of `V''` takes q
to `X_j` and `-u` to `-a_j`, and its multiplier is `B_j / 2^e`. So
`(q + u) B_j / 2^e = H B_j`, that is

    q = H 2^e - u.

Let `e >= 1`, let the path first agree with the cycle at the step h,
and put `p = floor(h/2)`. Its first h factors have a product of at
least `1/(h + 1)`: `1 - 1/(3x) >= x/(x + 1)` for `x >= 1`, and h
distinct positive integers, in increasing order, are at least
`1, ..., h`. Put `F_-(x) = 3x - 2^(v_2(x))`. It is the same map
without the divisions: `F_-^h(u)` is `u_h` times 2 to the length of
the first h blocks. The whole excess e is in those blocks, so the
display for the first h steps gives

    u / 2^e <= (h + 1) F_-^h(5) / 3^h <= 5 (h + 1) (8/9)^p <= 90.

For the second inequality, two steps of `F_-` multiply 5 and 7 by 8,
and one step multiplies by less than 3. For the third,
`h + 1 <= 2 (p + 1)` and
`(p + 1)(8/9)^p <= 1 + 8/9 + ... + (8/9)^p <= 9`.

So q is an integer; it is odd, because H is even and u is odd; and
`q >= (H - 90) 2^e > 0`. By the remark of the setting, `V'` is then
the word of an orbit of T from a positive integer m to q. Let Q be
its multiplier. Then `q >= Q m`, and the multiplier of V is
`Q B_j / 2^e`. It is at least the ray's only if `Q >= 2^e` on the
first ray, and only if `Q >= (3/2) 2^e` on the second. In both cases
`m <= q/Q < H`. Two cases.

- `e = 0`. Then q is 93 or 95. No history into 93 has a letter 1,
  because `2^v 93 - 1` is not divisible by 3. So on the first ray
  `V'` would be empty, and this case does not occur. On the second
  ray `V'` is the word of an orbit from an `m < 100` to 95.
- `e >= 1`. Then `V'` is the word of an orbit from an `m < H` to the
  odd integer `H 2^e - u`, with a multiplier of at least `2^e`.

What is left is a statement about the orbits of the positive integers
below 100.

**The finite check.** Every positive integer below 100 reaches the
cycle 1, 2, and a turn of that cycle multiplies the multiplier by
`3/4`. Over all `m < 100` and all odd terms of the orbit of m, the
largest multiplier from m to the term is
`3^32 / 2^44 = 1853020188851841/17592186044416`, which is below 128.
It is on the orbit of 27, at the time 44, at the term 3077, which is
also the largest odd term of these orbits. So `e <= 6`. The largest
multiplier from an `m < 100` to 95 is `3/2`, from 63. This settles
`e = 0` on the second ray.

For `1 <= e <= 6` the check lists every u that can occur, and finds
that no number `H 2^e - u` is on the orbit of an `m < H`. A u that
can occur is odd, is below `H 2^e`, and has
`F_-^h(u) = 2^e F_-^h(5)` for some `h >= 1`. That equality says that
the path from u agrees with the cycle at the step h with the excess
e, and it then holds at every later step. By the bound above, a
first agreement at h needs `1 <= 5 * 2^e (h + 1)(8/9)^(floor(h/2))`.
Let `p_e` be the least `p >= 10` with
`5 * 2^e (2p + 2) 8^p < 9^p`. From there on the left side over the
right side falls, by the factor `8 (p + 2)/(9 (p + 1))` at each p. So
a first agreement has `h < 2 p_e`, and the equality is tested for
`h <= 2 p_e`.

| e | `p_e` | steps tested | the u that occur | on the orbit of an `m < H`, for either H |
| --- | --- | --- | --- | --- |
| 1 | 61 | 122 | 9 | none |
| 2 | 68 | 136 | 19 | none |
| 3 | 74 | 148 | 35 | none |
| 4 | 81 | 162 | 63, 75 | none |
| 5 | 87 | 174 | 89, 121, 125, 139, 143 | none |
| 6 | 94 | 188 | 159, 177, 199, 215, 223, 241, 251, 255, 271, 285, 299 | none |

For instance the path 9, 13, 19, 7 has `e = 1`, and gives the numbers
`196 - 9 = 187` and `200 - 9 = 191`. So no history has a larger
multiplier than the ray's own word, on either ray.

## The least donor on the first ray

This is the second half of statement 2. The donor of a word with
zeros in front is a power of 2 times the donor of the rest, and a
history into the value at a tail time `3p + 2`, followed by the
letter 0, is a history into `X_(2p+2)` with the same donor. So it is
enough to treat the words that begin with 1, at the odd ages; the
empty word has the donor `X_j >= 93`.

*At most j ones.* Let V have `r <= j` ones, and put `l = j - r`. As
above V is a path from u to `a_j`, and its real donor m has
`m + u = 98 B_l 2^e`. For the ray's own tail, `e = 0`, `u = a_l` and
`m = X_l >= 93`. Otherwise `e >= 1`, and the bound of the last
section, with the cycle read from `a_l`, is
`u / 2^e <= a_l (h + 1)(8/9)^p < 8 a_l`: the largest value of
`(p + 1)(8/9)^p` is `8^8 / 9^7`, at `p = 7` and `p = 8`, and it is
below 4. So `m > 2 (98 B_l - 8 a_l)`. For even l this is at least
`2 (98 - 40) = 116`, and for odd l, where `B_l >= 3/2`, at least
`2 (147 - 56) = 182`.

*More than j ones.* Then `V'` is the word of an orbit of T from the
donor m, a positive integer, to `q = 98 * 2^e - u`, and `e >= 1`,
since the case `e = 0` does not occur on this ray. For `e <= 6` the
table says that no `m < 98` has q on its orbit. For
`e >= 7`, `q > (98 - 40) * 128 = 7424`, which is above 3077, the
largest odd term of the orbits of the integers below 98. So
`m >= 98`.

## Positive integers that follow the first word for r blocks

This is statement 5. Let `r >= 2` and `M >= 1`.

**The integer.** Choose `m_0` with `8^r m_0 = 98 (mod 3^M)`, and an
integer `k > 0` with `2^k = 9^r m_0 - 5 (mod 3^(2r + M))`. Such a k
exists: the right side is 1 modulo 3, and 2 generates the units
modulo every power of 3, because `v_3(4^(3^i) - 1) = i + 1`. Put

    s = (2^k + 5) / 9^r,     n = 8^r s - 5.

Then s is a positive odd integer with `s = m_0 (mod 3^M)`, and
`n > 0` with `n = 93 (mod 3^M)`.

**The orbit.** For `0 <= p < r` put `b = 9^p 8^(r-p) s`. The orbit of
n is at `b - 5` at the time `3p`, then at `3b/2 - 7`, at
`9b/4 - 10`, and at `9b/8 - 5`, which is the start of the next block.
Since 8 divides b, the three letters are 1, 1, 0 and the depths are
2, 1, 0. After the r blocks the orbit is at `9^r s - 5 = 2^k`. From
there it halves to 1 and stays on the cycle 1, 2, with depths of at
most 1. So every depth of the orbit is at most 2, and the depths
after a time `3p + 1` are 0 and then at most 2. Hence the times
`3p` and `3p + 1` are pd, of depths two and one.
[[theory/spine_potential/L1563_negative_five_join_clock/_index|L1563 (tier 0) has the starts `8^r s - 5`, which follow `(110)^r` to `9^r s - 5`]],
and
[[theory/g2_divergence/L11817_half_affine_depth_separation/_index|L11817 (tier 0) has starts whose orbit is at a power of two after `3j` steps]].

**The multipliers.** For `0 <= t <= 3r`,
`T^t(n) - F_t(93) = P_t (n - 93)`, which is divisible by
`3^(A_t + M)` in the 3-adic integers. So a word with at most
`A_t + M` ones is a history into `T^t(n)` exactly when it is a
history into `F_t(93)`, and by statement 2 its multiplier is at most
`P_t`. The first t letters of the orbit of n attain `P_t`.

**An example, and where the statement ends.** For `r = 2` and
`M = 1`, `n = 889599926394171` is at `2^50` at the time 6, and at 1
at the time 56. There the empty history has the multiplier 1, and the
orbit's own prefix has `81 / 2^56`. So the bound of statement 5
fails at a later time, and these integers do not have the property
of statement 2 for ever.

## Denominators of the periodic points

**On an orbit of T.** Let n, t, z, `Delta`, g, den and u be as in the
third report. Since `2^t z = 3^(A_t) n + C_t`,
`C_t = 2^t (z - n) - Delta n`. `Delta` is prime to 6, so
`gcd(Delta, C_t) = gcd(Delta, z - n) = g`, and den is the denominator
of `-C_t/Delta`. The three identities follow:

- `n + C_t/Delta = 2^t (z - n)/Delta`, which gives the first and the
  second;
- `Delta z + C_t = 3^(A_t) (z - n)`, which gives the third.

`P_t > 1` gives `z > n`, so `u >= 1`; and if n and z are odd,
`z - n` is even and g is odd, so u is even.
[[theory/wall/foundations/L44_obstruction_stratification/_index|L44 (tier 0), clause (i), has the periodic point of a word in the letters of another form of the map]].

Let the orbit of n tend to infinity.
[[theory/g2_divergence/div/L325_divclose_equivalence_package/_index|L325 (tier 1), clause (a), gives that its values are distinct]].
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 (tier 0) then bounds `1/P_t` by a constant times `n/z`, so `P_t` tends to infinity, and gives the finite limit `K(n)` of `(z + 1)/P_t`]],
which is the completion `kappa(n)` of this folder's main page and is
also the limit of `z/P_t`. So
`n + C_t/Delta = (z - n)/(P_t - 1)` tends to `K(n)`, and with
`u >= 1` the first identity gives the lower limit `1/K(n)`.

**On the second ray.** At every time `t >= 1` the binary state is
`-a` with a in {5, 7, 10}, and `P_t >= 3/2`, so `Delta_t > 0`.
`F_t(-11/3) = -a` reads

    3 C_t - 11 Delta_t = (11 - 3a) 2^t.

So `gcd(Delta_t, C_t)` divides `11 - 3a`, which is `-4`, `-10` or
`-19`; it is odd, so it is at most 19. Hence
`den_t >= Delta_t / 19` and
`den_t / 2^t >= (P_t - 1)/19`. At `t = 3` the prefix is 111, with
`Delta_3 = C_3 = 19`: the fixed point is `-1`, and the constant 19 is
attained.

For statement 5, the fixed point of a prefix depends on the word
only. The word read from its second letter is `(110)^inf`, which
`-5` follows with the period 3; so `F` of its first `3p` letters
fixes `-5`.

**Figures on orbits of T, as reported.** The working text looks at
the prefixes of orbits that are **optimal**, with no history of a
larger multiplier into their end, and have `P_t > 1`. An optimal
prefix is optimal at every earlier time i as well, because a better
history there can be continued along the orbit; so `P_i >= 1`, by the
empty history. And `z/P_t` is n plus the sum of `1/(3 P_i)` over the
letters 1 at the places `i < t`. So a history from m that is at
least as good has `m <= z/P_t <= n + t/3`, and the search for one is
finite.

- Among the odd starts up to 65,536 and the times up to 150, the
  second reader counts 69,303 optimal prefixes with `P_t > 1`.
  Exactly 18 of them end at an odd pd term of depth at most two with
  `64 <= A_t <= 127`; their `A_t` run from 64 to 84, fifteen have
  `g = 1` and three have `g = 5`.
- Among the odd starts up to 262,144 and the times up to 320, the
  counts are 277,268 and 48, with `g = 1` for 44 and `g = 5` for 4.

Two larger starts are optimal at the time shown, by a search of
every `m <= z 2^t / 3^(A_t)`:

| start n | t | `z = T^t(n)` | `A_t` | g | depth of z | time at which the orbit is at 1 |
| --- | --- | --- | --- | --- | --- | --- |
| 20,160,255 | 196 | 2,366,668,955 | 128 | 25 | 2 | 313 |
| 26,716,671 | 248 | 3,871,376,963 | 161 | 11 | 2 | 413 |

So g is not bounded by 5 on orbits of T, nor by the 19 of the second
ray. Every orbit in these figures reaches 1.

## What a second reader did

*Report, not derived here: the first ray.* A second reader, a
session of the model that wrote the working text, judged that the
statement stands as written. It added the range of statement 5: the
working text had the bound on multipliers at the odd ages of the
first `r - 1` blocks, and the reader shows it at every time up to
`3r`. The programs that the working text names were not in the
reader's material. The reader ran the finite check again from the
ranges and bounds that the text states, with programs of its own, and
got the same table; so the check can be rerun from what the text
gives. It also went on to `e = 7, 8, 9, 10`, with 200, 214, 226 and
240 steps and 22, 34, 65 and 115 numbers u, none on an orbit from
below H. It tested every history of at most 20 letters at 15 times of
each ray, and statement 5 at every time up to `3r` on six integers
n, one with `r = 4`, `M = 7` and `k = 8442086`. This page's author
followed the argument as it is written above. With a program of its
own that is not in the repository it repeated the table, the two
maxima `3^32/2^44` and `3/2`, the term 3077, the example of statement
5, and both halves of statement 2 for the histories of at most 14
letters at the times up to 12.

*Report, not derived here: the second ray.* The same reader judged
that the statement stands as written, with the third report in the
form given here. Its finite check is the same table with
`H = 100`, and the reader reran it in the same way, so it can be
rerun from what the text gives. For the figures on orbits of T the
reader recomputed the first survey, added the second survey and the
second row of the table, and found the first row, which the working
text has from an earlier reading, correct. This page's author
followed the argument as it is written above, and repeated the bound
by 19 for `t <= 300`, the fixed points of statement 5 for three p,
and the two rows of the last table apart from their optimality. The
two surveys were not rerun.

## What the two rays do not give

- **No orbit.** Neither ray is an orbit of T: each is an orbit of a
  map on `Z_2 x R x Z_3` whose first coordinate starts at a negative
  rational and whose other two start at a positive integer. No
  positive integer follows either word. The orbits of 93 and 63
  under T leave the word at the times 1 and 3 and reach 1.
- **Nothing for or against L528.** The integers n of statement 5
  reach 1, and their bound is for the times up to `3r`. L527 and
  L528 are open on their cards.
- **Not that a pd time can be read from a prefix.** A pd time is a
  statement about every later depth. The second reader gives the
  positive integer `8^512 * 1151090842234625 - 5`, which follows 512
  blocks: its times 1531 and 1534 have depth one and are not pd,
  because the time 1538 has depth six.
- **No bound for the denominators read from another letter.** On the
  second ray the ratio `den_t / 2^t` tends to infinity from the first
  letter and to 0 from the second. The lower limit `1/K(n)` on an
  orbit of T is for one fixed start of the prefixes, and it assumes
  an orbit that tends to infinity. Nothing is shown for a start that
  is chosen later.
- **What a proof would have to use.** The three properties hold on
  the rays because the binary start is not the real and ternary
  start. An argument from them alone, with histories of any length,
  does not exclude a ray; it has to use that the same integer gives
  the letters and the values.
- **No review.** Each statement was judged by one second reader, of
  the model family of the writers.
