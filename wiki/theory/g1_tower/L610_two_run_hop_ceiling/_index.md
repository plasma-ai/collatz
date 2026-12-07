---
name: theory/g1_tower/L610_two_run_hop_ceiling
desc: |
  L610 (the two-run bounded-bank hop ceiling, displayed): every anchor
  hop with both endpoint mantissas <= M has bank length
  d <= 9.4e13·ln max(M,2) for M <= 10^100, and d <= Psi_0(M) with no
  range restriction — a displayed effective form of L580(a)'s
  bounded-endpoint face, gap hypothesis deleted, L591-consuming
  displays explicitly conditional on repaired L591(A.4)/(C.2)/(C.3);
  plus the kappa = 1 single-sided source-bank floor and the C→T
  value-transfer lemma behind T-side L29(i) uses. Map: T.
tags: []
sources: []
id: L610
statement: |
  Throughout `log` is the real natural logarithm, `lambda_M = log max(M,2)`,
  and the constants are L591's own, source-literal:

      C_A = 24*(7/5)*30^6*3^{9/2},   K = C_A log 3 log 2,
      A_2 = 48 log 3 / (log 2)^4,    delta = log log 2 + 2/5,
      P(t) = max{log(t/log 2 + 1/log 3) + delta, 10}.

  ## 0. The two-run collapse (the mechanism, not yet a bound)

  Take one L379 anchor hop on the plus lane: source anchor `x = 2^d m - 1`
  (`d = v_2(x+1) >= 1`, `m` odd), landing anchor `x' = 2^{d'} m' - 1`, gap
  `g = v_2(3^d m - 1) >= 1`, and THEOREM U's identity

      m' 2^{d'+g} = 3^d m + (2^g - 1),      A := d' + g.            (0.1)

  Two consequences, both exact.  First the archimedean display: with
  `f = m' 2^A / (3^d m) = 1 + (2^g - 1)/(3^d m)`,

      0 < A log 2 - d log 3 - log(m/m') = log f < 2^g / (3^d m),     (0.2)

  and `2^g - 1 < 3^d m` gives `f < 2`, hence `log f < log 2`.  Second the
  bit identity: `3^d m = (m'-1) 2^{d'+g} + (2^{d'}-1) 2^g + 1`, whose three
  blocks occupy disjoint bit ranges, so the ordinary binary expansion of
  `3^d m` is exactly

      [bits(m'-1)] [1^{d'}] [0^{g-1}] [1],                          (0.3)

  with at most `floor(log_2 m') + 4` maximal runs.  The `+1` sign-site is the
  positive Mersenne carry: it makes (0.2) strictly positive and supplies the
  final low bit of (0.3).  (0.3), not any slogan about "forbidding a third
  long run", is what carries the run bound.

  A bounded-bank hop is one with `m <= M` and `m' <= M`.  Then (0.2) is a
  three-term linear form in `log 3, log 2, log(m'/m)` of bounded height, and
  the carry exponent `g` is a demanded 2-adic valuation of `3^d m - 1`: the
  ones-run of (0.3) is priced archimedean, the zeros-run 2-adic.  Closing the
  two prices against each other is the whole content below.

  ## 1. The uniform carry cap

  For every source `m <= M`,

      g <= G_M(d) := max{ A_2 lambda_M P(d)^2,
                          2 + log(d + lambda_M/log 3)/log 2 }.       (1.1)

  The first branch is L591(C.2), weakened uniformly by `log H_m >= log 2`
  inside its bracket and `log H_m <= lambda_M` in its prefactor; the second is
  the dependent face `m = 3^r`, where L591(C.3) gives `g <= 2 + log_2(d+r)`
  and `r <= lambda_M/log 3`.  Also, from (0.1), `2^g < 3^d m`, so with
  `log_2 3 < 8/5`,

      max(d, A) < B_M(d) := 2d + 2 + lambda_M/log 2.                 (1.2)

  ## 2. The envelope

  Put

      R_M(t) := G_M(t) log 2
                + max{ K lambda_M (1 + log(2t + 2 + lambda_M/log 2)),
                       log(360/log 2) + (133/10) log t }.            (2.1)

  **Lemma (the two-sided pinch).** Every bounded-bank hop satisfies
  `d log 3 < R_M(d)`.

  *Proof.* Let `h = gcd(m,m')`, `a = m/h`, `b = m'/h` — coprime, odd, both
  `<= M`; `h | 2^g - 1` by reducing (0.1) mod `h`, so the reduced equation is
  integral, and the reduced endpoints are `P_M`-smooth for
  `P_M = max(3, largest prime <= M)` simply because both are `<= M`.  No local
  cofactor-conditioning claim is made anywhere.

  If `a != b`, then `-log f = d log 3 - A log 2 - log(b/a)` is exactly
  L591(A.4)'s form, with height `H(a,b) <= lambda_M` and coefficient
  parameter `max(d,A) < B_M(d)` by (1.2).  (A.4) gives
  `log f > exp{-K lambda_M log(e B_M(d))}`; combining with (0.2) and
  `log m >= 0`,

      d log 3 < g log 2 + K lambda_M log(e B_M(d)).                  (2.2)

  If `a = b` then `m = m'` and `log f = log 2 |A - d log_2 3|`, so L328
  (EIM(14.3, 360, 1), tier 1 — read live) gives
  `log f > log 2 / (360 d^{133/10})`, and with (0.2)

      d log 3 < g log 2 + log(360/log 2) + (133/10) log d.           (2.3)

  Either way, substituting (1.1) gives `d log 3 < R_M(d)`. ∎

  ## 3. The displayed ceiling

  **(a) Universal closed form.** With `W = A_2 log 2 + K` and
  `c_M = 2 lambda_M W / log 3`, every bounded-bank hop satisfies

      d <= Psi_0(M) := floor( 4 c_M (11 + log lambda_M + log c_M)^2 ).  (3.1)

  *Proof.* Four elementary envelope steps, each certified exactly in the
  evidence: `2t+2+lambda/log 2 <= 8 t lambda` for `t >= 1, lambda >= log 2`
  (reduces to `8 log 2 - 2 > 3`); `t/log 2 + 1/log 3 <= e t`;
  `1 + lambda/log 3 <= 3 lambda`; and the L328 face is dominated by `20 S`
  where `S := 11 + log lambda_M + log t`.  They turn the Lemma into
  `t log 3 < (A_2 lambda_M log 2 + 1 + K lambda_M) S^2 <= 2 lambda_M W S^2`,
  i.e. `t < c_M (A + log t)^2` with `A = 11 + log lambda_M >= 10`.  The
  fixpoint lemma — for `A >= 10`, `c >= e^{11}`, `t < c(A+log t)^2` implies
  `t < 4c(A + log c)^2`, because `u/(A+log u)^2` is increasing where
  `A + log u > 2` and `v >= log 4 + 2 log v` at `v = A + log c >= 21` — gives
  (3.1). ∎

  `Psi_0(M) = O(lambda_M (log lambda_M)^2)` explicitly.  Nothing here is a
  search: (3.1) is printed.

  **(b) The linear form, on an explicit range.** For every `M <= 10^100`,

      d <= 9.4 * 10^13 * lambda_M.                                   (3.2)

  *Proof.* Divide (2.1) by `lambda_M`.  The pieces increasing in `lambda_M`
  are bounded at `lambda_M = log 10^100`, the pieces decreasing in
  `lambda_M` at `lambda_M = log 2` (the decreasing-piece shape
  `[c + 14.3 log lambda]/lambda` needs `c >= 20`, certified); one exact
  rational comparison then bounds `R_M(t)/lambda_M` at `t = gamma lambda_M`
  for every conductor in the range at once — no per-`M` search.  A second
  comparison certifies the slope: the envelope's upper right derivative at
  `t >= gamma lambda_M` is at most
  `2 A_2 log2 P(gamma lambda_M)/gamma + (143/10)/(gamma lambda_M) + K/gamma
  < log 3` (each summand decreasing in `t`, so its value at
  `t = gamma lambda_M` dominates), and the mean-value inequality extends
  the pinch's failure from `t = gamma lambda_M` to every `t` above it.
  Both comparisons are in the evidence, together with the fact that the
  same point comparison FAILS at `7.5 * 10^13` (and the envelope directly
  permits a `t` above the `7.5 * 10^13` line at `M = 3`), so this envelope
  cannot give a linear coefficient below `7.5 * 10^13`; the point
  comparison first closes at `9.4 * 10^13` on the `5*10^11` grid it was
  located on (computed, not gated). ∎

  **(c) Monotone refinement (sharp).** `R_M` is nondecreasing, so
  `d <= Psi_k` implies `d <= Psi_{k+1} := R_M(Psi_k)/log 3`.  Seeded at
  (3.1) this approaches the envelope's own crossover — the largest `t` with
  `t log 3 < R_M(t)` — from above, ending within a factor 2 of it after at
  most eight rounds at every tested conductor from `M = 1` to
  `M = 10^100` (the gated bound; the computed ratios are below
  `1 + 10^{-11}`).  Every stage is a theorem; no dovetailing and no
  equality-decision assumption enter.

  ## 4. The orbit consequence

  The source anchor of a hop is `x = 2^d m - 1`, determined by `(d,m)`.  On a
  divergent positive shortcut-T orbit the anchor values are pairwise
  distinct: the T-orbit is a subsequence of the charter-map orbit at
  strictly increasing indices, unboundedness transfers both ways, and
  L29(i) gives the charter orbit pairwise-distinct values tending to
  infinity (the C→T transfer lemma below — the bridge every T-side
  consumer of L29(i) stands on, written down here).  Distinct
  bounded-bank hops therefore have distinct `(d,m)`.  There are
  `ceil(M/2)` odd `m <= M` and at most `Psi_0(M)` admissible `d`, hence

      #{bounded-bank hops on the orbit, EVER} <= ceil(M/2) * Psi_0(M),  (4.1)

  and every bounded-bank source anchor satisfies

      x = 2^d m - 1 < 2^{Psi_0(M)} M.                                 (4.2)

  The infinite tail is consumed ONLY through L29(i)'s divergence input.
  (4.1)–(4.2) are size and counting statements about integers, never a
  positional `I_J >= 1` bar over a finite window, so the post-tape
  obstruction class is cleared by construction.

  **Lemma (C→T value transfer).** Let `x_0` be a positive integer. Write `C`
  for the charter map (`C(n) = n/2` for even `n`, `3n + 1` for odd `n`) and
  `T` for the shortcut map (`T(x) = (3x+1)/2` for odd `x`, `x/2` for even
  `x`), with orbits `c_j = C^j(x_0)` and `t_k = T^k(x_0)`.

  (a) **Subsequence.** Define `j(0) = 0` and `j(k+1) = j(k) + 1` if `t_k` is
  even, `j(k) + 2` if `t_k` is odd. Then `j` is strictly increasing,
  `t_k = c_{j(k)}` for every `k >= 0`, and every C-orbit value is either a
  T-orbit value or equals `3 t_k + 1` for an odd `t_k`.

  (b) **Divergence transfer.** `{t_k}` is unbounded iff `{c_j}` is unbounded.

  (c) **Distinctness and escape.** If `{t_k}` is unbounded, then `t_k → ∞`
  and the `t_k` are pairwise distinct (`k ≠ l ⇒ t_k ≠ t_l`). In particular,
  on a divergent positive T-orbit the L379 anchor values — a subsequence of
  the odd `t_k` at strictly increasing positions — are pairwise distinct and
  tend to infinity.

  *Proof.* (a) Induction on `k`. If `t_k = c_{j(k)}` is even, then
  `T(t_k) = t_k/2 = C(c_{j(k)}) = c_{j(k)+1}`. If `t_k` is odd, then
  `C(c_{j(k)}) = 3 t_k + 1` is even, so
  `c_{j(k)+2} = (3 t_k + 1)/2 = T(t_k)`; the skipped index `j(k)+1` carries
  the value `3 t_k + 1`. The consecutive blocks `[j(k), j(k+1))` tile
  `[0, ∞)`, so every C-index is a `j(k)` or a skipped index, which is the
  last sentence. (b) If `t_k <= B` for all `k`, then by (a) every `c_j` is
  some `t_k <= B` or some `3 t_k + 1 <= 3B + 1`, so `{c_j}` is bounded;
  conversely every `t_k` is a `c_j`. (c) Unbounded `{t_k}` gives unbounded
  `{c_j}` by (b); L29(i) then gives `c_j → ∞` with the `c_j` pairwise
  distinct as a sequence. Since `t_k = c_{j(k)}` with `j` strictly
  increasing, the `t_k` are pairwise distinct; and `t_k → ∞` because
  `j(k) >= k`, so the tail of `{t_k}` sits inside a tail of `{c_j}`. ∎

  With (c), "divergent" for a positive T-orbit (unbounded ⟺ values → ∞,
  with pairwise-distinct values) matches the C-side dichotomy of L29(i)
  exactly; the lemma adds no strength to L29(i) — it only writes down the
  definitional bridge every T-side consumer stands on. L580's visit-once
  step consumes the identical bridge and is retroactively covered.

  ## 5. The single-sided low-landing source floor

  Fix `M' >= 1`, `lambda' = log max(M',2)`.  Consider a hop whose LANDING
  mantissa satisfies `m' <= M'` and whose source satisfies `m != m'` (which
  `d > Psi_0(M')` already forces, by (3.1) applied to the pair).  Put
  `y = log max(m,2)`,

      C(d) = A_2 log 2 P(d)^2 + K log(6ed),
      Z_{M'}(d) = d log 3 - K lambda' log(6ed) - 3 log 2 - log d,
      F_{M'}(d) = max{0, Z_{M'}(d)/C(d) - log 2}.                    (5.1)

  Then

      log m >= F_{M'}(d).                                            (5.2)

  *Proof.* If `y <= d` then (1.2) gives `max(d,A) < 6d`, so A.4's coefficient
  factor is `log(e max(d,A)) < log(6ed)`; L591(C.2) on the independent face
  and (C.3) on the dependent face, summed, bound `g` on both; the reduced
  ratio's height is `<= max(y, lambda') <= y + lambda'`.  Substituting in
  (0.2)/(A.4) and using `log m >= 0` gives `y >= Z/C`.  If `y > d` the same
  conclusion is automatic from `C(d) > log 3` and `Z(d) <= d log 3`.  Finally
  `log m >= y - log 2`. ∎

  **kappa = 1.** In `C(d)` the archimedean coefficient `K` exceeds the 2-adic
  coefficient `A_2 log 2` by a factor above `1.6 * 10^10`, so
  `C(d) <= (1 + eps(d)) K log(6ed)` with `eps(d) < 1.4 * 10^{-8}` for every
  `d <= 10^100` (certified in the evidence).  (The maximum over the range
  sits at an endpoint: `eps` decreases on `P`'s constant branch and
  increases on its log branch — both facts certified — so the two endpoint
  certificates cover every `d`.)  Hence, on that range, (5.2) is a
  first-power-log floor:

      log m >= d log 3 / (1.0000001 * K * log(6ed)) - lambda' - log 2 - 10^{-12}
             >= d / (2.4 * 10^12 * log(6ed)) - lambda' - 1.          (5.3)

  The `(log d)^kappa` exponent comes from L591(A.4)'s own first-power
  `log(eB)`, NOT from the 2-adic leg.  No source beyond L591 as filed is
  consumed.  For completeness: L591(C.2)'s bracket `max{...,10}` equals its
  floor `10` exactly when `d/log H_m + 1/log 3 <= exp(10 - log log 2 - 2/5)`,
  and that threshold exceeds `21301`, so on `d <= 21300 log H_m` (C.2) as
  filed — at the hop's own sign `v_2(3^d m - 1)` — gives the log-`d`-free cap
  `g <= 22845 log H_m`.  That regime is available from the filed import, but
  its hypothesis is self-referential and by itself yields only the tautology
  `log H_m >= d/21300`; it is NOT the source of (5.3).

  ## 6. Scope, stated loud

  - **What this is not.** No bound on WHEN a low landing occurs: recurrence
    stays open, and nothing here is a rate law or a frequency statement.  The
    door's no-go 1 (pairwise-Diophantine, height-degrading) is respected by
    construction; the near-critical staircase harness is passed because no
    per-hop pricing and no corridor allowance is used.
  - **Position against L580.** L580(a) stands on its own face: qualitative,
    hypothesis-free, ineffective (Evertse 1984).  The marginal content here is
    effectivity in displayed form plus the deletion of L579's gap hypothesis,
    exactly as L580(c) models the positioning.  This is not a rediscovery of
    L580(a).
  - **Position against the corpus's own nearest rows.** L591's interface C3
    ((I.5)–(I.8)) already gives an effective ceiling for a FIXED hop type
    `2^a mu = 3^b mu' + c`, located by search; its `b_T` depends on the carry
    `c = 2^g - 1`, which is a priori unbounded.  The content of §2–§3 is the
    UNIFORMIZATION over the whole bounded-bank family — closing the carry with
    (1.1) so that one `Psi_0(M)` covers every `(m, m', g)` with
    `m, m' <= M` — plus the displayed form in place of the search.  L595(4)
    runs the same import against the same fixpoint for CONSECUTIVE pd anchors
    (a sparse substream, priced through a pair window); §2–§4 here are about
    every consecutive-anchor hop and add the counting corollary (4.1) and the
    value threshold (4.2), which L595 does not carry.
  - **Killed lanes untouched.** No CGN/coset-cost shape (L597's wall), no
    H-REC/H-DROP increment sign, no finite-cylinder equidistribution, no
    per-hop L328 pricing (L328 enters ONLY on the `m = m'` face), no local
    cofactor conditioning, no finite-window positional bar, no `x_N - kappa N`
    corridor.
  - **Import exposure, stated as an explicit conditional.** L591 is proved
    tier 0, read live at its row. The carry cap (1.1), the §2 Lemma (the
    two-sided pinch `d log 3 < R_M(d)`), the unequal-face pinch (2.2), the
    ceilings (3.1)–(3.2) with the §3(c) refinement, the orbit consequence
    (4.1)–(4.2), the floors (5.2)–(5.3) and the §5 log-d-free cap
    `g <= 22845 log H_m` are stated as explicit conditionals on repaired
    L591(A.4) (integer `A_j`, first-power `log(eB)`, the corrected `b/a`
    sign), (C.2) (the multiplicatively-independent `v_2(3^d m - 1)` face), and
    (C.3) (the exact power-of-three LTE face), exactly as filed on that row —
    conditional on those clauses and nothing stronger, never a silent
    citation. The exact displays (0.1)–(0.3) and (1.2), the equal-face (2.3)
    (L328, tier 1, read live), and the C→T transfer lemma consume nothing from
    L591 and are asserted outright.

  No novelty is claimed (standing embargo pending the scout's prior-art
  verdict); the components are classical and named as such. [map: T]
status: proved
tier: 1
depends_on: [L29, L328, L379, L591]
created: 2026-07-30T06:40:00Z
updated: 2026-12-06T10:50:27Z
---

# theory/g1_tower/L610_two_run_hop_ceiling

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/_index|evidence/]]: Runnable exact-arithmetic checks for the two-run hop ceiling: the
certificate driver (envelope steps, fixpoint side conditions, the
linear point comparison at 9.5e13, the kappa = 1 eps bound at
d = 10^100, negative controls, realized-hop control), the
door-battery falsifier sweep with two mutation controls, and the
third-implementation recheck (36 certificates, among them the
9.4e13 point and slope steps and the kappa = 1 endpoint bridge).

***

**Dependency roles.** The setting uses one
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] anchor hop on
the plus lane. The infinite tail is consumed ONLY through
[[theory/wall/foundations/L29_divergence_dichotomy/_index|L29]](i)'s
divergence input.

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the recycling
demand this ceiling prices]].

## Significance

The bounded-bank condition turns a Collatz hop into a Pillai-type
exponential equation with the carry as the inhomogeneous term, and (0.3) is
why: a bounded landing bank forces `3^d m` to be a two-block binary number,
one long ones-run and one long zeros-run, with only `O(log m')` bits of
prefix. The ones-run is what the archimedean lower bound prices; the
zeros-run is what the 2-adic cap prices; and because the same integer carries
both runs, the two prices must meet. The meeting point is the ceiling.

The reason the ceiling is a ceiling and not an emptiness statement is that
short hops exist in abundance (`d = 3` sits far under any of these bounds);
the statement is that the bank length of a bounded-bank hop cannot be large,
and on a divergent orbit that caps how many such hops there can ever be.

## How to verify

`evidence/main.py` exits 0 and certifies, in exact integers and
`fractions.Fraction` with no floats in any decision: the `sqrt 3`
bracket behind `C_A`, by exact squaring; the four elementary envelope
steps of §3(a) and the fixpoint lemma's threshold inequalities
`A >= 10`, `c_M >= e^11`, `v = 11 + log lambda_M + log c_M >= 21` and
`v >= log 4 + 2 log v` at `v = 21`, each lower-bound condition decided
on a lower enclosure; that `Psi_0(M)` dominates the envelope's crossover
at `M = 1, 3, 31, 10^3, 10^6, 10^12, 10^30, 10^100`; that the §3(c)
refinement is monotone, stays at or above the crossover and ends within
a factor 2 of it; the §3(b) point comparison at `9.5*10^13` for all
`M <= 10^100` (it computes the least coefficient on a `5*10^11` grid,
`9.4*10^13`, without gating it; the `9.4*10^13` point and slope
certificates behind (3.2) are `resolve_recheck.py`'s); the
`eps < 2*10^{-8}` (at `d = 10^100`) and tail `< 10^{-12}` certificates
behind (5.3), the `1.4*10^{-8}` endpoint bounds that §5 quotes being
`resolve_recheck.py`'s; the (C.2) constant-branch coefficient
`>= 21300` (its leg compares against the upper enclosure of
`10 - delta`; the correctly directed `theta_at_least_21301` leg is
`resolve_recheck.py`'s); and negative controls, each with a named
failing input: the plan-era coefficient `7.5*10^13` FAILS the same
linear certificate; the envelope's lower bracket exceeds `t log 3` just
above the `7.5*10^13` line at `M = 3`; the crossover of the envelope
with `K/1000` in place of `K` is refuted by the unmutated lower
envelope, a test that fails with `K` unchanged; and every realized
bounded-bank hop in the door's seed battery respects the displayed
ceiling, while the same comparison reports a ceiling one below the
largest realized `d` as violated.

The exact certification of the §3(c) sub-claim and of the fixpoint side
conditions on which the 2026-10-07 record relied rests on its
`evidence/verify/refutation_review/independent_leg.py` (checks B1–B12,
C5 and C6); the adopted keeper leg `evidence/verify/main.py` (its Leg A)
also proves `log c_M >= 11`, hence `v >= 21`, with lower enclosures.
`evidence/main.py`'s factor-2 gate for §3(c) compares with an upper bound
on the crossover, so it does not certify that sentence; the legs under
`evidence/verify/refutation_review_2/` certify it against a certified
lower crossover.
The imported theorems [[theory/g1_tower/L591_linear_forms_import_row/_index|L591]](A.4)/(C.2)/(C.3) and [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] are CONSUMED, never
verified here. The two-run displays, the bit identity (0.3), the run bound,
the gcd/carry reduction, and all three degenerate faces are additionally
swept over the rank-1 door's exact battery (100,554 seeds, 1,888,645 anchor
hops, all 695,100 hops with `m' <= 31`, zero failures) with two mutation
controls firing 695,100/695,100 and 334,644/334,644
(`evidence/two_run_sweep.py`).

A second runnable, `evidence/resolve_recheck.py` (the third
implementation: independent log brackets, exact rationals), re-certifies
the constants and adds the three closing certificates — the §3(b) slope
step, the §5 endpoint bridge, and the supply-channel lead's share-floor
threshold — 36/36, exit 0. The script calls the last universal, but it
uses `eps <= 1.4e-8`, which is certified only for `d <= 10^100` (and
`eps(d)` grows without bound in `log d`), so it holds on that range,
the range (5.3) itself carries. Its comments write out the reduction of
the share floor to the one inequality it checks. Its two negative
controls fire: the `7.5*10^13` line is directly refuted at `M = 3`
(envelope's lower bracket exceeds `t log 3` just above the line), and
`gamma = 5*10^11` fails the point comparison. Its fixpoint and
elementary-step legs decide their lower-bound conditions on lower
brackets.

## Current standing

Proved, tier 1, on the acceptance filed under
[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]:
`evidence/verify/refutation_review_2/grade.md`, a PASS grade by a
fresh-context grader (Claude Opus 5.5), distinct from the author and the
reviewer, of the refutation-charge whole-claim review
`evidence/verify/refutation_review_2/report.md` by a fresh-context reviewer
(Claude Opus 5.5), verdict refutation-failed. The subject is the statement
as frozen at 2026-11-11T00:20:14Z: the `statement:` field, the three
evidence programs and the evidence index less its `verify/` entry and its
paragraph on the earlier record, with the statement fields and standing
rows of L29, L328, L379, L591, L579, L580, L595 and L597. The extraction the
review read is preserved at `evidence/assets/frozen_subject/`. The card
asserts no tier of its own.

The tier is of the frozen statement, and part of what it warrants is conditional
on L591. It warrants outright the exact displays (0.1)–(0.3) and (1.2), the
equal-face bound (2.3) on L328 (tier 1) and the C→T lemma on L29 (tier 1). It
warrants (1.1), the two-sided pinch of the §2 Lemma, (2.2), (3.1)–(3.2) with the
§3(c) refinement, (4.1)–(4.2), (5.2)–(5.3) and the §5 log-d-free cap
`g <= 22845 log H_m` only as an implication from L591 (A.4), (C.2) and (C.3) as
filed. L591 stands proved, tier 0, so that antecedent is unresolved and the
acceptance does not certify it. A consumer of those displays carries the L591
antecedent until L591 itself stands at tier 1 or higher. The antecedent is
L591's clauses as its statement field reads at 2026-11-11T00:20:14Z, preserved
in the snapshot; if that field changes in (A.4), (C.2) or (C.3), this card
discloses it. The field differs from the snapshot in two sentences, the one
before (C.2) and the one before (C.3), and in wording only. Before (C.2) the
snapshot says "For positive odd `m` not a power of `3`" and the field says "For
positive odd `m` that is not `3^r` for any integer `r >= 0` (so `m = 1` is
excluded)". Before (C.3) the snapshot says "If `m = 3^r`" and the field says "If
`m = 3^r` with `r >= 0`". No display and no number of L591 differs, and (A.4)
reads as in the snapshot. The use this statement makes of the two clauses is the
same under both texts: `m = 1 = 3^0` lies on the dependent face, where (1.1) and
the proof of (5.2) take (C.3), at `r = 0`, and the accepted review and its grade
read it there. No display applies (C.2) at `m = 1`. The §5 cap, which the
statement credits to (C.2) with no domain stated, holds at `m = 1` by (C.3), as
the second wording point below says. The antecedent of the acceptance stays the
snapshot's text. The acceptance also covers the statement's numeric, consequence
and positioning sentences as the report's sentence audit and the grade's section
7 rule on them. It does not decide the sentences that rest on material outside
the read set: "the post-tape obstruction class", "the door's no-go 1", "the
near-critical staircase harness", the killed-lanes names outside the subject,
and "the scout's prior-art verdict".

The review found no counterexample, no invalid step and no unproved
load-bearing step, and the grade agrees. The report records four wording
points that change no truth value: §3(c)'s "the largest t" means the
supremum; §5 credits the 22845 cap to (C.2) alone, though on `m = 3^r` it
follows from (C.3), also in the antecedent; §6 says L595(4) runs "the same
fixpoint", though L595's crossover is linear against the first power of the
log and L610's against its square; and §6's marginal content against L580
and L579 is, read together, effectivity plus a gap-free form. A fix would
edit the statement field and so make a new frozen subject; the grade
requires none. A fifth point waits for the same reason: the statement's last
sentence names a prior-art check that was pending when it was written and the
party that was to make it, which the acceptance does not decide (above). The
next review of this claim drops that clause from the statement and from the
two lines of `evidence/main.py` that repeat it. The report also files six
evidence-side findings, E1 to E6.
The grade confirms them, with one correction to E5: the eight `probe_*`
certificates of `resolve_recheck.py` can fail and are legs outside L610's
scope, not decoration. No sentence of the statement rests on these
findings, no checklist failure mode lies in the claim, and the grade rules
that demotion does not apply.

The acceptance rests on L29, L328 and L379, each proved, tier 1, with no
stale mark, as the grader read them at 2026-11-11T02:00:22Z. Read again
live on 2026-11-11 before the record was filed, all three stand at tier 1
and none is marked stale. The grade orders no promotion. L579, L580, L595
and L597 appear only in positioning sentences. The statement quotes live
standing, "L591 is proved tier 0, read live at its row" and "(L328, tier 1,
read live)"; both quotations match the ledger, and if either row changes
this card records the change, since an edit of the statement field would
make a new frozen subject. §4's "L580's visit-once step … is retroactively
covered" is true as mathematics; this acceptance changes neither L580's
standing nor its record.

The reviewer's environment refused its write of `report.md`, so the
reviewer returned the report as text and the commissioner filed it
verbatim, plus a final newline; the grade rules that this filing does not
affect the record's validity. The reviewer disclosed no excluded material:
the subject's own mentions of "the scout", "the plan" and earlier checks
carry none of those checks' content. The grader disclosed one exposure of
its own: the first run of its assignment check printed the two passages of
the evidence index that the extraction omits (the `verify/` entry and the
paragraph on the 2026-10-07 record) and the front-matter line
`status: proved`. The grader ruled that this text reached only the grader,
after the report was filed, so it does not touch the reviewer's
independence; that the contract does not require a blind grader; and that,
by the content test, nothing in the grade could only have come from those
lines. An earlier grade of the same review, made before `report.md` was
filed, is VOID and warrants nothing; it is filed as `void_grade.md` in the
same folder.

The statement field and the three evidence programs are the reviewed text.
The evidence index differs from the reviewed text in two insertions that
the grade's section 7, item 4 gives in exact words for the findings E3 and
E4: "(695,100 occurrences of 860 distinct hops)" after "on all 695,100 hops
with `m' <= 31`", and the sentence that `main.py`'s factor-2 gate for §3(c)
compares with an upper bound on the crossover, so it does not certify that
sentence, and that the legs under `verify/refutation_review_2/` certify it
against a certified lower crossover. They change text only, outside the
statement field, and were made as the grade specifies, so the acceptance
stays in force. The docstring corrections of items 1 to 3 are not made
(Roadmap).

The earlier records under `evidence/verify/` examined earlier statement
wording and are not reviews of this statement. The record filed under
[[theory/g1_tower/L610_two_run_hop_ceiling/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
covers the statement as frozen on 2026-10-07. A fresh-context reviewer
(Claude Opus 5.5) ran a refutation-charge review of that statement and its
three evidence programs (`evidence/verify/refutation_review/report.md`). Its
verdict is refutation-failed, read as an explicit conditional on L591 (A.4)
and (C.2), with (C.3) discharged independently. Its five findings refute
nothing: F1, the §2 Lemma and the 22845 cap are not named in §6's lists
(wording); F2, bracket-direction lapses in `main.py` and
`resolve_recheck.py`; F3, checks in `main.py` that cannot fail and two that
decide on floats; F4, evidence hygiene (a loose `sqrt 3` bracket, colliding
default output paths, the absent `RESOLUTION.md`); F5, positioning
sentences about other rows, outside the read set and not audited. A
separate fresh-context grader (Claude Opus 5.5), distinct from the author
and the reviewer, graded the report PASS and asserted tier 1 for that text
under the conditions of its section 9
(`evidence/verify/refutation_review/grade.md`). That text differs from the
statement above only in §6's lists, which name the §2 Lemma and the 22845
cap among the conditionals on L591 and (1.2) among the displays asserted
outright, and in the Lemma's smoothness bound, written `P_M`: the F1
repair, which that grade's section 9, item 5 lists as non-binding. As that
item states, that record warrants no tier for the statement above.

Apart from the F1 repair, the statement field, proofs included, is the text
the 2026-10-07 record reviewed. The three evidence programs differ from the
text it reviewed in the repairs that its grade's section 9, item 5
specifies for the findings F2 to F4: they decide the checks that F2 names
on the correct side of each bracket, `main.py`'s realized-hop and `K/1000`
controls carry named failing inputs, its refinement checks are decided in
`fractions.Fraction`, its `sqrt 3` bracket is tight, the three programs
write distinct ignored outputs, and `resolve_recheck.py` states the
share-floor reduction it checks in place of citing the absent
`RESOLUTION.md`. These corrections touch evidence code only and were made
as that item specifies. The 2026-10-07 acceptance is also conditional on
L591: it warrants outright (0.1)–(0.3), (1.2),
(2.3) and the C→T lemma (a)–(c), and (1.1), the §2 Lemma and (2.2), (3.1),
(3.2), §3(c), (4.1)–(4.2), (5.2)–(5.3) and the 22845 cap only as
implications from L591 (A.4) and (C.2) as L591's statement field reads on
2026-10-07, with (C.3) the classical lifting-the-exponent law. It also
covers the finite sub-claim of §3(c) at the tested conductors, as that
reviewer's check C6 certifies it, and it does not cover the F5 positioning
sentences as claims about other rows.

In that record the reviewer wrote the report during the blind cycle and
returned it as text, and the commissioner filed it verbatim on
2026-10-07T23:24Z, before the grade. The reviewer disclosed two exposures:
the docstring of `resolve_recheck.py`, inside the subject, says its
certificates close gaps that earlier checks found and cites an absent
`RESOLUTION.md`; and one directory listing showed the names of the files
under `evidence/verify/`, unopened, with the header and two unrelated rows
of `wiki/standing.md`. The grader found nothing in the report that could
only have come from these texts and ruled both exposures immaterial.

The statement above is the repaired statement. The batch
dependency-ordered verification pass frozen on 2026-07-30 adjudicated the
pre-repair card refuted-as-stated, graded and accepted in the
commissioning chain, not by the author, on two defects. No filed report
of that pass is retained in this tree, so its rulings are recorded here
as unretained history, in paraphrase. First, the pinned card overstated
what its author scripts certify: in the pinned `evidence/main.py`,
`c_hi_at_1` is formed from upper bounds and then used to claim the lower
bounds `c_M >= e^11` and `11 + log lambda_M + log c_M >= 21`, with
`resolve_recheck.py` repeating the direction with `c1_hi`, and an upper
enclosure crossing a threshold cannot certify that the exact displayed
`c_M` crosses it. Second, its load-bearing L591 citation failed the
live-ledger dependency rule (L591 is proved tier 0, read live). The pass
found that the two-run ceiling, the corrected sign, the orbit count, the
C-to-T bridge and the first-power-log floor survived its attacks
conditional on repaired L591(A.4)/(C.2)/(C.3). The repair executes that
shape, on the conservative branch: the certification note is narrowed to
what the committed scripts certify (the lower-enclosure certification
lives on the adopted keeper leg under `evidence/verify/`, whose Leg A
proves `log c_M >= 11`), and every L591-consuming display is restated as
an explicit conditional on repaired L591(A.4)/(C.2)/(C.3), read live at
that row. That pass reviewed the pre-repair card only and warrants
nothing for the statement above. The batch post-repair pass over L591 and
L610–L613 ran on the cards pinned on 2026-07-30T23:11:06Z (L611's card
records it); the report filed under L611's
`evidence/verify/refutation_review/report.md` keeps only its verdict
words on this row, refuted-as-stated, with the findings reduced away, and
no record of that verdict is retained on this card or under `evidence/`,
so it confers nothing here and its defect is not known on this card.
Statement-fidelity pass run: every quantifier, hypothesis, and constant
in the repaired statement traced to its proof or evidence line; no orphan
claims. The statement's glosses "tier 1 — read live" on L328 in §2 and
"L328, tier 1, read live" in §6 match the live ledger: L328 stands at
tier 1 on the record filed on 2026-09-18 under
`evidence/verify/refutation_review/` on its own card.

Two same-chain fresh-context verification passes walked every
load-bearing step, re-checked every imported constant against L591 as
filed, and re-ran every computation from digest-proved copies. They are
verification, not the independent adversarial audit tier 1 requires, and
the card claims no tier from them. An explicit certificate refutes the
calibration `7.5*10^13 * ln M`. This page makes no claim of priority.

## Roadmap

- [x] Two-run displays, uniform carry cap, envelope, displayed ceiling,
  linear form on `M <= 10^100`, orbit consequence, C→T transfer lemma,
  `kappa = 1` floor, and runnable evidence.
- [x] Statement repair per the batch verification verdict (by the owner):
  the fixpoint-certificate note narrowed to what the committed scripts
  certify; every L591-consuming display an explicit conditional on
  repaired L591(A.4)/(C.2)/(C.3); the pass's keeper harness adopted
  under evidence/verify/.
- [x] A post-repair re-verification of the row as it read on 2026-10-07, with a
  retained record: refutation-failed, graded PASS, tier 1 asserted for that text
  conditional on L591 (A.4) and (C.2) as they read that day
  (`evidence/verify/refutation_review/`).
- [x] The evidence repairs that the 2026-10-07 grade lists in section 9,
  item 5: the author programs decide their side conditions on the lower
  bracket (F2), their controls have named failing inputs and their
  refinement checks are exact (F3), and their `sqrt 3` bracket, output
  paths and share-floor reduction are repaired (F4).
- [x] The F1 repair that the same item lists as non-binding: §6's lists name the
  §2 Lemma, the 22845 cap and (1.2), and the Lemma's smoothness bound is written
  `P_M`.
- [x] A fresh blind review of the repaired statement, as frozen at
  2026-11-11T00:20:14Z, under a refutation charge, graded by a distinct
  grader, with a retained record and snapshot: refutation-failed, graded
  PASS, the tier-1 acceptance, outright for (0.1)–(0.3), (1.2), (2.3) and
  the C→T lemma and otherwise only an implication from L591 (A.4), (C.2)
  and (C.3) as filed, with L591 at tier 0 and that antecedent unresolved
  (`evidence/verify/refutation_review_2/`). The grade's section 7, item 4
  corrections to the evidence index (E3, E4) are made as worded.
- [ ] The grade's section 7, items 1 to 3, text-only corrections it
  recommends but does not require: in the `resolve_recheck.py` docstring,
  item N2's range (E2) and item N3's share-floor range (E1); in the
  `main.py` docstring, item B's relative-error range and the expected
  runtime (E4, E6). Made as worded and disclosed here, they leave the
  acceptance in force.
- [ ] Evidence finding E5, which the grade confirms and leaves open:
  `two_run_sweep.py`'s carry-sign and planted-third-run mutations and its
  (C.2) finite shadow, and `main.py`'s realized-hop ceiling and its
  mutation, have no failing input on the battery; `two_run_sweep.py`'s
  display checks are identities given `anchor_hop`; and
  `resolve_recheck.py`'s eight `probe_*` certificates can fail but are
  legs outside L610's scope.
- [ ] The four wording points of the 2026-11-11 report (§3(c)'s "largest
  t", the §5 cap's attribution to (C.2), §6's "the same fixpoint", §6's
  marginal content against L580 and L579). The grade requires no fix; one
  would edit the statement field and make a new frozen subject.
- [ ] The remaining non-binding repair of the 2026-10-07 grade's section 9,
  item 5: correct the docstring run time of that record's
  `independent_leg.py` to about four minutes.
- [ ] `evidence/resolve_recheck.py` guards its logarithm brackets and its
  `sqrt 3` bracket with four bare `assert` statements, which `python -O`
  removes. Explicit checks that fail the run would close this. The change
  touches a reviewed program and is disclosed in Standing when made.
- [ ] Two legs of `evidence/main.py` compare on the wrong side of an
  enclosure. The seed-dominance check compares the crossover with the upper
  enclosure of the displayed seed Psi_0, so both sides are upper bounds. The
  (C.2) constant-branch leg compares with `10 - DELTA_LO`, the upper enclosure
  of 10 - delta, as the evidence page says. A lower enclosure on that side of
  each comparison would close this. The change touches a reviewed program and
  is disclosed in Standing when made.
- [ ] Position on L427's `bounded_type_hop_ceiling` route once the
  sharpened route text lands.
- [ ] The open half: WHEN low landings occur. Nothing here touches it.

**Next:**

1. The recurrence question, which is the door's injection (b) and is not
   advanced by this card.
