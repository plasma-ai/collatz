---
name: theory/g0_cycles/L372_area1_shell/_proof
desc: |
  The complete proof of L372: the unit reduction through the
  Wronskian ladder identity, the three-regime exclusion (head /
  tail / window) for the base word, the rotation and wrap closure,
  the Cond+ master inequality and its L328 closure for all j >= 14,
  the cycle corollary, the overshoot theorems U/K/S/CG/M, the
  certificate saturation law, and the fence-cell prime.
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-12-24T11:56:11Z
---

# theory/g0_cycles/L372_area1_shell/_proof

***

## 0. Objects

Word w = (e_0, ..., e_{k-1}), letters e_i >= 1; heights E_0 = 0,
E_i = e_0 + ... + e_{i-1}, E = E_k; rho(w) = SUM_{i<k} 3^{k-1-i}
2^{E_i} (odd: the i = 0 term 3^{k-1} is the only odd term);
D(w) = 2^E - 3^k (odd, prime to 3, nonzero). Cycle identity, in
the necessary direction of
[[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Bohm-Sontacchi
Proposition 5]] (printed for the 3x + 1 map only; the c = -1 case is
the same computation): an integer periodic orbit of
x -> (3x + c)/2^e, c = +-1, on either sign of integers, with parity
word w satisfies 2^E x_0 = 3^k x_0 + c rho(w), i.e.
x_0 D(w) = c rho(w), hence D(w) | rho(w).

alpha = log2 3, continued-fraction convergents p_j/q_j:
(1,1), (2,1), (3,2), (8,5), (19,12), (65,41), (84,53), (485,306),
(1054,665), (24727,15601), (50508,31867), (125743,79335),
(176251,111202), (301994,190537), (16785921,10590737), ...
theta_j = p_j - q_j alpha (sign alternates, theta_j > 0 iff j odd);
D_j = 2^{p_j} - 3^{q_j} = 3^{q_j}(2^{theta_j} - 1); standard words
s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2}, with
(|s_j|, E(s_j)) = (q_j, p_j); rho_j = rho(s_j); P = p_j + p_{j-1}.

The AREA-1 SHELL of the balanced necklace at level j: all words w'
with (|w'|, E(w')) = (q_j, p_j) whose height path differs from the
height path of some rotation r_i(s_j) = s_j[i:] + s_j[:i] at exactly
one interior point, by +-1 -- equivalently one letter pair
(e_{m-1}, e_m) replaced by (e_{m-1} + d, e_m - d), d = +-1. The
proof covers all (m, d) even without the letter-validity constraint.

Size facts used throughout (best-approximation bounds, certified in
evidence): 0.3 * 3^{q_j}/q_{j+1} < |D_j| < 0.8 * 3^{q_j}/q_{j+1},
and the same at level j - 1 (S); and the balanced-path corollary
m alpha - 2.1 <= v_m <= m alpha + 1.1 for 1 <= m <= q_j - 1 (V),
where v_m is as in section 2.

## 1. The ladder identities (re-derived; L337 lineage)

Concatenation: for words u, v,
rho(uv) = 3^{|v|} rho(u) + 2^{E(u)} rho(v) (split the defining sum
at |u|). Applying this to the standard recursion gives the two-term
Wronskian W_j = rho_j D_{j-1} - rho_{j-1} D_j: expanding both
products by the recursion and telescoping the exponents yields
W_j = -2^{p_j - p_{j-2}} W_{j-1} = -2^{a_j p_{j-1}} W_{j-1} with
W_1 = -2, hence the closed form

rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j + p_{j-1} - 2}. (4)

Consequences: gcd(D_{j-1}, D_j) = 1 (any common divisor is odd and
divides the right side), and rho_j D_{j-1} == (-1)^j 2^{P-2}
(mod D_j). Rotation transport (Theorem B of the lineage): rho of a
rotation differs from rho by 2-3-unit factors modulo D, so
D | rho(w) at one rotation forces gcd(rho, D) = |D| at every
rotation; in particular D_j | rho is a property of the necklace
class, not the rotation.

## 2. The reduction (inverse-free)

Fix j >= 3. An area-1 defect on s_j itself at interior position
m in {1, ..., q_j - 1} with height deviation d = +-1 gives

rho' = rho_j + d' 2^{v_m} 3^{q_j - 1 - m}, with
(d', v_m) = (+1, E_m) if d = +1 and (-1, E_m - 1) if d = -1.

Since gcd(D_{j-1}, D_j) = 1 and rho_j D_{j-1} == (-1)^j 2^{P-2}
(mod D_j), and dividing out the unit 2^{v_m} (D_j odd):

D_j | rho' <=> D_j | G, G := 3^b D_{j-1} - sigma 2^a, (R)

with b = q_j - 1 - m in [0, q_j - 2],
a = P - 2 - v_m >= p_{j-1} - 1 >= 2, sigma = -(-1)^j d' in {+-1}.
Both defect directions and both parities of j land in
sigma in {+-1}, so the exclusion is proved for both sigma.

## 3. The three regimes (base word)

Throughout: Cond-H(j): q_j - q_{j-1} >= log3 q_{j+1} + 2.4;
Cond(j): q_j - q_{j-1} >= 3 log3 q_{j+1} + 6.9 (implies Cond-H).
Fix (m, d), hence (a, b, sigma).

**Regime H (head): v_m <= p_{j-1} - 2, i.e. a >= p_j.** Modulo D_j,
2^{p_j} == 3^{q_j}, so D_j | G <=> D_j | H with
H := D_{j-1} - sigma 2^{a'} 3^{m+1}, a' = p_{j-1} - 2 - v_m >= 0.
(i) H != 0: 3 does not divide D_{j-1} while 3 | 3^{m+1} (m >= 1).
(ii) |H| < |D_j| under Cond-H: by (V),
log3(2^{a'} 3^{m+1}) <= q_{j-1} + 1.19, so with (S)
|H| <= 0.16 * 3^{q_{j-1}} + 3^{q_{j-1} + 1.19} <=
3^{q_{j-1} + 1.23} <= 0.3 * 3^{q_j}/q_{j+1} < |D_j| whenever
q_j - q_{j-1} >= log3 q_{j+1} + 2.33, implied by Cond-H. Hence
0 < |H| < |D_j|: no hit.

**Regime T (tail): m >= M_T(j) := q_{j-1} + log3 q_{j+1} + 1.46.**
By (S) and (V), 3^b |D_{j-1}| <= 0.054 * 3^{q_j + q_{j-1} - m} and
2^a <= 3^{q_j + q_{j-1} - m + 0.242}, so
|G| <= 1.36 * 3^{q_j + q_{j-1} - m} < |D_j| whenever
m >= q_{j-1} + log3(4.54 q_{j+1}), implied by m >= M_T. And G != 0:
if b >= 1 then G == -sigma 2^a != 0 (mod 3); if b = 0 then
G = D_{j-1} - sigma 2^a is odd (a >= 2). No hit.

**Regime W (window): v_m >= p_{j-1} - 1 and m < M_T(j).** Then
m >= q_{j-1} - 1 (from (V)), so b <= q_j - q_{j-1}; and
1 <= p_j - a = v_m - p_{j-1} + 2 <= log2 q_{j+1} + 5.62, so
2^{p_j - a} <= 49.2 q_{j+1}. Suppose G = t D_j, t integer. By (S),
|t| <= |G|/|D_j| <= 2.46 q_{j+1}. Under Cond(j), b >= 1 throughout
W (the m = q_j - 1, b = 0 position cannot be in W). Reduce
t D_j = 3^b D_{j-1} - sigma 2^a modulo 3^b:
3^b | t 2^{p_j - a} + sigma, while
|t 2^{p_j - a} + sigma| <= 2.46 q_{j+1} * 49.2 q_{j+1} + 1 <=
122 q_{j+1}^2 < 3^b for every window m under Cond(j). Hence
t 2^{p_j - a} + sigma = 0: impossible, since p_j - a >= 1 makes
t 2^{p_j - a} even while sigma is odd (and t = 0 gives 0 = -sigma).
No hit.

Coverage: every (m, d) is in H, T, or W. So under Cond(j), no
area-1 defect on s_j is a hit.

## 4. Rotation and wrap closure (the necklace statement)

Let r_i = s_j[i:] + s_j[:i], defect (m, d) at interior position m
of r_i, heights E'_m of r_i, h = E_i.

**Non-wrap (i + m <= q_j - 1).** E'_m = E_{i+m} - h. Multiplying
the hit condition by the unit 2^h D_{j-1}, applying transport and
(4), and factoring 3^i, the condition becomes exactly the base
condition (R) at position M = i + m. Covered by section 3.

**Wrap (i + m >= q_j; seam offset n = i + m - q_j in [0, i - 1]).**
E'_m = p_j - h + E_n, so v'_m + h = p_j + v_n with
v_n in {E_n, E_n - 1} (v_0 in {0, -1}). Factoring 3^{i-1-n}, the
condition is i-free:

D_j | 3^{n+1} 2^{P-2} + sigma' 2^{p_j + v_n} D_{j-1}. (R')

Hence the union over ALL rotations of all area-1 defects reduces
to: base positions M in [1, q_j - 1] union wrap offsets
n in [0, q_j - 2], both signs. Three regimes for (R'), same
skeleton:

- **H' (v_n <= p_{j-1} - 2):** factor 2^{p_j + v_n}: D_j | K with
  K = D_{j-1} + sigma' 3^{n+1} 2^{a'}, a' = p_{j-1} - 2 - v_n.
  As in H: K != 0 (mod 3) and |K| < |D_j| under Cond-H (the bound
  log3(3^{n+1} 2^{a'}) <= q_{j-1} + 1.19 is valid for n = 0 too).
  No hit.
- **T' (v_n >= p_{j-1} - 1, n <= N_T(j) := q_j - log3 q_{j+1} -
  3.5):** factor 2^{P-2}: D_j | G' with
  G' = 3^{n+1} + sigma' 2^{a''} D_{j-1}, a'' = v_n - p_{j-1} + 2 >=
  1. G' != 0 (mod 3); |G'| <= 3^{n + 2.34} < |D_j| for n <= N_T.
  No hit.
- **W' (v_n >= p_{j-1} - 1, N_T < n <= q_j - 2):** if G' = t D_j
  then |t| <= 43.5 q_{j+1} / 3^{q_j - n}; reducing modulo 2^{a''}:
  2^{a''} | t 3^{q_j - n - 1} + 1, while
  |t 3^{q_j - n - 1} + 1| <= 15 q_{j+1} < 2^{a''} under Cond-W'(j):
  p_j - p_{j-1} >= 2 log2 q_{j+1} + 9.7. Hence
  t 3^{q_j - n - 1} = -1, forcing n = q_j - 1, contradicting
  n <= q_j - 2. No hit.

**Master condition Cond+(j): q_j - q_{j-1} >= 3.2 log3 q_{j+1} + 12**
implies Cond(j), Cond-H(j), and Cond-W'(j) (using
p_j - p_{j-1} >= 1.5849 (q_j - q_{j-1}) - 0.3, from the alternation
of theta).

## 5. Level coverage and the EIM closure

- j in {3, 4, 6}: Cond fails (these are the only failures
  anywhere); the levels are finite (q_j <= 53) and close by
  exhaustive exact scan of the full necklace shell, both signs,
  zero hits. (At j = 6 the base-word per-position certificates pass
  anyway -- Cond is sufficient, not necessary.)
- j = 5 and 7 <= j <= 13: Cond+(j) holds numerically; the arguments
  of sections 3-4 apply, and every position is ALSO certified by
  exact per-position inequality; direct divisibility confirms it by
  exhaustive scan at j = 5, 7, 8 and by big-modulus sweeps at
  j = 9..11, and the small-prime certificate of section 7 clears
  the letter-valid stratum at j = 13 independently.
- j >= 14: from L328, the effective irrationality measure of
  log2 3 (|alpha - p/q| > 1/(360 q^{14.3})), together with the CF
  upper bound |alpha - p_j/q_j| < 1/(q_j q_{j+1}):
  q_{j+1} < 360 q_j^{13.3}, i.e.
  log3 q_{j+1} < 13.3 log3 q_j + 5.37. So Cond+(j) is implied by
  q_j - q_{j-1} >= 42.56 log3 q_j + 29.19. Since
  q_j - q_{j-1} >= q_{j-2} (CF recursion, a_j >= 1) and, applying
  the measure twice more,
  log3 q_j <= 176.89 log3 q_{j-2} + 76.791, Cond+(j) is implied by
  q_{j-2} >= 7528.5 log3 q_{j-2} + 3297.5
  (42.56 * 76.791 + 29.19 = 3297.415 < 3297.5), which holds at
  q_12 = 111202 with margin ~28,282 and is monotone for
  q > 7528.5/ln 3 ~ 6852. Hence Cond+(j) for ALL j >= 14.

The bound is consumed three times per level (j+1 -> j -> j-1 ->
j-2). One source derivation printed the intermediate constant as
76.79 (rounded down; the true value is 76.791); the final
constants above use the corrected value and survive, as does the
independent second closure chain (in the constants of section 3's
other write-up: the closure at q_12 reads 82,132 < 176,251 =
alpha q_12, monotone for q > 4283). The EIM enters ONLY here -- any
finite range of j is EIM-free arithmetic on three consecutive
convergent denominators.

**Theorem (necklace-closed area-1 shell theorem).** For every
j >= 3, no word in the area-1 shell of the balanced necklace at
(q_j, p_j) satisfies D_j | rho(w'). Consequently no integer
periodic orbit of x -> (3x + c)/2^e, c = +-1, on either sign of
integers, has a parity word in the area-1 shell at any convergent
level. (Rotation-invariance step: a cycle realizes D | rho at its
own rotation; by transport, D | rho is necklace-invariant, so a
cycle word anywhere in the shell would put a hit in the swept
family.) Levels j <= 2 are the |D| = 1 loophole cells (1,1),
(1,2), (2,3), hosting the trivial cycle and the two classical 3n-1
cycles; the (7,11) twin 17-cycle lives at a non-convergent cell.

## 6. Retirement of the per-prime obstruction

The proof consults no prime of D_j: regimes H, T, T' are pure
size-plus-(mod 3) arguments, W is a 3-adic pin, W' a 2-adic pin,
and the only global inputs are the Wronskian identity and the CF
size facts (S), (V). The per-prime obstruction for this
stratum -- "exclusion needs one prime ell | D_j avoiding all sweep
points; no known prime suffices" -- is therefore retired: the sweep
points never needed prime-by-prime avoidance. What remains beyond
the shell is the two-defect family: two +-1 defects at positions
(m_1, m_2) reduce, by the same unit collapse, to a THREE-monomial
integer (five signed 2-3-monomials with the unit conductor expanded)
whose corner/straddle configurations are not covered by any
single-unit regime argument
([[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|door]]).
The 92.8/76.0 percent figure for the single-unit mechanism's partial
coverage of the area-2 strata at j = 7/8 has no runnable derivation and
is unsupported (see the door). For every convergent level j >= 4,
and for positive gaps at j = 3, [[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]] excludes the whole
family at tier 0 by the two-position result of [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]].
The ungraded audit concerns the separate staircase argument.

## 7. Overshoot theorems

**Theorem U (isolation: multiplicity dies at area 1).** Let (k, E)
be a corridor cell, M = |D| > 1. If two DISTINCT area-1 sweep
points are both hits, then M < 81 * 3^{k/2}. Proof: subtract the
two hit congruences and divide by the common monomial
(gcd(D, 6) = 1): 2^a == s 3^{Delta} (mod D) with
0 <= Delta <= k - 1, s in {+-1}. Delta = 0 forces D | 3,
impossible. For Delta >= 1: the exponent corridor |a - Delta alpha|
< 3 (from the floor-form window); a <= 0 forces Delta = 1 and
M in {5, 7}; in the main case the 2-adic pin
v_2(2^a - t 2^E) = a applied to N = t D gives
2^a <= 1 + |t| 3^{k - Delta}, and combining with the cell size
facts yields M^2 < 72 M + 648 * 3^k, hence
M < 36 + sqrt(1944) * 3^{k/2} < 81 * 3^{k/2}. Coverage: for
k <= 140 the letter-valid area-1 stratum at every corridor cell is
hit-free outright (machine); for 141 <= k <= 2000 the exact integer
inequality M^2 > 81^2 * 3^k holds at every corridor cell, both
signs (machine), and for k >= 25 the tail
M >= 3^k ln 2 * dist(k alpha, Z)/2 with the L328 measure
dist > 1/(360 k^{13.3}) keeps M above the bound for all larger k.
So two area-1 hits never coexist at any corridor cell of any size.

**Theorem K (reciprocity kill of the raise side).** At every level
with q_j even and j odd, no raise-side (sigma such that the target
is -M_{j-1}) area-1 hit exists: a hit forces +-M_{j-1} into the
subgroup <2, 3> mod M_j (M = |D|); at q_j even both 2 and 3 are
quadratic residues mod M_j (q even makes p odd,
M = |2 X^2 - Y^2| == +-1 mod 8, and the mod-3/mod-4 bookkeeping
gives chi(3) = +1), while chi(-1) = -1 at j odd, so the raise-side
target is a non-residue and cannot lie in <2, 3>. There are 491
such levels to CF depth 2997; the first eight are
j = 7, 15, 21, 23, 31, 33, 37, 43.

**Theorem S (shell-floor transfer; the sign input).** Realization:
if D(w') | rho(w') at any word w' at any cell, then
x* = c rho(w')/D(w') is a nonzero integer for both c = +-1 and the
exact dynamics realizes an honest cycle of x -> (3x + c)/2^e with
parity word w' through x* (2-adic parity coding). Window: at a
convergent cell the elements of such a cycle lie in an explicit
window of size on the order of q_j q_{j+1}. Hence every area-<= m
hit IS an integer 3x+1 or 3x-1 cycle in that window -- exclusion
past the shell must input the sign, and the wall is at area 4: the
3n-1 twin 17-cycle at (7, 11) has word area 4 against its balanced
necklace, so an area-4 exclusion uniform in c is false (convention
flag: that area is 4 under the fixed representative and 3 minimized
over rotations, so "area 4 exactly" is not a sharp fence until the
convention is pinned; see the two-defect frontier door).
Positive-side corollaries of the transfer (floor-conditional
statements) are NOT part of this claim.

**Theorem CG (conductor growth, Baker-free).** Let R_j be the
product of the distinct primes dividing D_j that divide some
D_i with i < j. Then log2 R_j <= 8 sqrt(alpha q_j) + j.

Indeed R_j divides the product over i < j of G_i = gcd(D_i, D_j).
Put d = |p_i q_j - p_j q_i| > 0. Raising the two congruences
2^{p_i} == 3^{q_i} and 2^{p_j} == 3^{q_j} modulo G_i to the
powers q_j and q_i gives G_i | 2^d - 1 since G_i is odd.
The convergent bounds |theta_i| < 1/q_{i+1} give
d < q_j/q_{i+1} + 1 and |D_i| < 3^{q_i}. Thus log2 G_i
is at most min(alpha q_i, q_j/q_{i+1} + 1).

Split at X = sqrt(q_j/alpha). Since q_{i+2} >= 2q_i,
summing separately at even and odd indices gives
SUM_{q_i <= X} q_i <= 4X and SUM_{q_i > X} 1/q_{i+1} <= 4/X.
For j >= 1 omit i = 0 since |D_0| = 1. At most j - 1 terms
then contribute the additive one. Thus
log2 R_j <= 4 alpha X + 4 q_j/X + j - 1, allowing one bit
for rounding. At j = 0 the empty product is 1.
Through j = 16 the unique nontrivial cross-level
gcd is gcd(D_4, D_11) = 23 (machine, from scratch).

**Theorem M (exchange law).** Lemma 2 (surplus identity): for every
word w at (k, E), (E - k) - m(w) = SUM_i (e_i - 2)^+, where m(w) is
the number of letters >= 2 (E - k = SUM (e_i - 1); letters 1
contribute 0, letters >= 2 contribute 1 + (e_i - 2)). Theorem: for
b any word at (k, E) with letters in {1, 2} and w' any word at
(k, E), area(w', b) >= SUM_i (e'_i - 2)^+ = (E - k) - m(w'); both
sides of the equality are rotation-invariant, so the same holds for
the necklace distance. Proof: with d_t = E'_t - E_t,
e'_i = b_i + (d_{i+1} - d_i) and b_i <= 2 give
(e'_i - 2)^+ <= (d_{i+1} - d_i)^+; summing, using d_0 = d_k = 0,
SUM (d_{i+1} - d_i)^+ = (1/2) SUM |d_{i+1} - d_i| <=
SUM_{t=1}^{k-1} |d_t| = area(w', b). Sharp: t disjoint
(2,2) -> (3,1) merges on a Christoffel word attain equality.
Consequence: the area-<= A shell lies entirely in the top m-band
[E - k - A, E - k] of the block-count coordinate -- a
bounded-radius shell theorem can never exclude anything below that
band, which is the exchange-locked boundary where this road meets
the fence accounting of the corner cell (see
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] for the cell's own ledger).

**Certificate saturation law.** For a prime ell | D_j, reducing the
sweep families (R)/(R') modulo ell leaves survivors in proportion
~ (stratum size)/T_ell, where T_ell is the order of the subgroup
<2, 3> mod ell -- each family is a coset condition on a 2-3
monomial. Quantitatively verified at every computed level; marquee
instance at j = 13: 15661 | D_13 and 714517 | D_13 leave 15 and 2
survivors over the 222,914-move stratum (15 ~ 222914/15661), and
ZERO joint survivors -- level 13 is certified empty by small primes
alone, independent of every big-modulus scan. Proposition R
(unconditional rank floor): a collision in the powers of 2 and 3
mod ell makes ell divide one of at most 2 s^2 Pillai forms of
bounded product, giving T_ell above a 2/3-power floor in ell.
Consequence: a LEVEL-UNIFORM certificate route needs primes with
T_ell on the order of q_j -- a Stewart-grade multiplicative-rank
input (threshold computed; at j = 43 the available rank ~1.6e13
sits seven orders below the needed ~2.4e20)
([[research/g0_cycles/area1_shell_l372/doors/level_uniform_certificates/_index|door]]).

## 8. The fence-cell prime

ell = 17218217 divides D_43 -- the FIRST known prime of the
fence-cell conductor (the 43rd convergent cell
(q_43, p_43) = (205632218873398596256, 325919355854421968365) is
the m = 92 fence cell; D_43 itself has ~3.3e20 bits and can only be
touched through ladders). Facts, all re-verified from scratch in
evidence: ell is prime; 2^{p_43} == 3^{q_43} (mod ell);
ell - 1 = 2^3 * 53 * 40609 (40609 prime); ord_ell(2) = 40609 and
ord_ell(3) = ell - 1, so <2, 3> is the full group (full rank --
consistent with the saturation law's demand, yet T_ell = ell - 1
~ 1.7e7 against q_43 ~ 2.1e20 leaves it some thirteen orders of
magnitude short as a certificate alone, and the available rank
~1.6e13 of section 7, a pair rank in the cell's ledger, still seven
orders short); rho(s_43) mod ell != 0 through the
concatenation ladder (validated against direct evaluation at small
j and against the Wronskian identity (4) mod ell at j = 43), so the
coprimality law holds at the fence cell itself; the neighboring
conductors carry 5 | D_42 and 109 | D_44. The same prime acts as
the strip-slice kill instrument at the corner cell on
[[theory/g0_cycles/L371_t_equals_f/_index|L371]] (one number, three roles); its
ledger-instrument role for deficit accounting lives on
[[theory/g0_cycles/L531_deficit_ledger_trichotomy/_index|L531]], the fresh mint of
the surviving deficit arithmetic after the earlier deficit ledger's
uniform-kill compression was refuted as worded.
