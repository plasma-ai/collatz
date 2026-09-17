---
name: theory/g0_cycles/L76_ray_padic_rigidity
desc: |
  L76 (ray p-adic rigidity): along any ray g -> D(g) = 2^(g nh) -
  3^(g kh) (coprime direction), a fixed prime p appears exactly at the
  multiples of its rank of apparition e = ord_p(2^nh 3^-kh), with
  v_p(D(g)) = v_p(D(e)) + v_p(g/e) (lifting the exponent). Per-prime
  behavior along rays is fully rigid; small primes cannot carry any
  single D(g)'s mass. Sign-blind input. Proved; map: cycle-equation
  side.
tags: []
sources: []
id: L76
statement: |
  Fix a reduced direction (nh, kh) (coprime, nh, kh >= 1), write
  D(g) := 2^(g nh) - 3^(g kh), and fix a prime p dividing |D(g0)| for
  some g0 >= 1. Define the rank of apparition
  e := min{j >= 1 : p | D(j)}. Then: (i) p does not divide 6, and with
  r := 2^nh 3^(-kh) in F_p^*: e = ord_p(r), and for every g >= 1,
  p | D(g) iff e | g; (ii) for every g with e | g,
  v_p(D(g)) = v_p(D(e)) + v_p(g/e) (lifting the exponent; proof
  recapped inline) — the valuation is constant along the ray off the
  p-divisible sublevels and grows only logarithmically in g on them;
  (iii) every prime of D(g) has its rank of apparition dividing g, and
  its exact valuation is given by (ii): the factorization of D(g) is
  exhausted by the levels e | g. Statements are about |D(g)| and hold
  for either sign. [map: cycle-equation side -- pure arithmetic, no
  dynamical map enters; consumers reach cycles through the cycle
  equation x_min * D = rho, named per part.]
status: proved
tier: 1
depends_on: [L73]
created: 2026-07-23T16:35:30Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L76_ray_padic_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L76_ray_padic_rigidity/_proof|_proof]]: Proof of L76 (ray p-adic rigidity): the apparition set is the order
of 2^nh 3^-kh via L73's lattice criterion, and the valuation formula
is the lifting-the-exponent lemma for odd primes, recapped inline.

[[theory/g0_cycles/L76_ray_padic_rigidity/evidence/_index|evidence/]]: Machine evidence for L76: apparition sets, rank = order of
2^nh 3^-kh, LTE valuations, the per-level mass bound, and the exact
summed-lift (digit-sum) identity, verified on every prime of seven
rays (both signs) with complete factorizations, exact arithmetic.

***

**Significance.** Companion to [[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]]:
together they organize the complete factorization of D = 2^n - 3^k along
any ray. New (ray-primitive) primes p = 1 (mod e) enter at each level
e >= 2 (L75), and every prime, once entered at its rank of apparition e,
recurs exactly on the multiples of e with valuation frozen at v_p(D(e))
except for the +v_p(g/e) lift (this claim). Nothing about D(g)'s
factorization is free to move: per-prime behavior along rays is
completely rigid.

**The consumable mass bound (per level).** At any single level g,
v_p(D(g)) <= v_p(D(e)) + log_p g, so a fixed prime's contribution to
ln|D(g)| — which grows linearly in g along the ray — is O(log g) * ln p:
small primes cannot carry the mass of ANY single D(g). The mass must flow
to new primes as g grows.

**A withdrawn overclaim, kept on the record.** The SUMMED lift along a
ray is linear, not logarithmic: with M := floor(G/e), the total valuation
over levels g <= G is exactly M * v_p(D(e)) + (M - s_p(M))/(p - 1), where
s_p is the base-p digit sum (each level g = e*m contributes v_p(m), and
the sum of v_p over m <= M is Legendre's formula). An earlier reading
that the total lift term is O(log G) is false and was withdrawn; the
correct per-level bound above is the form safe to consume. The evidence
re-checks the exact summed identity.

**Sign discipline.** Sign-blind by design: all statements are about
|D(g)| and hold on both sides of the sign. Input only; no exclusion is
fed. The sign enters only through which side of the window a ray
direction sits (L75, parts (o) and (v)).

**How to verify.** [_proof.md](_proof.md) reduces (i) to the lattice
membership criterion of
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]] and proves (ii) by
the lifting-the-exponent lemma, recapped inline rather than cited blind.
`evidence/main.py` verifies apparition sets (p | D(g) iff e | g), the
valuation formula on every (p, g) pair of seven rays (both signs), the
per-level bound, and the exact summed-lift identity including the
digit-sum term.

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green. Holding at tier 1: an
independent fresh-context refutation review — factorization-free
valuation certification over 6016 cells (26 primes to 10007, deep
sublevels to p^3) with the p = 2 trap excluded structurally — failed
to refute the claim. The quantitative
"mass flows to new primes" counting consequences are developed in L79
(per-prime window collinearity) and L80 (ray primitive-part
effectivity), not here. No record of that verification (revision, scope,
verdict) is retained in this repository; the tier rests on this card's
assertion until a record is filed under `evidence/verify/` or the tier is
revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the divisor-lattice wall: complete p-adic rigidity along rays
-- apparition ranks and the lifting-the-exponent law the band's counting
consumes]].

## Roadmap

Closed — nothing open; per-prime behavior along rays is completely
rigid, and the quantitative counting consequences live downstream (L79,
L80), not here.

- [x] Proved by the lattice criterion of L73 plus lifting-the-exponent,
  recapped inline; machine evidence green on every prime of seven rays,
  both signs.
- [x] Holding at tier 1: an independent fresh-context refutation
  review (factorization-free certification over 6016 cells, the
  p = 2 trap excluded structurally) failed to refute.
- [x] The withdrawn summed-lift overclaim is carried in corrected form:
  the per-level bound is the form safe to consume, and the exact summed
  identity is machine-checked.
