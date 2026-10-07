---
name: theory/g1_tower/L697_degree_one_mahler_pinch
desc: |
  L697 (the degree-one Mahler pinch): for
  H_g=x^2+2^g x^3+4^g H_g(x^2), the pair
  B=1-2^g x, A=x^2 has exact remainder order 5 and gives an
  elementary two-completion irrationality proof at q=(2/3)^D.  Its
  vanishing-to-denominator ratio is the ceiling 2, certified by 4>3.
  Author-recorded tier 0; no novelty or priority claim.
tags: []
sources: []
id: L697
statement: |
  LEMMA P1 (DEGREE-ONE MAHLER PINCH). Let integers `g,D >= 1` be
  fixed. Let `H_g in Z[[x]]` be the formal solution

      H_g(x) = x^2 + 2^g x^3 + 4^g H_g(x^2),

  and put `B(x)=1-2^g x`, `A(x)=x^2`, and
  `R(x)=B(x)H_g(x)-A(x)`. Then `R` has order exactly `5`, with
  leading coefficient `-2^(3g)`; every coefficient `r_j` for
  `j >= 5` satisfies `v_2(r_j) >= 3g`, with equality only for
  `j in {5,6}`. Consequently, for `q=(2/3)^D` and
  `q_n=q^(2^n)`,

      v_2(R(q_n)) = 3g + 5D 2^n                         (n >= 0).

  If `H_g(q)=a/b in Q_2`, then for every `n>=1` iteration of the
  functional equation and multiplication by the exact odd denominator
  `3^(5D 2^(n-1))` produce a nonzero integer `N_n` whose 2-adic
  valuation has exponential coefficient `10D 2^(n-1)` while its
  ordinary height has coefficient `5D 2^(n-1) log_2(3)`. This is
  impossible because `2>log_2(3)`, with exact certificate
  `2^10=1024>243=3^5`. Hence `H_g((2/3)^D)` is irrational in `Q_2`.

  The displayed pair has two-completion ratio `2`, the construction's
  ceiling; the ordinary-place estimate bounds only finite rational
  coefficients and never identifies a 2-adic series value with its
  real sum. The `+1` sign-site is the inhomogeneous polynomial
  `x^2+2^g x^3`: deleting it rebuilds `H_g=4^gH_g(x^2)`, whose only
  formal solution is zero, and the order-5 remainder predicate fails.
  This is an author-recorded tier-0 statement on its own chain and
  makes no novelty or priority assertion.
  [map: none consumed -- pure formal-series and two-completion lemma;
  the Collatz application uses the shortcut map T in L696]
status: proved
tier: 0
depends_on: []
created: 2026-07-31T23:25:09Z
updated: 2026-10-07T20:17:23Z
---

# theory/g1_tower/L697_degree_one_mahler_pinch

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L697_degree_one_mahler_pinch/_proof|_proof]]: Proof of L697: exact support of H_g, order-5 degree-one remainder,
unique-minimum 2-adic valuation, exact denominator clearing, and the
ordinary-height contradiction certified by 4>3.

[[theory/g1_tower/L697_degree_one_mahler_pinch/evidence/_index|evidence/]]: Deterministic exact-integer support for L697: the order-5
degree-one pair, exact denominator-degree ledger, ratio 2 and the
certificate 2^10>3^5, plus a rebuilt wrong-coefficient mutation.

***

## Significance

This is the optimal small auxiliary pair used by
[[theory/g1_tower/L696_doubling_ladder_mahler_class/_index|L696]] to turn the
doubled-pair schedule's one-variable Mahler collapse into irrationality of
its 2-adic seed.  It replaces the correct but tighter `[4/4]` first route:
the margin is `2-log_2(3)` rather than `18/11-log_2(3)`, and the certificate
is `4>3` rather than `2^18>3^11`.

## How to verify

The proof is `_proof.md`.  From this claim directory, run

```sh
python evidence/main.py evidence/output/report.json
```

The finite driver supports the exact algebra and denominator bookkeeping;
the quantified irrationality conclusion rests on the proof.

## Current standing

**Candidate proof awaiting adversarial audit**, author-recorded at tier 0 on
the digit-forcing door's own chain. No novelty or priority claim is made.
Prior-art relations for the whole W/P1/K/NT package are recorded in
[[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]]'s prior-art
section; this lemma's Pade-plus-two-completion scheme is standard at
instrument level (nearest: Bugeaud-Yao 2017, whose Remark after Theorem 3.1
reaches `q=2^D/3^D`, and the p-adic q-series literature), with no exact match
located for the order-5 pair and its certificate. The irrationality of
`H_g(q)` itself is, on L699's reading (claims checked, proofs not verified), a
weak special case of the Wang-Xu (2006) p-adic transcendence theorem, which
with the Mahler rational/transcendental dichotomy covers the value at `q` of
every nonrational member of THEOREM NT's genre, `H_g` among them.

## Roadmap

- [x] Statement, self-contained proof, and deterministic evidence drafted from
  the door's filed LEMMA P1 package.
- [ ] Independent fresh-context adversarial verification in the staged Mahler
  batch.

**Next:**

1. Refute or confirm the exact denominator exponent and ordinary/2-adic place
   separation in the staged verification pass.
2. On survival, consume this row from L696 at the tier then held.
