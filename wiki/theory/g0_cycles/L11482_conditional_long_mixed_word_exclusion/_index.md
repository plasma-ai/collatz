---
name: theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion
desc: "Conditional exclusion of long mixed-word rigidity parameters by explicit logarithmic and congruence bounds."
tags: []
sources: []
id: L11482
statement: "Assume the degree-one real additive logarithmic-form bound (MF) in Conventions. There are no integers r,F,e,f,d>=1 and j>=0 with r>=201, r<=F<=3r/2+3, min(e,f)<=2, max(e,f)<3+log_2(r), d<4r, j<=log_3(9fd), and (3^r-2^F)3^j(2^e-1)=(2^f-1)(2^d-1)."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:49:08Z
updated: 2026-10-29T03:49:08Z
---

# theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_proof|_proof]]: The explicit Matveev substitution, exact coefficient reduction and finite congruence contradiction.

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/_index|evidence/]]: Exact logarithm intervals, coefficient reduction and the complete finite RF congruence box.

***

Assume the degree-one real additive logarithmic-form bound (MF) below.
There are no positive integers r, F, e, f, d and nonnegative integer j with
r >= 201, r <= F <= 3r/2+3, min(e,f) <= 2,
max(e,f) < 3+log_2(r), d < 4r, j <= log_3(9fd), and

    (3^r-2^F) 3^j (2^e-1) = (2^f-1)(2^d-1).

Standing: author-recorded conditional implication, tier 0. Neither the
external theorem's proof nor the surrounding mixed-word reduction is a
conclusion of this claim. No ordinary integer-cycle exclusion is asserted.

## Conventions

Here log is the natural logarithm and log_b is logarithm to base b. For a
positive reduced rational a/b, h(a/b)=log max(a,b).

The assumed statement (MF) is this rational specialization: for k in {2,3},
positive rationals alpha_i with nonzero real logarithms, integers b_i, and
nonzero Lambda=sum b_i log alpha_i, choose
A_i >= max(h(alpha_i), |log alpha_i|, 0.16) and
B=max(1, |b_1|, ..., |b_k|). Then

    log |Lambda| > -2^(6k+20) A_1 ... A_k (1+log B).       (MF)

[[../library/matveev_2000_linear_forms/_index|Matveev Corollary 2.3, display (2.6), with its B-star clause]]
supplies this weaker bound over Q from its explicit minimum of constants.
The source interface is claims-checked, proofs-unread. The present result
uses that statement conditionally and does not reconstruct or accept its proof.

## Proof and evidence

[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_proof|The proof]]
reduces r to below 10^20 using (MF), retains r+j below 2*10^20, then
reduces r below 1200 with exact rational logarithm intervals. An integer
congruence check excludes the remaining window. The
[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/_index|evidence entry point]]
rebuilds those finite obligations; it does not verify (MF).

From the repository root, run:

    uv run --no-sync python wiki/theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/evidence/main.py

**Area and role.** [[theory/g0_cycles/_index|The cycle chapter]] frames the
target. The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/long_words|long mixed-word reduction]]
derives the numerical hypotheses from actual AMP rigidity and consumes this
exclusion for its RF link. Those orbit-specific deductions, and the stronger
quiet-close hypotheses used for the remaining short shapes, are separate.

## Roadmap

The conditional arithmetic implication is closed at author standing.
The full rational supplier, other support patterns, aligned forms and the
integral full-return supplier remain open in the linked research.
