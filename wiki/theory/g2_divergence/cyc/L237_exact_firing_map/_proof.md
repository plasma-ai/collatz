---
name: theory/g2_divergence/cyc/L237_exact_firing_map/_proof
title: L237 -- proof
desc: |
  Complete self-contained proof: the firing predicate against the
  pinned band form, the structure lemma (monotone in X; the
  closed-form double equivalence via n_req minimality and strict
  pair-sum increase; strict monotonicity in m via the ceil-gap
  argument, a proof-level repair), the certified 50-row table
  m = 91..140, the X_0 and X* endpoint/cascade arithmetic, and the
  rung-geometry observations (coincidences, plateaus,
  semiconvergent pricing).
tags: []
sources: []
created: 2026-07-23T22:56:02Z
updated: 2026-10-07T20:38:14Z
---

# L237 -- proof

***

**Claim.** See the statement in [_index.md](_index.md): the all-upper
exclusion of
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]] fires,
as a function of the verified floor, exactly on the integer ray
X >= X_fire(m) with X_fire(m) = ceil(m s_{n_req(m)-1} / ln 2); X_fire
is strictly increasing in m; the certified table m = 91..140 realizes
the map with both code paths agreeing at both sides of every
threshold; the fire set at X_0 = 2^71 - 1 is {91, 92} and at
X* = 17233559145553948757361 it is {91, ..., 97}.

## 1. Notation and the firing predicate

Throughout, delta = log2 3, with continued-fraction expansion
delta = [1; 1, 1, 2, 2, 3, 1, 5, 2, 23, ...], convergents p_n/q_n
(n >= 0, degenerate head q_0 = q_1 = 1), and pair sums
s_n = q_n + q_{n+1}. Two monotonicity facts are used constantly and
follow from the recursion q_{n+1} = a_{n+1} q_n + q_{n-1} with all
a_n >= 1:

- q_n is nondecreasing in n (strictly increasing from n = 1 on);
- s_n is STRICTLY increasing: s_{n+1} - s_n = q_{n+2} - q_n =
  a_{n+2} q_{n+1} > 0.

Since s_n -> infinity, for every real X >= 1 and integer m >= 1 the
quantity n*(X, m) = least n >= 0 with s_n > X ln 2 / m is
well-defined.

L235 proves: a nontrivial 3n+1 cycle (shortcut map
C(n) = (3n+1)/2 for odd n, n/2 for even n) with m local minima in
the band 91 <= m <= 515619, every element above the floor X, and
every min-to-min block form upper, forces K >= m q_{n*(X,m)} odd
steps. The band ceiling (Simons--de Weger, version 1.44 (2010) of
the paper published in Acta Arith. 117 (2005), Theorem 3(d),
restated as external input C7 on L235's proof page) bounds
K < 1.4784 m delta^m on the same band. The exclusion therefore
fires -- no such cycle exists -- exactly when the forced rung clears
the per-m ceiling:

Fire(X, m) :<=> q_{n*(X,m)} >= 1.4784 delta^m.

Write target(m) := 1.4784 delta^m for the right side. Two reading
conventions, fixed once:

- **Band form pinned.** 1.4784 is the printed band constant (its
  value at the band edge m = 91). A sharper per-m ceiling (decreasing
  in m between champion denominators) exists in the literature and
  would only make each row fire at a weakly LOWER floor; everything
  below is exact for the band form and an upper bound on the true
  firing floor (doors/sharper_per_m_ceiling records the re-pricing
  route).
- **Equality is unreachable.** target(m) is irrational: delta is
  irrational since 2^a = 3^b has no solution in positive integers,
  hence transcendental (Gelfond--Schneider 1934: were delta
  algebraic, 2^delta = 3 would be transcendental), so delta^m is
  transcendental, and 1.4784 is a nonzero rational. So
  q_n >= target(m) and q_n > target(m) agree; the same applies to
  every comparison of an integer against target(m), and, for integer
  X >= 1, against X ln 2 / m below (ln 2 is irrational, section 2).

## 2. Structure lemma: closed form

**Definition.** n_req(m) := least n with q_n >= target(m). In the
band, target(m) >= target(91) > 10^18 > 1 = q_1, so n_req(m) >= 2
(in fact n_req(91) = 36); in particular s_{n_req(m)-1} is defined.

**Lemma (closed form).** For every real X >= 1 and every m in the
band:

Fire(X, m) <=> n*(X, m) >= n_req(m) <=> X >= m s_{n_req(m)-1} / ln 2.

Consequently the least integer floor at which the exclusion fires is

X_fire(m) = ceil(m s_{n_req(m)-1} / ln 2),

and the ceiling is never a tie: m s_{n_req(m)-1} / ln 2 is not an
integer.

*Proof.* Write n* = n*(X, m), n_req = n_req(m).

First equivalence. If n* >= n_req then q_{n*} >= q_{n_req} >=
target(m) (q nondecreasing, definition of n_req): Fire holds. If
n* < n_req then q_{n*} < target(m) by the minimality of n_req (every
index below n_req has q below the target): Fire fails.

Second equivalence. By the definition of n* as a least index and the
STRICT increase of s_n, the condition n* >= n_req is equivalent to
"s_n <= X ln 2 / m for every n < n_req", and monotonicity makes the
binding constraint the last one: s_{n_req - 1} <= X ln 2 / m,
i.e. X >= m s_{n_req - 1} / ln 2. (Here n_req >= 2 >= 1 keeps the
index n_req - 1 in range.)

Integer form. For integer X, X >= m s_{n_req-1}/ln 2 iff
X >= ceil(m s_{n_req-1}/ln 2). No tie: if m s / ln 2 = N in Z
(s = s_{n_req-1} >= 2, m >= 91, so N >= 1), then ln 2 = m s / N is
rational, hence e^{m s / N} = 2 with a nonzero rational exponent --
contradicting the classical theorem (Lambert 1761) that e^r is
irrational for every rational r != 0. QED

**Monotone in X (statement leg (i)).** Immediate from the closed
form: the condition X >= m s_{n_req(m)-1} / ln 2 is upward closed in
X. (Directly: raising X raises the threshold X ln 2 / m, so n*(X, m)
is nondecreasing in X and q_{n*} nondecreasing.)

## 3. Structure lemma: strict monotonicity in m

**Lemma.** X_fire(m+1) > X_fire(m) whenever m and m + 1 are both in
the band. Hence at any fixed floor X the firing set within the band
is the down-closed head {91, ..., m_max(X)} (empty when even m = 91
does not fire).

*Proof.* delta > 1 makes target(m) strictly increasing in m, so
n_req(m+1) >= n_req(m) and (s strictly increasing in the index,
nondecreasing under a weakly larger index)
s_{n_req(m+1)-1} >= s_{n_req(m)-1}. Write s = s_{n_req(m)-1},
s' = s_{n_req(m+1)-1}, so s' >= s. The real thresholds then separate
by more than 1:

(m+1) s' / ln 2 - m s / ln 2 >= ((m+1) s - m s) / ln 2 = s / ln 2
> 1,

since n_req >= 2 forces s >= s_1 = 3 > ln 2 (s_0 = 2 already
exceeds ln 2, so the bound holds at every index). A gap exceeding 1
forces strictly ordered
ceilings: ceil((m+1) s'/ln 2) >= (m+1) s'/ln 2 > m s/ln 2 + 1 >
ceil(m s/ln 2) (the last step because ceil(x) < x + 1). QED

*Repair note.* The strict-increase conclusion genuinely needs the
gap argument: "the real threshold strictly increases" alone does not
separate ceilings (two reals in the same unit interval share one).
The threshold increment s / ln 2 > 1 is what closes it. The
statement is unchanged by this repair; only the argument is
completed here.

## 4. The certified table (m = 91..140)

For each row: n_req(m), then X_fire(m) = ceil(m s_{n_req(m)-1}/ln 2)
as an exact integer, then log2(X_fire) to two decimals (display
only). Every integer below is certified by `evidence/main.py`, which
recomputes the closed form per row from a fresh certified continued
fraction of delta (exact rational arithmetic; interval decisions
raise when undecided) and then re-verifies the threshold DIRECTLY:
Fire(X_fire(m), m) TRUE and Fire(X_fire(m) - 1, m) FALSE by the
mechanism evaluation of section 1 -- an independent code path from
the closed form, agreeing at both sides of all 50 thresholds.

| m | n_req | X_fire(m) | log2 |
| --- | --- | --- | --- |
| 91 | 36 | 609200610546956684043 | 69.05 |
| 92 | 36 | 615895122750769394857 | 69.06 |
| 93 | 38 | 3682196883689853745429 | 71.64 |
| 94 | 38 | 3721790398568239269573 | 71.66 |
| 95 | 38 | 3761383913446624793718 | 71.67 |
| 96 | 39 | 6959281685084000397613 | 72.56 |
| 97 | 40 | 10872345145840354577094 | 73.20 |
| 98 | 41 | 18088697898461615511276 | 73.94 |
| 99 | 42 | 29369793659148960010704 | 74.64 |
| 100 | 43 | 48124313239994825980883 | 75.35 |
| 101 | 44 | 1157241100859664103129552 | 79.94 |
| 102 | 44 | 1168698933541442955635786 | 79.95 |
| 103 | 44 | 1180156766223221808142019 | 79.97 |
| 104 | 44 | 1191614598905000660648252 | 79.98 |
| 105 | 44 | 1203072431586779513154485 | 79.99 |
| 106 | 44 | 1214530264268558365660718 | 80.01 |
| 107 | 44 | 1225988096950337218166951 | 80.02 |
| 108 | 44 | 1237445929632116070673185 | 80.03 |
| 109 | 45 | 6115173053636252933425708 | 82.34 |
| 110 | 45 | 6171275558715484611714018 | 82.35 |
| 111 | 45 | 6227378063794716290002327 | 82.36 |
| 112 | 46 | 283122116364863734519878463 | 87.87 |
| 113 | 46 | 285649992403835732149520235 | 87.88 |
| 114 | 46 | 288177868442807729779162007 | 87.90 |
| 115 | 46 | 290705744481779727408803779 | 87.91 |
| 116 | 46 | 293233620520751725038445551 | 87.92 |
| 117 | 46 | 295761496559723722668087323 | 87.93 |
| 118 | 46 | 298289372598695720297729095 | 87.95 |
| 119 | 46 | 300817248637667717927370867 | 87.96 |
| 120 | 46 | 303345124676639715557012639 | 87.97 |
| 121 | 48 | 912181100372271054466985613 | 89.56 |
| 122 | 49 | 30874346396635757114204894001 | 94.64 |
| 123 | 49 | 31127414809722935451206573460 | 94.65 |
| 124 | 49 | 31380483222810113788208252919 | 94.66 |
| 125 | 49 | 31633551635897292125209932378 | 94.68 |
| 126 | 49 | 31886620048984470462211611837 | 94.69 |
| 127 | 49 | 32139688462071648799213291296 | 94.70 |
| 128 | 49 | 32392756875158827136214970755 | 94.71 |
| 129 | 49 | 32645825288246005473216650214 | 94.72 |
| 130 | 49 | 32898893701333183810218329673 | 94.73 |
| 131 | 51 | 98799470136194785832505288655 | 96.32 |
| 132 | 52 | 165702298601923172949224083966 | 97.06 |
| 133 | 53 | 568189055018820846784419535358 | 98.84 |
| 134 | 53 | 572461153176857093752723441639 | 98.85 |
| 135 | 53 | 576733251334893340721027347920 | 98.86 |
| 136 | 53 | 581005349492929587689331254200 | 98.87 |
| 137 | 55 | 2823062601547510962150364928010 | 101.16 |
| 138 | 55 | 2843668897909171626107666861791 | 101.17 |
| 139 | 55 | 2864275194270832290064968795573 | 101.18 |
| 140 | 56 | 7458456987647329710941718429413 | 102.56 |

Certified across the table: X_fire strictly increasing (all 50
rows, confirming section 3 in the instances); the both-sides battery
on every row; the band cap 91 <= m <= 515619 respected (rows beyond
m = 140 continue the same closed form and were not tabulated).

## 5. Endpoints and the cascade

**At the verified floor X_0 = 2^71 - 1 = 2361183241434822606847.**
The fire set within the band head m = 91..140 is exactly {91, 92}:
X_fire(92) = 615895122750769394857 <= X_0 <
X_fire(93) = 3682196883689853745429, and monotonicity in m
(section 3) caps the set as a down-closed head. m = 91 is redundant
-- Hercher's theorem (C. Hercher, "There are no Collatz m-cycles
with m <= 91", arXiv:2201.00406v3; J. Integer Seq. 26 (2023),
art. 23.3.5, Theorem 23) excludes all m <= 91 cycles outright -- so
among open rows the set is exactly {92}, reproducing L235's headline.

**The mechanism was live below X_0.** X_fire(92) ~
2^69.06 = 0.2608 X_0: the m = 92 all-upper kill was already
purchasable at a floor about a quarter of X_0. At the firing floor
the binding rung is q_36 = 4242721909926539673 (n_req(92) = 36); at
X_0 the rung has moved up to q_37 = 4640282259296926456
(n*(X_0, 92) = 37). Both exceed target(92) ~ 3.72854e18.

**The first cascade rung is cheap.** X_fire(93) =
3682196883689853745429 = 1.5595 X_0 ~ 2^71.64: the m = 93 all-upper
row dies at a 56% floor raise.

**Cascade at X* = 17233559145553948757361 ~ 2^73.87.** The fire set
within the band head is exactly {91, ..., 97}:
X_fire(97) = 10872345145840354577094 <= X* <
X_fire(98) = 18088697898461615511276, again down-closed by
section 3. So raising the verified floor from X_0 to X* fires the
all-upper exclusion at FIVE new rows m = 93, 94, 95, 96, 97 beyond
the m = 92 row already firing at X_0 -- and the cascade stops just
short of m = 98: X*/X_fire(98) = 0.9527, so a further floor raise
of about 5% fires m = 98.
(X* enters this claim as a bare integer evaluation point; its
provenance as the corner-closing price is restated on the enclosure
claim [[theory/g2_divergence/cyc/L240_one_bit_window_form/_index|L240]],
which quotes the window theorem and certifies Lambda * X* in (1, 2).)

## 6. Rung geometry (exact observations)

- **Coincidences.** a_37 = 1 makes s_35 = q_35 + q_36 = q_37 =
  4640282259296926456: the pair sum that prices rows m = 91, 92 IS
  the next convergent. Likewise a_39 = 1 makes s_37 = q_39 =
  27444133206411171953 -- settling the provenance of that ladder
  integer as the CONVERGENT q_39 (it is simultaneously a pair sum).
- **Plateaus.** Rows sharing n_req share the pricing pair sum and
  X_fire scales linearly in m along the plateau (increment
  ~ s/ln 2 per row); between plateaus X_fire jumps by the
  continued-fraction geometry. The longest tabulated plateaus are
  m = 112..120 and m = 122..130 (nine rows each), then m = 101..108
  (eight rows); the last is priced by
  s_43 = q_43 + q_44 = 7941964418702608664581, a SEMICONVERGENT
  denominator (q_43 + 1*q_44 with a_45 > 1; certified not a
  convergent denominator).
- **Certification depth.** The certified continued fraction used by
  the evidence reaches far past every decision in the table, and no
  interval comparison came back undecided (the loud-fail path never
  triggered in the committed runs).

## 7. External inputs and the fence

All external inputs enter through the firing predicate, i.e. through
L235: the band ceiling (SdW v1.44 (2010) Thm 3(d)) defines target(m);
the analytic anchor (SdW v1.44 (2010) Lemma 4 + Corollary 5) and the floor
hypothesis live inside L235's pin; Hercher's Theorem 23 is used only
to call the m = 91 row redundant. The one classical input used
directly on this page is the irrationality of ln 2 (Lambert 1761,
via e^r irrational for rational r != 0) for the never-a-tie clause
-- and the transcendence of delta (Gelfond--Schneider 1934, with
2^a != 3^b for its irrationality) for the equality-unreachable
convention.

The fence is L235's, inherited verbatim: at EVERY floor the map
prices the all-upper word class only. No wedge cell (m, K, x_min) is
removed at any floor, including X*; the sign-mixed escape (two
blocks with canceling forms carrying the approximation depth) is
untouched at every price point.
