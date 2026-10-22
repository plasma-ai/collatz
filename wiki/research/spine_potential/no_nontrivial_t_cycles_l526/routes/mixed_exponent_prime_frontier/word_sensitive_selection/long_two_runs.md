---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/long_two_runs
title: Two long literal runs with arbitrary prototypes
desc: |
  For a primitive positive word U^m V^n with m,n at least six,
  the whole original gcd is less than K times 2^(37A/39).
  This excludes the family on the qualified L328 width input
  and Hercher's published all-cycle period floor. The prototypes
  are arbitrary; literal repetition remains essential.
tags: []
sources: []
created: 2026-10-20T21:31:19Z
updated: 2026-10-20T21:31:19Z
---

# Two long literal runs with arbitrary prototypes

**Standing.** Author-recorded argument by Plasma AI. This strengthens
the [two-block-power construction](unequal_block_powers.md) to
arbitrary positive prototype words, including proportional base
cells. The elementary whole-gcd bound below is unconditional. Its
cycle consequence uses the two source qualifications stated below.
The hypothesis that the entire cyclic word consists of these two
runs is not extracted from an unrestricted integral survivor.

## A common-factor bound from positivity

Use the notation of the two-block-power construction for
\(w=U^mV^n\), with positive prototype words in cells
\((k,a),(\ell,b)\). Put

\[
 A_1=am,\quad K_1=km,\quad A_2=bn,\quad K_2=\ell n,
 \qquad A=A_1+A_2,\quad K=K_1+K_2,
\]

and assume \(\Delta=2^A-3^K>0\). Positivity of the word exponents
gives \(A_i\ge K_i\). Since the denominators of the two geometric
sums are nonzero integers,

\[
 G=\gcd(S_m,R_n)
 <\min\{\max(2^{A_1},3^{K_1}),\max(2^{A_2},3^{K_2})\}.       \tag{1}
\]

Write \(\alpha=\log_2 3<8/5\), using \(3^5<2^8\). If both
maxima in (1) are powers of 2, their smaller logarithm is at most
\(A/2\). If both are powers of 3, it is at most
\(\alpha K/2<A/2\); in fact both being powers of 3 is impossible
under the positive-conductor hypothesis. In a mixed case, say
the first maximum is \(2^{A_1}\) and the second is \(3^{K_2}\),
we have \(A_1+K_2\le A\). Therefore

\[
 \min(A_1,\alpha K_2)
 \le\frac{\alpha}{1+\alpha}(A_1+K_2)
 <\frac{8A}{13}.
\]

The other mixed case is symmetric. Consequently

\[
                         G<2^{8A/13}.                      \tag{2}
\]

No cell determinant, factorization, or fixed-prime hypothesis is
used. The estimate is deliberately uniform in the two prototype
words and their repetition counts.

## Zero mismatch and primitivity

Recall

\[
 N=(2^a-3^k)\rho(V)-(2^b-3^\ell)\rho(U),\qquad g\mid NG.       \tag{3}
\]

If \(N=0\), the two words have the same rational fixed point

\[
 \frac{\rho(U)}{2^a-3^k}
   =\frac{\rho(V)}{2^b-3^\ell}.
\]

Each cyclic iterate has odd numerator and odd denominator.
Accordingly, the exact value of \(v_2(3x+1)\) determines the
next exponent of either word. Repeating \(U\) and repeating \(V\)
therefore give the same infinite exponent sequence, of periods
\(k\) and \(\ell\). Its least period \(r\) divides both lengths,
by the Euclidean algorithm on periods. Thus \(U,V\) are powers
of the same length-\(r\) word, with the same starting phase.
Their concatenation \(U^mV^n\) is a proper power. In particular,

\[
                    w\text{ primitive}\quad\Longrightarrow\quad N\ne0.
                                                                    \tag{4}
\]

This also handles proportional base cells. For example,
\(U=(1,2,2)\), \(V=(2,1,2)\), \(m=6,n=7\) gives a primitive
word with \(a\ell-bk=0\), \(N=30\), and \(G=g=1\).
Conversely \(U=(2)\), \(V=(2,2)\) have \(N=0\) and give the
attained trivial cycle for every pair of counts. The zero case
cannot be removed from (3).

## A uniform whole-gcd saving

Every positive prototype satisfies the elementary height envelope
from the two-block-power construction:

\[
             |N|<(k+\ell)2^{a+b}3^{k+\ell}.                 \tag{5}
\]

Suppose now that \(m,n\ge6\) and \(N\ne0\). Then

\[
 a+b\le A/6,\qquad k+\ell\le K/6,\qquad 3^K<2^A,
\]

so (5) gives \(0<|N|<K2^{A/3}\). Retaining the whole common
factor in (3), and then applying (2), proves

\[
                 \boxed{g<K\,2^{37A/39}}.                  \tag{6}
\]

More generally, counts at least \(R\) give
\(g<K2^{(8/13+2/R)A}\) when \(N\ne0\).
The choice \(R=6\) makes the exponent strictly less than 1.
The argument allows arbitrarily large and internally irregular
prototype words; it imposes no bound on their number of minima.

For any word for which \(0<|N|G<\Delta\), the exact prime-power
rule remains the one in the two-block-power construction:
some \(p\mid\Delta\) satisfies

\[
 v_p(N)+\min\{v_p(S_m),v_p(R_n)\}<v_p(\Delta).
\]

Using the corresponding identity gives the exact numerator
valuation after subtracting \(v_p(2^a-3^k)\) or
\(v_p(2^b-3^\ell)\). This selects an omitted original prime
power. Equations (3) and (6) account for every other component.

## The qualified cycle consequence

Consider the primitive positive integral domain of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]], in which \(g=\Delta>0\) and \(K<A<2K\).
The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|width
derivation]] from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
gives

\[
                \log_2\Delta>A-10-14\log_2K.                \tag{7}
\]

L328 retains tier 1 for its recorded derivation, with Rhin's
published source proof and computation unverified here.
For \(A\ge4096\), (6)--(7) contradict each other, since

\[
 \frac{2A}{39}-10-15\log_2A>0.
\]

At \(A=4096\) the left side is \(782/39\); its derivative is
positive there and above, using \(\log2>1/2\). Also \(K<A\),
so replacing \(\log_2K\) by \(\log_2A\) weakens the comparison.

If \(A<4096\), then \(K<4096\). The published
[[../library/hercher_2023_no_mcycles_91/_index|Hercher all-cycle
odd-period floor]] closes this range: Corollary 24, Table 1,
the final all-\(m\) row on printed page 16 of the JIS version,
requires more than \(7.20\cdot10^{10}\) odd members in a
nontrivial cycle. This is consumed at the card's claims-checked
standing, with its cited proof and computational inputs unverified.
The all-\(m\) row agrees with held arXiv v3; the JIS Definition 4
uses \(695\cdot2^{60}\), while v3 uses \(704\cdot2^{60}\).
No stronger floor or at-most-91-minima theorem is substituted.
Without this published floor, \(A<4096\) is an explicit remaining
obligation.

On these two qualified inputs, there is therefore no original
primitive positive integral word \(U^mV^n\) with \(m,n\ge6\).
This is a structural exclusion, not a decomposition theorem for
all words. Arbitrary interleaving is still subject to the
[retained switching counterexample](unequal_block_powers.md).

The [exact evidence](evidence/_index.md) checks the geometric
estimate, the zero-mismatch control, a primitive proportional-cell
control, the whole-gcd inequality, and the large-range endpoint
without floating-point logarithms. It does not verify either
external source proof or derive the repetition hypothesis.
