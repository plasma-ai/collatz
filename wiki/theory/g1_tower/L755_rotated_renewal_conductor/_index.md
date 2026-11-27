---
name: theory/g1_tower/L755_rotated_renewal_conductor
desc: |
  Rotated two-run words have a unique short-degree renewal row
  passing the weak cone and relative escape but requiring quadratic
  logarithmic height. A cheap period row survives on the same words.
tags: []
sources: []
id: L755
statement: |
  For every integer M>=64 put L=floor(5M/8), p=M-L, and choose
  coprime h,ell>=2 with h+ell=p as follows: h=(p-1)/2 when p
  is odd, h=p/2-1 when p=0 mod 4, and h=p/2-2 when p=2 mod 4;
  put ell=p-h. There is an explicitly constructed cyclic phase s
  of the repeating binary word 1^h 0^ell such that, for its first
  M coefficients c_0=1, c_(i+1)=2^(b_i)c_i and
  S_M=sum_(n=1)^(M-1)(2c_(n-1)-c_n)z^n, the rational solution
  space of V S_M-U=0 mod z^M, deg U<=L, deg V<p is
  one-dimensional. Its primitive integer generator (U,V), oriented
  by V(0)>0, has |V_j|<=2^j V(0). The associated integer pair
  P=V-U, Q=(1-2z)V is primitive and coprime, deg P=L,
  deg Q<=p, has QH_M-P=0 mod z^M, and obeys
  sum_(j>=1)|Q_j|7^(-j)<(4/5)Q(0) and
  |Q(q)|>N(Q)(2q)^M/(1-2q) for every 0<q<=1/4, where
  H_M=sum_(i<M)c_i z^i and N(Q)=sum_j |Q_j|2^(-j).
  Nevertheless D_*=(2^(h ell)-1)/[(2^h-1)(2^ell-1)] divides
  its nonzero coefficient P_L, so its joint height is greater
  than 2^(h ell-h-ell). On the same word the primitive period
  pair (A_s,1-2^h z^p), A_s=sum_(i<p)c_i z^i, has degrees
  at most p, height 2^h, and passes relative escape for every
  0<q<=1/4. Thus accepting the unique row with deg V<p merely
  because it passes the weak cone does not give the uniform
  height D^(M/4)exp(O(M)) at k=2^n, d=n+6, D=3^d,
  M=ceil(16k/d). Its quadratic logarithmic cost survives joint
  content, common monomial and common polynomial cancellation.
status: proved
tier: 0
lean: Collatz.L755.claim
depends_on: []
created: 2026-10-21T02:28:09Z
updated: 2026-11-05T19:35:16Z
---

# theory/g1_tower/L755_rotated_renewal_conductor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L755_rotated_renewal_conductor/_proof|_proof]]: A twisted coefficient rotation enforces the weak cone, while a
modular conductor survives primitive normalization and all factors.

***

**Conventions.** A word has M-1 transitions and M coefficients.
The phase s is constructed in the proof by rotating a polynomial
coefficient of maximal |V_j|2^(-j) to the constant position.
All rows and all coefficient prices are integral after joint content
is removed. The renewal variable is the original variable z.

**Scope.** The expensive row is a particular unique rational line,
defined by deg U<=L and deg V<p. The theorem does not give a lower
bound for every contact row, every cone row, or every relative row.
Its cheap period pair explicitly prevents those interpretations.
It is a failure of a proposed selector, not of the relative supplier
or of L527.

## Significance

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/_index|renewal
construction]] separates real feasibility from integer price.
The coefficient cone can hold with a fixed strict margin while
the selected primitive row has unaffordable height. A rule that
accepts its first geometrically successful row must therefore also
control its arithmetic price or continue to other contact rows.

The same word has an inexpensive relative row. Allowing one more
degree in the renewal denominator exposes that period model;
cancelling its common factor 1-2z recovers the cheap pair.
This is a repair for the stated family, not a uniform selection rule.

## How to verify

Read [_proof.md](_proof.md). It constructs the phase, proves the
one-dimensional contact line, the cone and relative bounds,
coprimality, and the conductor divisibility for the rotated word.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/renewal_selection/evidence/main.py
```

The finite checks reconstruct the rows at M=64,65,67,128,512 and
compare their cheap period replacements, including every branch
of the run-length definition. The unbounded conclusion is the
written argument, not extrapolation from these cases.

## Current standing

Proved, tier 0: an author-recorded argument by Plasma AI.
The declaration named in the `lean:` field, `Collatz.L755.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained, so the tier stays as recorded
(tier 0). The uniform affordable relative supplier and L527 remain
open.

## Roadmap

- [x] Exhibit geometrically successful primitive renewal rows whose
  quadratic logarithmic height defeats the proposed first-row rule.
- [x] Price a distinct successful row on the entire counterfamily.
- [ ] Construct an affordable signed selector for arbitrary words,
  controlling degree delay and integer height together.
