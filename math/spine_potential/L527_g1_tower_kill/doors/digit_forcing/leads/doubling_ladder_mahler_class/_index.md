---
name: spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class
desc: |
  Candidate sub-critical digit-forcing family, two-parameter.  For all
  D, g >= 1, the doubled-pair word W_{D,g} = product_m (1^(D2^m)0^g)^2
  satisfies H1 (TENDING) and DIV*, has deficit delta -> +infinity, and
  its seed collapses to the single Mahler value
  nu = -2^(-g) - (1-2^(-g))H_g(q)/q^2, q = (2/3)^D, where
  H_g = x^2 + 2^g x^3 + 4^g H_g(x^2).  The optimal degree-1 pinch
  (LEMMA P1: remainder order 5 against cleared denominator degree 5/2,
  ratio 2 = the ceiling, certificate 4 > 3) gives a self-contained
  candidate proof that the seed is irrational and has unbounded binary
  support; the order-9 [4/4] pair with 3^11 < 2^18 is the recorded
  first route.  PROPOSITION K: pair-multiplicity k >= 2 is exactly the
  sub-criticality threshold (3^k > 2^{k+1}).  Tier 0, author-recorded,
  awaiting independent fresh-context audit; no novelty claim.
tags: []
sources: []
status: open
created: 2026-07-31T21:55:48Z
updated: 2026-07-31T21:56:52Z
---

# spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/audit|audit]]: Refutation-first author audit of the doubled-pair candidate: the
p-adic/real-value fallacy found and excluded, denominator clearing,
valuation and height legs, H1 quantifiers, sub-criticality, and the
sign-site mutation controls.

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/derivation|derivation]]: The full derivation: W_D membership (H1 TENDING, DIV*,
sub-criticality), the one-value Mahler collapse, the [4/4] Pade
irrationality lemma (first route), then LEMMA P1 (the optimal
degree-1 pinch), THEOREM W (the widened class W_{D,g}), and
PROPOSITION K (the pair-multiplicity threshold 3^k > 2^{k+1}).

[[spine_potential/L527_g1_tower_kill/doors/digit_forcing/leads/doubling_ladder_mahler_class/evidence/_index|evidence/]]: Exact stdlib-only support for the doubled-pair candidate: main.py
covers the W_D spine (five-way seed collapse at 1536 bits,
positionwise H1 inventory, exact deficit and DIV* data, formal Pade
and denominator/valuation checks, the integer height certificate,
and four rebuilt mutation controls); widened.py covers the
W_{D,g}/P1/K legs (general-gap seed identity, P1's exact remainder
valuations, the multiplicity threshold).

***

**Status: open lead (tier 0 throughout; candidate proof awaiting independent
adversarial audit).**  This is not a claim of record and makes no novelty or
priority assertion.

## Candidate theorem

For all integers `D >= 1`, `g >= 1`, define

    W_{D,g} = (1^D 0^g)(1^D 0^g)(1^(2D) 0^g)(1^(2D) 0^g)
              (1^(4D) 0^g)(1^(4D) 0^g) ... .

> **Doubled-pair theorem (candidate; THEOREM W in `derivation.md`).**
> `W_{D,g}` is aperiodic, satisfies positional H1 and DIV*, lies in the
> sub-critical region of the bridge lead (`delta -> +infinity` on every
> cofinal all-one window), and has irrational 2-adic seed.  Therefore
> `nu(W_{D,g})` has infinitely many nonzero binary digits and
> `beta(N) -> infinity`.

This is full-strength geography for the digit-forcing door: it is disjoint
from THEOREM R2's banked super-critical wedge and inhabits the region where
THEOREM N1's entire Archimedean prefix channel is eventually vacuous.
PROPOSITION K places it minimally: repeating each run `k` times per level is
sub-critical iff `3^k > 2^{k+1}`, i.e. iff `k >= 2` — the single-run
geometric ladder is super-critical and already banked (THEOREM R2), so the
pair is the cheapest device that reaches bar ground.

## Exact membership

Put `d_m=D2^m`.  The two starts of pair `m` are

    p_m  = 2D(2^m-1)+2mg,
    p'_m = p_m+d_m+g.

Their L577 anchor scores satisfy `s_m-s_(m+1)=d_m+4g` and
`s_(m+1)-t_m=d_m-2g`.  Once `d_m>2g`, the eventual pd times are exactly
`p_m+j` with `0 <= j < d_m`, `5j <= d_m+4g`, and their depths are at least
`(4d_m-4g)/5 -> infinity`.  Equivalently the clearance at the first anchor is
`4d_m-4g -> infinity`.  This is H1 in the TENDING form of L577 (tier 1, read
live), not a merely-unbounded weakening.

Writing `lambda=log_2(3)`, the exact certificate `3^12>2^19` gives

    delta_hat(p_m,d_m)  >= d_m/6 - 7D/6 - 2mg - 1,
    delta_hat(p'_m,d_m) >= 3d_m/4 - 7D/6 - (2m+1)g - 1.

Both tend to positive infinity (`d_m` exponential in `m`, `mg` linear); an
all-one subwindow has an even larger lower bound.  Since the bridge has
`delta>=delta_hat`, the family is sub-critical for every fixed `g`.  Its zero
count is `O(log N)`, so `O_N=N-O(log N)` and `3^O_N/2^N -> infinity`, giving
DIV*.  Infinite zeros plus unbounded one-runs rule out eventual periodicity.

It is not a fixed-`q` theta ladder in disguise.  For successive zero terms
`E_(i+1)/E_i=2^g(2/3)^(d_(i+1))`, and the exponent pattern
`D,2D,2D,4D` has an equality followed by a strict change.  A form
`rho*sigma^i` would make that equality force `sigma=1` and hence make the
next quotient equal as well.  The corpus's boundary reading concurs:
`leads/theta_reach_boundary` reaches exactly the eventually quasi-affine
block schedules, and the doubling schedule is not quasi-affine.

## One-value doubling collapse

Let

    F_g(x) = sum_(m>=0) 4^(gm) x^(2^m),       q=(2/3)^D.

Block telescoping of L601's seed series (L601 tier 0, consumed only at that
standing) through the general-gap identity
`nu(w) = -1 - sum_i (2^(g_i)-1) 2^(z_i) 3^(-S_i)` gives

    nu(W_{D,g}) = -1 - (2^g-1) q^(-2) (F_g(q^3)+2^g F_g(q^4)).

The functional equation `F_g(x)=x+4^g F_g(x^2)` spends the two points.  With

    H_g(x)=F_g(x^2)+2^g F_g(x^3),

one obtains the new carrying identity

    H_g(x)=x^2+2^g x^3+4^g H_g(x^2),
    nu(W_{D,g})=-2^(-g)-(1-2^(-g))H_g(q)/q^2.            (1)

Thus the plan's weighted two-point independence problem is unnecessary:
the schedule's multiplicative relation collapses the exact Collatz linear
combination to one Mahler value.

*Caution on reading the collapsed identity termwise (at `g=1`,
`nu = -1/2 - H(q)/(2q^2)`):* `v_2(H(q)) = 2D` exactly, so each of `-1/2` and
`H(q)/(2q^2)` has valuation `-1` and only their sum lies in `Z_2`; the
integral form is `nu = -(q^2+H(q))·3^(2D)/2^(2D+1)`, with
`v_2(q^2+H(q)) = 2D+1`.  Termwise division hits a spurious divisibility
failure; the evidence drivers use the integral form.

## Specialized 2-adic irrationality lemma

The headline instrument is **LEMMA P1** (`derivation.md` §6), the optimal
degree-1 pinch:

    B = 1 - 2^g x,   A = x^2,
    R = B H_g - A = -2^(3g) x^5 + O(x^6),

with `v_2(R(q_n)) = 3g + 5D2^n` exactly for every `n >= 0`.  Under
rationality of `H_g(q)` in `Q_2`, clearing the exact denominator
`3^(5D2^(n-1))` produces nonzero integers whose 2-adic valuation grows with
coefficient `10·2^(-1) = 5` per `D2^n` against ordinary height coefficient
`(5/2)log_2(3)`; the two-completion ratio is `2`, the construction's ceiling,
and the certificate is `4 > 3`.  The elementary inequality `v_2(N)<=log_2|N|`
is contradicted.

The recorded first route is the `[4/4]` pair (`derivation.md` §3):
`B=5+4x-6x^2-4x^3-8x^4`, `A=5x^2+14x^3+22x^4`,
`BH-A=32x^9+O(x^10)`, cleared denominator degree `11/2`, certificate
`3^11=177147 < 262144=2^18` — correct, 8.1x tighter against
`log_2 3 < 485/306`, and the reason the optimum was worth finding.

No published Mahler-value theorem is consumed.  The ordinary-place bound
uses only the finite rational coefficients of the constructed integer form;
it does **not** identify a p-adic series value with its real sum.
Consequently `H_g(q)` and, by (1), `nu(W_{D,g})` are irrational.

## Lens and sign-site

**Completion pair:** the 2-adic order of the Pade remainder against the
ordinary height of the same cleared integer form.  **Transfer identity:**
L601's seed series, followed by the doubling-collapse identity (1).
**Sign-site:** the `+1` carry becomes the inhomogeneous polynomial
`x^2+2^g x^3` in the Mahler equation.  Deleting the `+1` rebuilds the carry
as zero and the equation as `H_g=4^g H_g(x^2)`, whose only formal solution is
zero (coefficient descent on `v_2(k)`); the order-5 remainder predicate
fails.  The evidence driver rebuilds and names this failure rather than
changing an expected output in place.

This mechanism uses no class-wide re-anchor size estimate, no
measure-to-pointwise step, and no residual seed-supply count.  Its height is
construction-owned: the strict comparison is `2>log_2(3)` (first route:
`18>11log_2(3)`), not N1's prefix deficit (which is positive and vacuous on
this family).

## Machine evidence

`evidence/main.py REPORT` (the `W_D` spine) takes its report destination
explicitly (default `output/report.json` beside itself) and uses only
arbitrary-precision integers and modular inverses.  The acceptance run at
1536 bits carries sixteen exit-determining checks and four mutation families.
`evidence/widened.py REPORT` carries the thirteen `W_{D,g}`/P1/K checks,
including the general-gap seed identity, P1's exact remainder valuations at
every `t >= 1`, and the `3^k > 2^{k+1}` threshold.  Each report's exact
finite scope is stated in its JSON; the quantified theorems rest on the
derivation, not on extrapolation.

## Literature and novelty

Nishioka's *Mahler Functions and Transcendence* (LNM 1631) and her 1996
Tohoku paper are the general reference frame.  Modern several-variable work
records both the Loxton--van der Poorten lineage and a flaw in the old general
1982 argument.  No theorem from that line is imported because the exact
Collatz combination collapses to one variable and the proof above is
self-contained.  Searches found no exact match for the displayed functional
equation; that does not establish novelty.  Novelty remains unresolved and no
claim is made.

## Failed approaches and obstruction

- **Naive equal-depth truncation of the two F-values.** Its raw valuation to
  denominator ratio is `4/3<log_2(3)`; it cannot close.  The obstruction is
  real but belongs to the uncollapsed presentation.
- **Weighted two-point Hermite--Pade.** Not needed: the exact coefficient
  combination is itself the one-variable function `H_g`.  Funding multivariate
  independence here would be a rename of an algebraic simplification.
- **Bounding a p-adic rational tail by the real analytic tail.** Invalid:
  equality at the 2-adic place does not identify the real sum.  The retained
  integer-form height bound avoids this fallacy.

## Posed sub-problem

Fresh-context, non-author verification of the whole candidate package
(`W_{D,g}`, LEMMA P1, THEOREM W, PROPOSITION K), with priority on the
real/p-adic separation in the height bound, the exact cleared exponents
`5D2^(n-1)` (P1) and `11D2^(n-1)` (first route), and P1's remainder-support
argument.  On survival, the package should graduate to a claim of record
before external consumption.  Until then it is author-chain tier-0 ground
only.
