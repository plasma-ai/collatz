---
name: theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness
desc: |
  Effective weighted Matveev linear headroom max(1, H, H') >= L > 2^(-48) Z
  on positive-clearance stretches (2 G <= 3 d') and all ordinary hops (with
  L > 2^(-104) Z), plus the Bugeaud-Laurent Thm 3 bound g + d' <= 90000 lam P^4
  giving source-only ln max(2, m) > 2^(-48) d on ordinary hops with d' >= d/2;
  sharp fixed-W ordinary-hop return finiteness upgrading L13725(b) to c < log_2 3
  (sharp at W = 1) via Evertse Thm 2; and exclusions of W1-W4 via VW Satz / plateaus.
tags: []
sources:
  - "E. M. Matveev, An explicit lower bound for a homogeneous rational linear form in the logarithms of algebraic numbers. II, Izv. Math. 64(6) (2000), 1217–1269, Corollary 2.3 (library/matveev_2000_linear_forms)"
  - "Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres algébriques, J. Number Theory 61 (1996), 311–342, Theorem 3 (library/bugeaud_laurent_1996_padic_distance_powers/theorem_3)"
  - "J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Math. 53(2) (1984), 225–244, Theorem 2 (library/evertse_1984_sums_of_s_units/theorem_2)"
  - "K. Väänänen and R. Wallisser, Zu einem Satz von Skolem über lineare Unabhängigkeit von Werten gewisser Thetareihen, Manuscripta Math. 65(2) (1989), 199–212, Satz (library/vaananen_wallisser_1989_tschakaloff_independence/satz)"
id: L13743
statement: |
  Use the positive integer shortcut map T(x) = x/2 (x even), (3 x + 1)/2
  (x odd), and set sigma = log_2 3 = 1.584962500721... and
  beta_0 = (5 - 3 sigma)/2 = 0.122556248918... > 3/25. At a maximal odd-run
  start write x + 1 = 2^d m (d >= 1, m >= 1 odd) and H = log_2 m; at a later
  odd-run start write x' + 1 = 2^(d') m' and H' = log_2 m'. From the even exit
  of the first odd run to the later start take G >= 1 shortcut steps including
  o >= 0 odd steps (beginning with an even step), so 2^A m' = 3^s m + C with
  A = G + d', s = d + o, 0 < C <= 2^G (3/2)^o odd (on an ordinary hop, o = 0,
  G = g = v_2(3^d m - 1) >= 1, C = 2^g - 1). Set Z = sigma d + H = log_2(3^d m),
  u = m / gcd(m, m'), v = m' / gcd(m, m'), L = max(1, ln max(u, v)),
  lam = ln max(2, m), and P = max(10, 2 + ln(1 + d / lam)).
  (a) EFFECTIVE WEIGHTED LINEAR HEADROOM AND CONDITIONAL SOURCE-ONLY FLOOR
  (relative to published Matveev (2000) Corollary 2.3 and Bugeaud-Laurent
  (1996) Theorem 3):
  (a1) Positive-clearance stretches: whenever 2 G <= 3 d', one has
  h' = d' + H' <= Z / beta_0 and
      max(1, H, H') >= max(1, log_2 u, log_2 v) >= L > 2^(-48) Z >= 2^(-48) beta_0 d'.
  (a2) All ordinary hops (no clearance hypothesis): for every ordinary hop
  (o = 0, G = g),
      max(1, H, H') > 2^(-48) Z    and    L > 2^(-104) Z.
  (a3) Source-only 2-adic bound and depth-comparable linear floor: for every
  ordinary hop,
      g + d' <= 90000 lam P^4 <= 9 * 10^8 lam (1 + ln d)^4.
  In particular, for every ordinary hop satisfying d' >= d / 2,
      ln max(2, m) > 2^(-48) d
  (and more generally d' >= kappa d for fixed kappa > 0 yields an effectively
  invertible positive linear floor lam > c(kappa) d). Neither the ordinary-hop
  nor the depth-comparability hypothesis can be dropped: for m = 1 and every
  odd d >= 2^48 + 1, g = d' = 1 (even obeying 2 g < 3 d') while
  ln max(2, m) = ln 2 < 2^(-48) d; and m = 1, g = 3, d = 2 e with
  9^e == -7 (mod 2^n) yields ordinary hops with m = 1 and d' >= n - 3
  arbitrarily large.
  (b) SHARP FIXED-DISTANCE RETURN FINITENESS AND W1-W4 EXCLUSIONS
  (relative to published Evertse (1984) Theorem 2 and Vaananen-Wallisser
  (1989) Satz):
  (b1) Fix an integer W >= 1 and real delta > 0. There exists a finite
  (ineffective) constant C_(W, delta), independent of the chain, such that
  every positive integer chain of W consecutive ordinary hops
  (d_0, g_0, m_0) -> ... -> (d_W, m_W) with u = m_0 / gcd(m_0, m_W) and
  v = m_W / gcd(m_0, m_W) satisfies
      S = log_2(u v) >= (1 - delta)(sigma d_0 + sum_(j = 1)^W d_j) - C_(W, delta).
  Consequently, for every fixed real c < sigma = log_2 3 = 1.584962500721...,
  there are only finitely many positive integer W-hop ordinary chains with
  log_2(u v) <= c d_0, upgrading L13725(b) from 2 - sigma = 0.4150374992... to
  the sharp common threshold sigma. Sharpness holds already at W = 1 via the
  infinite integer family m_0 = 1, d_0 >= 1 odd (g_0 = d_1 = 1, u = 1,
  v = (3^(d_0) + 1)/4 < 3^(d_0), S / d_0 -> sigma from below). Over positive
  odd-denominator rationals, integrality is essential: for every d >= 1, g = d
  and m = (2^d - 1)/(4^d - 3^d) give x = 2^d m - 1 > 0 with odd denominator
  and exact one-hop equal-bank return u = v = 1.
  (b2) None of the four infinite ordinary-hop schedules (d_i, g_i)_(i >= 0) —
  W1: (20 + i, floor((20 + i)/2)), W2: (20 + i, floor(29 (20 + i)/50)),
  W3: (20 + floor(log_2(i + 1)), floor(d_i / 2)), W4: (20 + i, 1) — nor any
  tail obtained by deleting finitely many initial hops, is followed by a fixed
  positive integer. (W1, W2, W4 use Vaananen-Wallisser (1989) Satz at p = 2,
  derivative order 0, with l = 4, 100, 1; W3 is elementary via constant-depth
  plateau divisibility.)
  [map: shortcut T on positive integers]
status: proved
tier: 0
depends_on:
  - L13725
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_proof|_proof]]: Complete self-contained proof of L13743 given published Matveev (2000) Corollary 2.3, Bugeaud-Laurent (1996) Theorem 3, Evertse (1984) Theorem 2, and Vaananen-Wallisser (1989) Satz: weighted linear headroom on clearance stretches and all ordinary hops, two-stage 2-adic source bound and d' >= d/2 floor, sharp W-hop return threshold c < log_2 3 via interlacing dyadic valuations, and W1-W4 exclusions.

[[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for L13743 covering all explicit inversion constants, 10,784 finite mixed stretches with 927 clearance checks, source-only boundary families, 4,096 signed W-hop Evertse bridges, rational equal-bank cycles, W1/W2/W4 theta second-difference and inequivalence checks, least 20-hop lifts, and W3 plateau entry bounds.

***

**Establishes effective weighted Matveev linear headroom
$\max(1, H, H') \ge L > 2^{-48} Z$ on every positive-clearance stretch
($2 G \le 3 d'$) and $\max(1, H, H') > 2^{-48} Z$, $L > 2^{-104} Z$ on every
ordinary hop (removing the $\log d$ divisor), proves the Bugeaud–Laurent
Theorem 3 source-only bound $g + d' \le 90000\,\lambda P^4$ yielding
$\ln \max(2, m) > 2^{-48} d$ on every ordinary hop with $d' \ge d/2$, upgrades
`L13725(b)`'s fixed-$W$ return finiteness threshold from $2 - \log_2 3$ to the
sharp common threshold $c < \log_2 3 = 1.584962500721...$ (sharp already at
$W = 1$), and excludes all four infinite control words `W1`–`W4` and their
tails.**

## Statement

Use the positive integer shortcut map $T(x) = x/2$ ($x$ even), $(3 x + 1)/2$
($x$ odd), and put $\sigma := \log_2 3 = 1.584962500721...$ and
$\beta_0 := (5 - 3\sigma)/2 = 0.122556248918... > 3/25$. At a maximal odd-run
start write $x + 1 = 2^d m$ ($d \ge 1$, $m \ge 1$ odd) and $H := \log_2 m$; at
a later odd-run start write $x' + 1 = 2^{d'} m'$ and $H' := \log_2 m'$. From
the even exit of the first odd run to the later start take $G \ge 1$ shortcut
steps including $o \ge 0$ odd steps (beginning with an even step), so
$2^A m' = 3^s m + C$ with $A = G + d'$, $s = d + o$, and
$0 < C \le 2^G (3/2)^o$ odd (on an ordinary hop, $o = 0$,
$G = g = v_2(3^d m - 1) \ge 1$, $C = 2^g - 1$). Put
$Z := \sigma d + H = \log_2(3^d m)$, $u := m/\gcd(m, m')$,
$v := m'/\gcd(m, m')$, $L := \max(1, \ln \max(u, v))$,
$\lambda := \ln \max(2, m)$, and $P := \max(10, 2 + \ln(1 + d/\lambda))$.

- **(a) Effective weighted linear headroom and conditional source-only floor**
  *(relative to published
  [[../library/matveev_2000_linear_forms/_index|Matveev (2000), Corollary 2.3]]
  and
  [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent (1996), Theorem 3]])*.
  1. *(Positive-clearance stretches)* Whenever $2 G \le 3 d'$, one has
     $h' := d' + H' \le Z / \beta_0$ and
     $\max(1, H, H') \ge \max(1, \log_2 u, \log_2 v) \ge L > 2^{-48} Z \ge 2^{-48} \beta_0 d'$.
  2. *(All ordinary hops)* Without any clearance hypothesis, every ordinary hop
     ($o = 0, G = g$) satisfies $\max(1, H, H') > 2^{-48} Z$ and
     $L > 2^{-104} Z$.
  3. *(Source-only $2$-adic bound and depth-comparable linear floor)* For every
     ordinary hop,
     $g + d' \le 90000\,\lambda P^4 \le 9 \cdot 10^8\,\lambda (1 + \ln d)^4$.
     In particular, for every ordinary hop with $d' \ge d/2$,
     $\ln \max(2, m) > 2^{-48} d$ (and $d' \ge \kappa d$ for fixed
     $\kappa > 0$ gives an effectively invertible positive linear floor
     $\lambda > c(\kappa) d$). Both hypotheses are necessary: $m = 1$ with odd
     $d \ge 2^{48} + 1$ gives $g = d' = 1$ (even obeying $2 g < 3 d'$) while
     $\ln \max(2, m) = \ln 2 < 2^{-48} d$; and $m = 1, g = 3, d = 2 e$ with
     $9^e \equiv -7 \pmod{2^n}$ gives ordinary hops with $m = 1$ and
     $d' \ge n - 3$ arbitrarily large.

- **(b) Sharp fixed-distance return finiteness and `W1`–`W4` exclusions**
  *(relative to published
  [[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]]
  and
  [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz]])*.
  1. *(Sharp $W$-hop return threshold)* Fix an integer $W \ge 1$ and real
     $\delta > 0$. There exists a finite (ineffective) constant
     $C_{W, \delta}$, independent of the chain, such that every positive
     integer chain of $W$ consecutive ordinary hops
     $(d_0, g_0, m_0) \to \dots \to (d_W, m_W)$ with
     $u = m_0/\gcd(m_0, m_W)$ and $v = m_W/\gcd(m_0, m_W)$ satisfies
     $S := \log_2(u v) \ge (1 - \delta)(\sigma d_0 + \sum_{j=1}^W d_j) - C_{W, \delta}$.
     Consequently, for every fixed real $c < \sigma = \log_2 3 = 1.584962500721...$,
     only finitely many positive integer $W$-hop ordinary chains obey
     $\log_2(u v) \le c d_0$, upgrading
     [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(b)]]
     from $2 - \sigma = 0.4150374992...$ to the sharp common threshold $\sigma$.
     At $c = \sigma$, the $W = 1$ integer family $m_0 = 1$, $d_0 \ge 1$ odd
     ($g_0 = d_1 = 1$, $u = 1$, $v = (3^{d_0} + 1)/4 < 3^{d_0}$) is infinite
     with $S/d_0 \to \sigma$ from below. Over positive odd-denominator
     rationals, $g = d$ and $m = (2^d - 1)/(4^d - 3^d)$ ($d \ge 1$) give
     infinitely many one-hop equal-bank returns ($u = v = 1$).
  2. *(Exclusions of `W1`–`W4`)* None of the four exact infinite ordinary-hop
     schedules $(d_i, g_i)_{i \ge 0}$ — `W1`: $(20 + i, \lfloor (20 + i)/2 \rfloor)$,
     `W2`: $(20 + i, \lfloor 29(20 + i)/50 \rfloor)$,
     `W3`: $(20 + \lfloor \log_2(i + 1) \rfloor, \lfloor d_i/2 \rfloor)$,
     `W4`: $(20 + i, 1)$ — nor any tail obtained by deleting finitely many
     initial hops, is followed by a fixed positive integer. (`W1`, `W2`, `W4`
     use Väänänen–Wallisser (1989) Satz at $p = 2$, derivative order $0$, with
     $\ell = 4, 100, 1$; `W3` is elementary via constant-depth plateau
     divisibility.)

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) upgrades unweighted linear-forms headroom bounds of order
$d / \log d$ to completely effective **linear** bounds without a $\log d$
divisor by retaining Matveev's weighted parameter
$B = \max(1, \max_j |b_j| A_j / A_3)$ with $A_3 = L$ in the denominator.
On positive-clearance stretches ($2 G \le 3 d'$, which holds on every eventual
`H1` present-dominated hop by `L577`), the reduced bank-ratio height $L$ itself
exceeds $2^{-48} Z$; on arbitrary ordinary hops with no clearance requirement,
combining Matveev with Bugeaud–Laurent Theorem 3 preserves
$\max(1, H, H') > 2^{-48} Z$ and $L > 2^{-104} Z$, while two applications of
Bugeaud–Laurent Theorem 3 yield the source-only bound
$g + d' \le 90000\,\lambda P^4$ and the explicit linear source floor
$\ln \max(2, m) > 2^{-48} d$ whenever $d' \ge d/2$.

Clause (b) closes the gap between `L13725(b)`'s $2 - \log_2 3 = 0.4150374992...$
and the exact one-hop endpoint $\log_2 3 = 1.584962500721...$: applying Evertse
Theorem 2 at $\infty$ to the reduced pair $(v 2^A, -u 3^D)$ and at $3$ to the
$(2 W + 1)$-term expanded signed ordinary bridge (whose dyadic valuations
interlace strictly, certifying nondegeneracy in one line) pins down the sharp
common threshold $c < \log_2 3$ for every fixed $W \ge 1$. Separately, `W1`,
`W2`, and `W4` are excluded via the $2$-adic Väänänen–Wallisser Satz on
$4, 100, 1$ inequivalent theta-series points, and `W3` is excluded elementarily
by exact $B^s$-divisibility across its constant-depth plateaus.

## What it does not give

- **No proof of `L527` or uniform growing-$W$ Evertse constant.** Clause (b1)
  inherits the ineffective, $W$-dependent constant of Evertse (1984) Theorem 2
  and does not extend to growing hop distance $W \to \infty$ or to arbitrary
  aperiodic schedules.
- **No unqualified source-only linear floor.** Clause (a3) explicitly documents
  the $m = 1$ counterfamilies showing that $d' \ge d/2$ (or $d' \ge \kappa d$)
  and the ordinary-hop hypothesis cannot be omitted from the source-only floor.
- **No independent proof verification of imported literature.** All four
  published theorems (Matveev 2000 Corollary 2.3, Bugeaud–Laurent 1996
  Theorem 3, Evertse 1984 Theorem 2, Väänänen–Wallisser 1989 Satz) are
  consumed at their library read status (*claims checked; published proofs
  unread/unverified*).

## What was on file and what is new

- **On file:** `L577` framed the `H1` anchor-clearance reduction; `L591` and
  `L3973` recorded unweighted linear-forms import interfaces and signed $2$-adic
  dependent faces; `L1452` recorded stretch composition; `L13725(b)` proved
  fixed-$W$ wild-prime return finiteness up to $c_0 < 2 - \log_2 3 = 0.4150374992...$;
  and `L602`/`L3864` treated related quasi-affine / constant-gap ramps.
- **New here:** effective log-free linear headroom $L > 2^{-48} Z$ on clearance
  stretches and $\max(1, H, H') > 2^{-48} Z$, $L > 2^{-104} Z$ on all ordinary
  hops; the explicit two-stage Bugeaud–Laurent Theorem 3 source bound
  $g + d' \le 90000\,\lambda P^4$ and conditional linear source floor
  $\ln \max(2, m) > 2^{-48} d$ for $d' \ge d/2$; the sharp common $W$-hop
  return threshold $c < \log_2 3$ upgrading `L13725(b)`; and complete
  exclusions of `W1`–`W4` and all their tails.

## Standing

Proved, tier 0 (author-recorded by Plasma AI), conditional on the four
carded published theorems at their library read status (*claims checked; proofs
unread/unverified*):
[[../library/matveev_2000_linear_forms/_index|Matveev (2000), Corollary 2.3]],
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud–Laurent (1996), Theorem 3]]
(explicit-constant Theorem 3, not Theorem 2 which carries an unspecified
cutoff),
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2]],
and
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz]].
Clause (b2)'s exclusion of `W3` is completely elementary (zero external
imports).

**Dependency roles.**

- [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725]]:
  Clause (a) supplies the exact $W$-hop ordinary-anchor cylinder bridge
  parameterization and Clause (b) supplies the prior return-finiteness
  threshold $c_0 < 2 - \log_2 3$ upgraded here to $c < \log_2 3$.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/evidence/main.py
```

Default (full) mode runs in under three seconds and verifies all 256-bit
`flint.arb` inversion and window inequalities, $10{,}784$ finite mixed stretches
($927$ with clearance $2 G \le 3 d'$), both source-only $m = 1$ boundary
families, $4{,}096$ signed $W$-hop Evertse bridges ($1 \le W \le 4$), $12$
rational equal-bank cycles, all `W1`/`W2`/`W4` theta second-difference and
$q_\theta^\mathbb{Z}$-inequivalence relations, least $20$-hop lifts for
`W1`–`W4`, and `W3` plateau bounds through $j = 9$. Pass `--quick` (under one
second) for reduced finite enumeration ranges while retaining all constant,
theta, and control checks.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Seek a growing-window ($W \to \infty$) substitute for fixed-arity Evertse
      Theorem 2 on actual `H1` chains toward
      [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
