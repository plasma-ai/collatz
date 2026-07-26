---
name: g2_divergence/b1/L161_true_pessimal_exponent/_proof
desc: |
  Refutation of L161's headline (the start-4 shift fence is
  unrealized: menus start at shift 1 or 2, witness 13 -> 17; the
  claimed f_min sits below every realizable placement by the gap
  z^4(1-z^4)/(1-z^6) > 0, so the true floor is L150's bracket) and
  the self-contained re-derivation of the surviving certificate
  layer: placement-minimum mechanism, six mass certificates, exact
  atlas identities, robustness NOs.
tags: []
sources: []
created: 2026-07-23T21:50:00Z
updated: 2026-07-24T21:55:27Z
---

# g2_divergence/b1/L161_true_pessimal_exponent/_proof

[[g2_divergence/b1/L161_true_pessimal_exponent/_index|..]]

Throughout, the charter map is C(n) = n/2 (n even), 3n + 1 (n odd);
backward odd steps from an odd w recover the odd n with
C-trajectory reaching w by one tripling: n = (2^k w - 1)/3 for a
shift k >= 1 making n a positive odd integer. Fertile means 3 does
not divide w. Write alpha = log2 3.

## 1. Refutation of the headline

**Lemma R1 (realized menus).** For fertile odd w, the admissible
backward shifts are exactly k0(w) + 2Z_{>=0} with k0(w) = 1 when
w == 2 (mod 3) and k0(w) = 2 when w == 1 (mod 3). No menu starts at
shift 4 or higher.

*Proof.* Fix k >= 1 and write n = (2^k w - 1)/3. Three conditions,
each automatic or a pure residue condition. Integrality: since
2 == -1 (mod 3), 2^k w - 1 == (-1)^k w - 1 (mod 3), so 3 divides
2^k w - 1 iff (-1)^k w == 1 (mod 3) -- for fertile w this holds
exactly when k is even (w == 1 mod 3) or exactly when k is odd
(w == 2 mod 3), i.e. on the full arithmetic progression
k0(w) + 2Z_{>=0} with k0(w) as stated. Positivity:
2^k w - 1 >= 2 * 1 - 1 = 1 > 0. Oddness: 3n = 2^k w - 1 is odd
(k >= 1 makes 2^k w even), and 3n odd forces n odd. So EVERY
divisibility-admissible shift yields a positive odd n, the menu is
exactly k0(w) + 2Z_{>=0}, and k0(w) in {1, 2}. (The evidence census
re-confirms the menu shape exhaustively for all fertile odd
w <= 10^6 with shifts up to 9 -- corroboration, not load-bearing.)
**Witness:** w = 13 (fertile, 13 == 1 mod 3): k = 2 gives
n = (2^2 * 13 - 1)/3 = 51/3 = 17, odd -- a genuine shift-2 backward
odd step. QED

The claim's fence prices shifts {4, 6, 8, ...} only. By Lemma R1
the realized worst-case (p = 2 parity forcing) menu is {2, 4, 6,
...}, with 2-of-3 sterility triples {2, 4, 6}, {8, 10, 12}, ...
(the fence of
[[g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]], whose
restored reading is consumed here as the canonical inventory). So
the claim's inventory is not the faces-only technology of the map.

**Lemma R2 (the claimed f_min is an unrealized sub-inventory).**
For every placement P of the canonical fence and every z in (0, 1),
f_P(z) - (z^6 + z^8)/(1 - z^6) >= z^4 (1 - z^4)/(1 - z^6) > 0.

*Proof.* By the placement-minimum mechanism (section 2, applied to
the canonical triples), the canonical termwise minimum is
kill-smallest, f(z) = (z^4 + z^6)/(1 - z^6), so
f_P(z) >= (z^4 + z^6)/(1 - z^6) for every canonical P; and
(z^4 + z^6)/(1 - z^6) - (z^6 + z^8)/(1 - z^6)
= (z^4 - z^8)/(1 - z^6) = z^4 (1 - z^4)/(1 - z^6), positive on
(0, 1). QED

**Refutation.** L150 certifies the canonical pessimal crossing --
the any-placement FLOOR of the realized technology -- in
(407/1024, 51/128). The claimed bracket (293/1024, 147/512) lies
strictly below and disjoint from it (147/512 = 294/1024 <
407/1024). By Lemma R2 no realizable placement has generating
function f_min, so theta*_min is the crossing of an inventory the
map never realizes, and claim (ii)'s denotation -- "the TRUE
pessimal faces-only critical exponent" -- is false. The friendliest
placement consequence also falls: the realized kill-largest
placement f_3(z) = (z^2 + z^4)/(1 - z^6) is supercritical at 27/64
(certified M > 1.66 in the evidence), so the faces-only inventory
certifies no NO at 27/64 from the friendliest side, and
"bounded away from 27/64 at every placement" is unavailable as
stated. Refuted as stated. QED

## 2. Surviving layer: the placement-minimum mechanism

**Lemma S1.** Let a < b < c be positive reals -- in use, the three
shifts of any 2-of-3 triple read through z^s, so z^c < z^b < z^a
for z in (0, 1). The three surviving pair-sums after killing one
element are z^a + z^b (kill c), z^a + z^c (kill b), z^b + z^c
(kill a); since z^b <= z^a and z^c <= z^b, kill-SMALLEST (kill a)
gives the termwise minimum and kill-LARGEST (kill c) the termwise
maximum.

*Proof.* z^b + z^c <= z^a + z^c and z^b + z^c <= z^a + z^b
term-by-term; symmetrically z^a + z^b majorizes both others. QED

Summed over triples (all terms positive, absolute convergence on
0 < z < 1) this gives, for ANY grouping of an arithmetic shift menu
of step 2 into consecutive triples, f_min <= f_P <= f_max termwise
for every placement P, with equality patterns at the uniform
kill-smallest / kill-largest placements. Multiplying by
3^theta > 0 transfers the ordering to masses:
M_min(theta) <= M_P(theta) <= M_max(theta). Applied to the claim's
start-4 grouping {4,6,8}, {10,12,14}, ... this yields the claimed
(i) verbatim, with f_min(z) = (z^6 + z^8)/(1 - z^6) and
f_max(z) = (z^4 + z^6)/(1 - z^6) by geometric summation with ratio
z^6. Applied to the canonical grouping {2,4,6}, {8,10,12}, ... it
re-derives L150's reading: kill-smallest survivors {4, 6} per
period, f(z) = (z^4 + z^6)/(1 - z^6) as the FLOOR. The mechanism is
grouping-agnostic; only the claim's choice of grouping was wrong.

## 3. Surviving layer: the six mass certificates

M_min(theta) = 3^theta f_min(2^(-theta)) is a sum of terms
2^(theta (alpha - e)) over surviving exponents e in
{6, 8, 12, 14, 18, ...}; every e >= 6 > alpha, so each term is
continuous and strictly decreasing in theta, the sum converges
locally uniformly (geometric domination), and M_min is continuous,
strictly decreasing, with at most one crossing of 1. The same
argument gives strict decrease of M_max (every e >= 4 > alpha).

Certificates, decided by exact rational arithmetic (dyadic brackets
lo < r^(p/q) < hi for r in {2, 3} proved by exact q-th powering --
the decimal seed only proposes, powering decides -- then endpoint
substitution, sound because M is increasing in the z and 3^theta
placeholders separately):

1. M_min(293/1024) > 1.0014 > 1 and M_min(147/512) < 0.9962 < 1:
   the sub-inventory crossing lies in (293/1024, 147/512). This is
   the surviving reading of claim (ii): true of f_min, silent about
   the map.
2. M_min(27/64) < 0.518 < 1 and M_min(21/32) < 0.202 < 1: claim
   (iv)'s direct certificates.
3. Re-certification of the canonical floor endpoints consumed by
   the refutation and carried to the successor:
   M(407/1024) > 1.0023 > 1 > 0.9993 > M(51/128) for
   f = (z^4 + z^6)/(1 - z^6).

All are re-proved in this claim's evidence harness with 80-digit
dyadic brackets; the margins printed there are certified bounds,
not float displays.

## 4. Surviving layer: atlas identities, one channel honest

Claim (iii)'s six endpoint identities are exact rational
arithmetic and all hold:
407/1024 - 147/512 = 113/1024; 51/128 - 293/1024 = 115/1024;
149/256 - 147/512 = 151/512; 149/256 - 293/1024 = 303/1024;
149/256 - 51/128 = 47/256; 149/256 - 407/1024 = 189/1024.
But the LABELS of channels 1-2 ("placement value-add inside the
technology", "genuine-k3 vs true pessimal baseline") name the
refuted denotation -- both measure distances to the unrealized
sub-inventory crossing -- and do not survive relabeling. Channel 3
survives with corrected semantics: 149/256 minus the faces-only
FLOOR bracket (407/1024, 51/128) equals (47/256, 189/1024) -- the
genuine-k3 exponent's margin over the realized faces-only
technology at its pessimal reading. The successor claim
[[g2_divergence/b1/L173_canonical_pessimal_fence/_index|L173]] carries
exactly this surviving arithmetic; channels 1-2 are not carried.

## 5. What a reader may consume

Nothing from the headline. From the surviving layer: Lemma S1
(grouping-agnostic placement-minimum mechanism); the six
certificates as facts about f_min and the canonical floor
endpoints; identity arithmetic per section 4 with channel-3
semantics only. The realized-technology content lives in
[[g2_divergence/b1/L150_faces_only_pessimal_exponent/_index|L150]] (floor
bracket, NOs) and
[[g2_divergence/b1/L173_canonical_pessimal_fence/_index|L173]] (canonical
fence packaging). The 2-of-3 sterility rule defining every
inventory here is
[[g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s.
