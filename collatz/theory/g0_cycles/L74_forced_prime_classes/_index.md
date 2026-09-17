---
name: theory/g0_cycles/L74_forced_prime_classes
desc: |
  L74 (forced prime classes): residue profile of D = 2^n - 3^k for
  n >= 3 -- D = 5/7 (mod 8) by parity of k and (-1)^n (mod 3);
  positive D is never a square and always carries a prime p != 1
  (mod 8); cousins (D < 0) still force p = +-3 (8) at k odd and
  p = 2 (3) at (k even, n even), and escape ALL forcing exactly at
  (k even, n odd) (witness 73). The band's first sign-asymmetric
  input. Proved; map: cycle-equation side.
tags: []
sources: []
id: L74
statement: |
  Let n >= 3, k >= 1, D := 2^n - 3^k. (i) D = 5 (mod 8) if k is odd,
  D = 7 (mod 8) if k is even; D = 2 (mod 3) if n is odd, D = 1 (mod 3)
  if n is even. (ii) If D > 0, D is not a perfect square. (iii) If
  D > 0, some prime p | D has p != 1 (mod 8); precisely: k odd forces
  some p = +-3 (mod 8); k even forces some p = 3 (mod 4); n odd forces
  some p = 2 (mod 3). (iv) If D < 0: |D| = 3 (mod 8) for k odd and
  some p = +-3 (mod 8) is still forced; |D| = 1 (mod 8) for k even and
  no mod-8 class is forced; the mod-3 mechanism forces some p = 2
  (mod 3) exactly at n even; at (k even, n odd) NOTHING is forced by
  either mechanism (witness 3^4 - 2^3 = 73, prime, = 1 mod 24).
  [map: cycle-equation side -- pure arithmetic, no dynamical map
  enters; the facts reach shortcut-T cycles only through the cycle
  equation x_min * D = rho, named per part by every consumer.]
status: proved
tier: 1
depends_on:
  - L73
created: 2026-07-23T16:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L74_forced_prime_classes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L74_forced_prime_classes/_proof|_proof]]: Proof of L74 (forced prime classes): elementary residue arithmetic
mod 8 and mod 3 plus one multiplicative-character argument (Jacobi
symbols) run through the full sign x parity table.

[[theory/g0_cycles/L74_forced_prime_classes/evidence/_index|evidence/]]: Machine evidence for L74: congruences, non-squareness, and every
cell of the sign x parity forcing table re-checked on the grid
3 <= n <= 40, k <= 25 with complete factorizations, plus the
witnesses 73 and 65 and the negative-cycle fixtures.

***

**Significance.** These are the cheapest uniform-in-k facts in the
divisor-lattice band: they hold for EVERY pair (n, k) with n >= 3, with
constants independent of (n, k) beyond parity. They are also the band's
first genuinely sign-asymmetric input: the achievable residue classes of
D mod 8 are {5, 7} for D > 0 but {1, 3} for |D| when D < 0, and at even k
the cousin side forces no mod-8 class at all. Each forced class chains
with the Legendre case table of
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]](vi): at a forced
prime the case table converts one symbol value into the other. The
+-3 (mod 8) cells also carry a subgroup consequence: (2|p) = -1 there,
so ord_p(2) is even and -1 lies in <2> mod p — a per-prime read of the
fence predicate shared by
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273's census
transport (-1 in <2> mod q^r)]] and
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's twin-split
criterion at S-unit conductors]].

**Convention.** Pure arithmetic about D(n, k) := 2^n - 3^k; no dynamical
map enters. The facts reach cycles only through the cycle equation of the
shortcut map T (L2, the cycle equation admissibility claim): a positive
T-cycle with n even steps and k odd steps satisfies x_min * D = rho with
rho a positive integer, so D | rho.

**Scope.** The hypothesis n >= 3 covers the entire regime the band must
serve, with integer certificates: the nontrivial positive cycle window has
k >= 2, hence n > 19/6 > 3 (since n/k > log2 3 > 19/12, certified by
2^19 = 524288 < 531441 = 3^12); and k = 1 admits no window pair at the
floor 2^68 — the sole candidate n = 2 has margin delta_2 = 2 - log2 3 >
2/5 (certified by 3^5 = 243 < 256 = 2^8), far above the window width
1/(3 * 2^68 * ln 2) < 2^-68 — consistent with Steiner's exclusion of
1-cycles.

**Sign discipline (the cousin log).** Part (iv) is the exact record of how
the 3n-1 world escapes the residue profile. The full forcing table of the
two mechanisms (mod 8 by k-parity, mod 3 by n-parity) — each cell lists
guaranteed existence statements; the named primes may differ within a
cell:

| side | k odd, n odd | k odd, n even | k even, n odd | k even, n even |
| --- | --- | --- | --- | --- |
| D > 0 (window) | p = +-3 (8) and p = 2 (3) | p = +-3 (8) | p = 3 (4) and p = 2 (3) | p = 3 (4) |
| D < 0 (cousins) | p = +-3 (8) | p = +-3 (8) and p = 2 (3) | NOTHING forced (witness 73) | p = 2 (3) |

Two independent asymmetries: the mod-8 mechanism weakens from {5, 7} to
{1, 3} on the cousin side, and the mod-3 mechanism fires at n odd on the
positive side but at n even on the cousin side (witness 3^4 - 2^4 = 65 =
5 * 13, with 5 = 2 mod 3). The positive side always forces at least one
class; the ONLY total escape in either world is (D < 0, k even, n odd).
No exclusion is claimed here; any parent-side consumption of (iii)
inherits the asymmetry explicitly through the sign of D.

**A recorded dead end (class naming does not transport).** An attempted
strengthening — deriving the positive-side profile from cousin-side data
by "transporting" the forced class through the sign flip — fails at a
precise step: the orientation D > 0 implies D = -3^k (mod 8) is what
rho-positivity supplies, and its cousin analog names a DIFFERENT class;
the two sides' forced classes are facts about different residues (5/7 vs
1/3 mod 8), not one fact seen from two sides. The forcing table above is
the sharp, sign-explicit statement; the escape cell (k even, n odd) has
unexcluded fixtures and cannot be repaired by class naming alone.

**How to verify.** [_proof.md](_proof.md) is self-contained residue
arithmetic (one Jacobi-symbol argument). `evidence/main.py` re-checks
every part and every cell of the table on the grid 3 <= n <= 40,
1 <= k <= 25 (complete factorizations, exact arithmetic only), plus the
witnesses 73 and 65 and the negative-cycle fixtures.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green. Holding at tier 1: an
independent fresh-context refutation review — a 25,740-pair
congruence sweep, the full 8-cell forcing table on a disjoint
factorized grid, achievability exactness, and hypothesis tightness
(n >= 3 necessary) — failed to refute the claim. The statement is existential
where it must be: the no-forcing claim in (iv) says "consistent with all
prime factors = 1 (mod 8), witness 73" — it does NOT claim k-even cousins
never carry small classes. No record of that verification (revision,
scope, verdict) is retained in this repository; the tier rests on this
card's assertion until a record is filed under `evidence/verify/` or the
tier is revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the divisor-lattice wall: the forced residue classes of the
denominator's prime divisors, the band's first sign-asymmetric input]].

## Roadmap

Closed — nothing open; the forcing table is complete in both signs, the
escape cell (k even, n odd) carries its witness, and the class-naming
transport dead end is recorded.

- [x] Proved: elementary residue arithmetic plus one Jacobi-symbol
  argument; machine evidence green on the grid with complete
  factorizations and the witnesses 73 and 65.
- [x] Holding at tier 1: an independent fresh-context refutation
  review (25,740-pair sweep, the full 8-cell table on a disjoint
  grid, achievability exactness, hypothesis tightness) failed to
  refute.
