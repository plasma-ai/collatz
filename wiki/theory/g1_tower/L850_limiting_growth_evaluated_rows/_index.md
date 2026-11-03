---
name: theory/g1_tower/L850_limiting_growth_evaluated_rows
desc: |
  A DIV* word with a limiting logarithmic growth rate has integral
  chronological contact rows with a nonzero evaluated pair and a
  positive height margin. Odd content pays common-root removal.
  Literal seed equality remains a separate obligation.
tags: []
sources: []
id: L850
statement: |
  Let epsilon be an infinite binary word. Put X_0=1 and
  X_(n+1)=(3X_n+1)/2 if epsilon_n=1, and X_(n+1)=X_n/2 otherwise.
  Suppose X_n tends to infinity and d=lim_(n to infinity)
  log_2(X_n)/n exists. Write O_b=sum_(i<b)epsilon_i and
  F_N(z)=sum_(i<N)epsilon_i z^i/3^(O_(i+1)). For every eta>0
  and every sufficiently large integer N there are an integer
  1<=u<N with u<=(1/2+eta)N and nonzero W in Z^u such that
  Q(z)=sum_(b=1)^u 3^(O_b)W_b z^(u-b) and
  P(z)=trunc_(degree<u)[Q(z)F_N(z)] are integral polynomials,
  Q is nonzero, QF_N-P is divisible by z^N in Q[z], and
  (P(2),Q(2)) is not (0,0). The same row satisfies
  max(||P||_infinity,||Q||_infinity)<=2^(5N/6) and
  2^u sum_(b=1)^u |W_b|X_b<=2^(11N/12).
  More precisely, rows can be chosen with price at most
  2^[gamma(d)N+o(N)], where gamma(d)=(1/2)log_2(2^(1+d)+1/2).
  In particular, if d=0 their price is at most 2^(2N/3)
  for all sufficiently large N. No nonvanishing of
  cP(2)+aQ(2) for a fixed rational literal seed a/c is asserted.
status: proved
tier: 0
lean: Collatz.L850.claim
depends_on: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T02:58:03Z
---

# theory/g1_tower/L850_limiting_growth_evaluated_rows

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L850_limiting_growth_evaluated_rows/_proof|_proof]]: A chronological cube gives subexponential weights at half order.
Common-root division retains a power of three determined by the
minimum odd count of a moving interval. Its weighted price is
absorbed uniformly over every possible root multiplicity.

[[theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence/_index|evidence/]]: Exact chronological root-removal checks over 768 mixed-word rows,
including odd content, weighted cost, coefficient height, contact,
and a failing extra-factor-of-three mutation.

***

**Area frame.** [[theory/g1_tower/_index|The tower-horn chapter]]
studies exclusion of integer realizers. This result supplies evaluated
nonvanishing for a chronological approximation construction, under a
limiting-growth hypothesis.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/chronological_contact/_index|chronological
interface]] retains every ordered parity letter. The proof supplies
small rows directly, then removes their common root at 2 together
with a proved power of three. Coefficient height, integer weights,
formal contact and weighted height hold for the resulting row.

This complements [[theory/g1_tower/L849_chronological_height_supplier/_index|L849]],
which needs no limiting growth rate but permits a zero evaluated pair.
Neither claim supplies literal nonvanishing. Under a fixed rational
literal seed a/c, c>0 odd, the rows here eventually satisfy
cP(2)+aQ(2)=0. Since their evaluated pair is nonzero, Q(2) is then
nonzero and -P(2)/Q(2)=a/c. For a positive seed the two values have
opposite signs. Excluding that equality is still required for
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]].

Every choice sequence in the logarithmic-depth family
`d_j=floor(log_2(j+1))+6`,
`g_j=floor((log_2(3)-1)d_j)-epsilon_j`, epsilon_j in {1,2},
has DIV* and growth rate zero. The elementary bounds proving this
specialization are included in the proof. Thus arbitrary choices are
covered by the evaluated-pair conclusion, without an assertion of
irrationality or realizer exclusion.

## How to verify

Read [_proof.md](_proof.md), including the odd-content divisibility,
the uniform error in the growth profile, and the distinction between
the evaluated pair and the literal seed form.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L850_limiting_growth_evaluated_rows/evidence/main.py
```

The exact finite checks test common-root removal, integer weights,
coefficient height, contact and the weighted estimate. They do not
replace the asymptotic argument.

## Current standing

Proved, tier 0: an author-recorded elementary argument by Plasma AI.
The retained checks are author evidence. The declaration named in the
`lean:` field, `Collatz.L850.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, so the tier stays as
recorded (tier 0). No whole-target conclusion is asserted.

## Roadmap

- [x] Pay common-root removal under a limiting growth rate.
- [x] Obtain a nonzero evaluated pair at the same contact order.
- [ ] Escape the fixed literal seed line at the supplied price.
- [ ] Extend the evaluated-pair supplier to all DIV*/TENDING words.
