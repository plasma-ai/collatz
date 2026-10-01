---
name: theory/g0_cycles/L74_forced_prime_classes/_proof
desc: |
  Proof of L74 (forced prime classes): elementary residue arithmetic
  mod 8 and mod 3 plus one multiplicative-character argument (Jacobi
  symbols) run through the full sign x parity table.
tags: []
sources: []
created: 2026-07-23T16:50:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L74_forced_prime_classes/_proof

[[theory/g0_cycles/L74_forced_prime_classes/_index|..]]

***

Throughout, n >= 3, k >= 1, D := 2^n - 3^k. All congruence classes of
primes are classes of odd primes coprime to 3 (automatic for p | D by
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]](i)).

**(i) (sign-free congruences).** For n >= 3, 8 divides 2^n, so
D = -3^k (mod 8). Since 3^2 = 1 (mod 8), 3^k = 3 (mod 8) for k odd and
1 (mod 8) for k even, so D = -3 = 5 or -1 = 7 (mod 8) respectively.
Mod 3: D = 2^n = (-1)^n (mod 3). QED (i).

**(ii) (positive side: non-square).** D is odd, and every odd square is
1 (mod 8) — (2t+1)^2 = 4t(t+1) + 1 with t(t+1) even — while D = 5 or 7
(mod 8) by (i). QED (ii).

**(iii) (positive side: forced prime classes).** All three clauses are
instances of one argument: a real quadratic character chi (a completely
multiplicative function with values in {+-1} on integers coprime to its
modulus) with chi(D) = -1 forces a prime p | D with chi(p) = -1, since
chi(D) is the product of chi(p)^v_p(D) over the primes of D.

- Unified class: if every p | D had p = 1 (mod 8), then D = 1 (mod 8)
  by multiplicativity of residues, contradicting (i). So some p | D
  has p != 1 (mod 8).
- k odd: take chi = (2|.), the Jacobi symbol, which is +1 exactly on
  +-1 (mod 8). D = 5 (mod 8) gives chi(D) = -1, so some p | D has
  (2|p) = -1, i.e. p = +-3 (mod 8).
- k even: take chi = (-1|.), which is +1 exactly on 1 (mod 4). D = 7 =
  3 (mod 4) gives chi(D) = -1, so some p | D has p = 3 (mod 4).
- n odd: the class of D mod 3 is the product of the classes of its
  prime factors; if all were 1 (mod 3) then D = 1 (mod 3), contradicting
  D = 2 (mod 3) from (i). So some p | D has p = 2 (mod 3). QED (iii).

**(iv) (cousin asymmetry — the sign-sensitivity record).** Let D < 0,
so |D| = 3^k - 2^n. For n >= 3, |D| = 3^k (mod 8), giving |D| = 3
(mod 8) for k odd and 1 (mod 8) for k even.

- k odd: (2|.)(3 mod 8) = -1, so the argument of (iii) forces some
  p | |D| with p = +-3 (mod 8), exactly as on the positive side.
- k even: |D| = 1 (mod 8) is consistent with ALL prime factors being
  1 (mod 8) — no mod-8 class is forced by this mechanism.
- Mod 3, the mechanism is still available on the cousin side but with
  the n-parity FLIPPED: |D| = 3^k - 2^n = -(-1)^n (mod 3), which is 2
  (mod 3) exactly when n is EVEN, forcing some p = 2 (mod 3) there
  (witness 3^4 - 2^4 = 65 = 5 * 13, and 5 = 2 mod 3).
- In the remaining cell (k even, n odd), |D| = 1 (mod 8) AND |D| = 1
  (mod 3), and 3^4 - 2^3 = 73 — a prime with 73 = 1 (mod 24) —
  realizes total non-forcing: no congruence class of prime divisor is
  forced by any mechanism of this page. The escape statement is
  existential (73 witnesses consistency); it does not assert that
  k-even cousins never carry small classes. QED (iv).

The sign x parity forcing table on the
[[theory/g0_cycles/L74_forced_prime_classes/_index|claim page]] collects
(iii)-(iv) cell by cell; each cell is the conjunction of the clauses
above that fire there.

**Fixtures.** The known negative T-cycles, as instance data (no
inference drawn): the -5 cycle has (n, k) = (3, 2), D = -1, |D| = 1,
vacuous; the -17 cycle has (n, k) = (11, 7), |D| = 139, prime, and
139 = 3 (mod 8) — the k-odd forced class is present, as (iv) predicts;
the -1 cycle has (n, k) = (1, 1), n < 3, outside scope (recorded).
