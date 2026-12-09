---
name: theory/g2_divergence/native_remainder/L9151_fifth_power_terminal_price
title: L9151 A fifth-power price for native terminal shadows
desc: An open quantitative price on the fixed ordinary pair r and r/2; finite completed-orbit tests support it but universal compactness already has full Collatz strength.
tags: []
sources: []
id: L9151
statement: |
  For every even ordinary integer r>=4, put z_t=S^t(r), Y_s=S^s(r/2),
  K_t=O_t-V_(t-1), and w_t=Y_(t-1)-3^(-K_t)(z_t+1/5), where S
  and the one counts are as in L9148. For every t>=1, the reduced
  numerator-denominator height satisfies ht(w_t)<=r^5.
status: open
depends_on: []
created: 2026-10-28T13:20:00Z
updated: 2026-12-09T09:10:34Z
---

# L9151 A fifth-power price for native terminal shadows

[[theory/g2_divergence/native_remainder/_index|..]]

***

**Standing: open; no verification tier.** The proposed estimate, called
GP5, is exploratory. The exponent five is selected after lower powers
failed; no theory predicts it. For $r=28,t=45$ the exact shadow is
$7948529/2657205$, whose height is greater than $28^4$ and less than
$28^5$. Even the quadratic price fails at $r=10$ with height 164.

The [[research/g2_native_remainder/terminal_shadows/evidence/_index|finite evidence]]
completes 50599 initial test pairs and 27652 structured test pairs,
including their full periodic tails, without a counterexample. These
banks can overlap. No unexamined original or infinite orbit is bounded
by that computation.

[[theory/g2_divergence/native_remainder/L9149_terminal_compactness_strength/_index|L9149]]
shows that even unpriced universal compactness is equivalent to full
Collatz; GP5 would additionally bound shortcut stopping time by
$O((\log n)^2)$. It is not a minor or independently confirmed weaker lemma.
For L528 only eventual compactness on a hypothetical least H2 original
would suffice by
[[theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_index|L9148]].
That restricted supplier remains open too.

## Exact arithmetic interface

For $K=K_t\ge0$, write
$N=5\cdot3^KY_{t-1}-5z_t-1$, $D=5\cdot3^K$ and
$g=3^{\min(K,v_3(5z_t+1))}$. The height is exactly
$\max(|N|,D)/g$. For $K<0$ it is
$\max(|5Y_{t-1}-3^{-K}(5z_t+1)|,5)$.
The intercept is included in either expression.

Equivalently, for every finite source word beginning with one, its
terminal height is at most $r_t^5$, where $r_t$ is the least even
integer at least 4 in that word's residue class. The output prefix is
fixed by this word. A larger representative increases only the allowed
price; the certificate itself is unchanged.

## Next link

[[theory/g2_divergence/native_remainder/L9150_finite_terminal_height/_index|L9150]]
pays the initial precision and all finite lifts of one rational control.
A fixed original can have arbitrarily many subsequent extensions with
no increase of its least representative. Pay their accumulated count
and intercept together, or prove that the stronger least-H2 prohibition
on all smaller future ancestors supplies a delayed literal merger.
The [[research/g2_native_remainder/terminal_shadows/controls|controls]]
rule out replacing this full future information by a source floor or
by inverse ancestry at a single endpoint.

## Roadmap

- [ ] Prove the fifth-power terminal-height bound (GP5) by jointly paying accumulated count and intercept over extensions of one original, or exhibit an ordinary counterexample.
- [ ] Alternatively, prove eventual terminal compactness restricted to a hypothetical least H2 original to feed [[theory/g2_divergence/native_remainder/L9148_native_terminal_consumer/_index|L9148]], respecting the obstructions in [[research/g2_native_remainder/terminal_shadows/controls|the terminal-shadow controls]].
