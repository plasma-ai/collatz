---
name: theory/g2_divergence/z/L346_balanced_word_kill/_proof
desc: |
  Proof of L346's closing layer: Lemma M (the master inequality),
  Theorem J6 (the two-step squeeze -- full-phase Sturmian kill at
  every positive drift), the BK-2 assembly over the lemma package
  plus the classical balanced classification, Proposition U, and
  Proposition J7 with the endpoint-corrected threshold s_3*.
tags: []
sources: []
created: 2026-07-24T06:31:19Z
updated: 2026-12-05T02:46:56Z
---

# theory/g2_divergence/z/L346_balanced_word_kill/_proof

***

The lemma package ([lemma_package.md](lemma_package.md)) prices
Sturmian divergence words and kills all slopes below 0.9130901, plus
the characteristic phase at every slope; the residue it left --
Sturmian words with slope alpha in [0.9130901, 1), bounded quotient
ratios, non-characteristic phase -- was posed there as a
max-plus/Ostrowski closure problem. This page closes it with a proof
much simpler than a max-plus eigenvalue computation: a two-step
chaining of the package's own pricing inequality. The survival set is
EMPTY. No max-plus machinery is needed.

Machine leg: `evidence/util/checks_chain.py` (CH0 threshold algebra;
CH1 chain structure + certified floors, 5 angles x 5 phases x 8-13
scales, all cells; CH2 exact-integer end-to-end verification with
true minimal realizers, 10 cells, no floats; CH3 adversarial phases
at a near-cap angle). All package lemmas consumed below (P, P±, B, H,
GS, Prop R, Facts T/A) are proved in the lemma package; classical
imports are flagged where used.

Conventions as in the lemma package: T(x) = (3x+1)/2 for x odd, x/2 for x even;
w(x) = parity word; L3 = log2(3), gamma = 1/L3 = 0.63092975...;
for a Sturmian word of angle (slope) alpha, s := alpha*L3 - 1 is the
drift; q_m are the CF denominators of alpha, eta_m = ||q_m alpha||;
S_m := { t >= 0 : w_t != w_{t+q_m} } is the scale-m mismatch set and
M_m(n) := min{ t >= 0 : n + t in S_m } its hitting time from n;
h_n := log2 x_n. Balance B = 1 throughout (Sturmian).

## 1. Lemma M (the master inequality)

**Lemma M.** Let (x_n) be a divergent T-orbit whose parity word w is
Sturmian of angle alpha with drift s > 0, any phase. Put

    beta := (1+s)(1-gamma),        K := h_0 + c_B + 1 + L3,

with c_B = c_B(1, s) the package's Lemma H supply constant. Then for every
scale m with q_m > L3/s and every n >= 0:

    M_m(n) <= max( beta*q_m + L3 ,  s*(n + q_m) + K ).        (*)

*Proof.* Write M := M_m(n), u := w[n .. n+q_m), o := #ones(u). Balance
gives alpha*q_m - 1 <= o <= alpha*q_m + 1, so o*L3 >= (1+s)q_m - L3 >
q_m by q_m > L3/s: u is supercritical, and Lemma SER-P/P applies to its
pole x_u = -A_u/q_u, q_u = 3^o - 2^{q_m} > 0, A_u = A(u) > 0.

If M <= beta*q_m + L3 there is nothing to prove. Otherwise
M > beta*q_m + L3 >= o(L3-1) + 1 (using o <= alpha*q_m + 1 and
beta = alpha(L3-1) so o(L3-1) <= beta*q_m + (L3-1)). By definition of
M_m, the word sigma^n w agrees with the q_m-periodic word u^inf for at
least agr := q_m + M letters. Fact A gives A_u < 2^{q_m + o(L3-1)} <=
2^{agr - 1}, so Lemma P applied to the positive integer x_n:

    x_n >= (2^{agr} - A_u)/q_u >= 2^{agr-1}/q_u,
    h_n >= agr - 1 - log2 q_u > q_m + M - 1 - o*L3
        >= M - s*q_m - 1 - L3          (o*L3 <= (1+s)q_m + L3).

Lemma H (supply, B = 1): h_n <= h_0 + s*n + c_B. Combining,
M <= s*(n + q_m) + h_0 + c_B + 1 + L3 = s*(n+q_m) + K. QED

Remark (where the +1 is read): Lemma P's floor is the positivity
q_u*x_n + A_u > 0, i.e. the supercritical pole sits on the minus leaf
because A_c(u) = c*A(u) with c = +1. Every kill below routes through
(*). See sec. 6 for the two-sided (P±) variant and the cousin ledger.

## 2. Theorem J6 (the two-step squeeze; full-phase Sturmian kill at every drift)

**Theorem J6.** Let alpha in (gamma, 1) be irrational (equivalently
s = alpha*L3 - 1 in (0, L3-1)) and let rho be ANY phase. No divergent
T-orbit has parity word st(alpha, rho). In particular the package's
residue (s >= 1/sqrt5, bounded ratios, non-characteristic phase) is
EMPTY, and J5(a)/(b)/J3 are subsumed.

Define f(s) := s*(1 + beta) = s*(1 + (1+s)(1-gamma)). The whole proof
rests on:

**Fact F (the golden margin).** f is increasing on (0, L3-1], and

    f(L3-1) = (L3-1)*L3 = L3^2 - L3 = 0.9271436... < 1.

Indeed f(s) <= f(L3-1) since beta = (1+s)(1-gamma) <= L3(1-gamma) =
L3 - 1; and L3^2 - L3 < 1 iff L3 < phi = (1+sqrt5)/2. Numerically
phi - L3 = 0.03307.... So mu := 1 - f(L3-1) = 1 + L3 - L3^2 ≈ 0.0728564
is a uniform positive margin on the ENTIRE admissible drift range.
(Machine CH0; root of f = 1 is s* = 0.62509, safely above the cap
L3 - 1 = 0.58496....)

*Proof of Theorem J6.* Suppose such an orbit (x_n) exists; let K, beta
be as in Lemma M and set K_2 := s*(K + L3 + 2) + K + 2. Since alpha is
irrational, q_m -> infinity; fix any scale m with

    (i)   q_m > L3/s                       (supercriticality),
    (ii)  q_m > (L3 + 2)/(1 - beta)        (note beta <= L3 - 1 < 1,
                                            so q_m >= 9 suffices),
    (iii) q_m > K_2 / (1 - f(s))           (possible by Fact F),
    (iv)  eta_m < min(alpha, 1-alpha)      (the two boundary intervals
                                            A, B of Lemma GS disjoint).

STEP 1 (the first mismatch is early). Apply (*) at n = 0: with
t_0 := M_m(0),

    t_0 <= max(beta*q_m + L3, s*q_m + K) <= beta*q_m + K + L3,

using s <= beta (equivalent to s <= (1-gamma)/gamma = L3 - 1). Note
t_0 < infinity since S_m has density 2*eta_m > 0 (w aperiodic).

STEP 2 (a q_{m+1}-gap event follows immediately). By Lemma GS(i), S_m
is the set of visit times of the rotation orbit to J_m = A u B, with
B = A + alpha; so every visit to B at a time tau >= 1 is preceded by a
visit to A at tau - 1 (here (iv) keeps A, B disjoint). Consequently the
element t_0 belongs to a pair {t*, t*+1} (A-visit then B-visit) with

    t* = t_0,  or  t* = t_0 - 1 = -1   (only when t_0 = 0 is a B-visit
                                        whose A-partner is at time -1).

By Lemma GS(ii) (first return of A takes exactly the two values
q_{m+1}, q_{m+1} + q_m) the next element of S_m after t* + 1 is t* + G
with G in {q_{m+1}, q_{m+1}+q_m}: there is no A-visit in the open
return window, and any B-visit there would be preceded by an A-visit
inside it. Hence at n_1 := t* + 2 (so 1 <= n_1 <= t_0 + 2):

    M_m(n_1) = G - 2 >= q_{m+1} - 2.

Apply (*) at n = n_1:

    q_{m+1} - 2 <= max( beta*q_m + L3 ,  s*(n_1 + q_m) + K ).

Branch (b): q_{m+1} <= beta*q_m + L3 + 2. Impossible: q_{m+1} > q_m
and (ii) gives q_m(1 - beta) > L3 + 2.

Branch (a): using n_1 <= t_0 + 2 and Step 1,

    q_{m+1} <= s*(t_0 + 2 + q_m) + K + 2
            <= s*(1 + beta)*q_m + s*(K + L3 + 2) + K + 2
            =  f(s)*q_m + K_2 .

But q_{m+1} > q_m, so q_m*(1 - f(s)) < K_2, contradicting (iii).

Both branches are impossible; no such orbit exists. QED

**Corollary J6-Q (finite, machine-checkable form; what CH2 verifies).**
Fix alpha, rho, a scale m satisfying (i)+(iv), and compute t*, G, n_1
from the word as above. Every positive integer x whose parity word
agrees with st(alpha, rho) for the first n_1 + q_m + (G-2) letters
satisfies

    log2 x >= [ q_m + (G-2) - 1 - o_{u(n_1)}*L3 ] - [ s*n_1 + c_B ]  =: E_1,

and, when t_0 >= o_{u(0)}(L3-1) + 1, also log2 x >= (q_m + t_0) - 1 -
o_{u(0)}*L3 =: E_0 (this one needs no supply constant at all). The
certified seed floor is max(E_0, E_1), and the proof of J6 shows

    max(E_0, E_1) >= min( (beta - s)*q_m ,  (r_m - f(s))*q_m ) - O_s(1),
    r_m := q_{m+1}/q_m,

which is >= ((1 - s - s^2)/(1+s))*q_m - O_s(1) over all CF geometries
(adversary balances the two events at t_0 ~ q_{m+1}/(1+s); note
1 - s - s^2 > 0 on the admissible range iff s < 1/phi, again L3 < phi).
Machine: CH1 — all 5x5x(8..13) cells have positive, linearly growing
certified floors (cert/q_m in [0.11, 3.1]); cells with E_1 < 0 (t_0
adversarially large) always have E_0 large, confirming the two-branch
max is load-bearing. CH2 — exact-integer verification at 10 cells: the
TRUE minimal realizer r_L of the event prefix (computed exactly as
r_L = -A_L * 3^{-o_L} mod 2^L, cross-validated by simulating T for L
steps and matching every parity letter) satisfies the exact Lemma-P
floor at y = T^{n_1}(r_L), the exact affine-inversion floor at r_L, the
A-condition, and log2 r_L >= E_1, at every cell. CH3 — adversarial
phases at s = 0.58338 (near-cap) achieving prescribed t_0 (max,
E0/E1-balancing, and A-condition-threshold values) still yield min cert/q_m
in [0.44, 0.83]; worst of 60 random phases 0.113; theory worst-case
rate 0.048.

## 3. Theorem BK-2 (full balanced kill) and what it means

**Theorem BK-2.** No divergent T-orbit has a balanced parity word.

*Proof.* An infinite balanced binary word is either ultimately periodic
or Sturmian (classical classification, Morse–Hedlund
[[../library/morse_hedlund_1940_sturmian_trajectories/theorem_3_3|§ 3 and Theorem 3.3 of the 1940 paper]]
/ Coven–Hedlund; skew words are ultimately periodic — classical import,
Tier 0, textbook form
[[../library/lothaire_2002_algebraic_combinatorics_words/theorem_2_1_5|Lothaire Theorem 2.1.5]]).
Ultimately periodic:
Prop R (lemma package; = L11's statement, self-contained proof
there).
Sturmian: by the representation imported in the lemma package's
sec. 3 (Morse–Hedlund
[[../library/morse_hedlund_1940_sturmian_trajectories/theorem_5_3|Theorem 5.3 with § 4 of the 1940 paper]],
in the slope normalization; textbook form
[[../library/lothaire_2002_algebraic_combinatorics_words/theorem_2_1_13|Lothaire Theorem 2.1.13]])
the word is, for an irrational slope alpha and some intercept rho,
the lower mechanical word s(n) = floor(alpha(n+1) + rho) -
floor(alpha n + rho), i.e. [ {n alpha + rho} in [1-alpha, 1) ], the
coding of Lemma GS(i), or the upper one s'(n), with ceilings in place
of floors. Since ceil(y) = floor(y) + 1 - [y in Z],
s'(n) - s(n) = [alpha n + rho in Z] - [alpha(n+1) + rho in Z], and
irrational alpha admits at most one n_0 >= 0 with alpha n_0 + rho in
Z; so s' agrees with s from position n_0 + 1 on (everywhere if there
is no such n_0). For an upper word pass to x_{n_0+1}: it lies on the
same divergent orbit, and its parity word is the lower word of slope
alpha and intercept rho + (n_0 + 1) alpha. So it suffices to treat
lower words, at every phase.
Sturmian with s < 0: Theorem J1 (lemma package, drift). s = 0
(alpha = gamma): Theorem J5(c) (lemma package, via Lemma P±,
logarithmic supply). s > 0:
Theorem J6 above. These exhaust alpha in (0,1). QED

Reading of the constants (the "why now" of the closure):

- The two-step squeeze pays supply cost s*(t_0 + q_m) to reach a demand
  of size q_{m+1}. Step 1 caps t_0 at ~beta*q_m. Total survival need:
  q_{m+1} <= s(1+beta) q_m = f(s) q_m. Since q_{m+1} > q_m always, the
  stratum closes exactly when f(s) < 1 on the admissible range, i.e.
  (L3-1)L3 < 1, i.e. **L3 < phi**: the balanced stratum of 3n+1 dies
  because log2(3) is less than the golden ratio, with 3.3% to spare.
  The same chain on 5n+1 (L5 = log2 5 = 2.3219... > phi) closes only
  s < 0.5338 of the admissible (0, 1.3219): a genuine 5n+1 residue
  remains, as it must — the mechanism is arithmetic, not formal.
- The package's J5 fired one event from the worst-case tower position
  (~q_{m+1} + q_m), needing golden-ratio-frequency large ratios: hence
  the 1/sqrt5 threshold. The squeeze instead uses the n = 0 event to
  FORCE the first mismatch early, then prices the return gap at cost
  ~beta*q_m instead of ~q_{m+1} + q_m. That repositioning is the whole
  content of the squeeze — and it is why the package's empirical probes saw
  kills everywhere in the "open" residue: the long gaps genuinely
  cannot be delayed at any phase, because delaying the FIRST mismatch
  is itself priced.
- Where the +1 is read, chain-audited: (*)'s demand side is Lemma P's
  positivity q_u x + A_u > 0 with A_u = (+1)-signed (L260 T2 sign
  content). On 3n-1 the analogous (*) cannot be written (supercritical
  poles positive); on divergence words P± substitutes (see sec. 6), so
  the twin analog of J6/BK-2 is TRUE but asserts nothing about twin
  cycles (periodic words, exempt) — fence-compliant per the package's
  sec. 9 analysis, which carries over verbatim.

Scope honesty: BK-2 closes the zero-entropy, complexity-(n+1) stratum
at ALL drifts and phases. It does not touch the positive-entropy
shallow-horn language of G2' (bounded-run words at complexity 2^{ck});
divergence words, if any, have CLT-fluctuating one-counts (unbalanced
at every B by L10-type fluctuation arguments — not claimed here). The
value is structural: (1) it is, to our knowledge, the first COMPLETE
closure of a natural infinite complexity stratum on the divergence
side, one level above periodic (L11/L260); (2) the width-L3 Sturmian
stratum (the L320 lane, filed as
[[theory/wall/strips/L320_pinch_width_classification/_index|L320]]; cited
here as context, not consumed) is exactly
the alpha = gamma member of the killed family (package J5(c)) and its
whole slope family is now dead at every phase; (3) the kill functional is
constructive and per-scale certified, so any future word class that
embeds long Sturmian windows inherits quantitative floors.

## 4. Proposition U (universal early-repetition law; balance-free bonus)

The squeeze's Step-1 event needs no balance at all; isolating it gives
a law for EVERY positive T-orbit (divergent or not), stated here
because it is the natural export of the squeeze mechanism to
arbitrary (positive-entropy) words:

**Proposition U.** Let (x_n) be any T-orbit of positive integers, w its
parity word, o_n := #ones(w[0..n)). Let u := w[n..n+p) be supercritical
(3^{o_u} > 2^p), and suppose w has a p-periodic stretch at n of length
lambda >= p + o_u*(L3-1) + 1 (i.e. w_{n+t} = w_{n+t+p} for
0 <= t <= lambda - p - 1). Then

    lambda <= o_n*(L3 - 1) + o_u*L3 + log2(x_0 + 1) + 1
           <= (L3-1)*n + L3*p + log2(x_0 + 1) + O(1).

*Proof.* Demand: as in Lemma M (the lambda-hypothesis is exactly the
A-condition), h_n >= lambda - 1 - o_u*L3. Supply, unconditional: from
Fact A, x_n = (3^{o_n} x_0 + A_n)/2^n <= 2^{o_n L3 - n} x_0 +
(3/2)^{o_n} <= 2^{o_n(L3-1)}(x_0 + 1). Combine. QED

Sharpness: x_0 = 2^k - 1 (word 1^k ...) meets it within L3 + 1 bits at
n = 0, p = 1. Sign content, falsified on the twin: on 3n-1 the orbit
of 5 has word (110)^inf — a supercritical (o=2, l=3) periodic stretch
of INFINITE length with bounded x_0, so Proposition U is FALSE for
3n-1. It is a genuinely signed, balance-free, universal law: "positive
3n+1 orbits cannot afford long supercritical repetitions early" — the
minus-leaf pricing in its purest exportable form. (5n+1: holds, same
proof.) Not machine-checked separately; it is the n = 0 / E_0 member
of the CH1/CH2 family (E_0 is exactly this law at p = q_m), which is
machine-checked at every cell.

## 5. Proposition J7 (first step off the balanced stratum: rotation words, complexity 2n)

Status: proof written below in full; machine leg `checks_j7.py`
verifies the threshold algebra (J7A: the exact root
s_3* = 0.27325... — 5-dp machine display 0.27326 — and regime
validity), the GS' structure (J7B: S_m = two SINGLETON visit streams,
zero adjacent pairs — geometry genuinely different from the Sturmian
pair structure — with per-stream return gaps exactly in
{q_{m+1}, q_{m+1}+q_m} at every sampled cell), and exact-integer
certified floors from the three chain events growing to 10^3-10^4 bits
at 2 angles x 4 densities x 2 phases x 6-11 scales (J7C; kills observed
even at s = 0.4, above the proven threshold — the theorem claims only
s < s_3*). The discrepancy-supply Lemma H' is paper-only (the numeric
functional avoids it entirely via exact affine inversion). Confidence:
higher than medium on structure and constants; H' unaudited.

Setting: a (binary) rotation word of angle alpha (irrational) and
interval length c in (0,1), phase rho: w_t = [ {t*alpha + rho} in
[1-c, 1) ], with c not in Z + alpha*Z (c in {alpha, 1-alpha} gives a
Sturmian word, covered by J6/BK-2; the other c in Z + alpha*Z give
bounded-remainder words that are not 1-balanced and are covered by
neither J6 nor this proposition). These words have eventual factor
complexity 2n (Alessandri–Berthé Theorem 10 with its remark: from the
connectedness index on, when 1, alpha and the boundaries are rationally
independent; classical import, its fit to this coding unresolved on that
card) and are NOT balanced (Kesten: [1-c,1) is a bounded-remainder interval
iff c in Z + alpha*Z) — so BK-2 says nothing about them. Drift
s := c*L3 - 1.

(a) Supply with discrepancy correction (Lemma H'). The Lemma H proof
consumes balance only through suffix-window one-counts; replacing
B-balance by the coding discrepancy D(h) := sup over windows of
|#ones - c*h| gives, for s > 0, h_n <= h_0 + s*n + L3*D*(n) + O_s(1)
where D*(n) := max_{h<=n} D(h). By unique ergodicity of the rotation,
D(h) = o(h) for EVERY irrational alpha (Weyl), and D(h) = O(log h) for
bounded partial quotients. Demand side likewise: o_u <= c*q_m + D(q_m).
All chain inequalities below then close with o(q_m) corrections, so the
theorem needs no Diophantine hypothesis, only per-angle thresholds.

(b) Mismatch geometry (GS'). S_m = { t : w_t != w_{t+q_m} } is the
visit set of x_t = {t alpha + rho} to J_m = A u B, where A, B are the
two half-open intervals of length eta_m abutting the partition points
1-c and 1 (0) on the side determined by sign(q_m alpha - p_m) — same
proof as the package's GS(i), which never used c = 1-alpha except in the
pairing B = A + alpha. For c not in Z + alpha*Z the two points are in
distinct rotation cosets, so A-visits and B-visits are separate
singleton streams; each stream separately has the GS(ii) two-value
return law {q_{m+1}, q_{m+1}+q_m} (GS(ii) holds for ANY interval of
length exactly eta_m). Take m with eta_m < dist(1-c, 1) so A, B are
disjoint.

(c) The three-step squeeze. Let t_A, t_B be the first A- and B-visit
times, t_0 = min(t_A, t_B) = M_m(0), t_2 = max(t_A, t_B). The master
inequality (*) holds verbatim (its proof used only Lemma P + supply +
one-counts, now via (a)). Chain, writing O() for s-and-angle constants:

  Step 1 (n = 0):       t_0 <= beta*q_m + O(o(q_m)).
  Step 2 (n = t_0 + 1): the next element of S_m after t_0 is
      min(t_other, t_0 + G_0), G_0 >= q_{m+1} (own-stream return).
      If the return fires first we are in the J6 endgame (kill, as
      f(s) < 1 a fortiori below); otherwise survival forces
      t_2 <= t_0 + max(beta*q_m, s*(t_0 + q_m)) + O(o(q_m)).
  Step 3 (n = t_2 + 1): both streams have been visited; every later
      element of S_m is a return, hence >= t_0 + q_{m+1}. Since
      t_2 - t_0 <= max(beta, f(s))*q_m + O(o(q_m)) < q_{m+1} - 1 (for
      q_m past a threshold), M_m(t_2 + 1) >= t_0 + q_{m+1} - t_2 - 1,
      and (*) gives
      q_{m+1} <= (t_2 - t_0) + max(beta*q_m, s*(t_2 + q_m)) + O(o(q_m)).

  With u_1 := max(beta, f(s)) (= beta for s <= 0.32910) and
  g(s) := u_1 + max(beta, s*(1 + beta + u_1)), survival at scale m
  forces q_{m+1} <= g(s)*q_m + o(q_m); q_{m+1} > q_m kills whenever
  g(s) < 1.

**Proposition J7.** No divergent T-orbit has a rotation-word parity
word (any irrational alpha, any phase, any interval with
c not in Z + alpha*Z) with drift s = c*L3 - 1 in (0, s_3*), where s_3*
is the root of 2*nu*s^2 + (1+3*nu)*s + nu - 1 = 0, nu := 1 - gamma:

    s_3* = 0.27325...   (i.e. ones-density c < 0.80333...).

(For s < 0 the H'-supply makes the orbit bounded — dead; s = 0 needs
the P± logarithmic-supply variant, not claimed here.) In the u_1 = beta
regime (valid since s_3* < 0.32910) the survival bound is g(s) =
beta + s(1 + 2 beta) and g(s_3*) = 1 by the quadratic above.

Reading: each additional partition point of the coding costs one more
chain step and one more factor of supply, shrinking the killable drift
range (Sturmian/1 point-pair: all s; two points: s < 0.273; k points:
s < s_k* -> 0). The squeeze climbs the complexity ladder but with
geometrically decaying reach — consistent with the corpus expectation
that the positive-entropy shallow-horn language needs a genuinely new
supply-demand ledger, not more chaining.

## 6. Cousins and wall compliance (delta to the lemma package)

Everything in the lemma package's sec. 9 carries over; the two
additions:

- Theorem J6/BK-2 on 3n-1: Lemma P is unavailable (poles positive),
  but on a DIVERGENT twin orbit P± (lemma package) substitutes with cost
  log2|q_u| — same exponent — so twin-J6/BK-2 are TRUE statements with
  the same proof shape; they say nothing about twin cycles (periodic
  words). The sign remains load-bearing exactly at the periodic
  stratum. Proposition U is the clean separator: FALSE on 3n-1
  (witness: 5, word (110)^inf), TRUE on 3n+1 and 5n+1 — a universal,
  balance-free, signed law.
- The closure constant is map-specific: closure of the full balanced
  stratum <=> L3 < phi (Fact F). For 5n+1, L5 > phi and the chain
  leaves s in [0.5338, 1.3219) open — the method does not fake
  uniformity across maps (and believed-divergent 5n+1 orbits, with
  CLT words at s ~ 0.161, are inside the killed range but not
  balanced, so nothing false is asserted).

## 7. Honesty ledger

- Theorem J6, Corollary J6-Q, Theorem BK-2, Proposition U: proven
  here modulo the package lemmas (P, P±, H, GS, B, Prop R, Facts T/A)
  and two
  classical imports (balanced-word classification; Slater-degenerate
  return structure already inside the package's GS). The balanced-word
  classification is read under the terminology, sidedness and
  normalization conventions recorded on the Morse-Hedlund card (see the
  claim card). The Slater structure is read in print at
  [[../library/slater_1967_pcps/three_gap_theorem|Slater's three-gap theorem]]
  (claims checked on Slater's print, which states it for the
  interval [0, phi); no proof verified); listing it here among the
  classical imports sits beside the
  lemma package's record that Lemma GS is self-contained -- a
  consumer-side inconsistency recorded, not resolved. Machine-verified at
  every claimed numeric (CH0-CH3, all PASS).
- Proposition J7: proven on paper; structure + constants + exact
  floors machine-verified (`checks_j7.py`, structure PASS with
  floors printed transparently -- J7C floors are non-monotone and
  shown as data); the
  discrepancy-supply Lemma H' is the one paper-only ingredient
  (standard argument, but audit it in the verifier batch).
- The lemma package's residue table (sec. 10 there) is superseded:
  every row of the Sturmian stratum is now DEAD.
- Priority for verification (fresh-context adversarial batch, in
  order): Lemma M -> Theorem J6 (the two steps + branch algebra +
  Fact F) -> BK-2 assembly -> package Lemmas P/H/GS (its inputs) ->
  Prop U -> J7.
- What this does NOT do: G2' shallow horn needs the positive-entropy
  bounded-run language, which is strictly bigger than anything with
  rotation structure. BK-2 retires the ordered end of the spectrum and
  sharpens the frontier: the enemy is now provably disordered — any
  divergence word must be unbalanced at every scale window (violating
  1-balance infinitely often is now a THEOREM-level constraint usable
  by other lanes, e.g. as an input fence for run-capped strata floors).

## Assembled statement

**THEOREM BK-2 (headline).** No divergent T-orbit of 3n+1 has
a balanced parity word. Equivalently: every T-orbit of positive
integers whose parity word is 1-balanced is bounded. The proof is
constructive per scale, with certified seed floors growing at rate
>= ((1-s-s^2)/(1+s)) * q_m at every phase, and the closure of the full
stratum is equivalent to the inequality log2(3) < (1+sqrt5)/2.
