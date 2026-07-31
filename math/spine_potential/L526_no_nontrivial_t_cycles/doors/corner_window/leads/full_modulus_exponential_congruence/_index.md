---
name: spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence
desc: |
  Open lead: the corner closure demand restated exactly as an m-term
  two-parameter exponential congruence in (Z/Delta)^*, with the cell
  relation u^K 2^(A-K) = 1. Reaches neither the fixed-conductor
  pricing (no proper divisor appears) nor the cover-pricing wall (no
  covering argument); the m = 1 instance is killed outright by the
  size relation 1 < 2^(A-K) < Delta. The successor object for the
  mod-Delta residue half of map gap g1. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-31T00:38:52Z
updated: 2026-07-31T00:38:52Z
---

# spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/full_modulus_exponential_congruence

[[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/leads/_index|..]]

***

**Status: open.** A **lead**, not a claim: the identity is proved
(candidate rung), the kill is untouched. **Tier: 0.**

## The identity — rung: candidate proof

Let \(u\equiv2\cdot3^{-1}\pmod\Delta\) (3 is invertible since
\(\Delta\equiv(-1)^A\pmod3\)). For an m-block cycle word with odd runs \(k_j\),
even runs \(e_j\), and partial sums \(F_j=\sum_{l<j}e_l\),
\(I_j=1+\sum_{l<j}k_l\), the closure demand \(\Delta\mid S(w)\) is equivalent to

\[
\sum_{j=1}^{m}2^{F_j}\,u^{\,I_j-1}\bigl(u^{k_j}-1\bigr)\equiv0\pmod{\Delta},
\]

and the cell satisfies \(u^{K}2^{A-K}\equiv1\pmod\Delta\).

*Proof.* \(S=\sum_{i=1}^{K}3^{K-i}2^{s_{i-1}}=3^{K-1}\sum_iu^{i-1}2^{E_{i-1}}\)
with \(E_{i-1}\) the even-step count before the \(i\)-th odd letter, constant
\(=F_j\) across block \(j\)'s odd run. Summing each run geometrically in \(u\)
and clearing \(u-1\equiv-3^{-1}\) gives the form. The relation is
\(u^K2^{A-K}\equiv2^A3^{-K}\equiv1\) from \(2^A\equiv3^K\). \(\square\)

## The m = 1 instance is already killed — rung: candidate proof

At \(m=1\) (a single block: \(K\) odd steps then \(A-K\) even steps) the
congruence reads \(u^{K}\equiv1\pmod\Delta\), which by the cell relation is
equivalent to \(2^{A-K}\equiv1\pmod\Delta\). But \(1<2^{A-K}<\Delta\) at the
corner cell — \(A-K=120287136981023372109\) against
\(\log_2\Delta=325919355854421968291.7495\ldots\) — so the congruence fails
outright and **no \(m=1\) corner word closes.** It is the size relation doing
the work at the full modulus, not at a conductor: exactly the consumption mode
this lead exists for. It does not extend to \(m\ge2\) as written (the
two-term sum can cancel); extending it is the pose, not a corollary.

## Why it is the successor object

The corner kill becomes: *no admissible 92-term two-parameter exponential sum
vanishes mod \(\Delta\)*. The word's \(3.26\times10^{20}\) letters are replaced
by **184 exponents in one multiplicative group** \((\mathbb Z/\Delta)^\times\),
coupled only through \(u^{K}2^{A-K}\equiv1\).

- It is **not** a fixed-conductor statement — no proper divisor of \(\Delta\)
  appears — so the door's fixed-conductor pricing (second amendment, part 3)
  does not reach it.
- It is **not** a covering statement, so the interval-closure pricing (Lemma
  C+D of
  [[spine_potential/L526_no_nontrivial_t_cycles/doors/corner_window/block_compression|block_compression]])
  does not reach it either.
- It is where the chart's rank-2 door ("genuinely new arithmetic consuming
  \(\Delta=2^A-3^K>0\)") would have to live, and where the classical machinery
  on vanishing exponential sums applies.

The heuristic that says it should be provable: the admissible class has
\(\approx2^{11279}\) members against a modulus of \(\log_2\Delta\approx
A-73.25\), so the expected number of vanishing sums is
\(2^{11279-3.26\times10^{20}}\).

**Twin-spend obligation, inherited (2.11 audit):** any kill content posed on
this lead must fail on the \((11,7)\) \(\Delta=-139\) cell and the 17-cycle's
rotations for a stated sign-consuming reason. The m=1 kill already spends the
sign correctly (it consumes \(1<2^{A-K}<\Delta\), which is \(\Delta>0\)
material); the \(m\ge2\) pose must keep that discipline.

## Runnable check

```sh
python3 ../../evidence/block_compression/full_modulus_congruence.py
```

Prints `RESULT PASS` with `congruence form matches the direct integer S on
252568 words, mismatches=0` — the identity verified against the direct integer
\(S\) as both an iff and an exact value match, over the cells (5,8), (41,65),
(306,485) and (15601,24727), the last with a 24,712-bit \(\Delta\), plus
\(u^K2^{A-K}\equiv1\) at each.
