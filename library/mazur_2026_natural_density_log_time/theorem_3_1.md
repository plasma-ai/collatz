---
name: mazur_2026_natural_density_log_time/theorem_3_1
title: "Theorem 3.1: two-block transport and scheduled hitting"
desc: |
  For 0 < d < 5/143 and x >= x_0(d), on both odd source blocks
  y in {x^alpha, x^(alpha^2)} with alpha = 1001/1000, the uniform-source
  probability of not reaching x by the schedule s(x) is at most
  184 x^(-1/32000) and the full l^1 distance between the uniform and
  logarithmic first-passage laws is at most 384256 (log x)^(-d). Claims
  checked; proof not read; the threshold x_0 is existential.
tags: []
sources: []
created: 2026-09-09T23:13:06Z
updated: 2026-10-07T12:21:20Z
---

# Theorem 3.1: two-block transport and scheduled hitting

[[mazur_2026_natural_density_log_time/_index|Source digest]]

***

## Statement

Setting (Section 2, pages 4–5). For odd N and real x ≥ 1 the extended-natural
first-passage time is T_x(N) = min{m ∈ N : Syr^m(N) ≤ x} when that set is
nonempty and ∞ otherwise (display (9)); the first-passage location Pass_x(N)
is Syr^{T_x(N)}(N) when the orbit comes down to x and, by the totalization
convention the paper takes from Tao, the value 1 when it never does, so that
the pass law is a probability measure on [1, ⌊x⌋]. The scale exponent is
Tao's α = 1001/1000, and for y ≥ 1 the block is
B_y = {N ∈ N : N odd, ⌈y⌉ ≤ N ≤ ⌊y^α⌋}. On a nonempty block the
natural-counting law is U_y = Unif(B_y) and the logarithmic law is
L_y(N) = N^{-1}/Σ_{M ∈ B_y} M^{-1}. Expressions such as T_x(U_y) evaluate the
function at a random input with law U_y, and L(·) denotes the resulting law.
The full ℓ^1 distance is ‖μ − ν‖_1 = Σ_z |μ(z) − ν(z)| (display (10)),
twice the other normalization of total variation. For x ≥ 2 (Section 3,
page 5), the schedule is

    s(x) = ⌊log ⌊x⌋/(10 log 2)⌋,

and the two constants are

    C_hit = 184,    C_tr = 384256.    (11)

**Theorem 3.1** (Two-block transport and scheduled hitting; pages 5–6). Fix d
with 0 < d < 5/143. Then there is a threshold x_0 ≥ 2 such that for every
x ≥ x_0 and each of the two source scales y ∈ {x^α, x^{α²}}, the block B_y
is nonempty and the two bounds

    P(T_x(U_y) > s(x)) ≤ C_hit x^{-1/32000},    (12)

    ‖L(Pass_x(U_y)) − L(Pass_x(L_y))‖_1 ≤ C_tr (log x)^{-d}    (13)

hold with the constants of (11), which the paper calls explicit and
certified but not optimized. The paper adds that the d of (13) is the same
literal exponent available in Theorem 1.2.

The paper's remarks (page 6): the passage clause (13) is the checked ND-M2
transport component; the weaker never-hit bound of ND-M2 and the stronger
scheduled bound (12) happen to share the witness 184, which does not make
them the same event. The scheduled no-hit bound (12) decays like a true
negative power of x, while the transport bound (13) decays only like a
negative power of log x, its exponent capped by a Diophantine phase
estimate; since x^{-a} = o((log x)^{-d}) for a, d > 0, the exponent 1/32000
could be absorbed into any fixed logarithmic rate, but it is kept explicit
and separate.

## Proof and use

**Read status: claims checked; proof not read.** The setting and the theorem
were read clause by clause on the page images of pages 4–6. The proof
occupies Sections 3.1–3.6 (pages 6–12) and Appendices A–D (pages 17–24):
[[mazur_2026_natural_density_log_time/proposition_3_2|Proposition 3.2]]
supplies the phase gap; Lemma 3.3 turns it into an Erdős–Turán discrepancy
bound; Lemmas 3.4–3.5 and Proposition 3.6 compare each band's flat and
harmonic passage profiles with a common profile Z_B(E) within 7 (log B)^{-d};
the whole-source mixture, totalization and a real-floor ledger give the
constants 184 and 384256 (displays (35)–(37)). Beyond Proposition 3.2 these
were followed in the text layer only and none is verified here.

Use and cautions. The theorem is asymptotic: the threshold x_0 is existential
and depends on d, so, as the paper says (page 17), the fixed-target prefactor
it feeds is existential and the theorem is not a practical finite-range
estimate. Its role is as the transport step behind
[[mazur_2026_natural_density_log_time/theorem_1_2|Theorem 1.2]]. The
formal counterpart is not this theorem verbatim: the package conjunct
`NDM2Bounds (1 / 32000 : ℝ) (6993 / 200000 : ℝ)` records the never-hit
probability of the uniform source rather than the scheduled event of (12),
with existential prefactors whose proof witnesses are 184 and 384256, while
the scheduled bound (12) is a separate declaration in the tree; see the
[[mazur_2026_natural_density_log_time/formalization|formalization page]].
No corpus page consumes this theorem.
