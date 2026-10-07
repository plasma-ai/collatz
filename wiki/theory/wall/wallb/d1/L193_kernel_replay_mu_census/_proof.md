---
name: theory/wall/wallb/d1/L193_kernel_replay_mu_census/_proof
title: Proof
desc: |
  Proof of L193: the margin identity; LTE exactness by direct
  valuation; the attainment family's forced word, numerator
  bar_3(r), and class; the minima and the r = 4 peak; second
  bar-chains from the order of 2 mod 3^r; the q = 9 and q = 17
  instances (completion congruence re-derived); census method,
  completeness in range, the bar-empty corner with its W1-tight
  read, the C2'b fence, and the forward-scan second route with its
  completeness bound.
tags: []
sources: []
created: 2026-07-24T02:22:16Z
updated: 2026-10-07T20:19:54Z
---

# Proof

***

Throughout, chains are INTO-1 odd chains in orbit order: q v_i + c =
2^(e_i) v_(i+1) with v_(i+1) odd (so e_i = v_2(q v_i + c) is forced),
v_r = 1, class (r, E) with E = sum e_i. Unwinding the relation r times
gives the margin identity: with s_i = e_0 + ... + e_(i-1) (s_0 = 0)
and rho = sum_i q^(r-1-i) 2^(s_i),

2^E - q^r v_0 = c rho.

Every claim below is an identity or a finite computation; the
evidence re-runs all of them in exact integer arithmetic.

## 1. The kernel replay

**LTE exactness.** nu_3(2^(3^(r-1)) + 1) = r for r <= 6. This is the
lifting-the-exponent identity for odd n: nu_3(2^n + 1) =
nu_3(2 + 1) + nu_3(n) = 1 + nu_3(n); at n = 3^(r-1) that is r. The
replay does not consume
LTE as a theorem: it computes the 3-adic valuation of the integer
2^(3^(r-1)) + 1 directly for each r <= 6 and finds exactly r.

**The attainment family.** Fix r and set j = (3^(r-1) + 1)/2. By LTE
exactness, t + 1 = (2^(3^(r-1)) + 1)/3^r is a positive integer, and
v_0 = 2^r (t + 1) - 1 is odd. Claim: the forced chain from v_0 with
c = +1 has word (1, ..., 1, 2j) (r - 1 ones) and hits 1.

Write v_0 = 2^r (t+1) - 1. Then 3 v_0 + 1 = 3 * 2^r (t+1) - 2 =
2 (3 * 2^(r-1) (t+1) - 1) with the bracket odd, so e_0 = 1 and v_1 =
3 * 2^(r-1) (t+1) - 1. Inductively v_i = 3^i 2^(r-i) (t+1) - 1 with
e_i = 1 while i < r - 1, since 3 v_i + 1 =
2 (3^(i+1) 2^(r-i-1) (t+1) - 1) has odd bracket for r - i - 1 >= 1.
At i = r - 1: v_(r-1) =
3^(r-1) 2 (t+1) - 1, and 3 v_(r-1) + 1 = 3^r 2 (t+1) - 2 =
2 (3^r (t+1) - 1) = 2 (2^(3^(r-1)) + 1 - 1) = 2^(3^(r-1) + 1), so the
last letter is e_(r-1) = 3^(r-1) + 1 = 2j and v_r = 1. The class is
(r, E) with E = (r - 1) + 2j = r + 3^(r-1).

The numerator of the all-ones-then-2j word telescopes: rho =
sum_(i=0)^(r-1) 3^(r-1-i) 2^i = 3^r - 2^r = bar_3(r) (the geometric
sum (3^r - 2^r)/(3 - 2)). The margin identity then reads 2^E -
3^r v_0 = bar_3(r), which the evidence checks as an exact integer
equation for every r <= 6.

**Minima and the peak.** The family's v_0 at r = 1, 2, 3, 4 evaluates
to 1, 3, 151, 26512143 — the known bar-attaining minima (minimality
is the kernel row's theorem, consumed not re-proved). The r = 4 chain
visits 26512143 -> 39768215 -> 59652323 -> 89478485 -> 1: its peak
89478485 exceeds 10^7 and 2 * 10^6, the two historical value fences —
so the witness is invisible to any value-fenced enumeration, which is
why the census below enumerates words, not values.

**Second bar-chains.** For the bar to be realized at exponent E the
margin identity forces 2^E == bar_3(r) (mod 3^r); since 2 has
multiplicative order 2 * 3^(r-1) modulo 3^r, the admissible exponents
form an arithmetic progression of common difference 2 * 3^(r-1). At
the next admissible exponent past the family's, the word with last
letter enlarged by 2 * 3^(r-1) — i.e. (1, ..., 1, 2j + 2 * 3^(r-1)) —
realizes the bar again: the evidence constructs its v_0 by the
backward cascade and forward re-verifies the whole chain for each
r <= 4. (The letter shift adds 2 * 3^(r-1) to E and nothing to rho,
since the last letter never enters the numerator.)

**Larger kernels.** bar_q(r) = (q^r - 2^r)/(q - 2) is the all-ones
numerator over kernel q. At q = 9: the chain 101 -> 455 -> 1 has
forced word (1, 12) (9 * 101 + 1 = 2 * 455, 9 * 455 + 1 = 2^12), rho
= 9 + 2 = 11 = bar_9(2), margin 2^13 - 81 * 101 = 11. At q = 17 the
instance is re-derived, not copied: a two-step chain with first
letter 1 ending at 1 needs 17 v_1 + 1 = 2^s, i.e. 2^s == 1 (mod 17),
so 8 = ord(2 mod 17) divides s; and v_0 = (2 v_1 - 1)/17 integral
lifts the condition to 2^(s+1) == 19 (mod 289), i.e. 2^s == 154
(mod 289) after halving. The minimal s satisfying both is s = 32,
giving v_1 = (2^32 - 1)/17 = 252645135, v_0 = 29722957, word (1, 32),
rho = 17 + 2 = 19 = bar_17(2), margin 2^33 - 289 * 29722957 = 19.

## 2. The census

**Method.** For each (r, E, c) with r <= 4, E <= 20, c = +-1,
enumerate every word (e_0, ..., e_(r-1)) with letters >= 1 and sum E
(compositions of E into r parts), and run the backward divisibility
cascade from v_r = 1: v_i = (2^(e_i) v_(i+1) - c)/3, demanding
integrality, positivity and oddness at every rung. A word survives
iff it is realized by an INTO-1 chain, and the surviving v_0 is its
unique chain start (letters are forced forward, so word <-> v_0 is a
bijection on realized chains). mu_c(r, E) is the minimum of rho over
the class's realized chains. Every surviving chain is forward
re-verified — the forced letters reproduce the word and the terminal
value is 1 — and carries two exact identities: the margin identity,
and C2'a (rho == c 2^E mod 3^r), which is the margin identity read
modulo 3^r; it is proved upstream and checked here purely as
bookkeeping.

**Completeness in range.** The enumeration is complete for the stated
caps because a class (r, E) has finitely many words (compositions)
and the cascade decides realizability of each exactly; no value fence
is ever imposed. This is what "fence-free" means, and it is what lets
the census contain chains whose values dwarf the class's 2^E (the
family witnesses above are the extreme case).

**Results.** 43 (r, E) classes are realized by both signs, and
mu_+ != mu_- on all 43; 27 more are realized by exactly one sign (113
realized (r, E, c) classes in all). Headline pairs: mu_+(2,4) = 7 vs
mu_-(2,4) = 11; mu_+(2,10) = 7 vs mu_-(2,10) = 11; mu_+(3,10) = 79 vs
mu_-(3,10) = 29.

**The bar-empty corner.** In class (2, 10), c = +1, a bar-attaining
chain would have rho = bar_3(2) = 5 and hence, by the margin
identity, 9 v_0 = 2^10 - 5 = 1019. But 1019 == 2 (mod 9), so no such
integer v_0 exists: the class is bar-empty by a one-line congruence,
and its minimum is realized instead at rho = 7 by 113 -> 85 -> 1,
word (2, 8). That corner is W1-tight: v_2(113 + 1) = 1, and 7 =
bar_3(2) + 2^1 bar_3(1) exactly — the entry-germ floor of the window
law (L316's identity; cited, not re-proved) is attained by this
chain, so the corner's excess over the bar is structural, not a
residue accident. The sign variance itself carries no content beyond
C2'a: the two signs impose different residue constraints, and the
census records where each bites.

**The C2'b fence.** C2'b concerns a paired residue shift of size
3^(r-1) (the mu-shift identity mu_(-c)(r, E + 3^(r-1)) = mu_c(r, E) on
realized classes, proved at q = 3 for r <= 6 by L224 and not used
here); at r = 4 that shift is 27, and any exponent range in which
it could be tested exits E <= 20. The census therefore checks C2'b
nowhere, supports it nowhere, refutes it nowhere — the fence is
stated loud precisely because a table this complete invites
over-reading.

**The second route.** The whole table is re-derived by forward scan:
every odd v_0 < 2^E, both signs, up to four forced odd steps,
recording each visit to 1. Completeness of the scan bound: on a
realized chain the partial sums obey s_i <= E - (r - i) (each later
letter is >= 1), so rho = sum 3^(r-1-i) 2^(s_i) <= 2^(E-r) sum
3^(r-1-i) 2^i <= 3^r 2^(E-r), and the margin identity gives v_0 <=
2^E/3^r + 2^(E-r) < 2^E. The two tables agree cell-for-cell — same
realized classes, same minima, same witnesses — which is the
content of the original script-vs-script comparison, restated as an
in-folder computation with no external pins.
