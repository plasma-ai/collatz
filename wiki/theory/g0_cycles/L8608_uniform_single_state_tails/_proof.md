---
name: theory/g0_cycles/L8608_uniform_single_state_tails/_proof
desc: "Forward binary forcing and backward ternary decoding give uniform BOD single-state tails."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L8608_uniform_single_state_tails/_proof

***

## Statement and standing

Under [[research/g0_cycles/dyadic_hole_lifting/actual_transport/conventions|the literal BOD law]],
for all sufficiently large K, every fixed rational \(\kappa\) and
\(1\le r\le k_0\), we have
\[
 \Pr\bigl(v_2(D(x_a-\kappa))\ge r\bigr)
 \le 2^{5/2}2^{-r/12}\quad (0\le a<K-k_0), \tag{2}
\]
\[
 \Pr\bigl(v_3(D(x_a-\kappa))\ge r\bigr)
 \le 2e^{-r/18}+(2/3)^{(r-21)/4}\quad (a\bmod K). \tag{3}
\]
Use \(v_p(0)=+\infty\). Constants and the sufficiently-large-K threshold
are uniform over the displayed variables, including the rational's height.
The center is fixed independently of the draw.

Standing: author-recorded proof, tier 0. The finite decoder tests check
arithmetic and information flow, not the asymptotic probability statement.
No external S-unit premise is used. These are separate prime bounds,
without an independence assertion.

## Binary forcing

The denominator D is prime to six. If \(\kappa\) is not an odd
2-adic integer, the event in (2) is empty. Otherwise congruence modulo
\(2^r\) forces its forward letters to agree with the source until the
exponent sum S first reaches \(r-3\). While \(S<r-3\), at least four
binary digits remain. They distinguish exponent 1 from exponent 3
and from every other possibility; if neither is possible, the event is
empty. The decoded path therefore depends only on \(\kappa,r,a\).

For \(r\ge4\), the number n of forced letters satisfies
\[
 \lceil(r-3)/3\rceil\le n\le r-3.
\]
The index condition \(a<K-k_0\), with \(r\le k_0\), puts the final
state by \(K-4\). All decoded letters lie before both the closing
edge and the at most three fixed terminal ones. There are at least
\(\max(0,\lfloor(n-6)/4\rfloor)\) complete random blocks in this
interval. A prescribed block has probability at most 1/2 and complete
blocks are independent. The integer identity
\[
 \left\lfloor\frac{\lfloor(r-1)/3\rfloor-6}{4}\right\rfloor
 =\left\lfloor\frac{r-19}{12}\right\rfloor
\]
implies
\[
 \max(0,\lfloor(n-6)/4\rfloor)\ge r/12-5/2.
\]
This proves (2). For the remaining small r the right side is at least
one, so the same bound holds.

## Ternary decoding across the closing edge

Condition only on J, the number of 1111 blocks. It fixes \(k=k_0+2J\).
All other exponents are odd. Thus the residue of every state modulo
three is known from its index and k:
\[
 x_i\equiv 2^{-e_{i-1}}\pmod3.
\]
Only the parity of the preceding exponent enters this expression.
If \(\kappa\) is not a ternary unit, the event is empty. Otherwise
its residue modulo \(3^r\) gives the specified value of \(x_a\) on
the event.

At the backward step \(i=a-j\bmod K\), for \(1\le j\le r-1\),
the current state \(x_{i+1}\) is known modulo at least 9. The equation
\[
 2^{e_i}x_{i+1}\equiv3x_i+1\pmod9
\]
selects at most one of \(e_i=1,3\): the two multipliers 2 and 8
are distinct modulo 9 and \(x_{i+1}\) is a unit. At \(i=K-1\)
the sole possible exponent is the known k. Once selected,
\((2^{e_i}x_{i+1}-1)/3\) gives the previous state with one fewer
ternary digit. Hence all \(r-1\) preceding letters are prescribed,
including a possible wrap, by \((\kappa\bmod3^r,J,K,a)\).
No intermediate true exponent or word oracle has been conditioned on.

## Conditional block masses

The block types are fair independent bits before conditioning. The
elementary Chernoff estimate is
\[
 \Pr(|J-M/2|>M/10)\le2e^{-M/50}.
\]
For completeness, independence gives
\(\mathbb E e^{t(J-M/2)}=\cosh(t/2)^M\le e^{Mt^2/8}\).
Markov's inequality and \(t=2/5\) give each one-sided bound
\(e^{-M/50}\); symmetry gives the factor two.

Eventually \(k_0<(9/25)M\). Thus the exceptional probability is
at most \(2e^{-r/18}\) for \(r\le k_0\).
Conditional on a central J, the locations of the 1111 blocks form
a uniform J-subset, and the non-1111 permutations are independent
uniform choices from four possibilities.

After omitting a closing edge, fixed terminal ones, and incomplete end
blocks, the decoded window includes at least \((r-21)/4\) full random
blocks. It exposes at most \(r/4+2<M/10\) block positions eventually.
For any sequentially specified full-block outcome, conditioned on earlier
outcomes its probability is at most
\[
 \frac{\max(J,M-J)}{M-m'}\le\frac{3/5}{9/10}=\frac23.
\]
For a specified non-1111 permutation the additional factor 1/4 only
improves the bound. Therefore the conditional probability for the
particular pattern selected by the decoder is at most
\((2/3)^{(r-21)/4}\). Averaging over central J incurs no multiplicative
count of possible J. Adding the exceptional probability proves (3).

## Consequence, controls and finite checks

These bounds supply
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/local_tail_interface|the exact TAIL premise]]
of [[theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_index|L8606]].
Consequently its pair/terminal o(1) conclusion holds at author scope
without an additional unproved tail premise. The use there unions over
a fixed power of \(\log K\) possible numerical integer centers.
The present theorem does not permit conditioning on a center chosen
after seeing the source, as in an arbitrary LOW affine residual.

The [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|shared exact evidence]]
reconstructs all 625 K=17 BOD words and verifies 12,500 backward and
15,000 forward decodings. The backward decoder accepts only the
residue and \((r,K,a,k)\), never the true exponent word. Some test
lengths exceed \(k_0\); they check the decoding identities only.
The probability proof uses the eventual inequalities above.

The source is one closed rational orbit under a specified random law.
No positive-integer orbit coverage is used or deduced. The native
3x-1 and 5x+1 controls retain their shifted constants; this particular
block-law probability statement is not an exclusion of their cycles.
