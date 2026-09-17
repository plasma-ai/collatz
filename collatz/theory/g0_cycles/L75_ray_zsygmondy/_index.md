---
name: theory/g0_cycles/L75_ray_zsygmondy
desc: |
  L75 (ray Zsygmondy): the cycle window is a union of rays, and every
  pair with g = gcd(n, k) >= 2 (either sign) gives D = 2^n - 3^k a
  ray-primitive prime p = 1 (mod g) with ord exactly g — Zsygmondy's
  exceptions never fire — so P(2^n - 3^k) >= g + 1 > k/k_hat: effective
  unconditional GPF growth along each ray. Residual gap: the primitive
  pairs g = 1, including every principal convergent. Proved; map:
  cycle-equation side.
tags: []
sources: []
id: L75
statement: |
  Let n, k >= 1 be integers. Write g := gcd(n, k), (n_hat, k_hat) :=
  (n/g, k/g), and W_B :=
  {(n, k) : 0 < n/k - log2 3 < 1/(3 B ln 2)} (the abstract cycle window
  at floor B, ratio form). (o) Membership of (n, k) in W_B and the sign
  of D := 2^n - 3^k depend only on n/k, so the window is a union of
  rays {(g n_hat, g k_hat) : g >= 1}. (i) For every pair with
  2^n > 3^k and g >= 2, D = A^g - B^g with A := 2^(n_hat),
  B := 3^(k_hat) coprime, A > B >= 1, and no exception of Zsygmondy's
  theorem fires. (ii) Hence D has a ray-primitive prime p (dividing no
  2^(j n_hat) - 3^(j k_hat), 1 <= j < g) with
  ord_p(2^(n_hat) 3^(-k_hat)) =
  g exactly, so p = 1 (mod g) and p >= g + 1. (iii) Therefore
  P(2^n - 3^k) >= g + 1 = k/k_hat + 1 > k/k_hat: effective,
  unconditional greatest-prime-factor growth, linear in k along each
  ray with slope 1/k_hat. (iv) For g = 1 the mechanism is empty, and
  principal convergents of log2 3 always have g = 1 (determinant
  identity), so every principal-convergent pair lies outside (i)-(iii).
  (v) If instead 3^k > 2^n, (i)-(ii) hold verbatim with the roles of
  the powers of 2 and 3 exchanged. External input: Zsygmondy 1892
  (a^m - b^m also Birkhoff-Vandiver 1904). [map: cycle-equation side --
  pure arithmetic; the window is the shortcut-T cycle window through
  x_min * D = rho, named per part by every consumer.]
status: proved
tier: 1
depends_on: [L3, L73]
created: 2026-07-23T16:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L75_ray_zsygmondy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L75_ray_zsygmondy/_proof|_proof]]: Proof of L75 (ray Zsygmondy): reduction of D = 2^n - 3^k to the
binomial A^g - B^g along the reduced direction, exception analysis for
Zsygmondy's theorem, the order argument pinning ord = g, and the
convergent determinant identity for the residual g = 1 gap.

[[theory/g0_cycles/L75_ray_zsygmondy/evidence/_index|evidence/]]: Machine evidence for L75: ray-primitive primes with exact order g and
p = 1 (mod g) verified at every level of seven rays (both signs),
exception analysis, window-form equivalence, level stacking, and the
convergent determinant identity — exact arithmetic only.

***

**Significance.** This is the band's first effective "prime property
growing with k" for window pairs: on every imprimitive direction the
greatest prime factor of D = 2^n - 3^k grows linearly in k, with the exact
k-dependence named (slope 1/k_hat, direction-dependent, uniform in
everything else), effectively and unconditionally. By (o) that covers
everything in the window off the coprime directions themselves. The
ray-primitive prime is an integrality-carrying input in the sense of L5,
the real relaxation barrier: it is an arithmetic invariant of the integer
D, invisible to any real-approximation relaxation. The exact per-prime
valuations along a ray are developed in
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]].

**Convention.** Pure arithmetic about D(n, k) := 2^n - 3^k, feeding the
shortcut-T cycle window of L3, the cycle product identity: a positive
T-cycle with n even steps, k odd steps, and minimum x_min >= B satisfies
x_min * D = rho, which places (n, k) in W_B. The ratio form of W_B above
and the cone form 0 < n ln 2 - k ln 3 < k/(3B) define the same set —
multiply the ratio inequalities by k ln 2 > 0. What a primitive prime
forces about cycles is the consumer's lane; this page delivers the input.

**External input [Z].** Zsygmondy's theorem (Zsygmondy 1892; the
a^m - b^m case also Birkhoff-Vandiver 1904): for coprime a > b >= 1 and
m >= 1, a^m - b^m has a prime factor dividing no a^j - b^j with
1 <= j < m, EXCEPT exactly: m = 1 with a - b = 1 (no prime factors at
all); m = 2 with a + b a power of 2; m = 6 with (a, b) = (2, 1). Citation
honesty: this three-case exception-LIST form is folklore-shaped — its
citable carriers are the range form of Bilu-Hanrot-Voutier 2001 (m > 6,
sharp at 2^6 - 1 = 63 = 7 * 9), their complete defective-pair tables for
2 <= m <= 30 as corrected by Abouzaid 2006 together with their Theorem 1.4
(every m > 30 totally non-defective), and Stewart's P-form (Stewart 2013,
display (2)): P(a^m - b^m) >= m + 1 for m > 2, which absorbs the
(2, 1, 6) exception exactly (P(63) = 7 = 6 + 1). The corrected
small-index tables are Abouzaid's Théorème 4.1
([[library/abouzaid_2006_jtnb/theoreme_4_1|carded]]), whose Lucas table has
no row with (a, b) = (5, 1); the card records that Abouzaid's corrections
cover only the small indices (Lucas indices 2, 3, 4, 6; Lehmer indices 3,
4, 5, 6, 8, 10, 12), Voutier's tables for the other indices <= 30 being
cited there as exhaustive and not corrected, and that "their Theorem 1.4"
is Bilu-Hanrot-Voutier's (Abouzaid prints no theorem numbered 1.4). The
proof consumes only what this backbone carries, and (i) shows the listed
exceptions never fire for this family in any case.

**Level stacking.** At level g, one ray-primitive prime p_e = 1 (mod e)
is guaranteed for EACH divisor e | g with e >= 2 — apply the lemma at
(e n_hat, e k_hat), whose D(e) divides D(g) — and these are pairwise
distinct because each p_e gives ord = e. So an imprimitive window pair at
level g carries at least d(g) - 1 distinct primes, where d is the divisor
count. The exact valuations are
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]]'s subject.

**Sign discipline.** The statement is sign-aware, not sign-blind: (v)
gives the cousin side (the 3n-1 world) the same primitive prime with the
roles of 2^(n_hat) and 3^(k_hat) exchanged. The input is available on
BOTH sides of the sign, so it excludes nothing by itself; any exclusion
consuming it must introduce the sign of D elsewhere. Recorded instance
data: the three known negative T-cycles have (n, k) = (1, 1), (3, 2),
(11, 7) — all g = 1, all outside this lemma's scope (three instances, no
inference drawn).

**The residual gap.** (iv) is the exact obstruction row for cyclotomic/Zsygmondy
machinery on this family: a^m - b^m structure exists only through the gcd, and
the principal convergents p_j/q_j of log2 3 — the spine of the window — always
have gcd(p_j, q_j) = 1, from the determinant identity p_j q_(j-1) - p_(j-1)
q_j = (-1)^(j-1). Whether any primitive-divisor machinery can be transported to
the coprime ladder is the subject of the walled door
[[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|bhv_primitive_ladder]];
the counting replacement on the g = 1 ladder is developed in L79, the per-prime
window collinearity claim.

**How to verify.** [_proof.md](_proof.md) is self-contained except for the
cited classical theorem [Z]. `evidence/main.py` re-verifies, with exact
arithmetic only: ray-primitivity, ord = g, and p = 1 (mod g) at every
checked level of seven rays (both signs); the exception analysis; the
ratio/cone window-form equivalence; level stacking with distinctness; and
the convergent determinant identity.

**Dependency roles.**
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 supplies the
shortcut-cycle window in which the ray arithmetic is consumed]], and
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 supplies the
coprimality and order-divisibility facts]] that turn a primitive
divisor into the congruence p = 1 (mod g). The
[[library/stewart_2013_divisors_lucas_lehmer/_index|S-unit shelf's held Stewart 2013
card supplies one citable carrier of the primitive-divisor lower
bound]] used in the external-input provenance.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
divisor-lattice ray program and its coprime-direction boundary]].

**Standing.** Proved by the argument in [_proof.md](_proof.md) on the
classical external input [Z]; machine evidence green. Holding at
tier 1: an independent fresh-context refutation review — exhaustive
existence over 319 (direction, level) cells, the continued fraction
of log_2 3 rebuilt from a certified enclosure, the exceptional pairs
re-excluded, and the citation backbone diffed against the source
ledger — failed to refute the claim. The g = 1 gap is
stated as THE gap, not papered over: the lemma covers exactly the
imprimitive part of the window. No record of that verification (revision,
scope, verdict) is retained in this repository; the tier rests on this card's
assertion until a record is filed under `evidence/verify/` or the tier is
revised.

## Roadmap

The proved ray theorem and its scrutiny are folded into Standing.
The sole residual is:

- [ ] The g = 1 residual gap: the coprime directions — every principal
  convergent, the window's spine — lie outside (i)-(iii); primitive-divisor
  transport to that ladder is walled at
  [[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|bhv_primitive_ladder]].

**Next:**

1. Meet the walled door's stated condition — a replacement for
   cyclotomic levels on a Sturmian-indexed family — before any renewed
   Lucas/Lehmer-style transport attempt; nothing weaker reopens it.
2. Until then the g = 1 ladder is worked through its counting replacement
   ([[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79's per-prime window
   collinearity]]) and the
   [[research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points/_index|base-point
   effectivity door on L80]].

## Research

Approaches and exploratory work concerning L75 are collected in
[[research/g0_cycles/ray_zsygmondy_l75/_index|its research collection]].
