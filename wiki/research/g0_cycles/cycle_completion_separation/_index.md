---
name: research/g0_cycles/cycle_completion_separation
title: Separation of the completions of a cycle word
desc: |
  A report. Fix the outer part of a cycle word of the shortcut map and
  the step counts of a missing middle part that starts high above the
  root. The root then lies in one explicit interval and in one class
  modulo a product of powers of 2 and 3, and two different middles give
  roots whose denominators have a large product. So at most one integer
  can be the root. An example, recomputed here, shows that it need not
  close a cycle. No second reader has read the whole argument.
tags: []
sources: []
created: 2026-12-04T02:00:44Z
updated: 2026-12-04T02:00:44Z
---

# Separation of the completions of a cycle word

[[research/g0_cycles/_index|..]]

***

**When the outer part of a cycle word is fixed and its missing middle
part starts high above the root, at most one integer can be the root,
and an example shows that this integer need not be the root of any
cycle.** The statement and its argument are a report from one working
text; "Standing" below says what stands behind them. The example was
recomputed for this page.

The page bears on
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, the open claim that the shortcut map has no nontrivial positive cycle]].
A cycle with a large ratio between its run starts has a part that lies
high above its least element. The statement says how little that part
can move the least element, and what the rest of the word then fixes.
The exclusion of cycles with exactly 92 circuits that the same text
contains is on file as
[[theory/g0_cycles/L13509_no_cycle_with_92_circuits/_index|L13509 (tier 0), which rests on two published statements]].
This page files its separation statement.

## Setting

Use the shortcut map `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for
odd x. A **circuit** `(d, g)`, with `d, g >= 1`, is d odd steps
followed by g even steps. On values it is the map

    x -> (3^d x + 3^d - 2^d) / 2^(d+g).

A **word** J is a finite sequence of circuits, with `k_J` odd steps
and `t_J` steps in all. Composing its circuits gives

    F_J(x) = (3^(k_J) x + rho_J) / 2^(t_J),        P_J = 3^(k_J) / 2^(t_J).

Here `rho_J` is a positive odd integer when J is not empty, and `P_J`
is the **multiplier** of J. The empty word has `F_J(x) = x`.

A **cycle word** is a word with K odd steps and n steps in all such
that `2^n > 3^K`. Put

    D = 2^n - 3^K,        eta = n - K log2 3 > 0,        so that  2^eta - 1 = D / 3^K.

The number D is the `D(w)` of the card of L118 and the `Delta` of the
card of L13519. The map F of a cycle word has one fixed point, the
**root** `x = rho/D`, a positive rational with odd numerator and odd
denominator. Its images along the word are the roots of the rotations
of the word. Each has an odd denominator, so each has a parity, and
each takes the branch of T that the word prescribes: at each step
`2 x' = 3^e x + e`, with `e = 1` at an odd step and `e = 0` at an even
one, and `x'` has an odd denominator, so x is odd exactly when
`e = 1`. These values are the **rational cycle** of the word.
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0) works on the same rational cycle and records that its states have one denominator q in lowest terms]],
`q = D / gcd(D, rho)`, which is prime to 6. A cycle of T in the
positive integers is the case `q = 1`.

Number the odd steps of a cycle word `j = 0, ..., K - 1`. Let `E_j` be
the number of steps before odd step j and put `P_j = 3^j / 2^(E_j)`,
the multiplier of the part of the word before that step. Composing the
steps gives `rho = sum_(j < K) 3^(K-1-j) 2^(E_j)`, the numerator of
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|the cycle equation of L2 (tier 1)]].
Dividing by `D = 3^K (2^eta - 1)`:

    x = rho / D = (1 / (3 (2^eta - 1))) * sum_(j < K) 1 / P_j.                    (1)

A **run start** is the first odd step of a circuit, and also the value
of the rational cycle at that step. From one odd step of a circuit to
the next, `1/P_j` is multiplied by `2/3`.

## Statement

Write a cycle word as `U V W`, three words of whole circuits, with V
not empty. Fix U, W and the two counts `k_V` and `t_V`. A
**completion** is a choice of V with these counts. Fix an integer
`s >= 1` and a real number B, and consider the completions in which V
has at most s circuits and every run start of V has `P_j >= 2^B`. Put

    L = (1 / (3 (2^eta - 1))) * (sum of 1/P_j over the odd steps j of U and of W),
    w = s 2^(-B) / (2^eta - 1),
    M = 2^(t_U + 1) 3^(k_W).

The counts fix K, n and `eta`. At an odd step of W, `P_j` is
`P_U 3^(k_V) / 2^(t_V)` times a multiplier inside W. So L, w and M are
the same for every completion.

In (b) and below, a congruence between rationals whose denominators
are prime to 6 means that the difference, in lowest terms, has a
numerator divisible by the modulus.

- **(a) Interval.** The root x of every such completion lies between
  L and `L + w`: `L < x < L + w`, with both inequalities strict.
- **(b) Class.** The root of every completion, whatever its circuits,
  satisfies `3^(k_U) x + rho_U = 2^(t_U) (mod 2^(t_U + 1))` and
  also `2^(t_W) x = rho_W (mod 3^(k_W))`. The two coefficients of x
  are units, so these fix one class `a (mod M)`, read off U and W
  alone, and `x = a (mod M)`.
- **(c) Separation.** Two different such completions have different
  roots, and their reduced denominators satisfy `q_1 q_2 > M/w`.
- **(d) One candidate.** At most one such completion has
  `q <= sqrt(M/w)`. If `w <= M`, at most one integer can be the root
  of such a completion: the least member of the class of (b) above L,
  and only if it is below `L + w`.
- **(e) Every high run erased.** Let the word be that of a cycle in
  the positive integers with m circuits, rooted at its least element
  z, and let H be the largest value of `log2 P_j` over its run starts.
  Erase every circuit whose run start has `log2 P_j >= H/2`, keep the
  two counts of each erased stretch, and let L be the sum above taken
  over the odd steps that are kept. There is an absolute constant C
  such that `H > C log2(2m)` implies `z = 1 + floor(L)`.

So the kept part of a tall integer cycle, with the counts of what was
erased, determines its least element.

## Argument

**(a).** By (1), `x - L` is `1/(3 (2^eta - 1))` times the sum of
`1/P_j` over the odd steps of V, which is positive. The odd steps of
one circuit give a geometric sum of ratio `2/3`, which is below 3
times its first term, and the first term is at most `2^(-B)`. So the
sum is below `3 s 2^(-B)`, and `x - L < w`.

**(b).** The word U takes x to the first run start y of V:
`3^(k_U) x + rho_U = 2^(t_U) y`. The value y is odd, which is the
first congruence. The word W takes its own first run start v to x:
`2^(t_W) x = 3^(k_W) v + rho_W`. The denominator of v is prime to 3,
which is the second congruence. Neither step uses the circuits of V.

**(c).** Let `x_1` and `x_2` be the two roots. If they were equal the
two words would be equal, since the steps of a rational with odd
denominator are determined by its parities. Put
`l = lcm(q_1, q_2)`, which is prime to 6. Then `l (x_1 - x_2)` is a
nonzero integer, and by (b) it is divisible by M. Hence
`|x_1 - x_2| >= M/l >= M/(q_1 q_2)`. By (a) both roots are in
`(L, L + w)`, so `|x_1 - x_2| < w`.

**(d).** If two completions had `q <= sqrt(M/w)`, their product would
be at most `M/w`, against (c). An integer root is an integer of the
class a that lies in `(L, L + w)`, and an open interval of length at
most M holds at most one member of a class modulo M.

**(e).** The proof of (a) does not use that the erased circuits are
consecutive. With s the number of erased circuits, `s <= m`, and
`B = H/2`, it gives `L < z < L + w` with
`w = s 2^(-H/2) / (2^eta - 1)`. It remains to show `w < 1`; then the
integer z lies strictly between L and `L + 1`, which is the claim. The
steps are these.

- The margin has a floor: `eta > 1/(360 K^(13.3))`. This is
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|the irrationality measure of L328 (tier 1)]]
  at `p = n`, `q = K`.
- Multiplying the ratios of the odd steps along the whole cycle gives
  `eta ln 2 = sum of ln(1 + 1/(3x))` over its odd elements x, which is
  at most `K/(3z)`. With the floor, `z < (120/ln 2) K^(14.3)`.
- The odd elements of one circuit grow at least like `(3/2)^i` from
  its run start u, so the circuit adds at most `1/(u ln 2)` to `eta`.
  The m run starts are different positive integers, so the margin
  has `eta <= (1 + ln m)/ln 2`.
- The same product along the arc from z to a run start `x_i` gives
  `0 <= log2(x_i/z) - log2 P_i <= eta`. So every run start is at
  most `z 2^(H + eta)`, and `log2 R` lies between H and the sum
  `H + eta`, both included.
- A circuit of d odd steps from the run start u has `2^d | u + 1`, so
  `d <= log2(u + 1)`. Adding over the circuits,
  `K <= m (H + eta + log2 z + 1)`. With the two bounds above this is
  `K/m <= H + 14.3 log2 K + c_1 log2(2m)`. Writing `log2 K` as
  `log2 m + log2(K/m)` and absorbing the last term,
  `K <= c_2 m (H + log2(2m))`, with absolute constants `c_1, c_2`.
- Finally `2^eta - 1 >= eta ln 2`, so
  `w < (360/ln 2) m K^(13.3) 2^(-H/2)`. The bound on K makes the right
  side at most `c_3 m^(14.3) (H + log2(2m))^(13.3) 2^(-H/2)`, which
  is below 1 once `H > C log2(2m)` for a large absolute C.

The working text gives no value for C. The step from the last bound to
`w < 1` is routine and is compressed here.

## Example

Take `U = (5, 1)` and `W = (1, 5)`, and for the middle part the two
circuits `(3, 1)` and `(8, 3)` in either order. Then `K = 17`,
`n = 27`, `D = 2^27 - 3^17 = 5077565`, the middle part has 11 odd
steps among 15 steps, and `M = 2^7 * 3 = 384`. In both orders the
first run start of the middle part has `P_j = P_U = 243/64` and the
second has a larger one, so (a) to (d) apply with `s = 2` and
`2^B = 243/64`.

| Middle part | Root, in lowest terms | Numerator `rho_V` of the middle part |
| --- | --- | --- |
| `(8, 3)` then `(3, 1)` | `154387427/5077565` | 209147 |
| `(3, 1)` then `(8, 3)` | `157534691/5077565` | 225539 |

- **The roots bracket 31.** The first root is below 31 and the second
  is above it, and they differ by `3147264/5077565`, which is less
  than 1.
- **Both congruences hold.** Each root is 31 modulo 384: its
  numerator minus 31 times its denominator is divisible by 384. With
  `rho_U = 211` and `rho_W = 1`, the integer 31 satisfies
  `3^5 * 31 + 211 = 2^6 (mod 2^7)` and `2^6 * 31 = 1 (mod 3)`.
- **The interval holds no other candidate.** Here
  `L = 114231203/5077565`, between 22 and 23, and
  `w = 68024448/5077565`, between 13 and 14. Both roots and 31 lie in
  `(L, L + w)`, and `w < 384`. So by (d) the only integer that could
  be the root of a completion is 31.
- **31 is not a root.** From 31 the word U gives 31, 47, 71, 107,
  161, 242, 121. The word W ends at 31 only from 661: 661, 992, 496,
  248, 124, 62, 31. A middle part would have to take 121 to 661 in 15
  steps, with numerator `2^15 * 661 - 3^11 * 121 = 224861`, which is
  strictly between the two numerators of the table. But
  `T^15(121) = 668`, with 11 odd steps among the 15.

The map T decides the 15 steps after 121. So no middle part of 15
steps, whatever its circuits, closes a cycle through 31, and by (d) no
completion of the kind above has an integer root.

**What the example shows.** Two rational roots of actual completions,
less than 1 apart, lie on the two sides of the one admissible integer,
and that integer satisfies both congruences. Still no cycle passes
through it. So the interval of (a) together with the class of (b)
does not give existence: an integer in both need not be a root.
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|The reports beside the tower-kill door give the exact condition for such an integer to exist, a test on the numerator of the middle part that rejects this one, and a second example with 15 circuits]].

## Relation to claims on file

- [[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0) compares two positions of one word that read the same letters]]:
  the two states differ by at least `2^l / q` before l common
  letters, and by at least `3^a / q` after them when a of the letters
  are odd steps. Statement (c) compares the roots of two different
  words with a common outer part, and uses both moduli at once.
- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118 (tier 0), part (A), identifies the starts that follow a given parity word with one class modulo a power of 2]].
  The first congruence of (b) is that class for the word U, with one
  more bit, which says that the value after U is odd. The second is
  the same fact read backwards along W, modulo a power of 3.

## What it does not give

It excludes no cycle. Statements (c) and (d) leave one completion with
a small denominator and one candidate integer, and say nothing about
whether that integer is a root. The example shows that being in the
interval and in the class is not enough for it to be one. Whether
the candidate can be shown never to be a root when the word is tall is
not settled: the corpus has no proof of it, and L526, of which it
would be a part, is open.

## Standing

*Report, not derived here.* The statement and the argument restate one
working text in this page's notation. No second reader has read the
statement as a whole, and this page is not a review of it. A second
reader of the rational towers of the same text checked (a), (b), (c)
and the first sentence of (d) in the one case that the towers use,
where the middle part is a whole crest, and found them correct there.
The rest of (d), and (e), were outside that reading. Nothing here has
a tier, and a reader who needs (a) to (e) should check the argument
above first. Clause (e) rests on L328 for the floor of the margin,
and its constant C is not computed.

The example was recomputed for this page in exact integers and
fractions, by a short program that is not in the repository. What was
recomputed: the value of D and of M; the two roots in lowest terms,
their order around 31 and their difference; the residue 31 modulo 384
of each root, and the two congruences of (b) for each root and for
the integer 31; the values of L and w, and the place of the roots and
of 31 in `(L, L + w)`; the two orbit segments from 31 and from 661;
the three numerators 209147, 225539 and 224861; and `T^15(121) = 668`
with its 11 odd steps. Every figure agrees with the working text. The
second reader named above also recomputed the two roots, their
residue modulo 384, the values 121 and 661, the three numerators and
`T^15(121)`, with the same values.
