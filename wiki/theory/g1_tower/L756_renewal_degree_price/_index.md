---
name: theory/g1_tower/L756_renewal_degree_price
desc: |
  Arbitrary binary windows have affordable renewal rows after
  O(M/d) extra denominator degrees. Two-run words require
  Omega(M/d) such degrees, even after all allowed cancellations.
tags: []
sources: []
id: L756
statement: |
  For every integer M>=64 put L=floor(5M/8), r=M-L-1, c_0=1,
  c_(i+1)=2^(b_i)c_i for arbitrary b_i in {0,1}, and
  S_M=sum_(i=1)^(M-1)(2c_(i-1)-c_i)z^i.
  If s is a nonnegative integer and R=r+s<=L-1, put u=R+1.
  For every integer H>=1
  with H^(s+1)>(2u)^r 2^[r(r-1)/2], there is a nonzero integer
  renewal row V S_M-U=0 mod z^M with deg U<=L, deg V<=R.
  Its associated contact pair P=V-U, Q=(1-2z)V has joint
  coefficient height at most (u+1)c_(L+1)H.
  At k=2^n, d=n+6, M=ceil(16k/d), s=ceil(M/d),
  at all sufficiently late n this gives
  log_2 height(P,Q)<=9Md/128+O(M), uniformly in the word.
  It does not assert relative escape for this row.
  Conversely let h be the largest odd integer at most r/2,
  let t>=4 be a power of two with t<=h and p=2h+t<=L-1,
  and put ell=h+t. For every cyclic phase of the repeated word
  1^h 0^ell, for every 0<=v<L each nonzero integer contact pair
  of order K=M-v and degree at most m=L-v that does not share
  the period rational function has final primitive height C satisfying
  log_2 C>(h^2-h)/t-h-2-log_2(p+2), even after arbitrary common
  polynomial cancellation with its contact loss. In particular
  this applies to every renewal row with denominator degree
  below both m and p. Taking t to be
  the largest power of two at most M/(64d) forces every row
  below renewal degree p to exceed D^(M/4)exp(cM), D=3^d,
  for every fixed c at all sufficiently late scales. Every
  affordable original contact pair then shares the period
  function; at order M their coefficient span has dimension
  exactly L-p+1. Thus an affordable renewal selector can require at least
  M/(128d)-3 extra degrees beyond r. On the same windows the
  period renewal denominator of degree p gives, after cancelling
  1-2z, a primitive pair of height 2^h and relative escape for
  every 0<q<=1/4. The lower bound therefore rejects bounded
  retries and does not obstruct the full relative supplier.
status: proved
tier: 0
lean: Collatz.L756.claim
depends_on: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# theory/g1_tower/L756_renewal_degree_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L756_renewal_degree_price/_proof|_proof]]: Row-wise integer counting supplies the upper price. A binomial
resultant gives a matching-order lower delay for two-run words,
uniformly over valuations and common-factor removals.

***

**Conventions.** The height is the maximum absolute coefficient of
both integer entries after joint content is removed. A common
monomial loses its exact order of contact; a factor with nonzero
constant term loses no contact. The upper bound supplies a short
row, not a cone row or a nonzero evaluation certificate.

**Scope.** The lower bound covers every cyclic phase and every
allowed initial valuation for the stated periodic words. It limits
the renewal denominator degree before the known factor 1-2z is
removed. The cheap period pair fits the original degree cap.
No arbitrary-word relative supplier or positive-realizer exclusion
is proved.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/_index|signed
renewal construction]] has an arithmetic delay of order M/d:
that order suffices to find a short row for every word and is
necessary on an explicit family. A bounded number of retries
cannot repair every expensive first row. The remaining selection
must obtain real escape and this integer price on the same row.

The fixed strict cone of
[[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755]]
does not provide that simultaneous control. This result extends
the conductor method to a whole interval of denominator degrees;
it is a related obstruction, not a separate method for L527.

## How to verify

Read [_proof.md](_proof.md). The upper bound is an integer
pigeonhole construction. The lower bound evaluates the periodic
determinant modulo a conductor and uses an irreducible binomial
resultant, retaining every cancellation's degree and contact.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence/main.py
```

The directed finite cases test the modular root, determinant,
resultant and cheap replacement. Their full words and rows are
specified by formulas in the entry point. The unbounded lower and
upper bounds are the written argument, not a finite census.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L756.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins are retained, and no independent whole-statement
fidelity audit is retained, so the tier stays as recorded.
No independent verification is asserted.
The uniform affordable relative supplier and L527 remain open.

## Roadmap

- [x] Recover an affordable renewal row within O(M/d) extra degrees.
- [x] Prove that bounded retries cannot uniformly recover that price,
  including after monomial and polynomial cancellation.
- [ ] Select a row with both affordable height and relative escape
  for every arbitrary choice word within the full degree allowance.
