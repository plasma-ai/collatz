---
name: research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder
desc: |
  Walled door of L75: transport Lucas/Lehmer primitive-divisor
  machinery (Bilu-Hanrot-Voutier) to the g = 1 primitive ladder. The
  wall: every pair-based theorem quantifies over a rank-1 index whose
  divisor lattice provides cyclotomic levels; the window's coprime
  directions have no level structure at all (x^a - y^b is irreducible
  for gcd(a, b) = 1). Missing: a replacement for cyclotomic levels on
  a Sturmian-indexed family.
tags: []
sources: []
status: walled
created: 2026-07-23T16:50:00Z
updated: 2026-10-07T20:38:24Z
---

# research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder

[[research/g0_cycles/ray_zsygmondy_l75/doors/_index|..]]

***

**Status: walled** (prose judgment — the brick is a structural mismatch,
not a theorem).

**The question.** [[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]](iv) leaves
the coprime directions — every principal convergent of log2 3, the spine
of the window — outside Zsygmondy's reach. The strongest classical
machinery for primitive divisors is Bilu-Hanrot-Voutier 2001 (with
[[../library/abouzaid_2006_jtnb/_index|Abouzaid 2006]]'s corrections to the
small-index tables): every Lucas or Lehmer number u_m with m > 30 has a
primitive divisor, with complete defective-pair tables for m <= 30. Can
that machinery be transported to the g = 1 ladder?

**The wall.** Three obstructions, in increasing order of finality:

1. **No Lucas/Lehmer pair exists.** A Lucas pair is a fixed (alpha,
   beta) — alpha + beta and alpha * beta nonzero coprime integers,
   alpha/beta not a root of unity — chosen BEFORE the sequence exists;
   all machinery then quantifies over a single running index m and its
   divisors. To realize 2^n - 3^k one would need alpha^m = 2^(n(m)) and
   beta^m = 3^(k(m)) for a single index m, which forces n(m), k(m)
   both linear in m — exactly the ray case n = m n_hat, k = m k_hat,
   which is L75 itself and needs g = m >= 2 to bite.
2. **No cyclotomic factorization off the rays.** The engine behind
   every such theorem is a^m - b^m = prod over d | m of Phi_d(a, b):
   the divisor lattice of the single index supplies the levels that
   sort primes. In Z[x, y], the binomial x^a - y^b factors nontrivially
   iff gcd(a, b) > 1 — for coprime exponents its Newton polygon is a
   primitive segment (no interior lattice points), and a two-term
   polynomial with primitive-segment Newton polygon is irreducible. So
   for coprime (n, k) the integer D(n, k) has no algebraic
   sub-expression at all: there is no level d to sort its primes into.
3. **The window's spine is exactly the bad set.** Every direction the
   ladder can enter through is coprime: principal convergents by the
   determinant identity (L75(iv)), and semiconvergents too — they sit
   at determinant +-1 from a convergent, so a common divisor of
   numerator and denominator would divide that determinant. Rays with
   g >= 2 do occur in the window (g-multiples of in-window primitive
   directions — L75's domain); but the level-1 rungs D(n_hat, k_hat)
   generating each ray sit at g = 1, outside cyclotomic reach.

**The exact missing inequality.** The index set of the family is rank 2
(n and k move independently, subject only to the window ratio), while
every pair-based primitive-divisor theorem quantifies over a rank-1
index whose divisor lattice provides the cyclotomic levels. The only
rank-1 sublattices with algebraic level structure are the rays
g (n_hat, k_hat) — covered by L75 — and the window's coprime directions
sit at g = 1, where x^(n_hat) - y^(k_hat) is irreducible over Z[x, y].
To unblock, a materially new mechanism must replace cyclotomic levels
on a Sturmian-indexed family (each convergent direction is visited
once; no direction recurs).

**Known exits (not through this door).** Two replacement mechanisms are
on record, neither cyclotomic. Counting: the per-prime lattice of
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]](iii)–(iv) plus window
thinness means a fixed prime meets W_B only where its rank-2 lattice
meets a cone of width O(1/B), so each prime covers few ladder points
and the ladder must keep recruiting new primes — quasi-primitivity by
counting, not by algebra; developed as L79, the per-prime window
collinearity claim. Smoothness: cap v_p(2^n 3^(-k) - 1) by effective
p-adic linear-forms bounds (Bugeaud-Laurent's Theorem 3 bound, with
prefactor 24 p g/((p - 1)(log p)^4) and a squared logarithmic max
term, quadratic in log b'; Yu's C(p) log B linear bound — both
effective with constants at the pair (2, 3), where the
p-adic-logarithm bridge condition fails for every p >= 5 and the
power-product form must be consumed directly —
[[../library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud-Laurent 1996]] and [[../library/diophantine_linear_forms|the modern Yu-line tool]] are carded on the linear-forms shelf, unconsumed);
summing over p <= y against |D| ~ 3^k would force P(D) to grow
window-wide, g = 1 included. Neither exit restores a primitive-divisor
THEOREM on the ladder; both are open programs recorded elsewhere.
