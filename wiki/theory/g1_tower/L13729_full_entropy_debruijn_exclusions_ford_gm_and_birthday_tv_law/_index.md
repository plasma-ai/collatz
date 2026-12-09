---
name: theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law
desc: |
  Optimal leading entropy M/2 - O(M log m / m^(1/4)) low-discrepancy de
  Bruijn families and explicit poly(m)-time local successor rule with
  H_0 > 3 M at every cut for every m >= 1; unbounded g_m improvement on
  canonical and all-cut Ford de Bruijn sequences plus almost-all-cut light
  split (d m sqrt(M)) and heavy 2^(2 m / 7); exact killed-Laplacian
  birthday-scale TV law O((n^2 + n ell)/U); and Ford 29 / Split 26
  all-cut H_0 > 3 M certificates with replayable product-tree code.
tags: []
sources: []
id: L13729
statement: |
  For order m >= 1, put M = 2^m, d = m + 6, D = 3^d, C = D - 2^d,
  a = floor(log_2 D) - 2, and H_0 = log_2(X_0 + 2) for positive integral
  followers of 2^(a + b) X' = D X + C along a circular order-m binary
  de Bruijn cycle (full drift Lambda = M log_2 D - a M - M/2).
  (a) OPTIMAL-ENTROPY LOW-DISCREPANCY DE BRUIJN FAMILIES AND ALL-ORDER
  LOCAL RULE:
  (a1) Terminal-drift recovery: three disjoint equal-length s-bit factors
  F_1, F_2, F_3 (in traversal order, with F_3 starting at index t from the
  cut) with aligned equal-weight blocks and carries A_j + B_j k_i
  (distinct integers k_1, k_2, k_3, primitive annihilator c, B = sum |c_i|,
  2^s > B) force H_0 > s log_2 D - Lambda - log_2 B and H_0 > a s - 3 t - log_2 B.
  (a2) For every m >= 1, there is an explicit arithmetic-independent
  poly(m)-time local successor rule generating a circular order-m binary
  de Bruijn cycle obeying H_0 > 3 M at every circular cut (every circular
  cycle and unrestricted length-M word for 1 <= m <= 7; residue-certified
  two-tag family for 8 <= m <= 21; four-tag full-entropy family of size
  2^(M/2 - O(M/m)) for all m >= 22).
  (a3) There exists a family F_m of circular order-m binary de Bruijn
  cycles produced by a deterministic poly(M)-time seeded generator (taking
  an O(m log m)-bit template/translation prefix plus routing bits) with
      log_2 |F_m| >= M/2 - O((M log m) / m^(1/4))
  such that every cycle in F_m has an (M - O(M / m^30))-arc of centered
  oscillation O(sqrt(m log m)) and obeys H_0 > (3 alpha - 3/2 - o(1)) M
  = (3.254887502163... - o(1)) M at every cut (alpha = log_2 3); a separate
  table-free poly(m)-time local successor rule generates one such cycle.
  (b) UNBOUNDED FORD g_m IMPROVEMENT AND CANONICAL SPLIT BOUNDS:
  (b1) Put g_m = sqrt(m / (log_2 m log_2 log_2 m)). For all sufficiently
  large m, every positive integral follower of Ford's order-m de Bruijn
  sequence obeys H_canonical >> d m sqrt(M) g_m,
  min_(cuts) H_0 >> (d m)^(3/2) M^(1/4) sqrt(g_m), and for every fixed
  eta in (0, 1/4] every cut with H_0 <= d m M^(1/2 - eta) lies inside one
  terminal arc of O(M^(1 - 2 eta)) bits preceding 0^m. Four sharp traversal
  obstructions explain the 4 sqrt(M) identical-predicate ceiling and exact
  quadratic tail sharpness N asymp M^(1/4), T asymp M^(1/2).
  (b2) For every fixed eps > 0 and large m, every completed canonical
  split-weight cycle (regardless of bridge and opposite tour) satisfies
  H_0 >>_eps d m sqrt(M) on at least |light| - eps M light-side cuts and
  H_0 >> d m 2^(2 m / 7) at a heavy-side cut; moreover (3/4) H_2(1/3)
  = 0.688721875540... is optimal for whole pointed-core synchronized light
  subtrees.
  (c) KILLED-LAPLACIAN BIRTHDAY-SCALE TV LAW: Put ell = m - 1, U = 2^ell,
  and let P be the fair shift transition matrix on {0, 1}^ell with
  g(u, v) = sum_(s=0)^(ell - 1) P^s(u, v). For a uniformly random circular
  order-m de Bruijn cycle and uniform cut, the exact Radon-Nikodym density
  of any simple ell-label path x_0, ..., x_n (r = x_0) relative to iid fair
  bits is det A where
  A_(ij) = 2 delta_(ij) + g(x_(i+1), x_j) - g(x_i, x_j) - g(x_(i+1), r) + g(x_i, r)
  (1 <= i, j < n). For n = o(sqrt(U)), total variation distance from iid
  fair bits is O((n^2 + n ell)/U) (sharp at n asymp sqrt(M)), and hiding
  any N = o(sqrt(M)) contiguous output bits allows unique reconstruction in
  poly(M) total time (poly(M) visible-prefix scan to determine the full
  register mask, then O(m) per recovered output bit) on 1 - o(1) of cuts of
  1 - o(1) of cycles.
  (d) EXACT ALL-CUT CERTIFICATES: Every circular cut obeys
  H_0 > 1,871,989,110 > 1,610,612,736 = 3 M for Ford order 29 (d = 35), and
  H_0 > 220,197,665 (light) / H_0 > 220,197,660 (heavy) > 201,326,592 = 3 M
  for Canonical Split order 26 (d = 32, independent of bridge and opposite
  tour), with self-contained C/gmpy2 product-tree replay archived in evidence/main.py.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13619
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_proof|_proof]]: Complete proof of L13729: terminal-drift recovery, all-order m >= 1 poly(m) local successor rule, Gaussian Voronoi-translation framing for M/2 - O(M log m / m^(1/4)) low-discrepancy entropy, overlapping-factor pigeonhole carry cancellation for Ford g_m, unbordered core almost-all-cut light split and 6-tag heavy split, killed-Laplacian birthday-scale TV law, and Ford 29 / Split 26 certificates.

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence/_index|evidence/]]: Exact integer, Fraction, gmpy2, and 60-digit mpmath.iv verification suite
for L13729 checking all-word H_0 > 3 M for m = 1..7, exact two-tag cap
residues for m = 8..21, exact four-tag margins for m = 22..255, lossless
all-cut Ford checks for m = 1..8, table-free local rule single cycles for
m = 6..9, all 240/240 killed-Laplacian det A simple-path identities across
all roots for m = 2, 3, 4, structural Clause (b) checks, and exact drift
margins plus optional full C/gmpy2 product-tree replay for Ford 29 and
Split 26.

***

**Achieves optimal leading entropy $M/2 - O(M\log m / m^{1/4})$ for
low-discrepancy binary de Bruijn families, gives an explicit
$\operatorname{poly}(m)$-time local successor rule obeying $H_0 > 3 M$ at
every cut for every $m \ge 1$, breaks both canonical and all-cut Ford de
Bruijn bounds by an unbounded factor $g_m = \sqrt{m / (\log_2 m \log_2\log_2 m)}$,
proves almost-all-cut $d m\sqrt{M}$ light split and $2^{2 m/7}$ heavy split
bounds, establishes the exact killed-Laplacian birthday-scale TV law
$O((n^2 + n\ell)/U)$, and records live exact all-cut $H_0 > 3 M$
certificates for Ford 29 and Split 26.**

## Statement

For order $m \ge 1$, put $M = 2^m$, $d = m + 6$, $D = 3^d$, $C = D - 2^d$,
$a = \lfloor \log_2 D \rfloor - 2$, and $H_0 = \log_2(X_0 + 2)$ for positive
integral followers of $2^{a + b} X' = D X + C$ along a circular order-$m$
binary de Bruijn cycle ($\Lambda = M\log_2 D - a M - M/2$).

- **(a) Optimal-entropy low-discrepancy families and all-order local rule (zero-import).**
  - *(a1) Terminal-drift recovery:* Three disjoint equal-length $s$-bit
    factors $F_1, F_2, F_3$ with aligned equal-weight blocks and carries
    $A_j + B_j k_i$ (distinct integers $k_1, k_2, k_3$, primitive annihilator
    $c$, $B = \sum |c_i|$, $2^s > B$) force
    $H_0 > s\log_2 D - \Lambda - \log_2 B$ and $H_0 > a s - 3 t - \log_2 B$
    (where $t$ is the starting index of $F_3$).
  - *(a2) All-order $m \ge 1$ $\operatorname{poly}(m)$ local rule:* For
    every $m \ge 1$, an explicit arithmetic-independent $\operatorname{poly}(m)$-time
    local successor rule generates a circular order-$m$ binary de Bruijn
    cycle obeying $H_0 > 3 M$ at **every** circular cut (all cycles for
    $1 \le m \le 7$; residue-certified two-tag family for $8 \le m \le 21$;
    four-tag full-entropy family of size $2^{M/2 - O(M/m)}$ for all
    $m \ge 22$).
  - *(a3) Polynomial saving in low-discrepancy entropy:* A family
    $\mathcal{F}_m$ of circular order-$m$ binary de Bruijn cycles produced
    by a deterministic $\operatorname{poly}(M)$-time seeded generator
    (taking an $O(m\log m)$-bit template/translation prefix plus routing
    bits) obeys

    $$
    \log_2 |\mathcal{F}_m| \ge \frac{M}{2} - O\!\left(\frac{M\log m}{m^{1/4}}\right),
    $$

    with every cycle having an $(M - O(M/m^{30}))$-arc of centered
    oscillation $O(\sqrt{m\log m})$ and all-cut height
    $H_0 > (3\alpha - 3/2 - o(1)) M = (3.254887502163... - o(1)) M$
    ($\alpha = \log_2 3$); a separate table-free $\operatorname{poly}(m)$-time
    local successor rule generates one such cycle.

- **(b) Unbounded Ford $g_m$ improvement and canonical split bounds.**
  - *(b1) Ford's sequence:* With $g_m = \sqrt{m / (\log_2 m\log_2\log_2 m)}$,
    for all large $m$, every positive integral follower of Ford's order-$m$
    sequence obeys $H_{\mathrm{canonical}} \gg d m\sqrt{M}\, g_m$ and
    $\min_{\mathrm{cuts}} H_0 \gg (d m)^{3/2} M^{1/4}\sqrt{g_m}$, with every
    cut obeying $H_0 \le d m M^{1/2 - \eta}$ ($\eta \in (0, 1/4]$) confined
    to one terminal arc of $O(M^{1 - 2\eta})$ bits preceding `0^m`. Four
    sharp traversal obstructions pin the $4\sqrt{M}$ identical-predicate
    ceiling and quadratic tail sharpness ($N \asymp M^{1/4}, T \asymp M^{1/2}$).
  - *(b2) Canonical split tours (zero-import):* For every fixed
    $\varepsilon > 0$ and large $m$, every completed canonical split-weight
    cycle (independent of bridge and opposite tour) obeys
    $H_0 \gg_\varepsilon d m\sqrt{M}$ on at least $|\mathrm{light}| - \varepsilon M$
    light-side cuts and $H_0 \gg d m\, 2^{2 m / 7}$ at a heavy-side cut.
    Moreover, $(3/4) H_2(1/3) = 0.688721875540...$ is optimal for whole
    pointed-core synchronized light subtrees.

- **(c) Killed-Laplacian birthday-scale TV law (zero-import).**
  Set $\ell = m - 1$, $U = 2^\ell$, and let $P$ be the fair shift transition
  matrix on $\{0, 1\}^\ell$ with $g(u, v) = \sum_{s=0}^{\ell - 1} P^s(u, v)$.
  For a uniform circular order-$m$ de Bruijn cycle and uniform cut, the exact
  Radon–Nikodym density of any simple $\ell$-label path $x_0, \dots, x_n$
  ($r = x_0$) relative to i.i.d. fair bits is $\det A$, where
  $A_{i j} = 2\delta_{i j} + g(x_{i+1}, x_j) - g(x_i, x_j) - g(x_{i+1}, r) + g(x_i, r)$
  ($1 \le i, j < n$). For $n = o(\sqrt{U})$, total variation distance from
  i.i.d. fair bits is $O((n^2 + n\ell)/U)$ (sharp at $n \asymp \sqrt{M}$),
  and hiding any $N = o(\sqrt{M})$ contiguous output bits allows unique
  reconstruction in $\operatorname{poly}(M)$ total time ($\operatorname{poly}(M)$
  visible-prefix scan to determine the full register mask, then $O(m)$ per
  recovered output bit) on $1 - o(1)$ of cuts of $1 - o(1)$ of cycles.

- **(d) Exact all-cut $H_0 > 3 M$ certificates.**
  Every circular cut obeys $H_0 > 1{,}871{,}989{,}110 > 1{,}610{,}612{,}736 = 3 M$
  for Ford order 29 ($d = 35, a = 53$), and
  $H_0 > 220{,}197{,}665$ (light) / $H_0 > 220{,}197{,}660$ (heavy), both
  $> 201{,}326{,}592 = 3 M$, for Canonical Split order 26 ($d = 32, a = 48$,
  independent of bridge and opposite tour). Full self-contained C/`gmpy2`
  product-tree replay is archived in [evidence/main.py](evidence/main.py)
  (`--split26` and `--ford29`).

The complete proof is on [the proof page](_proof.md).

## What it says

Closes the leading-entropy and all-order local-rule fronts for de Bruijn
exclusions on `log_depth_case`, while delivering the first unbounded
improvement $g_m$ past $\sqrt{M}$ (canonical) and $M^{1/4}$ (all-cut) on
Ford's de Bruijn sequence and the exact killed-Laplacian birthday-scale TV
law $O((n^2 + n\ell)/U)$ that explains why contiguous-tail hiding below
$\sqrt{M}$ cannot break de Bruijn register rigidity.

## What it does not give

- A fixed positive exponent increase on Ford's sequence beyond $M^{1/2}$
  (canonical) or $M^{1/4}$ (all-cut) remains open.
- An all-cut asymptotic theorem covering every single cut of canonical
  split-weight tours remains open.

## What was on file and what is new

- **On file:**
  [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]
  provided the discrepancy-adaptive two-sided divisibility framework for
  depth-$d$ plateaus.
- **New here:** full optimal leading entropy $M/2 - O(M\log m / m^{1/4})$
  low-discrepancy de Bruijn families; all-order $m \ge 1$ $\operatorname{poly}(m)$
  local successor rule with $H_0 > 3 M$; unbounded Ford $g_m$ improvement
  and four sharp traversal obstructions; almost-all-cut $d m\sqrt{M}$ light
  split and $2^{2 m/7}$ heavy split bounds; exact killed-Laplacian
  birthday-scale TV law; and live Ford 29 / Split 26 certificates.

## Standing

Proved, tier 0 (author-recorded). Clauses (a), (b2), (c), and (d) Split 26
are **100% zero-import**.

**External literature and dependency roles.**

- **Fredricksen–Maiorana (1978, *Discrete Math.* 23)** and **Cooper–Heitsch
  (2010, *Discrete Math.* 310)**: published peer-reviewed journal citations
  (no dedicated `library/` card yet), supplying the ordered-Lyndon
  characterization of Ford's de Bruijn sequence used in Clause (b1) and
  Clause (d) Ford 29.
- [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]:
  supplies the plateau recurrence and discrepancy-driven height framework.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Extend the canonical-split almost-all-cut bound to every circular cut
  uniformly in the bridge.
