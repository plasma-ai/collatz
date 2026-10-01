---
name: library/terras_1976_stopping_time_problem/theorem_1_2
desc: |
  Terras Theorem 1.2 and Corollaries 1.3-1.4: finite shortcut-map parity
  vectors distinguish exactly the residue classes modulo 2^k, and finite
  parity prescriptions have natural density 2^-k. Source fidelity reviewed.
tags: []
sources: []
created: 2026-09-11T01:29:51Z
updated: 2026-09-11T01:51:40Z
---

# library/terras_1976_stopping_time_problem/theorem_1_2

***

**Source.** Riho Terras, *A stopping time problem on the positive integers*,
Acta Arith. 30 (1976), 241-252. Theorem 1.2 starts on printed p. 242 and its
proof continues on p. 243; Corollaries 1.3 and 1.4 are on p. 243. These are
the left and right halves of PDF page 2 of the
[held source](terras_1976_stopping_time_problem.pdf). The map definition is on
printed p. 241, PDF page 1, right half.

**Read status: claims checked.** The statements and definitions below were
checked by the author against page images. In [[library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity/_index|the separate source-fidelity review]],
a separately commissioned reader found no required source-fidelity correction
to the frozen extraction. The source proofs and consumer standing were not
audited.

## Conventions

Terras sets N = {0, 1, 2, ...}, lets X(n) be 1 for odd n and 0 for even n,
and defines

\[
T(n)=\frac{3^{X(n)}n+X(n)}2
=\begin{cases}
n/2,&n\text{ even},\\
(3n+1)/2,&n\text{ odd}.
\end{cases}
\]

With T^0 the identity, section 1 on p. 242 defines
X_i(n) = X(T^i(n)) for i >= 0. For a positive integer k, the length-k
encoding vector is

\[
E_k(n)=(X_0(n),X_1(n),\ldots,X_{k-1}(n)).
\]

Thus the first letter records the parity of the input itself. Every iteration
includes exactly one division by 2; this is not an odd-only accelerated map.

## Theorem 1.2 and Corollary 1.3

**Theorem 1.2 (Periodicity).** For positive integers n and m, and a fixed
positive integer k,

\[
E_k(n)=E_k(m)\quad\Longleftrightarrow\quad n\equiv m\pmod{2^k}.
\]

**Corollary 1.3.** For fixed k, the function assigning E_k(n) to a positive
integer n is periodic with period 2^k and assumes every value in {0, 1}^k.
In particular, the proof of this corollary explicitly counts the distinct
values on the integer interval [1, 2^k]: each binary word occurs once there.
The residue representatives in this printed formulation are 1 through 2^k,
so the zero residue is represented by 2^k.

## Corollary 1.4: finite parity prescriptions

For any positive integer k, distinct nonnegative integer indices
i_0, ..., i_{k-1}, and bits epsilon_0, ..., epsilon_{k-1}, equation (3) on
printed p. 243 gives

\[
\lim_{m\to\infty}\frac1m
\#\{n\in N:n\le m,\ X_{i_j}(n)=\epsilon_j\text{ for }0\le j<k\}
=2^{-k}.
\]

The corollary calls the X_i independent random variables. The displayed
statement here records its finite-prescription natural-density meaning; its
quantification is over each fixed finite set of indices.

## Proof pointer and use

The proof of Theorem 1.2 is printed immediately after its statement on
pp. 242-243. It uses the remainder representation of Theorem 1.1, equations
(1)-(2), on p. 242. Corollaries 1.3 and 1.4 each have a proof on p. 243,
following the periodicity result. These pointers do not certify those proofs.

This is the precise coding source sought by
[[research/g0_cycles/difference_lattice_autocorrelation_l135/leads/terras_run_start_source/_index|the run-start source lead]].
A visual search of printed pp. 241-252 did not locate an explicit statement
identifying the all-ones word with -1 modulo 2^k or stating
v_2(z + 1) = k as a run-start law. No such specialization is proved here, and
L135's rider is not discharged by this extraction.

For
[[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205's self-contained word calculus]],
this is an attribution and convention reference; that claim re-derives its
inputs. The map definition also pins the attribution used by
[[theory/wall/drift/L64_zero_state_carry_defect/_index|L64's shortcut-map convention]],
whose two-sign state claim is not a theorem of this paper.
