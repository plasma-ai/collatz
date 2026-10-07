---
name: theory/g0_cycles/L179_marf_checker_benchmarks/_proof
desc: |
  Proof of L179: the exact window decision (every verdict-path sign
  an integer power comparison), the cycle-path and family-path
  refutation lemmas, the five GCD branch certificates, the 148-row
  zoo refusals on the twin and on honest T, the basin transport of
  the L167 kill, the verbatim A_J transport on all 40 templates,
  and the seven-class exact PASS derivation for the synthetic
  system S7 with the alpha-only two-window infeasibility.
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-10-07T22:38:42Z
---

# theory/g0_cycles/L179_marf_checker_benchmarks/_proof

[[theory/g0_cycles/L179_marf_checker_benchmarks/_index|..]]

***

Conventions as on the claim page: T honest 2-branch, T' the 3n-1
twin, L3 = log2 3 signed by the enclosure 84/53 < L3 < 485/306
(integer-power witnesses 2^84 < 3^53 and 3^306 < 2^485), MARF
certificates and kill families as on
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]].

## 1. The checker's soundness contract

A claimed certificate over a system (T, T', or a registered
guard-complete branch table) is the data (K, m, atoms u_j(x) =
c_j x + a_j with c_j odd >= 1, rational alpha, beta_j, a gamma
table over Z/2^m, rational delta > 0, threshold n0), defining
R(x) = alpha log2 x + sum_j beta_j nu2(u_j(x)) + gamma_{x mod 2^m}.
Validity is (D): R(map^K(x)) - R(x) <= -delta for every x > n0 at
which R is defined at both window endpoints (an atom vanishing at
an endpoint exempts that window: nu2(0) is undefined, and no
refutation below leans on an exempt window), together with (C):
alpha + sum_{j: beta_j < 0} beta_j > 0, sufficient for
R -> +infinity since nu2(u_j(x)) <= log2 x + O(1).

**The exact window decision.** Over one concrete window
x_0, ..., x_K the quantity Delta R + delta equals
alpha log2(rho) + s with rho = x_K / x_0 a positive rational and
s rational (collecting the nu2 increments against beta, the gamma
difference, and delta). For alpha != 0, Delta R + delta > 0 iff
log2(rho) compares to -s/alpha = p/q on the side of sign(alpha),
and that comparison is the integer comparison rho^q vs 2^p carried
on big integers; for alpha = 0 it is a rational comparison. No
floats, no enclosures, no error terms: a reported witness is exact
end to end. Every verdict-path sign below is one of these
comparisons.

**Refutation paths (constructive, claim-bearing).**

- *Cycle path.* If a cycle C of the map lies entirely above n0 and
  every atom is nonvanishing on C, then R is defined and finite on
  C, and T^K maps the finite set C into itself. Iterating (D) from
  any c in C: after j windows the orbit revisits a point (pigeonhole
  on the finite set; for the 3-cycle, T'^(3K) returns exactly), so
  R(c) <= R(c) - j delta for some j >= 1, i.e. 0 <= -j delta, a
  contradiction. This refutes EVERY certificate of the format at
  once -- no coefficient values are consulted. It applies to the
  twin exactly when a twin cycle sits above n0 (n0 < 17 at best).
- *Family path.* The four L167 kill families instantiate members
  above every threshold; each candidate member is settled by the
  exact window decision, so a returned witness refutes the given
  coefficient vector unconditionally. The L167 Farkas identity
  guarantees that for atom sets containing {x, x+1} (twin:
  {x, x-1}) at least one family member violates ANY coefficient
  vector; soundness never depends on the identity, because every
  witness is exactly confirmed.

**PASS path and honesty.** The refutation paths above carry the
soundness claim. A PASS verdict requires a per-class certification
covering all x > n0 (section 7 gives the S7 instance in full); a
class whose reads cannot be pinned or whose exact arithmetic cannot
be completed is reported UNDECIDED, never PASS and never silently
skipped -- the fail-loud posture is part of the contract, not an
implementation detail. A bitvector search lane may propose
candidate witnesses; candidates are re-verified by the exact window
decision before being reported and the lane never proves a PASS,
so it is not claim-bearing and is not rebuilt in this corpus.

## 2. B1: binary GCD passes with delta = 1 exact

Tuple-mode state (a, b), a, b >= 1; R(a, b) = log2 a + log2 b;
K = 1; delta = 1. Stein's branches with terminal set {a = b odd}:

| branch | guard | update | parametrization | slack ab - 2a'b' |
|---|---|---|---|---|
| both_even | a, b even | (a/2, b/2) | a = 2A, b = 2B; A, B >= 1 | 2AB |
| a_even_b_odd | a even, b odd | (a/2, b) | a = 2A, b = 2u+1 | 0 |
| a_odd_b_even | a odd, b even | (a, b/2) | a = 2u+1, b = 2B | 0 |
| both_odd_a_gt_b | a, b odd, a > b | ((a-b)/2, b) | b = 2u+1, a = b+2s, s >= 1 | b^2 |
| both_odd_b_gt_a | a, b odd, b > a | (a, (b-a)/2) | a = 2u+1, b = a+2s | a^2 |

With alpha = (1, 1) the decrease R' <= R - 1 exponentiates to
2 a'b' <= ab exactly. Each guard domain is parametrized bijectively
by shifted variables over N (third column), and the slack
polynomial expanded in those variables has all coefficients
nonnegative (fourth column) -- a replayable certificate of
nonnegativity over the whole guard domain. delta = 1 is exact: the
one-even branches attain zero slack. Coverage: parity x trichotomy
is exhaustive on {a, b >= 1} minus the terminal odd equal pairs
(even equal pairs keep halving through both_even); updates keep
a, b >= 1. Since R = log2(ab) >= 0 on the domain, termination
follows in at most log2(a_0 b_0) steps. Correctness of the computed
gcd value is not part of the claim; termination of a nu2-native
shift-and-add loop is.

## 3. B2: the twin global-descent zoo is refused 148/148

The zoo (atoms x and the trailing-run potential x - 1): six
coefficient patterns -- pure log (alpha = 1, beta = 0); run-killer
(beta_{x-1} = 1); balanced (beta = (1/2, 1/2)); congruence-only
(alpha = 0); negative-beta coercive (beta = (-1/4, 1/4));
noncoercive (alpha = 1/2, beta_x = -1) -- crossed with K in
{1, 2, 4, 8}, m in {0, 2}, n0 in {4, 100, 10^6}, plus two
gamma-spiced rows (gamma = (0, 1/8, -1/8, 1/4) on Z/4) and two spot
rows (n0 = 2^68; delta = 1/100). Refusals:

- *Cycle path at n0 = 4*: the cycle {5, 7, 10} lies entirely above
  4, both atoms are nonvanishing on it, and T'^(3K)(5) = 5 for
  every zoo K -- section 1's lemma refutes all such rows at once.
- *Family path at every n0*: exact witnesses. Which family kills
  which pattern is forced by the increment data: CLIMB (parity word
  1^K, rho > 1, run-potential decay -K) kills pure log, noncoercive
  and the gamma-spiced rows (its endpoints fix the gamma class, so
  the gamma difference vanishes); JUMP_X1 (K even steps landing on
  the climb entry, run-potential jump +t) kills run-killer,
  balanced, congruence-only and negative-beta rows once t exceeds a
  multiple of K -- the deep-target read is the L167 climb-entry
  jump in checker coordinates. Members exist above every threshold
  (starts grow without bound in the family parameters); the
  n0 = 2^68 row is refused by a witness above 2^68.

Coercivity is decided exactly as well -- it fails precisely on the
noncoercive and congruence-only patterns -- but no refusal leans on
(C): every row dies on (D) with a witness or on the cycle path.

## 4. B3: basin threshold -- the kill transported to the twin

At n0 = 136 all three twin cycles lie inside [1, 136], and the
orbit audit is exact: every x in [1, 136] reaches one of the three
re-derived cycles (peak transient 2188), so "descent to the basin"
is TRUE for the twin below 136. Yet the same 148-row zoo is refused
148/148, every refutation a family witness strictly above 136 --
the cycle path is unavailable (no cycle lies above the threshold)
and plays no role. This is the
[[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]] expressiveness
kill transported to the twin: the class cannot express basin
descent for 3n-1 (climb-entry on x = 1 mod 2^j against the
potential nu2(x-1)), though basin descent is verified true on the
audited range [1, 136]; above 136 it is the open 3n-1 basin
conjecture that L167 records.
The refusals are a property of the certificate language, not of the
dynamics and not of the instrument; a class expressive enough to
certify twin basin descent would be settling a statement of the
same strength as the open 3n-1 basin conjecture.

## 5. B4: the honest-T zoo agrees with the theorem

The mirrored zoo on T (atoms x and x + 1) is refused 148/148 by
exact family witnesses -- the checker-level constructive
counterpart of the L167 kill, template by template (e.g. the
run-killer at K = 8, m = 2 dies at a JUMP_X1 witness whose target
read jumps by t). Nothing new is consumed here beyond section 1 and
the L167 families; the value of the check is agreement of the
instrument with the theorem at every zoo template.

## 6. B5: verbatim transport to every truncated acceleration

Fix J >= 1 and the truncation A_J (even x -> x/2; odd x ->
(3x+1)/2^min(nu2(3x+1), J)). Claim: on every template (K, m) the
four-family Farkas kill holds for A_J with the same rows and
weights as for T.

*Family-by-family.* (i) CLIMB: on a climb member every odd step has
nu2(3x+1) = 1 (all-ones classes: x = -1 mod 2^t gives
3x + 1 = 2(3 * 2^(t-1)(2w+1) - 1) with odd cofactor), so
min(nu2(3x+1), J) = 1 for EVERY J and A_J agrees with T
step-for-step; the increment vector (o = K, run-read decay -K,
gamma difference 0) is unchanged. (ii) DESC and (iii) JUMP_X1 are
all-even windows, on which A_J = T by definition. (iv) JUMP_X: the
start 2^(K-1) z runs K - 1 even steps to the odd z with
nu2(3z + 1) = t + 1; for t >= J the odd step takes the tail branch
and ends at 2^(t+1-J) w_t -- still 2-adically deep in x, with
endpoint depth increasing by exactly 1 per unit t, so the realized
recession direction is e_x exactly as for T. All four claims are
verified on live members per template; the base rows (CLIMB, DESC)
keep (o, divisions) = (K, K) and (0, K), so the Farkas combination
with weights (1, L3-1, K, K(L3-1)) cancels every coordinate
identically and leaves right-hand side -L3 < 0 -- the same
certificate, re-derived under A_J semantics, at all 40 templates.

*Frontier reading.* Acceleration cannot help the class: the killers
live in the t = 1 and even branches, which every truncation
contains, and deeper truncation only adds tail branches whose deep
divisions are descent-friendly -- they never rescue the climb-entry
jump. What grows with J is the cost of exhaustive class enumeration
(~2^(KJ+m) classes, since each tail odd step consumes J bits),
while the family route stays O(1). Certificate-language verdicts
should therefore be computed on the honest map and transported.

## 7. B7: the PASS path end to end -- S7 and the seven-class proof

S7 ("shiftpay") is the guard-complete branch table

| guard | update | nu2(x+1) source | nu2(x'+1) target |
|---|---|---|---|
| x = 1 mod 4 | (x-1)/2 | 1 | 0 |
| x = 3 mod 8 | (x-1)/2 | 2 | 1 |
| x = 7 mod 8 | 2x+3 | >= 3 (free-deep) | 1 |
| x = 0 mod 4 | x/2 | 0 | 0 |
| x = 2 mod 8 | x/2 | 0 | 1 |
| x = 6 mod 16 | (x-2)/4 | 0 | 1 |
| x = 14 mod 16 | (x-4)/2 | 0 | 1 |

The guards partition Z (checked mod 16) and every branch is
integral on its guard. The climbing branch fires only at
deep-nu2(x+1) sources and pays through the read: with beta > 0 a
deep source read HELPS -- the L167 climb-entry jump reversed, which
is exactly why a nu2 atom is required for any true certificate.

**Theorem (PASS).** R(x) = log2 x + (3/4) nu2(x+1) satisfies
Delta R <= -1/8 for every x > 64.

*Proof, per guard class.* Write D = nu2(x'+1) - nu2(x+1) and
rho = x'/x. On each class the reads are determined by residue
arithmetic (table above; e.g. on x = 1 mod 4, x + 1 = 2 mod 4 pins
the source read at 1 and x' + 1 = (x+1)/2 is odd), except the
paying branch's source read, which is free-deep and BENIGN:
D = 1 - nu2(x+1) <= -2 there, and deeper is more negative. The
ratio rho is monotone in x on each class, so it is enveloped by
a rational bound valid for the entire class above 64 (the value at
the least member when rho decreases in x, the asymptote when it
increases toward it). The per-class margin log2(rho_sup) + (3/4) D_adverse +
1/8 is then a single exact sign decision:

| class | rho_sup | D_adv | margin <= |
|---|---|---|---|
| 1 mod 4 | 1/2 | -1 | -13/8 |
| 3 mod 8 | 1/2 | -1 | -13/8 |
| 7 mod 8 | 145/71 | -2 | log2(145/71) - 11/8 < 0 |
| 0 mod 4 | 1/2 (exact) | 0 | -7/8 |
| 2 mod 8 | 1/2 (exact) | +1 | -1/8 |
| 6 mod 16 | 1/4 | +1 | -9/8 |
| 14 mod 16 | 1/2 | +1 | -1/8 |

Every margin is certified nonpositive by one integer power
comparison (the paying branch: 145^8 < 2^11 * 71^8); the classes
cover Z; hence Delta R + 1/8 <= 0 on all of x > 64. QED. The
brute-force sweep to 10^6 cross-checks the derivation with zero
violations. The tightest certified margins are -1/8 (2 mod 8 and
14 mod 16); on 2 mod 8 the drop is exactly -1/4 for every member,
so the certificate is not at the edge of validity -- delta = 1/8
is the certified benchmark value, not the supremum.

**Alpha-only infeasibility, uniform in n0.** For R = alpha log2 x
alone (any alpha, any n0): the 7 mod 8 branch has rho = 2 + 3/x >
2, so log2(rho) > 1 > 0 and (D) forces alpha < 0; the 0 mod 4
branch has rho = 1/2 exactly, so (D) reads -alpha <= -delta, i.e.
alpha >= delta > 0. Both classes have members above every
threshold, so the two constraints clash at every n0. The concrete
instance alpha = 1 fails at the exact witness x_0 = 71 (payer
branch, 71 -> 145). Scope: S7 shows the PASS path is real and
sound where reads pin or point the benign way; it does not weaken
L167 -- on T the jump points the adverse way at every template and
the class stays dead.

## 8. Order/positivity clause inventory

Unchanged from L167: the format's only order/positivity-consuming
atoms are alpha log2 x, the decrease semantics, and coercivity;
nu2 and gamma atoms are congruence-only. The B2/B3 refusals consume
order clauses through the cycle argument (R returns while forced
down) and through the exact window decision (integer power
comparisons are order facts); the congruence-only subclass
(alpha = 0) dies in the zoo at every template, as the L167
recession geometry demands.
