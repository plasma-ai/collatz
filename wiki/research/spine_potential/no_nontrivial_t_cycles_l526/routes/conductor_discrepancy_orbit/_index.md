---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit
desc: |
  Open route: at conductor (p_r, q_r) each defect term factors through
  z_s = q_r*E_s - p_r*s, so a fixed-defect x0-pin depends only on the
  signed multiset {(z_s, c)}; the normalized quotient form removes all
  huge powers. Interior z-states two levels up fill an interval of
  q_r + a_{r+2} integers (r >= 1). At (7, 5) the census compresses to
  32,444 signed triples on 46 states; the single prime 44,835,377,399
  certifies the total miss. Open bridge: uniform moving-modulus
  geometric-sumset avoidance.
tags: []
sources: []
status: open
created: 2026-07-30T23:02:38Z
updated: 2026-10-07T22:36:35Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/conductor_discrepancy_orbit/evidence/_index|evidence/]]: Evidence for the conductor-discrepancy orbit: the exact orbit
factorization checks at every boundary, the state-interval ladder and
its adversarial directive family, the compressed census reproduction,
and the CRT divisor profile.

***

**Status: open.** A finite-place reformulation of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/_index|x0-pin
sieve]]'s fixed-defect pins. Tier-0 throughout; tiers below are read
live from `wiki/lemmas.md`.

## The exact identity

Let p, q be coprime positive integers, M = |2^p - 3^q| > 1, and let
E_s be the height at boundary s of any positive word of length Q. Put
z_s = q·E_s - p·s and U_s = 3^{Q-1-s}·2^{E_s}. Choose integers a, b
with q·a - p·b = 1 and set G = 2^a·3^{-b} (mod M),
C = 3^{Q-1} (mod M) (inverses exist since gcd(M, 6) = 1). Then

U_s ≡ C·G^{z_s} (mod M).

Proof in two lines: q(E_s - a·z_s) = p(s - b·z_s), so coprimality
gives an integer l with (E_s, s) = z_s·(a, b) + l·(p, q); hence
2^{E_s}·3^{-s} = (2^a·3^{-b})^{z_s}·(2^p·3^{-q})^l ≡ G^{z_s} (mod M).

Consequences, both exact for every word (checked at every one of the
305 interior boundaries and both defect signs at the cell below;
evidence/orbit_probe/):

1. **Defect pins factor through the discrepancy multiset.** With
   lambda_{+1} = 1 and lambda_{-1} = -2^{-1} (mod M), the fixed-cut
   k-defect pin of the x0-pin sieve is
   x ≡ D_j^{-1}·(rho(s_j) + C·sum_i lambda_{c_i}·G^{z_{s_i}}) (mod M):
   its finite-place value depends on the defect sites only through
   {(z_{s_i}, c_i)}.
2. **Normalized quotient form.** With word totals (K, P),
   delta = q·P - p·K and H(G) = sum_{s<K} G^{z_s}: since
   rho = 3^{K-1}·H(G) and 2^P - 3^K ≡ 3^K·(G^delta - 1) (mod M), the
   pin is x ≡ 3^{-1}·(H(G) + sum_i lambda_{c_i}·G^{z_{s_i}})/(G^delta - 1)
   (mod M) whenever the conductor gcd is 1 -- no huge raw power
   remains in the finite-place problem.

## The state-interval law (first lemma, derivation on record)

For the standard-word ladder s_n = s_{n-1}^{a_n}·s_{n-2} and any fixed
r >= 1, the interior discrepancy states two levels up form an interval
of exactly q_r + a_{r+2} consecutive integers:

\#{q_r·E_s - p_r·s : 1 <= s < q_{r+2}} = q_r + a_{r+2}.

The derivation (evidence/orbit_probe/, derivation section of the
compression record) imports only the balanced-necklace property of the
standard word carried by L372 (tier 0, read live): the q_r prefix
states of s_r are distinct and pairwise within q_r, hence an interval;
whole s_r blocks have increment 0 and whole s_{r+1} blocks increment
epsilon = q_r·p_{r+1} - p_r·q_{r+1} in {-1, +1}; the union over
h <= a_{r+2} of the shifted intervals is the displayed interval.
**Recorded kill at the r = 0 endpoint:** the same statement including
r = 0 is FALSE (at the degenerate first cell the lone interior state
has count 1, not q_0 + a_2 = 2) -- the law is stated for r >= 1 only.
The exact ladder check passes at every available cell 3 <= j <= 12,
and an adversarial family exhausting all 1,024 directive tails
(a_2, ..., a_6) in {1, 2, 3, 4}^5 with every available r >= 1 row
(4,096 exact checks) finds no counterexample; the derivation, not the
finite family, carries the statement.

**Independent hardening (tier 0, author-recorded).** The derivation has been
re-walked at its stated labels by a second, non-authoring chain and each
step confirmed: prefix distinctness from gcd(p_r, q_r) = 1; diameter below
q_r from the balanced-necklace property (imported from L372, tier read live
— balancedness is a property of L372's object, and the derivation does not
over-read it); increment 0 for a whole s_r block and epsilon = ±1 for a
whole s_{r+1} block from the consecutive-convergent determinant; the union
of a_{r+2}+1 unit-shifted copies. Two points that carry the statement were
checked rather than accepted. First, the r = 1 base needs its own argument,
because s_0 = (1) is not a prefix of s_1 = (2) and the general "s_{r−1} is a
prefix of s_r" reason fails there; it holds because P_1 = {0} and every
prefix of s_2 = (2, ..., 2, 1) at position s <= a_2 has E_s = 2s. Second,
deleting the empty prefix costs nothing exactly because position s = q_r is
interior and carries state 0 — and this is where r >= 1 is consumed and
where r = 0 breaks, since s_0 is not a prefix of s_2. **The recorded r = 0
kill is therefore not an empirical curiosity but the failure of that step.**
A second, independently written engine reproduces the law at every available
row 3 <= j <= 12 (each state set confirmed to be an interval, not merely of
the right cardinality), reproduces the r = 0 kill (count 1 against the false
prediction 2), and re-runs the full adversarial family — all 1,024 directive
tails (a_2, ..., a_6) in {1, 2, 3, 4}^5 crossed with every available r >= 1
row, 4,096 exact checks — with zero failures. Among the ladder rows recorded
in `evidence/orbit_probe/state_ladder.tsv`, the law's prediction
q_r + a_{r+2} reads (5, 3) → 8, (6, 4) → 13, (7, 5) → 46, (8, 6) → 55; the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/_index|certificate
admission price]] lead records no separate scan of these cells.

## The measured compression at (j, r) = (7, 5)

Exact values (evidence/orbit_probe/; independent reproductions by a
direct factored enumeration and a left-to-right nonadjacency state
DP):

| datum | exact value |
| --- | ---: |
| conductor M = D_5 | 420,491,770,248,316,829 |
| discrepancy z_s = 41·E_s - 65·s; G (a = 46, b = 29) | 218,582,928,794,300,119 |
| interior z-states (interval {-22, ..., 23}) | 46 = q_5 + a_7 |
| letter-valid signed (z, c) states | 57 |
| realized signed-state triples (non-adjacent) | 32,444 of 32,509 |
| distinct pin residues | 31,939 |
| weighted site configurations reproduced | 7,295,302 |
| in-window state triples (window 1 <= x <= 203,490) | 0 |
| least positive pin | 64,070,629,209,548 |

CRT divisor profile -- the certificate localizes to ONE prime: with
D_5 = 19·29·17021·44835377399 (primality checked), reducing the
compressed pins through every divisor above the window gives

| divisor m of D_5 | state-triple survivors | least positive pin mod m |
| ---: | ---: | ---: |
| 323,399 | 20,441 | 16 |
| 493,609 | 13,285 | 5 |
| 9,378,571 | 692 | 234 |
| 44,835,377,399 | 0 | 2,147,978 |

The single prime 44,835,377,399, not the whole 59-bit conductor,
already certifies total window miss at this cell; the 3x-1 twin stays
pinned at its realized x_0 = 17 modulo every divisor.

## Reformulation contract

**Direction: equivalent** -- an exact finite-place reformulation of the
fixed-defect x0-pin at any cell/conductor pair, NOT a reduction of
L526 and NOT a new exclusion: at the measured cell site legality
eliminates only 65 of 32,509 possible signed multisets, so the
compression itself excludes nothing -- the window does the excluding.
**Bridge obligation (the route's standing gap, owner: this route):** a
uniform moving-modulus statement that the short signed geometric-orbit
sumset rho_j + C·(lambda G^{I} + lambda G^{I} + lambda G^{I}) (mod D_r),
I the state interval, avoids the D_j-dilate of the realized window
1 <= x <= q_j·q_{j+1} for the moving conductor ladder. Generic
equidistribution is not a proof. Expanded over the integers the same
question meets the recorded moving-quotient obstruction (the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/quotient_t_slice_pipeline/_index|quotient
t-slice pipeline]]'s frontier: fixed-coefficient S-unit theory does
not apply while the quotient moves), so the genuinely new surface is
the modular side -- multiplicative-order and sumset structure of G at
fixed large prime divisors of the conductor, where the
one-prime certificate above is the concrete exemplar. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/_index|mixed-exponent
prime frontier]] records that no published theorem forces such a
divisor uniformly.

**What a landing buys:** the x0-pin sieve's per-cell avoidance work
collapses from stratum enumeration (millions of words) to a
three-term geometric sumset on an interval of q_r + a_{r+2} states --
finite, exact, and shaped for foreign tools (short character sums,
multiplicative orbits mod p, additive combinatorics of geometric
progressions) that never touch the integer S-unit wall.

## Posed sub-problem (what a child attacks first)

At fixed prime P = 44,835,377,399 (ord and orbit structure of G mod P
computable exactly): characterize when a three-term signed sumset
{lambda_1 G^{i_1} + lambda_2 G^{i_2} + lambda_3 G^{i_3}} over a
46-length exponent interval avoids a prescribed interval of length
~2·10^5 mod P -- first as a computed structure question (why does this
orbit miss?), then as a bound (what densities/orders force a miss?).
The state-interval law above is the first lemma and is already
derivation-backed; its independent verification is the cheapest
hardening step. Fences and done-condition as in the x0-pin sieve's
uniformity step: any uniform claim must handle the nonautonomously
CF-driven conductor ladder -- a fixed-r result is a legitimate finite
instrument, an all-j statement needs the digit stream.

**Settlement (tier 0, candidate — the obstruction branch).** The
sub-problem is answered on its obstruction branch: no function of the
fixed-divisor orbit/order data — P, G mod P, ord_P(G) = 22,417,688,699,
the subgroup index 2 — can force the miss, because the Delta > 0 cells
(7, 5) and (9, 5) share the conductor D_5 and hence all four data exactly,
yet at their own realized windows (7, 5) misses and (9, 5) hits (330,805
in-window multisets at P, least residue 2,212, while the total miss
modulo the full conductor D_5 still holds at both cells); no
translation-invariant summary of density/gap/shape data decides the
verdict either. What does have an exact answer is the certificate's
availability: the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/_index|certificate
admission price]] lead carries the criterion (a prime ell admits a
certifying phase iff its max cyclic gap exceeds W; ell > |S|·W suffices,
ell <= W forbids — a per-conductor horizon follows), the witness family,
and the green engine. The phase-consuming instrument class the
obstruction leaves open is recorded on the
[[research/spine_potential/no_nontrivial_t_cycles_l526/leads/linear_form_kernel/_index|linear-form
kernel]] lead. Both are per-cell instruments; an all-j statement still
needs the digit stream, exactly as above.

## Lens, twin, fences

Lens: joint -- the orbit identity is a finite-place object consumed
ONLY together with the Archimedean realized window (carriers L371/L372,
tier 0, read live); the identity alone is twin-neutral and spends no
+1. Sign-site: rho > 0 and D_j > 0 (Delta > 0 cells; L2, tier 1) make
the window comparison two-sided; the +1 enters through the window's
carriers. Twin: measured, not argued -- the 3x-1 17-cycle stays
inhabited at pin 17 through every divisor of every tested conductor.
Fences: L5 (never a pure-Archimedean exclusion; the window is consumed
jointly with the congruence); L118 (no sign-blind joint-local claim --
the twin control is inhabited); L167 (no well-founded-W claim; per-cell
statements only); the moving-quotient obituary honored (the orbit pins
and compresses, it does not bound); no predecessor cut; no
equidistribution assumption anywhere. L575(iii): N/A (no corner word
family is designed here). Fixed bar: N/A (moving conductor, coprime to
D_j).
