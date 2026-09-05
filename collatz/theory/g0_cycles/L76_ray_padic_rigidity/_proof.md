---
name: theory/g0_cycles/L76_ray_padic_rigidity/_proof
desc: |
  Proof of L76 (ray p-adic rigidity): the apparition set is the order
  of 2^nh 3^-kh via L73's lattice criterion, and the valuation formula
  is the lifting-the-exponent lemma for odd primes, recapped inline.
tags: []
sources: []
created: 2026-07-23T16:35:30Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L76_ray_padic_rigidity/_proof

***

Ray notation as in [[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]]: a reduced
direction (nh, kh) has nh, kh >= 1 coprime, and D(g) := 2^(g nh) -
3^(g kh) for g >= 1; statements use |D(g)| where positivity matters.

**Claim.** Fix a reduced direction (nh, kh) and a prime p dividing
|D(g0)| for some g0 >= 1. Define the rank of apparition
e := min{j >= 1 : p | D(j)}. Then:

- (i) p does not divide 6, and with r := 2^nh 3^(-kh) in F_p^*:
  e = ord_p(r), and for every g >= 1, p | D(g) iff e | g.
- (ii) For every g with e | g: v_p(D(g)) = v_p(D(e)) + v_p(g/e).
- (iii) Every prime of D(g) has its rank of apparition dividing g, and
  its exact valuation is given by (ii): the factorization of D(g) is
  exhausted by the levels e | g.

**Proof.**

**(i)** p does not divide 6 by
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]](i) applied to
D(g0), so r is a well-defined unit mod p. By L73(iv),
p | D(j) iff 2^(j nh) 3^(-j kh) = 1 (mod p) iff r^j = 1 iff
ord_p(r) | j. The least such j >= 1 is ord_p(r), so e = ord_p(r) and the
apparition set is exactly the multiples of e. QED (i).

**(ii)** Write X := 2^(e nh), Y := 3^(e kh), m := g/e >= 1. Then
D(g) = X^m - Y^m, p | X - Y = D(e), p is odd, and p divides neither X
nor Y. The lifting-the-exponent lemma for odd p gives
v_p(X^m - Y^m) = v_p(X - Y) + v_p(m), which is the claim.

LTE recap (for auditability, rather than a blind citation). Let
s := v_p(X - Y) >= 1 and write X = Y + t p^s with p not dividing t.

- Step case, exponent p: expanding binomially,
  X^p - Y^p = p Y^(p-1) t p^s + C(p,2) Y^(p-2) t^2 p^(2s) + ... ; the
  first term has valuation exactly s + 1 (p does not divide Y or t),
  the C(p,2) term has valuation 1 + 2s >= s + 2 (v_p(C(p,2)) = 1
  because p is odd and p > 2 divides p(p-1)/2 exactly once), and every
  later term has valuation >= 3s >= s + 2. So
  v_p(X^p - Y^p) = s + 1.
- Coprime case, exponent m' with p not dividing m':
  X^m' - Y^m' = (X - Y)(X^(m'-1) + X^(m'-2) Y + ... + Y^(m'-1)), and
  the second factor is congruent to m' Y^(m'-1) mod p (as X = Y mod p),
  which is nonzero mod p. So v_p(X^m' - Y^m') = s.
- Composition: write m = p^a m' with p not dividing m'. Iterating the
  step case a times up the tower X -> X^p -> X^(p^2) -> ... (each
  iterate again satisfies the step case's hypotheses with s increased
  by one) and finishing with the coprime case gives
  v_p(X^m - Y^m) = s + a = v_p(X - Y) + v_p(m). QED (ii).

**(iii)** Every prime q of D(g) divides |D(j)| for j = g, so its rank of
apparition e(q) is defined and divides g by (i); then (ii) at that rank
gives its exact valuation. Multiplying over the primes of D(g) exhausts
the factorization. QED.

## Remarks

1. **Per-level mass bound (the consumable form).** For e | g,
   v_p(g/e) <= log_p(g), so v_p(D(g)) <= v_p(D(e)) + log_p g. Since
   ln|D(g)| grows linearly in g along the ray, a fixed prime's share of
   ln|D(g)| at any single level is O(log g) * ln p — vanishing relative
   to the mass. Small primes cannot carry the mass of any single D(g).
2. **Summed lift is linear, not logarithmic.** Over levels g <= G with
   M := floor(G/e), the total valuation is exactly
   sum over g = e*m, m <= M of v_p(D(g)) = M * v_p(D(e)) +
   sum over m <= M of v_p(m) = M * v_p(D(e)) + (M - s_p(M))/(p - 1)
   (Legendre's formula; s_p is the base-p digit sum). A prior "O(log G)
   total lift" reading was wrong and is withdrawn; only the per-level
   bound of Remark 1 may be consumed as a smallness statement.
3. p = 2 never occurs (D(g) is odd by L73(i)), so "p odd" in LTE is
   automatic for this family; the mod-4 side condition of the even-p
   LTE variant is never needed.
