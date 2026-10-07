---
name: theory/wall/adelic/L219_halo_law
desc: |
  L219 (the halo law): for the signed shortcut maps T_d (d = +1
  Collatz, d = -1 the 3n-1 twin) on the 2-adic integers, every
  finite parity word V has a branch fixed point x_d(V) =
  d C(V)/Delta(V) in Z_2, and for EVERY y in Z_2 the 2-adic
  valuation of the cycle-equation discrepancy equals the
  word-agreement length: v2(Delta(V) y - d C(V)) =
  ell(W(y), V^infinity). Proved; map: signed shortcut T_d.
tags: []
sources: []
id: L219
statement: |
  Map convention: the signed shortcut maps T_d(n) = n/2 (n even),
  (3n + d)/2 (n odd), d in {+1, -1}, acting on the 2-adic integers
  Z_2 (d = +1 is the shortcut map T — collatz_t of the shared tools
  package — and d = -1 is the 3n-1 twin read directly, without the
  negation conjugacy). W(y) denotes the parity itinerary of y in
  Z_2: the sequence (T_d^i(y) mod 2)_{i >= 0}. For a finite word
  V = (v_0, ..., v_{A-1}) in {0,1}^A, A >= 1, with k ones, define
  C(V) = sum_{i<A} v_i 3^{sigma_i} 2^i where sigma_i = #{j > i :
  v_j = 1}, Delta(V) = 2^A - 3^k (odd), and the branch fixed point
  x_d(V) = d C(V)/Delta(V), a well-defined element of Z_2. ell(., .)
  is the agreement length of two parity words (length of the longest
  common prefix; infinite iff equal). CLAIM (Theorem H, the halo
  law). For every d in {+1, -1}, every finite word V, and every
  y in Z_2: v2(Delta(V) y - d C(V)) = ell(W(y), V^infinity), an
  equality in [0, infinity] whose two sides are simultaneously
  infinite exactly when y = x_d(V). In particular the parity
  itinerary of x_d(V) is the periodization V^infinity, the
  itinerary of y begins with V if and only if y == x_d(V)
  (mod 2^A) — equivalently y == -d C(V) 3^{-k} (mod 2^A) — and
  V -> x_d(V) mod 2^A is a bijection from {0,1}^A onto Z_2/2^A Z_2.
  [map: signed shortcut T_d on Z_2, both twins via d]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:09:06Z
---

# theory/wall/adelic/L219_halo_law

[[theory/wall/adelic/_index|..]]

[[theory/wall/adelic/L219_halo_law/_proof|_proof]]: Proof of L219 (the halo law): the one-step transport lemma and the
Bernstein-Lagarias isometry (parity agreement = 2-adic proximity),
the realization lemma (x_d(V) has itinerary V^infinity, via the
rotation identity for C), the residue normal form (prefix classes
are residue classes mod 2^A, bijectively), and the theorem by
factoring the discrepancy through the fixed point.

[[theory/wall/adelic/L219_halo_law/evidence/_index|evidence/]]: Machine evidence for L219: Theorem H exhaustive (both twins, all
words A <= 8, all |y| <= 40, infinite case by exact vanishing),
Lemma R bijectivity to A = 12 with prefix realization, Lemma F
rotation identity and 2-adic itineraries, the window-distance
formula vs direct maxima, the depth-blindness witness packages at
s = 7..12, and the wild-prime O2 sweep (all 15 wild p <= 59
witnessed). Quick ~0.1 s, full ~0.3 s.

***

**Significance.** The valuation of the cycle-equation discrepancy is
not merely bounded by the word data — it IS the word data. A formal
cycle with word V through y requires Delta(V) y - d C(V) = 0, and
this page computes the exact 2-adic size of that discrepancy for
every y at once: it equals the number of letters for which y's actual
parity itinerary agrees with the periodized candidate word. Three
readings organize the consequences. First, the law converts 2-adic
proximity questions into pure word combinatorics: every congruence
statement about candidate cycle values at the place 2 is equivalent
to a prefix statement about parity words, with nothing lost in either
direction. Second, the bijection V -> x_d(V) mod 2^A (the residue
normal form) says the word space of length A and the residue space
mod 2^A are the same finite set in two coordinate systems — there is
no 2-adic bias for any statistical argument to exploit, and any
claimed low-bit anomaly of candidate residues is refuted by the
bijection itself (the walled door below records what this kills).
Third, at integer points the law becomes the rigidity mechanism that
[[theory/wall/adelic/L220_anti_collision_place_two/_index|L220]] and
[[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]] consume:
deep agreement with a candidate word pins an integer into an
exponentially thin residue class. The same identity in the pointed
one-twin coordinates of
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218]] is the exact
2-adic pinning of the dichotomy's residue; this page is the
both-twins, all-of-Z_2 form. The d = +1 instance of the whole
engine — isometry, fixed point, halo law, residue normal form — is
also re-proved self-contained, as section-2 lemmas W1/W3/W4/W6 of
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
corner reduction theorem, which consumes the law only through its
own in-page derivation]] (a re-derivation, not a dependency in
either direction; the citation swap L239 fences would route its
engine to this page). The single-word instance already stands
on the cycle front: at d = +1, V = (1) — branch fixed point -1 —
Theorem H reads v2(y + 1) as the agreement of y's parity word with
1^infinity, and
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135's
Part B derives exactly this at T-cycle run starts (v2(z_i + 1) = k_i,
starts of runs of length >= k in the single class -1 mod 2^k),
independently, from the run condition]]; its printed-provenance
rider routes through this page's Bernstein–Lagarias attribution
rather than the cycle-bound literature.

**Conventions.** T_d is the signed shortcut map; step counts are
shortcut steps. The twin here is indexed by the sign d directly, NOT
by negation: x_d(V) may be any 2-adic integer, and the realized 3n-1
cycles appear at d = -1 as positive integers (1, 5, 17 and their
orbits). Words are plain (not pointed): any V in {0,1}^A with A >= 1 is
admissible, including the all-zeros word (whose fixed point is 0);
the empty word is excluded, since Delta = 0 there.
The agreement length ell is computed on one-sided infinite words;
V^infinity is the A-periodic word repeating V. The valuation v2 on
Z_2 takes v2(0) = infinity. The append recursion C(V v) =
3^v C(V) + v 2^A (appending letter v to V) generates C; the closed
form and the recursion are interchangeable.

**Attribution.** The underlying isometry — parity agreement equals
2-adic proximity, so the shortcut map is conjugate to the shift on
{0,1}^infinity — is the 2-adic conjugacy of the shortcut map with the
shift that Bernstein and Lagarias (1996) print: they record it as
constructed several times, apparently first in Lagarias (1985)
(page 2, with Phi^{-1} given by the parity itinerary in (1.5)), and
their Corollary A.3 (page 13) makes such a solenoidal bijection a
2-adic isometry
([[../library/bernstein_lagarias_1996_conjugacy_map/_index|the
analytic shelf's held Bernstein–Lagarias conjugacy card]] is the
attribution's source — attribution only; the proof here is
self-contained, and the paper treats d = +1, the d = -1 twin falling
under its ax + b generalization). The halo law is that isometry read at the
branch fixed points x_d(V), which is what makes the discrepancy
Delta(V) y - d C(V) — the S-unit form whose vanishing is cycle
existence — word-computable.

**Scope.** The law is complete at the place 2 and says nothing
anywhere else: no statement is made about the archimedean size of the
discrepancy (the wedge's difficulty — small-agreement lower bounds on
|D| are other terrain, W1's archimedean half), nor about wild primes
p >= 5 (the open door below records exactly what fails there). The
law is also decision-neutral for cycle EXISTENCE at any fixed depth:
truncated to any finite 2-adic precision it cannot distinguish a
cycle from a deep non-cycle — that obstruction is proved on the
walled door below, and the exact depth at which the answer does
appear is [[theory/wall/adelic/L221_deep_agreement_rigidity/_index|L221]]'s
terrain.

**Area frame.** [[theory/wall/_index|The wall chapter frames the halo law as
the adelic family's exact place-2 instrument: the isometry every
deep-agreement brick reads, with the depth-blindness wall grading
fixed-depth halo exclusion as walled]].

**Standing.** Proved (see [_proof.md](_proof.md)). Machine evidence
green in quick and full modes: the law is verified exhaustively (both
twins, every word of length A <= 8, every integer |y| <= 40, exact
integer arithmetic, with the infinite-agreement case handled by exact
vanishing, never a cap); the residue normal form's bijectivity is
verified exhaustively to A = 12; the fixed-point realization is
verified both algebraically (the rotation identity in exact integers)
and dynamically (parity itineraries of x_d(V) computed to 2-adic
precision 3A + 32); the window-distance formula and the
depth-blindness witness packages of the walled door and the
wild-prime counterexamples of the open door are re-derived and
checked exactly.
Correction (2026-10-07): the Attribution paragraph formerly called
the isometry a folklore conjugacy observed by Bernstein and Lagarias;
their paper records it as constructed several times, apparently
first by Lagarias (1985), and the paragraph now says so.
On 2026-10-07 the statement's word range was corrected from
V in {0,1}^A to V in {0,1}^A, A >= 1: at A = 0 Delta(V) = 0, so
Delta is not odd and x_d(V) is undefined (the proof's preamble and
the Conventions paragraph already take A >= 1).

## Roadmap

- [x] Proved ([_proof.md](_proof.md)); the law, the residue normal
  form's bijectivity, and the fixed-point realization are verified
  exhaustively in exact arithmetic, green in both modes.
- [x] Fixed-depth halo exclusion is walled — depth blindness is proved, and the
  decisive depth re-poses the problem
  ([[research/wall/adelic/halo_law_l219/doors/halo_depth_exclusion/_index|halo_depth_exclusion]]).
- [ ] A wild-prime analog of the law — run/block-statistic rules killed at
  p = 5 and machine-refuted for every wild p <= 59, open beyond —
  [[research/wall/adelic/halo_law_l219/doors/o2_wild_prime_analog/_index|o2_wild_prime_analog]].
- [ ] Tier 0 — author-recorded only; independent fresh-context
  adversarial verification is what a tier-1 assertion would need.

**Next:**

1. Push the wild-prime door: either a structural reason no
   statistic-based law can exist at any wild prime, or a law of a
   different shape (the isometry mechanism explains the expectation
   but proves nothing there).
2. Obtain the independent fresh-context verification the
   tier ladder requires; the exhaustive legs give a verifier exact
   replay targets, and
   [[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239's
   described fresh-context refutation review (its harness retained
   without a report or grade, so L239 reads tier 0) has already
   re-derived the d = +1 engine lemmas by hand and battery-tested them
   over all 510 words of length <= 8 in exact arithmetic]] — ready-made
   material, never a substitute for the fresh-context pass this page
   needs.

## Research

Approaches and exploratory work concerning L219 are collected in
[[research/wall/adelic/halo_law_l219/_index|its research collection]].
