---
name: theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness
desc: |
  Rational extensions of L13557 (a) and L13564 (a) via the second branch of
  L13555 (a) for positive rationals with odd denominator, plus the certified
  (RF_(c_0)) witness y_0 = 32768/5921 exceeding ratio 1 at t = 98, E_98 = 20.
tags: []
sources: []
id: L13582
statement: |
  T is the shortcut map on positive rationals with odd denominator: for
  x_0 = a_0/q > 0 (a_0, q >= 1 integers, q odd, gcd(a_0, q) = 1), put
  y_0 = x_0 + 1 = P_0/q (P_0 = a_0 + q > q), E_t(x_0) the number of even
  terms among x_0, ..., T^(t-1)(x_0), rho the number of gaps (maximal blocks
  of consecutive even terms) among the first N terms, and G_end the length
  of the gap containing T^(N-1)(x_0) (or 0 if odd). Put c_0 = 1 - log_3 2.
  (1) Rational L13557 (a): let N >= 2^1000 satisfy N >= 5.05 (1 + log2 P_0)
  and log2 q <= 0.0033 N (which holds unconditionally whenever
  N >= 305 (1 + log2 P_0)). Then rho > (log2 N)/100 or
  E_N(x_0) > 2.25 * 10^(-7) N 2^(-20 rho).
  (2) Rational L13564 (a): let N >= 2^1000 satisfy N >= 5.05 (1 + log2 P_0),
  and assume either (i) log2 q <= 0.0016 N (unconditionally whenever
  N >= 630 (1 + log2 P_0)) or (ii) y_0 satisfies (V2) on its first N steps
  and log2 q <= 0.0033 N (unconditionally whenever N >= 305 (1 + log2 P_0)).
  Then rho > (log2 N)/100 or
  E_N(x_0) - G_end > 2.25 * 10^(-7) N 2^(-20 rho).
  (3) Certified (RF_(c_0)) witness above 1: for x_0 = 26847/5921
  (y_0 = 32768/5921, P_0 = 2^15, q = 5921 odd, gcd(32768, 5921) = 1,
  1 + log2 P_0 = 16), exact orbit iteration gives E_98(x_0) = 20 and
  (98 c_0 - E_98(x_0)) / (1 + log2 P_0) > 1.0105 > 1 (equivalently
  3^62 > 2^98).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13555]
created: 2026-12-07T08:23:06Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_proof|_proof]]: Proof of L13582: rational extensions of L13557 (a) and L13564 (a) via the
second branch of L13555 (a), and exact integer certification of the
(RF_(c_0)) witness y_0 = 32768/5921 at t = 98, E_98 = 20.

[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence/_index|evidence/]]: 100-digit Decimal verification of every constant in L13582 against the
second branch of L13555 (a), exact rational segment-identity checks, and
exact integer and Fraction certification of y_0 = 32768/5921 at t = 98.

***

**The second branch of `L13555 (a)` extends both `L13557 (a)` and
`L13564 (a)` directly to positive rationals with odd denominator, and
$y_0=32768/5921$ gives an exact certified rational witness with
$(c_0 t-E_t)/(1+\log_2 P_0)>1$.**

## Statement

$T$ is the shortcut map on positive rationals with odd denominator: for
$x_0=a_0/q>0$ ($a_0,q\ge1$ integers, $q$ odd, $\gcd(a_0,q)=1$), write
$y_0=x_0+1=P_0/q$ ($P_0=a_0+q>q$), $E_t(x_0)$ for the number of even
terms among $x_0,\dots,T^{t-1}(x_0)$, $\rho$ for the number of gaps
(maximal blocks of consecutive even terms) among the first $N$ terms,
and $G_{\mathrm{end}}$ for the length of the gap containing
$T^{N-1}(x_0)$ (or $0$ if odd). Set $c_0=1-\log_3 2$.

**Claim.**

- **(1) Rational `L13557 (a)`.** Let $N\ge 2^{1000}$ satisfy
  $N\ge 5.05(1+\log_2 P_0)$ and $\log_2 q\le 0.0033 N$ (in particular,
  unconditionally whenever $N\ge 305(1+\log_2 P_0)$). Then

  $$
  \rho>\frac{\log_2 N}{100}\qquad\text{or}\qquad
  E_N(x_0)>2.25\cdot 10^{-7}\,N\,2^{-20\rho}.
  $$

- **(2) Rational `L13564 (a)`.** Let $N\ge 2^{1000}$ satisfy
  $N\ge 5.05(1+\log_2 P_0)$, and suppose either:
  - **(i)** $\log_2 q\le 0.0016 N$ (unconditionally whenever
    $N\ge 630(1+\log_2 P_0)$), or
  - **(ii)** $y_0$ satisfies `(V2)` through step $N-1$ and
    $\log_2 q\le 0.0033 N$ (unconditionally whenever
    $N\ge 305(1+\log_2 P_0)$).

  Then

  $$
  \rho>\frac{\log_2 N}{100}\qquad\text{or}\qquad
  E_N(x_0)-G_{\mathrm{end}}>2.25\cdot 10^{-7}\,N\,2^{-20\rho}.
  $$

- **(3) Certified `(RF_{c_0})` rational witness above $1$.** For
  $x_0=26847/5921$ ($y_0=32768/5921$, $P_0=2^{15}$, $q=5921$ odd,
  $\gcd(32768,5921)=1$, $1+\log_2 P_0=16$), exact iteration of $T$
  yields $E_{98}(x_0)=20$ and

  $$
  \frac{98\,c_0-E_{98}(x_0)}{1+\log_2 P_0}>1.0105>1
  \qquad\bigl(\text{equivalently }3^{62}>2^{98}\bigr).
  $$

## What it says

**Closes item 3 of the `L13557` roadmap and narrows `(GF+)`.**
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (a)]]
and
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (a)]]
were proved for positive integers using `L13534 (a)` and the $s=1$
branch of
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (a)]].
Feeding $s=q$, $Z=B P_0/q$ ($sZ=B P_0$) into the second branch of
`L13555 (a)` ($\log_2(sZ)\le 0.1984\,md$,
$\log_2 s+\kappa\le 0.00334\,md$) lifts both gap-form theorems to
positive rationals with odd denominator, with only a $1\%$ tightening
from $N\ge 5(1+\log_2 P_0)$ to $N\ge 5.05(1+\log_2 P_0)$. Under `(V2)`,
the real-size loss at the start of a terminal gap stays $\kappa=1$
(just as for integers), preserving the full denominator allowance
$\log_2 q\le 0.0033 N$; without `(V2)`, $x_{s_0}\ge 2/q$ costs
$\kappa=1+\log_2 q$, halving the allowance to $\log_2 q\le 0.0016 N$.

**Structural dichotomy for `(GF+)`.** Combined with
[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]]
and
[[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]],
any hypothetical counterexample to `(GF+)` at
$N\ge\max(2^{1000},10(1+\log_2 P_0))$ must simultaneously have
near-linear real size $\log_2(P_0/q)>N^{1-o(1)}$, be non-periodic (or
sub-period $N<n$), and either have $\log_2 q>0.0033 N$ or contain a
long interior gap ($E_N-G_{\mathrm{end}}>2.25\cdot 10^{-7}N 2^{-20\rho}$).

**First certified rational `(RF_{c_0})` ratio exceeding $1$.** Earlier
scans of small rationals ($P_0<2^{10}$) saw
$(c_0 t-E_t)/(1+\log_2 P_0)$ stay below $1$. Clause (3) certifies in
exact integer arithmetic that $y_0=32768/5921$ crosses $1$ at $t=98$
($E_{98}=20$, equivalent to $3^{62}>2^{98}$). Note that $y_0=32768/5921$
violates `(V2)` immediately at $t=0$, since $v_2(y_0)=15$ while
$y_0<6$.

## What it does not give

- **Nothing below $N=2^{1000}$ or above $\log_2 q>0.0033 N$ in clauses
  (1)–(2).** Both bounds inherit the $2^{1000}$ threshold and the
  $0.00334\,md$ denominator budget of `L13555 (a)`.
- **No refutation or proof of `(RF_{c_0})`.** Clause (3) shows that the
  supremum of $(c_0 t-E_t)/(1+\log_2 P_0)$ over positive rationals
  exceeds $1.0105$, not that it is unbounded. Whether `(RF_{c_0})` holds
  for some constant $B>1.0105$ remains open.
- **No unconditional `(GF+)` proof.** The linear real-value regime
  $\log_2(P_0/q)\asymp N$ remains open (as does the integer special case
  `(GF)` at $q=1$).

## What was on file and what is new

- **On file:** `L13557 (a)` and `L13564 (a)` for integers only, with
  `L13557` Roadmap item 3 explicitly asking for the rational extension
  via the second branch of `L13555 (a)`; small-scale `(RF_{c_0})` scans
  on
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|the rational-twins research page]]
  up to $P_0<2^{10}$ with maximum ratio below $1$.
- **New here:** the rational extensions of `L13557 (a)` and
  `L13564 (a)` (general and `(V2)`), and the exact certified rational
  witness $y_0=32768/5921$ exceeding $1$ ($3^{62}>2^{98}$).

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g0_cycles/L13557_*/`,
`wiki/theory/g2_divergence/L13564_*/`,
`wiki/research/g2_divergence/growth_ceiling_l984/`, and
`wiki/research/kills_and_linear_floor/` for `5.05`, `0.0033`, `32768/5921`,
and `26847/5921`. No ledger row or page contained clauses (1)–(3).

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof on 2026-12-07 and verified all `L13555`
constant checks in 60-digit arithmetic and the witness $32768/5921$ via
exact `Fraction` iteration (`refutation-failed`).

**Dependency roles.** Clauses (1) and (2) depend on
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0)]]
(its clause (a), second branch, plus Lemma 2.1, Lemma 2.2, and identity
(3.1) of its proof page). Clause (3) is completely unconditional and
independent of `L13555`. Tier-1 promotion of clauses (1)–(2) requires
`L13555` at tier $\ge1$.

## How to verify

Read [_proof.md](_proof.md) alongside the proof page of `L13555`, then
run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/evidence/main.py

## Roadmap

- [ ] Review under `docs/verification.md` once `L13555` reaches tier 1
  (clause (3) is already self-contained and unconditional).
- [ ] Determine whether `(RF_{c_0})` holds with a finite constant
  $B>1.0105$ across all positive rationals with odd denominator, or
  whether a rational family drives $(c_0 t-E_t)/(1+\log_2 P_0)\to\infty$.
