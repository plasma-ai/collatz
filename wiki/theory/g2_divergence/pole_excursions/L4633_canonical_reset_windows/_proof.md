---
name: theory/g2_divergence/pole_excursions/L4633_canonical_reset_windows/_proof
title: "The complete canonical binomial reset realizes every finite tail: proof"
desc: "Exact argument, integrality, controls and scope."
tags: []
sources: []
created: "2026-10-27T14:00:00Z"
updated: 2026-10-27T14:11:41Z
---

# The complete canonical binomial reset realizes every finite tail: proof

***

The first five bits are $01000$, and

$$T^5(\beta_J)=\frac{2+3^{1-J}}{17}.$$

The next three bits are $110$ for odd $J$ and $100$ for even $J$. At step eight the roots are respectively

$$\frac{103+9\,3^{1-J}}{136},\qquad\frac{23+3\,3^{1-J}}{136}.$$

Let $r=|V|$ and let $R$ be the parity-cylinder residue of $V$ modulo $2^r$. The required residue of $q=3^{1-J}$ modulo $2^{r+3}$ is respectively

$$q=(136R-103)/9,\qquad q=(136R-23)/3.$$

Division here is inversion of an odd number modulo a power of two. These residues are 1 and 3 modulo 8. Write $J=113+10\ell$ or $118+10\ell$. Powers of nine generate all residues 1 modulo 8 at this precision, because

$$v_2(9^{2^d}-1)=d+3.$$

Their order modulo $2^{r+3}$ is $2^r$. Multiplication of the exponent by five is invertible modulo this order, so $3^{-10\ell}=9^{-5\ell}$ attains the required residue in either parity class. Adding a full exponent period makes $J>r+8$ without changing the word. There have then been fewer than $J$ input odd steps, so the ternary exponent has not cleared. The formal first crossing to pole at most $-1$ has terminal exponent at most zero by L4629.

For all-one tails the resonance is explicitly

$$d(T^8\beta_J)=v_2(239\,3^{J-1}+9)-3\quad(J\text{ odd}),$$
$$d(T^8\beta_J)=v_2(159\,3^{J-2}+1)-3\quad(J\text{ even}).$$

Odd-exponent examples $(r,J)$ are $(5,143)$, $(16,193423)$, $(32,24757728143)$ and $(64,3943175139476960143)$. The evidence checks 72 prescribed tails through length 128 with modular arithmetic, plus direct rational replay for lengths at most five. It never constructs the enormous integers $3^J$ for the large examples.

The argument retains the entire binomial numerator. It refutes a uniform finite-window exclusion and a uniform bound on mixed runs in this family. It does not refute the final reset tax: the chosen $J$ can be much larger than the expanding factor. It also supplies no future word for an unchanged ordinary source.

For the unchanged first word $01000$, replacing $3x+1$ by $3x-1$ changes the endpoint by $-1/8$, and replacing it by $5x+1$ changes it by $\beta_J/16$. The displayed formulas therefore do not transport unchanged. This controllability result is an obstruction to a local proof, not a divergence exclusion.
