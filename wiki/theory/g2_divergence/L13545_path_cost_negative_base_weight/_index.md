---
name: theory/g2_divergence/L13545_path_cost_negative_base_weight
desc: |
  The cost of the paths of L13516 is, up to the factor 5, the number
  of non-zero digits in base -3/2: d(m) + 1 <= w(m) <= 5 (d(m) + 1).
  So the one-ratio hypothesis (T) says that every integer has a
  positive proportion of non-zero digits in that base, and the floor
  of L13543 bounds the digit count from below. Costs of products are
  at most 34 times the product of the costs. The digit columns of
  consecutive squares are bounded from above by the cost of the root
  and from below by a second difference, and a polynomial floor for
  the cost is reduced, both ways, to a count of occupied columns. No
  hypothesis is proved. An author-recorded proof on two claims.
tags: []
sources:
  - Lucia Rossi and Jörg M. Thuswaldner, A number system with base
    -3/2, American Mathematical Monthly 129 (2022), no. 6, 539-553,
    doi:10.1080/00029890.2022.2061281; arXiv:2102.11106. The
    numeration system is theirs; no statement of the paper is used.
id: L13545
statement: |
  q = 2/3 and rho = 3/2. A path is a finite sequence of positive
  integers x_0 = 1, ..., x_J with 2 x_i = 3 x_(i-1) + a_i and
  |a_i| <= 2, as in L13516 (c); its cost is the number of non-zero
  a_i, and d(m) is the least cost of a path that ends at m. For an
  integer v let delta(v) = 2v - 3 floor(2v/3) and
  G(v) = -floor(2v/3). Every integer v has
  2v = sum_j delta(G^j v) (-3/2)^j, a finite sum, and this is its
  only expansion with digits 0, 1, 2. w(m) is the number of j with
  delta(G^j m) not 0, and U(m, H) is the number of j for which
  delta(G^j((m + h)^2)) is not 0 for some 0 <= h < H.
  (a) d(m) + 1 <= w(m) <= 5 (d(m) + 1) for every integer m >= 1.
  (b) w(m m') <= 34 (d(m) + 1)(d(m') + 1) for all integers
  m, m' >= 1; so d(m m') + 1 <= 34 (d(m) + 1)(d(m') + 1).
  (c) If m is the end of a path of cost k and H >= 1, then
  U(m, H) <= 34 (k+1)^2 + (k+1)(14 + 2 log_rho(16 H)) + 14
  + 2 log_rho(4 H^2).
  (d) Let H >= 3 and l = floor((H-1)/2). If no square (m + h)^2 with
  0 <= h < H has a non-zero digit at the places j and j + 1, then
  G^j((m + h)^2) = A + V h for 0 <= h < H with integers A and V
  divisible by 9, and q^j l^2 < 2. So U(m, H) > log_rho(l / sqrt 2)
  whenever l^2 >= 2.
  (e) The hypothesis (T) of L13516 holds if and only if there are
  c > 0 and C >= 0 with w(m) >= c ln m - C for every integer m >= 1.
  Unconditionally w(m) >= 1 + ((log2 t_m - 2)^2 - 10^6)/400 for every
  integer m >= 2, where t_m = log_rho((m + 2)/3).
  (f) For 0 < beta <= 1 let P(beta) say: there are c > 0 and C >= 0
  with d(m) + 1 >= c (ln m)^beta - C for every integer m >= 1. Let
  b(m) be the bit length of m, and for 0 < eta <= 1 let S(eta) say:
  there are c > 0 and b_0 with U(m, b(m)) >= c b(m)^eta for every
  integer m >= 1 with b(m) >= b_0 and 6^ceil(sqrt(b(m))) dividing m.
  Then P(beta) gives U(m, H) >= w(m^2) >= c (2 ln m)^beta - C for all
  m, H >= 1, hence S(beta); and S(eta) gives P(eta/2).
  Neither (T) nor any P(beta) or S(eta) is proved.
  [map: none; the paths are those of L13516 (c)]
status: proved
tier: 0
depends_on: ["L13516", "L13543"]
created: 2026-12-02T23:16:00Z
updated: 2026-12-04T06:52:07Z
---

# theory/g2_divergence/L13545_path_cost_negative_base_weight

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_proof|_proof]]: The proof of L13545. The division by -3/2 with digits 0, 1, 2 and
its roundoff; the carries that turn an integer polynomial at -3/2
into the digits of its value, and a count of the digits they leave;
the two comparisons between the cost of a path and the number of
non-zero digits; products; the columns of consecutive squares, from
above by the cost of the root and from below by a second difference;
and the two reductions of a polynomial floor for the cost to a count
of occupied columns. Complete on the page.

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence/_index|evidence/]]: Exact checks for the comparison of path cost with the digits in base
-3/2: the division and its uniqueness, the roundoff and the time a
carry lives, the two counts of digits left by carries, the two-sided
inequality for every integer up to 200000 with the least cost found
by a search over all paths, the bound for products, the two bounds
for the columns of consecutive squares, the scalar steps, and one
shell of a census. No hypothesis is tested, and no floor.

***

**The claim proves comparisons, not a floor.** It says that three
counts measure the same thing up to constants, and it turns the open
hypotheses into statements about digits. It proves none of them.

## Statement

**The objects.** A **path** is a finite sequence of positive integers
$x_0=1,\dots,x_J$ with $2x_i=3x_{i-1}+a_i$ and $\lvert a_i\rvert\le2$,
as in
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (c), whose second form of (T) is that every path has $J\le H(k+1)$]].
Its **cost** $k$ is the number of non-zero $a_i$, and $d(m)$ is the
least cost of a path that ends at $m$.

For an integer $v$ put $\delta(v)=2v-3\lfloor2v/3\rfloor$ and
$G(v)=-\lfloor2v/3\rfloor$. Then
$2v=\sum_j\delta(G^jv)\,(-3/2)^j$, a finite sum, and this is the only
way to write $2v$ with digits $0,1,2$ in base $-3/2$. The **weight**
$w(m)$ is the number of non-zero digits of $m$, and $U(m,H)$ is the
number of places at which some square $(m+h)^2$, $0\le h<H$, has a
non-zero digit.

**Claim.** With $q=2/3$ and $\rho=3/2$:

- **(a), cost and weight.** $d(m)+1\le w(m)\le5\,(d(m)+1)$ for every
  integer $m\ge1$.
- **(b), products.** $w(mm')\le34\,(d(m)+1)(d(m')+1)$ for all integers
  $m,m'\ge1$. So $d(mm')+1\le34\,(d(m)+1)(d(m')+1)$.
- **(c), consecutive squares from above.** If $m$ is the end of a path
  of cost $k$ and $H\ge1$, then
  $U(m,H)\le34(k+1)^2+(k+1)(14+2\log_\rho(16H))+14+2\log_\rho(4H^2)$.
- **(d), consecutive squares from below.** Let $H\ge3$ and
  $l=\lfloor(H-1)/2\rfloor$. If the places $j$ and $j+1$ are empty in
  all $H$ squares, then $G^j((m+h)^2)=A+Vh$ for $0\le h<H$, with
  integers $A$ and $V$ divisible by 9, and $q^jl^2<2$. So
  $U(m,H)>\log_\rho(l/\sqrt2)$ whenever $l^2\ge2$.
- **(e), (T) in digits.** (T) holds if and only if there are $c>0$ and
  $C\ge0$ with $w(m)\ge c\ln m-C$ for every integer $m\ge1$.
  Unconditionally, $w(m)\ge1+((\log_2t_m-2)^2-10^6)/400$ for every
  integer $m\ge2$, where $t_m=\log_\rho((m+2)/3)$.
- **(f), the test on squares.** Let P($\beta$) say that
  $d(m)+1\ge c(\ln m)^\beta-C$ for every $m\ge1$, for some $c>0$ and
  $C\ge0$. Let $b(m)$ be the bit length of $m$, and let S($\eta$) say
  that $U(m,b(m))\ge c\,b(m)^\eta$ for every $m$ with $b(m)\ge b_0$
  and $6^{\lceil\sqrt{b(m)}\rceil}\mid m$, for some $c>0$ and $b_0$.
  Then P($\beta$) gives $U(m,H)\ge w(m^2)\ge c(2\ln m)^\beta-C$ for
  all $m,H\ge1$, hence S($\beta$); and S($\eta$) gives P($\eta/2$).

## What it says

**One classical count.** By (a), the least number of paid edges on a
path to $m$ and the number of non-zero digits of $m$ in base $-3/2$
differ by a factor between 1 and 5. With
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (d), which bounds $D_\varepsilon(m)$ below by $(d(m)-1)/2$]],
the number $D_\varepsilon(m)$ of phases $mq^j$ at distance at least
$\varepsilon$ from the integers is at least $(w(m)-10)/10$, for every
$0<\varepsilon\le1/10$.

**(T) says that sparse numbers do not exist in this base.** By (e),
(T) is the statement that every integer has a positive proportion of
non-zero digits in base $-3/2$. What is proved is far less: the digit
count of $m$ is at least of the order of $(\ln\ln m)^2$.

**Why the negative base.** Turning a path into digits means carrying.
In base $-3/2$ with digits $0,1,2$ a carry dies in a logarithmic
number of steps, so few inputs leave few digits. In base $3/2$ with
digits $-1,0,1$ a carry of 1 reproduces itself, and the same count
fails:
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_proof|Remark 4.2 on the proof page of L13516 leaves open whether the bounds for that division imply (T)]].

**A weaker target for a polynomial floor.** By (f) it is enough to
show that the squares of $b$ consecutive integers, taken together,
occupy at least $b^\eta$ places, and only at roots divisible by a
power of 6. Different squares may supply different places, and no one
square needs many digits.

## What it does not give

- **No floor.** Neither (T) nor P($\beta$) nor S($\eta$) is proved
  for any exponent. Between the floor of (e), of the order of
  $(\ln\ln m)^2$, and the trivial ceiling $w(m)\le\log_\rho(1+m)+4$,
  the claim decides nothing.
- **(d) is logarithmic.** It gives about $\log_\rho H$ occupied
  places for $H$ squares. S($\eta$) asks for a power of $b$.
- **Not a sharp constant.** The 5 of (a) is what the carries allow.
  Over $m\le2\cdot10^5$ the largest $w(m)/(d(m)+1)$ is 2, at $m=3$.
- **Reported, not derived here.** More is reported than clauses (c),
  (d) and (f), and the reader named under Standing checked what
  follows. A single
  empty interval can be long: a 749-bit root divisible by
  $6^{50}$ is reported whose 749 consecutive squares share 100
  consecutive empty
  places in the middle of the array. So an argument that charges each
  empty interval $O(\ln b)$ fails, and S($\eta$) needs a count across
  the whole array. The reader's census of the least $U(m,b(m))$ gives
  49, 61, 69, 71 at $b=19,24,28,29$ over all roots, and 54, 64, 74,
  77, 83, 92 at $b=19,24,28,29,32,36$ over the roots divisible by
  $6^{\lceil\sqrt b\rceil}$. The
  [[theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence/_index|evidence]]
  recomputes the row $b=19$ and no other. A later census of the
  source, over the 16,941,954 roots $m<2^{42}$ divisible by
  $6^{\lceil\sqrt{b(m)}\rceil}$, gives 103 and 106 at $b=41$ and 42,
  and $103/41$ as the least $U(m,b(m))/b(m)$ in that range. The
  census was computed and not rerun; a second reader reproduced the
  value $103/41$ at its root and did not repeat the census.

**Reported, not derived here: the hard step as one inequality.** The
source leaves the hard step in one more form, and a second reader,
another session of the model that wrote the source, judged that the
implication below stands. It is a report: the implication is not
derived on this page. Let $p(r)$ be the least cost of a path that
ends at a positive multiple of $6^r$. Without any hypothesis,
$p(1)=2$ and $d(6^ru)=d(4^ru)$ for all integers $r,u\ge1$, because
every edge into a multiple of 3 has $a_i=0$. Suppose that
$p(4r)\ge2\,p(r)$ for every integer $r\ge1$. Then:

- $p(r)\ge2^{1+\lfloor\log_4r\rfloor}>\sqrt r$ for every $r\ge1$;
- a state $x$ of a path that is reached with $k\ge1$ non-zero $a_i$
  has $v_2(x)\le2k^2-1$, and $v_2(x)=0$ when $k=0$;
- a path of cost $k$ has at most $k(k+1)(2k+1)/3$ edges;
- $D_\varepsilon(m)\ge\tfrac12\bigl((\log_\rho m)^{1/3}-1\bigr)$ for
  every integer $m\ge1$ and every $0<\varepsilon\le1/10$;
- $t^{1/3}\le90\,E_t(n)^2+3+2\log_\rho(n+2)$ for every integer
  $n\ge1$ and $t\ge0$, where $E_t(n)$ is the number of even terms
  among the first $t$ terms of the orbit of $n$ under the shortcut
  map.

The third line gives P($1/3$), since a path with $J$ edges ends
below $3\rho^J$. The reader takes the fourth line from L13516 (c) and
the fifth from L13516 (e). The inequality $p(4r)\ge2\,p(r)$ is not
proved, and neither is any of its consequences. The source reports
$p(1),\dots,p(14)=2,4,5,7,8,9,12,13,14,14,18,20,20,21$ and the
inequality for $r\le10$, from an exhaustive search that was not
rerun here. The second reader's own search reproduced
$p(1),p(2),p(4),p(8)=2,4,7,13$, found $11\cdot6^8$ to be the only
multiple of $6^8$ of cost 13, with $d(2^{16})=15$ against
$d(11\cdot2^{16})=13$, and confirmed the inequality for $r\le4$; it
did not rerun $5\le r\le10$.

## What was on file and what is new

- [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (c) gives the three forms of (T), on phases, on paths and on valuations]].
  Clause (e) here adds a form on digits.
- [[theory/g2_divergence/L13515_game_bound_digit_forms/_index|L13515 (c) and (d) do the same for the game of L13506 with the ratio 8/27: a rounded division whose digit count $D$ has $D(3^ku)\le8(k+1)^2$ for $u$ of cost $k$]].
  There the digit count is bounded by the square of the cost, and
  only after multiplying by a power of 3; (a) is linear and needs no
  multiplier.
- [[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (c) and (d) are the unconditional floor on the cost]],
  which (e) reads as a floor on digits.
- [[theory/spine_potential/L606_halving_realizer_correctness/_index|L606 works on the positive base 3/2 of Akiyama, Frougny and Sakarovitch]],
  for another purpose, the halving machine.

**The search behind "new".** Run on 2 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed strings
and patterns: `base -3/2`, `negative radix`, `negative base`,
`-3/2`, `Rossi`, `Thuswaldner`, `consecutive squares`,
`non-zero digits`, `nonzero digits`, the formula `floor(2v/3)` in
three spellings, `rational base`, `base 3/2`, `signed digit` and
`rounded division`. No page states a base $-3/2$ expansion: of the
eleven ledger rows that contain `-3/2`, nine use it as an exponent or
a constant, and L606 and L607 write `base-3/2` with a hyphen for the
positive base. `non-zero digits` leads to L13515 and L13516, and
`rational base` to L606, L607 and the cards on the positive base. No
row or page compares a path cost with a digit count in a negative
base, bounds the cost of a product, or counts the digit columns of
consecutive squares.

## Standing

**Tier 0, author-recorded.** No review record is filed.

- **The source.** Clause (c) without explicit constants, clause (d),
  the left inequality of (a) for squares, and clause (f) with a
  ceiling on the 2-adic valuations along a path in place of
  P($\beta$), were written on 2 December 2026 in a session of
  `gpt-6.2-astra`. The two-sided comparison (a), without a constant,
  is in that session's working notes.
- **One reading.** Another session of `gpt-6.2-astra` read the
  source's text for (c), (d) and (f) on the same day and found them
  correct, with $200\,[(k+1)^2+(k+1)\ln(2+H)]$ as its explicit form of
  (c). It did not read the working notes. It is not independent of
  the prover, and it is independent of this page's author by model
  family.
- **Derived again.** This page's author (Claude Fable 5.2) derived
  every statement on the
  [[theory/g2_divergence/L13545_path_cost_negative_base_weight/_proof|proof page]],
  with its own constants. The constant 5 of (a), clause (b), clause
  (e), the explicit bound of (c) and the explicit form of (d) are the
  author's.
- **Read once, not derived.** Also reported: an identity for
  the squares at the middle of a free run, a discriminant carried
  between affine rows, and the constructions of long empty intervals
  quoted above.

**Dependency roles.**
[[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 (tier 0) is used by the statement of its clause (c), in clause (e)]].
[[theory/g2_divergence/L13543_signed_two_order_walk_floor/_index|L13543 (tier 0) is used by the statement of its clause (d), in the second sentence of clause (e)]].
Clauses (a) to (d) and (f) use no other claim.

## How to verify

Read the proof page; it is complete. Then run the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence/main.py

## Roadmap

- [ ] Decide S($\eta$) for some $\eta>0$ on the roots divisible by
  $6^{\lceil\sqrt b\rceil}$, or find such roots with
  $\ln U(m,b)/\ln b\to0$.
  [[research/g2_divergence/growth_ceiling_l984/one_ratio_numerals|Three reports limit the ways to it: a numeral of a multiple of $6^R$ has no cut into two integers unless its cofactor is about $2^{2.7095...R}$; an empty interval common to two or more consecutive squares fixes one lift of the root and forces no new ternary digit; and two joint empty intervals can be $O(\ln b)$ occupied columns apart. A second reader judged each]].
- [ ] Find the best constant in (a). The search finds no ratio above 2.
- [ ] Prove or refute $p(4r)\ge2\,p(r)$, the inequality of the report
  under "What it does not give". The stronger
  $p(a+b)\ge p(a)+p(b)$ is false, since $p(10)=14<16=2\,p(5)$.
  [[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|A report has the lists by cost and by weight behind these values, a path of cost 14 to $6^{10}$, and the same failure for two neighbouring costs; a second reader judged that it stands, computed $p(1),\dots,p(14)$ again and verified the inequality for $r\le10$]].
- [ ] Read and card two papers that the reader of the source cites
  for averages of digit patterns in rational bases and for sparse
  values of polynomials: Morgenbesser, Steiner and Thuswaldner,
  *Patterns in rational base number systems*, arXiv:1203.4919; and
  Ghioca, Ostafe, Saleh and Shparlinski, *On sparsity of
  representations of polynomials as linear combinations of
  exponential functions*, arXiv:2102.01949. Neither was read for this
  page.
