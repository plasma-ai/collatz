---
name: theory/g0_cycles/L116_sdw_ceiling_anatomy/_proof
desc: |
  Proof of L116: the anatomy reading of the printed SdW chain
  (part A), the five-step flat-case derivation -- run-start minima,
  the run-condition product bound, the margin bound from the cycle
  product, the two-log lower bound at printed strength, the crossing
  -- with the bootstrap on the corrected Theorem 3(d) range split
  (part B), and the residual-gap quantification with the min-form
  remark (part C).
tags: []
sources: []
created: 2026-07-23T17:10:00Z
updated: 2026-10-07T22:38:36Z
---

# theory/g0_cycles/L116_sdw_ceiling_anatomy/_proof

[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|..]]

***

Throughout, T(x) = (3x+1)/2 for odd x, x/2 for even x; a nontrivial
positive T-cycle has K odd steps, n total steps, m circuits (maximal
odd-run/even-run pairs), run starts z_1, ..., z_m (the odd element
opening each run, the local minima of the cycle), run lengths k_i
(so K = sum k_i), and margin Lambda := n ln 2 - K ln 3 > 0 (positive
by the cycle equation, since 2^n > 3^K on positive cycles). delta :=
log_2 3 = 1.58496...; delta is the SdW exponent base, not the
margin. R := z_max / z_min is the minima spread.

## Part A -- anatomy of the printed chain

The Simons-de Weger ceiling chain consists of the following printed
steps (constants as printed; SdW's x_min is our z_min, their (K, L)
our (K, n - K)).

- (C1) Margin upper bound (Lemma 4 / Corollary 5): 0 < Lambda <
  sum_i 1/x_i over the m local minima x_i (our run starts z_i),
  hence Lambda < m / z_min -- each circuit contributes one term, at
  most 1/z_min. Real-variable; sign enters only through positivity.
- (C2) Run condition: at each run start, 2^{k_i} | z_i + 1. This is
  a one-line 2-adic fact about T: if z is odd and v_2(z + 1) = k,
  the next k iterates are the odd steps x -> (3x+1)/2 applied to
  numbers whose successor valuation decrements by exactly one each
  step -- writing z + 1 = 2^k u with u odd, T^j(z) + 1 =
  3^j 2^{k-j} u for 0 <= j <= k, odd until j = k. So a run of
  length k_i forces 2^{k_i} | z_i + 1, and therefore
  prod_i (z_i + 1) >= 2^K. This is the chain's SOLE integrality
  input.
- (C3) One-step height estimate (Lemma 6): z_{i+1} < b^delta
  z_i^delta with b = (1 + X_0^{-1}) / 2^{1/delta} = 0.64576...,
  where X_0 is the verification floor (dependence negligible).
  Real-variable.
- (C4) Chained ceiling (Lemma 7): composing (C3) m times around the
  cycle gives 0 < Lambda < m c_m 2^{-((delta-1)/(delta^m-1)) K},
  c_m < 0.30577 for m >= 30. THIS is where delta^m enters: as the
  chaining exponent (delta - 1)/(delta^m - 1) of the m-fold
  composition -- a worst-case height allowance for minima that grow
  delta-geometrically around the cycle. It is not a lattice count
  and not a per-block product.
- (C5) Two-log lower bound (Lemma 12, Rhin's estimate): Lambda >
  e^{-13.3 (0.46057 + ln K)}. Here 0.46057 is ln delta rounded UP
  at the fifth decimal, and the excess absorbs the printed
  1.000001-grade fudge: ln(log_2 3) + ln(1.000001) < 0.46057 while
  ln(log_2 3) > 0.46056. Applied once, K-dependent, m-free -- but
  NOT floor-free: the printed proof is Rhin's estimate together
  with Lemma 8, whose fudge consumes the verification floor (the
  paper certifies 1/(X_0 ln 2) < 1e-18 at its X_0 = 5 * 2^60);
  part B, Step 4 quantifies what the rounding budget absorbs and
  the x_min threshold it costs.
- (C6) Crossing: (C4) against (C5) defines K_1(m), with slope
  k_1(m) := K_1(m)/(m delta^m) decreasing to 13.3 ln delta /
  (ln 2 (delta - 1)) = 15.107... as m -> infinity;
  continued-fraction champion caps sharpen this to k_2(91) < 1.4784
  on 91 <= m <= 515619 (the CF table stops at the 515619/515620
  border), and a 2-D approximation lattice per m handles the low
  band: in the printed v1.44 it leaves four explicit candidate
  (K, L) pairs at m = 76-77 and gives the ceiling 1.3993 m delta^m
  on 78 <= m <= 90 -- the one floor-dependent range, whose lattice
  survivors die as the verification floor grows.

Anatomy conclusion: every step except (C2) is a statement about
positive reals satisfying the cycle equation's size relations. The
exponential-in-m allowance of (C4) is spent entirely on the
possibility that the minima z_i form a delta-geometric ascending
tower -- the profile family T-real(m) of real-admissible towers. If
integer cycles cannot realize such towers (if R is polynomially
confined), the allowance is unspent, and part B replaces the family
ceiling by a flat one.

## Part B -- the flat-case ceiling

**Theorem.** Any nontrivial positive T-cycle whose least element
satisfies x_min >= 3.3e4 -- in particular any cycle above a
published verification floor (the paper's own X_0 = 5 * 2^60, or
the Barina 2^68 / 2^71 floors, all far above) -- satisfies
2^{K/m} < (2/3) e^{13.3 * 0.46057} R K^{14.3}, equivalently K <
m (log_2 R + 14.3 log_2 K + c*) with c* := 13.3 * (0.46057 /
ln 2) + 1 - log_2 3 = 8.2523... < 8.26. With no floor input at all the
same chain closes at the weaker constant: n < 2K unconditionally
(each odd-step factor (3 + 1/y)/2 is < 2, so 2^n < 4^K), and
replacing the printed n ~ delta K reduction by n < 2K in Step 4
gives K < m (log_2 R + 14.3 log_2 K + c*_free) with c*_free =
13.3 + 1 - log_2 3 = 12.71503... < 12.72.

*Step 1 (minima are run starts; z_min is the least odd element).*
The least odd element x_min of the cycle is a run start: its
T-predecessor in the cycle is either 2 x_min (even) or an odd p with
(3p+1)/2 = x_min; the latter gives p = (2 x_min - 1)/3 < x_min,
contradicting minimality, so the predecessor is even and x_min opens
a run. Every run start is a local minimum of the odd subsequence, so
z_min = x_min. (This is the cycle-equation admissibility fragment,
re-derived; kinship: L2.)

*Step 2 (run-condition product bound).* By (C2), prod_i (z_i + 1) >=
2^K. Each z_i <= z_max = R z_min, so z_i + 1 <= 2 R z_min (using
z_min >= 1), giving 2^K <= (2 R z_min)^m, i.e. z_min >=
2^{K/m} / (2R).

*Step 3 (margin bound from the cycle product).* The cycle product
identity gives 2^n / 3^K = prod_y (1 + 1/(3y)) over the K odd
elements y of the cycle (each odd step multiplies by
(3 + 1/y) / 2 = (3/2)(1 + 1/(3y)) and each even step by 1/2; around
the cycle the product of all step factors is 1). Taking logarithms,
Lambda = sum_y ln(1 + 1/(3y)) < sum_y 1/(3y) <= K / (3 z_min),
since every odd element is >= z_min. (This is the product-identity
fragment, re-derived; kinship: L3.)

*Step 4 (two-log lower bound).* By (C5) at printed strength,
Lambda > e^{-13.3 * 0.46057} K^{-13.3}. Printed strength is where
the theorem's floor hypothesis is consumed: Lemma 12's printed
proof is Rhin's estimate together with Lemma 8, and Lemma 8's fudge
is floor-dependent (the paper certifies it at its 2010 floor
X_0 = 5 * 2^60, where 1/(X_0 ln 2) < 1e-18). Here the fudge is
absorbed by the rounding budget 0.46057 - ln delta = 9.25e-6: the
reduction needs ln(n/K) <= 0.46057, and n/K = delta +
Lambda/(K ln 2) with Step 3's Lambda < K/(3 x_min) gives
ln(n/K) <= ln delta + 1/(3 x_min delta ln 2), inside the budget
exactly when x_min >= 3.3e4 (the printed 1.000001-grade fudge
corresponds to x_min >= 3.0e5; every published floor is far above
either). Two citation riders: printed Lemma 12 sits under the
paper's standing m >= 2 convention (Sec. 2.1) while this theorem
covers m >= 1 -- legitimate because the reduction above consumes
only Step 3's margin bound (re-derived here at every m >= 1, where
the printed Lemma 8 uses Corollary 5's), never Lemma 7, and the fudge
control only tightens as m decreases; and with no floor at all the
budget argument is replaced by the unconditional n < 2K, giving
the c*_free form stated with the theorem.

*Step 5 (crossing).* Combining Steps 3 and 4:
e^{-13.3 * 0.46057} K^{-13.3} < K / (3 z_min), so z_min <
(1/3) e^{13.3 * 0.46057} K^{14.3}. With Step 2's z_min >=
2^{K/m} / (2R): 2^{K/m} < (2/3) e^{13.3 * 0.46057} R K^{14.3}.
Taking log_2 and multiplying by m: K < m (log_2 R + 14.3 log_2 K +
log_2(2/3) + 13.3 * 0.46057 / ln 2) = m (log_2 R + 14.3 log_2 K +
c*), and c* = 8.837345... - log_2 3 = 8.252382... < 8.26. QED.

**Corollary (tower kill converts m delta^m to m log m).** If R <=
m^c for some constant c, then K = O(m log m). *Proof.* The theorem
gives K < m (c log_2 m + 14.3 log_2 K + c*). It remains to bound
log_2 K by O(log m), for which any crude a-priori ceiling K <
2^{2m} suffices -- and one holds in every Theorem 3(d) range, using
the corrected range split: for 91 <= m <= 515619 the printed
ceiling is K < 1.4784 m delta^m, and 1.4784 m delta^m < 2^{2m}
there (at m = 91 both sides are explicit integers-scale quantities
and (2^{2-delta})^m / (1.4784 m) -- a lower bound for the ratio
2^{2m} / (1.4784 m delta^m), obtained by replacing delta^m with the
larger 3^m = 2^{delta m} -- exceeds 1 and grows monotonically,
since 2 - delta = 0.41503... > 0); for m > 515619 the printed
ceiling is K < 15.109 m delta^m and the same comparison holds from
m = 515620 upward; for 78 <= m <= 90 the lattice ceiling
1.3993 m delta^m is smaller still; and below m = 78 the printed
Theorem 3(b) eliminates m <= 75 while 3(c) leaves only four
explicit candidate (K, L) pairs at m = 76-77, with K between
1.18e17 and 2.55e17 -- far below 2^{2m} >= 2^152. (The bootstrap as first
written cited the 1.4784 constant for all m >= 91; the printed
range of that constant ends at 515619, and the split above repairs
the citation without changing the conclusion.) So log_2 K < 2m --
already enough for K = O(m^2) -- and feeding K < m (c log_2 m +
28.6 m + c*) back through the theorem once more: log_2 K <=
log_2 m + log_2(c log_2 m + 28.6 m + c*) = O(log m), whence K <
m (c log_2 m + 14.3 O(log m) + c*) = O(m log m). QED.

**Remark (min-form refinement; the 14.3 -> 13.3 gate fails).**
Step 3 can be replaced by the two-sided form Lambda <
min(K/3, m) / z_min (the m-form from (C1)); crossing as in Step 5
gives K < m (log_2 R + 13.3 log_2 K + log_2 min(K/3, m) + c_2) with
c_2 := 13.3 * (0.46057 / ln 2) + 1 = 9.83734... < 9.8374.
Collapsing min <= K/3 recovers the frozen form exactly (c_2 -
log_2 3 = c*). The min-form does NOT give a shape-preserving
14.3 -> 13.3 drop: that would need m / z_min <= (K/3) / z_min
always, i.e. K > 3m, and m = K is admissible (unit runs), so the
two bounds are incomparable and the frozen 14.3 exponent stands.

**Sign audit.** Steps 2-5 use positivity: Step 2 through z_min >= 1,
Step 3 through ln(1 + 1/(3y)) < 1/(3y) for y > 0 (for negative y
the terms are negative), Step 5 through Lambda > 0. The flat
crossing is otherwise sign-blind at large K -- no step consumes the
+1 beyond the run condition (C2), which holds verbatim at negative
run starts: on the cousin cycles through -1, -5, -17 (K = 1, 2, 7)
every run start z has 2^{v_2(z+1)} | z + 1 trivially, e.g. z = -5
has v_2(-4) = 2 opening its length-2 run; the degenerate case is
z = -1, where v_2(0) = infinity (the run condition is vacuous, the
-1 cycle realizing an infinite formal run). The flat inequality of
the theorem, read as a statement about |z| and checked directly, is
satisfied by all three cousins. This locates the +1's only possible
entry points exactly as part C states: tower realizability (an
integrality statement about ascending profiles) or floor growth (a
verified-computation statement) -- not the flat crossing.

## Part C -- the residual gap, quantified

Suppose towers are totally killed: R bounded, even R = 1
identically. The theorem still leaves the window 1.7095 m < K <
m (14.3 log_2 K + c*) open for all large m, because the only
m-GROWING printed floor is K > 1.7095 m (the last Theorem 3(d)
range; the other printed floors 1.1173e17, 7.5311e11, 9.0240e8 and
the conditional 1.375e11 are m-free constants, overtaken by
m (14.3 log_2 K + c*) once m is large). Closing the gap needs one
of exactly two inequality shapes:

- (N1) floor growth: a lower bound K > C m log_2 K with C >= 14.3,
  beating the linear floor by a log factor uniformly in m. All
  known m-growing floors are linear (the printed one descends from
  L >= m through Lemma 8's ratio bound, the last line of
  Corollary 11).
- (N2) an m-aware margin lower bound: a replacement for (C5) whose
  strength grows with m. Any polynomial-type bound Lambda >
  (cK)^{-A} -- the shape of effective irrationality measures such
  as Rhin's estimate (C5) -- reproduces the A log_2 K term in the
  crossing with only the constant changed; the general two-log
  bounds have the weaker shape ln Lambda >= -C (ln K)^2 at fixed
  bases 2 and 3, which gives a (log_2 K)^2 term, so the conclusion
  holds a fortiori. Closing the window this way needs
  Lambda > eta^{-K/m}-type awareness, i.e. a bound that knows the
  margin cannot be small when K/m is small. A better Baker-grade
  constant cannot close the gap; the log is structural.

Numerically, at m = 100 and R = 1 the crossing point K* of
K = m (14.3 log_2 K + c*) is enclosed in (20900, 21700) (about
2.14e4; the min-form remark improves it to about 2.07e4), against
the same-m family ceiling 1.4784 * 100 * delta^100 ~ 1.48e22 --
eighteen orders of magnitude of tower allowance that flatness
recovers, and the residual window 170.95 = 1.7095 m < K < K* (about
two decades) that it cannot.
The floor-window arithmetic (where the conditional 1.375e11 floor
stops exceeding the flat ceiling at R = m) is on the claim page as
standing prose, with the crossover certified in (2.3e8, 2.6e8).
