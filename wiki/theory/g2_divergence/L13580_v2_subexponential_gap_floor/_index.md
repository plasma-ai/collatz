---
name: theory/g2_divergence/L13580_v2_subexponential_gap_floor
desc: |
  Unconditional elementary (V2) gap floor: every positive rational y_0 = P_0/q
  satisfying (V2) on N >= 10(1 + log2 P_0) steps has y_0 >= 2, m >= 1, and
  m > (1/log2 alpha) log2(N / log2(P_0/q)) - 3, proving (GF+) for all
  sub-exponential real values log2(P_0/q) <= N^(1 - eps).
tags: []
sources: []
id: L13580
statement: |
  T is the shortcut map on positive rationals with odd denominator: for
  x_0 = a_0/q > 0 (a_0, q >= 1 integers, q odd, gcd(a_0, q) = 1) and
  y_0 = x_0 + 1 = P_0/q (P_0 = a_0 + q > q), write y_t = T^t(x_0) + 1 = P_t/q.
  Condition (V2) holds on the first N steps if y_t >= 2^(v_2(y_t)) for all
  0 <= t < N (equivalently odd_part(P_t) >= q). Let alpha = log2 3, and let m
  be the number of gaps (maximal blocks of consecutive even terms) among the
  first N terms x_0, ..., x_(N-1).
  Assume y_0 = P_0/q > 1 satisfies (V2) on its first N steps with
  N >= 10 (1 + log2 P_0). Then:
  (1) y_0 = P_0/q >= 2 (so log2(P_0/q) >= 1) and m >= 1;
  (2) m > (1 / log2 alpha) log2(N / log2(P_0/q)) - 3;
  (3) for every eps in (0, 1], whenever log2(P_0/q) <= N^(1 - eps),
  m > (eps / log2 alpha) log2 N - 3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-07T08:23:06Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/L13580_v2_subexponential_gap_floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_proof|_proof]]: Proof of L13580: exclusion of y_0 < 2 and m = 0 under (V2), exact -g_j
cancellation recursion, analytic supremum of (S_(m+1) + m)/alpha^m at
m = 4, and solution for m.

[[theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence/_index|evidence/]]: 100-digit Decimal verification of the analytic constants in L13580 and
exact rational-orbit checks of clauses (1) and (2) across sample (V2)
positive rationals.

***

**An unconditional elementary recursion proves the logarithmic gap floor
`(GF+)` for every `(V2)` positive rational whose real value satisfies
$\log_2(P_0/q)\le N^{1-\varepsilon}$, ruling out all small-value or
$q\approx P_0$ rational controls.**

## Statement

$T$ is the shortcut map on positive rationals with odd denominator: for
$x_0=a_0/q>0$ ($a_0,q\ge1$ integers, $q$ odd, $\gcd(a_0,q)=1$), put
$y_0=x_0+1=P_0/q$ ($P_0=a_0+q>q$) and $y_t=T^t(x_0)+1=P_t/q$.
Condition `(V2)` holds on the first $N$ steps if $y_t\ge 2^{v_2(y_t)}$
for every $0\le t<N$ (equivalently $\operatorname{odd\_part}(P_t)\ge q$).
Put $\alpha=\log_2 3$, and let $m$ be the number of gaps (maximal blocks
of consecutive even terms) among $x_0,\dots,x_{N-1}$.

**Claim.** Suppose $y_0=P_0/q>1$ satisfies `(V2)` on its first $N$
steps, where $N\ge 10(1+\log_2 P_0)$. Then:

1. $y_0=P_0/q\ge 2$ (so $\log_2(P_0/q)\ge1$) and $m\ge1$.
2. The gap count satisfies

   $$
   m>\frac{1}{\log_2\alpha}\log_2\!\left(\frac{N}{\log_2(P_0/q)}\right)-3.
   $$

3. For every $\varepsilon\in(0,1]$, if $\log_2(P_0/q)\le N^{1-\varepsilon}$,
   then

   $$
   m>\frac{\varepsilon}{\log_2\alpha}\log_2 N-3.
   $$

## What it says

**Exact $-g_j$ cancellation eliminates gap lengths from the run budget.**
Along each odd run $u_j$, condition `(V2)` forces $u_j\le\log_2 Y_j$.
Across an interior gap $g_j$ ending at an odd run ($u_j\ge1$), `(V2)` at
$Y_j$ forces $Y_j\ge2$, giving
$\log_2 Y_j<\alpha\log_2 Y_{j-1}-g_j+1$. Adding $g_j$ to
$u_j\le\log_2 Y_j$ cancels $g_j$ identically:
$u_j+g_j<\alpha\log_2 Y_{j-1}+1\le\alpha^j\log_2(P_0/q)+1$. Summing
over $j=0,\dots,m$ bounds $N$ directly in terms of $\log_2 q$, $m$, and
$\alpha^m\log_2(P_0/q)$, with no Diophantine input and no threshold
above $10(1+\log_2 P_0)$.

**Closes all sub-exponential real-value `(V2)` rational controls.**
Unrestricted rationals with $q$ close to $P_0$ (so $y_0$ is near $1$)
can follow long stretches with very few gaps. Clause (1) shows that
`(V2)` already excludes $y_0<2$, and clause (3) proves `(GF+)` with
slope $\varepsilon/\log_2\alpha\approx 1.505\,\varepsilon$ for every
`(V2)` rational of bounded, polynomial, or sub-exponential real size
$y_0\le 2^{N^{1-\varepsilon}}$.

## What it does not give

- **Nothing when $\log_2(P_0/q)$ is linear in $N$.** In particular, for
  integers ($q=1$) with $\log_2 P_0\asymp N/10$, $N/\log_2(P_0/q)\asymp10$
  and clause (2) gives a trivial bound; the open integer gap floor
  `(GF)` at $\log_2 n\asymp N/10$ is not proved here.
- **Nothing for rationals that violate `(V2)`.** Without `(V2)`,
  rationals with $1<y_0<2$ can stay in $(1,2)$ through long even runs
  and violate clause (1) and clause (2).

## What was on file and what is new

- **On file:**
  [[research/kills_and_linear_floor/next_steps|the next-steps page (Step 2)]]
  asked whether `(V2)` positive rationals satisfy `(GF+)` ($m>c\log_2 N$
  for $N\ge 10(1+\log_2 P_0)$), noting that `(GF+)` contains the open
  integer gap floor `(GF)` at $q=1$.
- **New here:** the completely elementary unconditional proof that
  `(V2)` forces $y_0\ge2$ and
  $m>(\log_2\alpha)^{-1}\log_2(N/\log_2(P_0/q))-3$ for every
  $N\ge10(1+\log_2 P_0)$, proving `(GF+)` across the entire
  sub-exponential real-value regime $\log_2(P_0/q)\le N^{1-\varepsilon}$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/theory/g2_divergence/`,
`wiki/research/g2_divergence/growth_ceiling_l984/`, and
`wiki/research/kills_and_linear_floor/` for `log2(N / log2(P_0/q))`,
`3.073`, and `sub-exponential` `(V2)` gap floors. No claim card proved
this bound.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited every step of the proof on 2026-12-07, checking
the $y_0\ge2$ dichotomy, the $-g_j$ cancellation recursion, the
terminal-gap branch, and the $m=4$ supremum in 60-digit arithmetic
(`refutation-failed`).

**Dependency roles.** None; the proof is completely self-contained and
elementary.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13580_v2_subexponential_gap_floor/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` to promote
  to tier 1 (no dependencies).
- [ ] Combine with
  [[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]]
  and
  [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582]]
  to attack the remaining linear-real-value `(GF+)` regime.
