---
name: nashida_2026_fixed_barrier_power_saving/theorem_1_1
title: 'Theorem 1.1: a power of the barrier bounds the orbits that stay above it'
desc: |
  There is K > 0 such that for all integers N0 >= 1 and X >= 0 at most
  K N0^(-c') X of the N in [1, X] have an ordinary-map orbit staying above N0,
  with c' = c_B/(160 ln 2), about 3.506e-6, explicit and K ineffective.
tags: []
sources:
- Hiroyuki Nashida, A power-saving bound, uniform in the endpoint, for Collatz
  orbits that stay above a fixed barrier, revision r8, Theorem 1.1, Remark 1.3,
  Theorems A, B and C, Sections 6 and 7.
created: 2026-11-25T05:12:37Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 1.1: a power of the barrier bounds the orbits that stay above it

[[nashida_2026_fixed_barrier_power_saving/_index|Source digest]]

***

## Statement

Let col be the ordinary map (n/2 for even n, 3n + 1 for odd n; the corpus's
C), col^0 the identity, Col_min(N) = min_{m≥0} col^m(N), and for N_0 ≥ 1 and
X ≥ 0 let

    E(X, N_0) = #{1 ≤ N ≤ X : Col_min(N) > N_0},

the starts up to X whose orbit, the start included, stays strictly above
N_0 (page 1). Logarithms ln are natural. Put

    t = 1/(32 log_2 3),   H(p) = −p ln p − (1 − p) ln(1 − p),
    fbRate = ln 2 − H(1/2 + t),   c_B = min(fbRate/2, (ln 2)/2),
    c' = c_B/(160 ln 2).

**Theorem 1.1** (page 2). There is a constant K > 0 such that for all
integers N_0 ≥ 1 and X ≥ 0,

    E(X, N_0) ≤ K N_0^{−c'} X.

The paper gives t = 0.01972, fbRate = 7.777 · 10^{−4},
c_B = fbRate/2 = 3.888 · 10^{−4} and c' = 3.506 · 10^{−6}; these decimals
are not formalized (page 12), and a recomputation from the closed forms
agrees with them. The bound is uniform in X, so, if the theorem is right,
the upper natural density of the starts whose orbit stays above N_0 is at
most K N_0^{−c'}.

## Scope

The exponent is explicit and K is not: K depends, through the thresholds
L_0, X_s and x_0 of Theorems A, B and C below, on statements made for all
sufficiently large arguments in the imported formalizations, none of
which is computed (Remark 1.3 and Section 7.2, pages 2 and 8). So no
nontrivial N_0 can be named, and N_0^{−c'} = 1/2 only near
N_0 ≈ 10^{85858}. Against a bound of the form (log N_0)^{−c}, the decay
N_0^{−c'} wins only for very large N_0 (with c = 1/2, once
ln N_0 > 2.07 · 10^6). The theorem concerns orbits that stay above N_0,
with no time bound, and says nothing about any single orbit.

## Inputs and proof pointer

Three inputs, stated on pages 3–4:

- **Theorem A** (fixed-barrier count). There are absolute constants C > 0 and
  L_0 such that for all integers L_0 ≤ L ≤ M,
  #{n ∈ [2^M, 2^{M+1}) : T^k(n) ≥ 2^L for all k ≥ 0} ≤
  C 2^M (M + 1)(L + 1) e^{−c_B L}, with T the shortcut map. The author argues
  it in Section 4 from three propositions of Shaik's Lean formalization of
  [[shaik_2026_polylogarithmic_descent_natural_density/_index|Shaik's
  polylogarithmic-descent paper]] (an initial-window bound, a landing-band
  bound and a terminal-profile bound for first-bad landings), joined by
  three new lemmas on
  re-certification runs; the parameters of that formalization are fixed at
  r = 7/8, η = 1/16, λ = 1/2, which gives t = λη/log_2 3. The factor L + 1
  is inserted only to match the later assembly.
- **Theorem B** (one-step recursion, Tao's Section 3 in natural density).
  With α = 1.001 and p(N_0, y) the 1/N-weighted proportion of odd N in
  [y, ⌊y^α⌋] whose Syracuse orbit stays above N_0, there is X_s such that
  p(N_0, x^{α²}) ≤ p(N_0, x^α) + 960084 (log x)^{−1/40} for all real
  x ≥ X_s and all integers N_0 ≥ 1. It is derived in the author's files from
  lemmas of Mazur's natural-density formalization; its arithmetic input is a
  phase gap ‖q log_2 3‖ ≥ c q^{−13.3} from Rhin's bound, which, by the
  paper's account, that formalization proves in weakened form inside Lean.
- **Theorem C** (top conversion). There are K_t ≥ 0 and x_0 ≥ 2 such that
  for all integers N_0 ≥ 1 and real X ≥ 1 with q = X^{α^{−2}} ≥ x_0, the
  proportion ρ(N_0, X) of odd N ≤ X whose Syracuse orbit stays above N_0
  (normalized by X) is at most
  K_t (X^{−1/32000} + q^{−1/32000} + (log q)^{−1/40}) + 2 p(N_0, X^{1/α}).

Section 6 (pages 6–8) reduces E to odd starts (Lemma 5.1), uses Theorem A
directly while log X stays below about α² e^{c_B L/2}, L = ⌊log_2 N_0⌋,
and otherwise runs Theorem C and then Theorem B down to a base window of
logarithmic scale about e^{c_B L/2}, where Theorem A applies; every error
term is then at most e^{−c_B L/80}, and absorbing the factor L + 1 into a
power of N_0 halves the exponent to c' = (c_B/80)/(2 ln 2). Section 7.1
says, without formalizing it, that the argument gives every
c' < c_B d_0/((1 + d_0) ln 2) with d_0 = 5/143, up to about 1.9 · 10^{−5}.

## Proof and read status

**Read status: claims checked; proof not verified here.** Theorem 1.1,
Remark 1.3 and Theorems A–C were read clause by clause on the page images
of pages 1–4; the proofs of Sections 4–6 and the constants of Section 7
were read in the text layer and not verified. The formal statements
`Collatz.nd_collatz_uniform` and `Collatz.nd_collatz_uniform_explicit` are
recorded on
[[nashida_2026_fixed_barrier_power_saving/formalization|the formalization
page]].

## Corpus use

No corpus page consumes the theorem.
[[mazur_2026_natural_density_log_time/theorem_1_2|Mazur's Theorem 1.2]]
bounds, among odd starts only, the timed set of starts with no Syracuse
iterate at most N_0 within C_Syr log N steps, which contains the odd starts
counted here, by C_d (log N_0)^{−d} x with d < 5/143; this theorem bounds
the untimed set of all starts, odd or even, at the rate N_0^{−c'}, so
neither statement contains the other.
[[../wiki/problems/collatz/collatz_conjecture/claims/2026_09_27_nashida|The
claim page on the Collatz conjecture]] records it as an unrefereed partial
claim.
