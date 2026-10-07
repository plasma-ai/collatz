---
name: theory/wall/foundations/L155_bounded_inventory_collapse/_proof
desc: |
  Proof of L155 (bounded-inventory channel collapse): the read-out
  and floor are L110(i) applied along the sequence under the
  inventory bound; necessity is the exact fixed-point computation of
  the witness family (100)^j (10)^j, whose germ points converge to 1
  with v_2(x_j - 1) = 2j + 1.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T20:41:04Z
---

# theory/wall/foundations/L155_bounded_inventory_collapse/_proof

[[theory/wall/foundations/L155_bounded_inventory_collapse/_index|..]]

***

## (1) Read-out and (2) floor

Both are [[theory/wall/foundations/L110_deep_arrival_dictionary/_index|L110]](i)
applied at each arrival. Clearing the odd denominator,
v_2(n_{t_i} - x_i) = v_2(q_i n_{t_i} - r_i), which is a function of
the pair (n_{t_i}, x_i): the read-out. At a negative germ the floor
L110(i)(b) gives n_{t_i} >= (2^{d_i} - P_i)/q_i; under the inventory
bound q_i <= B and P_i <= B, so when 2^{d_i} >= P_i,
n_{t_i} >= (2^{d_i} - P_i)/B >= (2^{d_i} - B)/B, and when
2^{d_i} < P_i <= B the right side (2^{d_i} - B)/B is negative and
n_{t_i} >= 1 exceeds it. Either way n_{t_i} >= (2^{d_i} - B)/B, which
tends to infinity with d_i. (At positive germs the bound is even
simpler: by L110(i)(c) depth from below is capped by log2 r_i <=
log2 B outright, and from above the cap L110(i)(a) with
q_i + |r_i| <= B forces n_{t_i} >= 2^{d_i}/B.) The one-sidedness is
L110(iii)(c)'s: the witness n = 2^50 + 1 arrives at -5 at depth 1,
so no converse holds at any scale. A mechanism reading only
(d_i) therefore reads exactly the function
(v_2(q_i n_{t_i} - r_i)) of the value-and-germ sequence, and at
bounded inventory its only unbounded-input regime is the
unbounded-value regime: it is equivalent to an arrival-value 2-part
reader.

## (3) Necessity: the witness family

Fix j >= 1 and let w_j = (100)^j (10)^j, a word of length 5j with
a = 2j odd symbols and e = 3j even symbols. No two 1s are adjacent
(each 1 is followed by at least one 0), so w_j is a golden-mean
word; its multiplier is M_j = 3^{2j}/2^{3j} = (9/8)^j > 1, so it is
expanding.

The word map factors through its two blocks. The block 100 acts as
the affine map n -> (3n + 1)/4, with fixed point +1 and slope 3/4;
j-fold iteration gives the affine map g(n) = 1 + (3/4)^j (n - 1).
The block 10 acts as n -> (3n + 1)/2, with fixed point -1 and slope
3/2; j-fold iteration gives h(n) = -1 + (3/2)^j (n + 1). The germ
point x_j is the fixed point of h o g: writing d_j = x_j - 1, the
fixed-point equation x_j = h(g(x_j)) reads 1 + d_j = -1 +
(3/2)^j (2 + (3/4)^j d_j), and solving, d_j (1 - (9/8)^j) =
2 ((3/2)^j - 1), i.e. d_j = 2 (3^j - 2^j) 4^j / (8^j - 9^j).

The 2-adic valuation reads off the factors: 3^j - 2^j is odd for
j >= 1 (3^j is odd, 2^j even), 8^j - 9^j is odd (even minus odd),
4^j contributes 2j, and the leading 2 contributes 1, so
v_2(x_j - 1) = 2j + 1 exactly. Hence x_j -> 1 in Z_2. The
denominator of x_j is odd (it divides 8^j - 9^j... more precisely
x_j = 1 + d_j has odd denominator q_j dividing |8^j - 9^j|), so
x_j is a legitimate germ, and since v_2(1 - x_j) = 2j + 1 while
1 is an integer, the depth-value lock forces the inventory up:
2^{2j + 1} <= |q_j * 1 - r_j| <= q_j + |r_j|. The inventory is
unbounded along the family.

Now take the orbit of 1: the cycle 1 -> 4 -> 2 -> 1, bounded with
values <= 4. At every visit to the value 1 (every third step) and
for every j, the orbit arrives at the germ x_j at depth
v_2(1 - x_j) = 2j + 1. So the single bounded orbit realizes the
arrival depths 3, 5, 7, ..., 2j + 1, ... -- unbounded -- against
the germ family, at values never exceeding 4. Every per-germ floor
n >= (2^{d_j} - P_j)/q_j is satisfied vacuously (the right side is
<= 1 -- the germs are negative, since
x_j = 1 - (2 * 12^j - 2 * 8^j)/(9^j - 8^j) and 2 * 12^j > 9^j + 8^j,
so r_j = -P_j, and the depth-value lock above gives
q_j + P_j >= 2^{2j + 1}, so 2^{2j + 1} - P_j <= q_j),
and no sequence-level floor survives: unbounded depths coexist with
bounded values. The bounded-inventory hypothesis in (2) is
therefore necessary, and any depth-record reader without an
explicit inventory bound on its germ set cannot distinguish this
bounded orbit from a divergent one. QED.

## Remarks

The witness is not pathological: each w_j is realizable and
expanding, exactly the inventory class the episode apparatus of
[[theory/wall/foundations/L65_shadow_episode_structure/_index|L65]] tracks. What fails
is only the promotion of the per-germ floor across an unbounded
germ family -- the germs chase the orbit 2-adically. This is the
sharpest known form of the rule that sequence-level statements over
germ sets must name their inventory bound.
