---
name: theory/models_computation/L7705_finite_colour_core_obstruction/_proof
title: "A finite integer chain with a repeated complete cell"
desc: "Expanding O^jQ blocks avoid finitely many centres while preserving prepaid parity precision, fixed valuations, and congruences."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# A finite integer chain with a repeated complete cell

***

Let \(w_j=O^jQ\), in chronological order. Direct composition gives

\[
 A_j=3^{j+2},\quad B_j=2^{j+3},\quad
 C_j=3^{j+2}+2^j,\quad
 \rho_j=-\frac{C_j}{A_j-B_j}.
\]

All these multipliers satisfy \(A_j>B_j\). Also

\[
 \rho_j=-1-\frac{9}{9(3/2)^j-8}.
\]

Thus the fixed points are distinct negative rationals tending to \(-1\).
Their denominators are coprime to two and three, and \(\rho_j\equiv2
\pmod3\).

Write \(M=2^u3^vM_0\) with \(\gcd(M_0,6)=1\).
For arbitrarily large \(j\) divisible by \(\varphi(M_0)\), with
\(\varphi(1)=1\), the difference \(A_j-B_j\) is congruent to
\(9-8=1\pmod {M_0}\). It is therefore coprime to \(M\).
Choose such a \(j\) whose \(\rho_j\) is different from every
\(-c_i/a_i\); only finitely many \(j\) are forbidden. Fix this word,
abbreviating its coefficients and fixed point by \(A,B,C,\rho\).

Each \(a_i\rho+c_i\) is a nonzero 3-adic integer. Choose
\(h\ge1\) greater than all its valuations. If \(n\equiv\rho\pmod{3^h}\),
then \(v_3(a_i n+c_i)=v_3(a_i\rho+c_i)\). The same fixed valuation
tuple is obtained at every such \(n\).

Let \(s\ge1\) be the number of colours. Since \(A-B\) is invertible
modulo \(B^sM3^h\), there are arbitrarily large ordinary positive
integers satisfying

\[
 n\equiv\rho\pmod{B^sM3^h}.
\]

Set \(m_0=n\) and, for \(0\le t\le s\), define

\[
 m_t=\rho+(A/B)^t(n-\rho).
\]

These are the actual successive block endpoints. Indeed
\(v_2(m_t-\rho)\ge k(s-t)+v_2(M)\), where \(B=2^k\).
For \(t<s\), the input \(m_t\) lies in the exact parity cylinder of
\(w_j\): \(A m_t+C\equiv0\pmod B\). To check this last implication,
reverse the literal affine composition one step at a time. Final
integrality forces an even integer predecessor for an even last symbol;
for an odd last symbol, divisibility first forces an integer predecessor
and then its odd parity. Induction recovers the whole word.
Taking \(n\) large also puts every intermediate source above one, so
the halted guards hold on this one integer's path.

The formula shows \(m_{t+1}>m_t>0\). It also shows that all \(m_t\)
remain congruent to \(\rho\) modulo \(M\): at the factor two the prepaid
precision suffices, and at every odd factor division by \(B\) is
invertible. Their 3-adic distances to \(\rho\) increase in valuation
by \(j+2\) per block. Hence their affine valuations stay fixed, and
all \(m_t\) are in \(U\).

On this fixed valuation and residue cell there are only finitely many
colours, each with its own eventual-monotonicity threshold. Choose
the initial \(n\) above their maximum and above every exceptional
affine zero. Among \(m_0,\ldots,m_s\), two endpoints \(m_i<m_l\)
share a colour. Local monotonicity implies \(F(m_l)\ge F(m_i)\).
The intervening legal \(O^jQ\) blocks imply \(F(m_l)<F(m_i)\).
This is the contradiction.

No repeated colour is pumped into an infinite positive path. The
construction prepays a finite divisibility budget, uses it finitely,
and contradicts a proposed ranking inequality.

## Polynomial and lexicographic consequences

On an unbounded cell, a real polynomial nonnegative at all members of
the cell is either constant or has positive leading coefficient.
It is therefore eventually nondecreasing. On a finite cell raise
the threshold past its largest member. Once the valuations and
residue are fixed, only finitely many colour thresholds are needed.

For affine forms of either sign, the sign is constant at all large
positive \(n\). Fixing \(v_3(a_i n+c_i)\) makes the core and weighted
core affine in \(n\). Thus a polynomial in finitely many such
coordinates is polynomial in \(n\) on the cell. Finitely many
polynomials have an eventual ordering, so taking a finite minimum
or maximum preserves eventual polynomial behaviour.

For a finite lexicographic tuple of nonnegative polynomial
coordinates, choose a common threshold for all coordinates and
colours. At the two selected endpoints every coordinate is
nondecreasing. This contradicts a strict lexicographic decrease.

Finally, an all-edge rank weak on both parity kinds and strict on
one kind is weak on \(O\) and strict on \(Q\), since \(Q\) contains
both kinds. This proves the stated consequence without asserting
a converse.
