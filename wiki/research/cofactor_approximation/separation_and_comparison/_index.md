---
name: research/cofactor_approximation/separation_and_comparison
title: "Separation and terminal comparison"
desc: "A strict limitation of the non-Liouville criterion, the failed two-stage height repair, and the arithmetic scope of companion comparisons."
tags: []
sources: []
created: 2026-10-28T14:01:31Z
updated: 2026-10-28T16:28:02Z
---

# Separation and terminal comparison

[[research/cofactor_approximation/_index|..]]

[[research/cofactor_approximation/separation_and_comparison/evidence/_index|evidence/]]: Exact approximants, endpoint comparisons, later-tail witnesses, controls, binary-block windows and finite nonvanishing certificates.

***

The [[research/cofactor_approximation/_index|conditional convergence sketch]]
has separate arithmetic-separation and actual-capture obligations. The
arguments below distinguish sufficient arithmetic inputs from necessary ones,
and literal ordinary comparisons from algebraic shadows. All deductions and
finite checks are author-recorded; neither open obligation is settled.

## The arithmetic target is weaker than a finite approximation exponent

For the even center \(3^{\eta+3}L=-1\), with \(L=\log(9)/8\), the
2-adic logarithm on \(1+4\mathbb Z_2\) gives
\[
(-3)^{\eta+3}L=1,\qquad
\eta=-3-\frac{\log L}{4L}.
\]
Here \(\log\) denotes the 2-adic logarithm; height estimates below use
the real base-two logarithm \(\log_2\).
The [[theory/models_computation/L9233_exact_cofactor_centers/_index|exact-center
valuation]] gives
\[
v_2(3^{h+3}L+1)=2+v_2(h-\eta).
\]
For a positive even integer \(h\), an exception \(v_2(h-\eta)\ge h\)
is equivalent to \(\eta\bmod 2^h=h\), because \(h<2^h\). If
\(h_1<h_2\) are two exceptions, then \(h_2-h_1\) is a positive multiple
of \(2^{h_1}\). Thus \(h_2\ge h_1+2^{h_1}\). Sparsity does not exclude
an infinite exceptional sequence.

A bound \(v_2(h-\eta)=O(\log h)\) would suffice for eventual separation,
but is stronger than needed. To see the strict logical distinction, put
\[
a_0=8,\qquad a_{j+1}=a_j^2,\qquad
\xi=\sum_{j\ge0}2^{a_j},\qquad s_j=\sum_{i=0}^j2^{a_i}.
\]
Then \(\log_2 s_j<a_j+1\) and \(v_2(\xi-s_j)=a_j^2\), giving an infinite
integer approximation exponent. Nevertheless \(v_2(h-\xi)<h\) for every
positive integer \(h\). Indeed, if the opposite held, the digits below
position \(h\) would force \(h=s_j\) for some \(j\), with
\(a_{j+1}\ge h\). This contradicts
\(a_j^2<2^{a_j}\le s_j\). If there is no one-bit below position \(h\),
the same congruence would force \(h=0\). This is a countermodel to the
claimed equivalence, not a conclusion about the actual center.

Algebraicity of the actual center would also suffice by an elementary
argument. For an integer polynomial \(P\) with \(P(\eta)=0\),
polynomial division gives \(P(X)=(X-\eta)Q(X)\) with
\(Q\in\mathbb Z_2[X]\). For integers \(h\) with \(P(h)\ne0\),
\[
v_2(h-\eta)\le v_2(P(h))\le\log_2|P(h)|=O(\log h).
\]
The finitely many integer roots of \(P\) do not affect an eventual bound.
No algebraicity, irrationality or finite approximation exponent for
\(\eta\) is inferred here. The proved irrationality of \(L\) alone does
not decide those questions.

In an exceptional event, the rational approximant
\(-3^{-(h+3)}\) to \(L\) has height \(3^{h+3}\) and error at most
\(2^{-(h+2)}\). That threshold has height exponent tending to
\(\log 2/\log 3<1\). A generic irrationality measure does not automatically
exclude this restricted denominator sequence. An argument exploiting that
restriction remains a separate possible arithmetic input.

## A two-stage height repair and its finite failure

Use the [[theory/models_computation/L9236_dyadic_logarithm_pade_bound/_index|one-log
Padé construction]]. An explicit normalization is
\[
q_{n,k}=\binom nk\binom{2n-k}{n},\quad
Q_n(x)=\sum_{k=0}^nq_{n,k}x^k,\quad
P_n(x)=\sum_{j=1}^n x^j\sum_{k=0}^{j-1}
 \frac{(-1)^{j-k+1}q_{n,k}}{j-k}.
\]
Set \(R_n=P_n/Q_n\), \(L_n=R_n(8)/8\), and try
\[
E_{n,m}=-3-\frac{R_m(L_n-1)}{4L_n}.
\]
For all sixteen pairs \(n,m\in\{2,4,8,16\}\), write the reduced
fraction as \(a/b\). Its numerator is negative, its denominator positive
odd, and \(v_2(b\eta-a)\) is below the bit length of
\(\max(|a|,b)\). The diagonal rows are:

| \(n=m\) | Height bit length | \(v_2(b\eta-a)\) |
| --- | --- | --- |
| 2 | 15 | 6 |
| 4 | 72 | 14 |
| 8 | 284 | 30 |
| 16 | 1261 | 62 |

Thus none supplies a nonempty
[[research/cofactor_approximation/arithmetic|sufficient signed-height
interval]]. The inner precision at the tested orders is \(6n-2\);
increasing only the outer order does not repair an inaccurate inner
argument. These are finite failures of this construction. They prove no
all-orders impossibility and no barrier against other approximation families.

## Adjacent ladder pairs and the native controls

Let \(F(y)=3y/2\) for even \(y\), and \(F(y)=(y+1)/2\) for odd \(y\).
If \(s=v_2(w)\), then after \(s\) steps the triple \(w,3w,9w\) is
\(w',3w',9w'\), with \(w'\) odd. At the next step it is
\[
(a,3a-1,9a-4),\qquad a=(w'+1)/2.
\]
If \(a\) is even, the first two entries have the same next image; if
\(a\) is odd, the last two do. Therefore the middle trajectory joins
one neighbor by time \(s+2\).

For \(y_j=2\cdot3^{H+j}A_h\), \(H=h+2\) even and \(j\ge-H\),
the congruence \(A_h=1\bmod4\) makes the adjacent pairs meeting at
time three exactly those with even \(j\). The target is paired with
its upward companion, while downward excesses one and two pair with
each other. This gives no smaller-original price for the upward pair.

Replacing the odd branch by \((y-1)/2\) gives the triple
\(a,3a+1,9a+4\) and the same sandwich conclusion for the signed
three-map. It is consequently not a convergence criterion.

For the algebraic five-map \(F_5(y)=5y/2\) on even \(y\) and
\((y+1)/2\) on odd \(y\), the triple \(1,5,25\) has images
\(1,2,7\) at time two. The analogous sandwich is false. This triple
must not be called three ordinary native Collatz inputs: the native
shortcut five-map uses \(y=3N+1\), and its ordinary inputs lie in
\(y=1\bmod3\). No triple \(w,5w,25w\) lies entirely in that class.
In particular the proposed triple \(4,20,100\) includes
\(N=19/3\). The valid ordinary controls remain the distinct odd
cycles \(1\) and \((5,7)\) for \(3x-1\), and \((1,3)\) and
\((13,33,83)\) for \(5x+1\).

Finite two-sided simulations establish no asymptotic joint survival
exponent or all-family obstruction. Even a summable Haar bound needs a
separate transfer to the one prescribed ordinary cofactor sequence.

## Terminal comparison needs more than residue data

Use the literal index map \(S\), with binary increments one for \(o\)
and two for \(u,p\). A residue-only replacement for
[[theory/models_computation/L9243_normalized_terminal_comparison/_index|normalized
terminal comparison]] fails at
\[
H=4,\quad A=53=5\bmod8,\quad Y=3^{H-1}A-1=1430,\quad
Z=3^HA-1=4292.
\]
The donor \(Y\) first reaches zero at binary clock 19, while the
target is 4353 at that same complete-letter clock. Even the weakened
bound by \(Z\) fails. This says nothing negative about comparison
with the true normalized original \(n_h\); the arbitrary residue
fixture has no such retained original.

Restoring
\[
r=2^hu-1,\quad A=\frac{9^{r+1}-1}{2^{h+3}},\quad
n=12\cdot8^r-3,\quad H=h+2
\]
passes all 195 exact comparisons with \(h=2,4,6\) and positive odd
\(u\le129\). Each companion completes. The respective numbers of
nonzero target endpoints are \(3,3,2\), all below the unchanged
original \(n\). This finite repair gives no successor closure or
uniform comparison.

The actual later-tail repair also has the following literal
certificates for \(u=1\), with
\(m_h=8^{2^h}-3=(2/3)n_h-1<n_h\):

| \(h\) | Target letters \(i\) | Donor letters \(j\) | Target letters after packet |
| --- | --- | --- | --- |
| 2 | 25 | 52 | 19 |
| 4 | 234 | 264 | 204 |
| 6 | 725 | 905 | 599 |
| 8 | 845 | 840 | 335 |
| 10 | 2240 | 2239 | 194 |

Each row has \(S^i(n_h)=S^j(m_h)\). The inputs and clocks determine
the witnesses exactly, without retaining large decimal integers.
They lie beyond the growing initial packet, so
[[theory/models_computation/L9251_ternary_capture_capacity/_index|the finite
catalogue obstruction]] does not exclude them. Uniform actual encounter,
or the normalized terminal inequality, remains the missing link.

## A finite central exclusion

The ternary center \(-15\) of
[[research/cofactor_approximation/ternary_capacity|the inverse-cylinder
construction]] is not decided by the all-depth measure bound. A first
inverse contraction with at most \(A\) ternary divisions has negative
endpoint \(-v-1\) satisfying
\[
v<14+\frac{3A}{20}.
\]
Indeed, until the first crossing the inverse slope \(\alpha\) is at
least one. A \(U\) or \(P\) step adds at most \(1/4\) to \(v/\alpha\),
and a \(V\) step leaves it unchanged. At the crossing \(\alpha<1\),
so \(v<14+(\#U+\#P)/4\). With \(a=\#U+\#V\) and
\(b=a+\#U+2\#P\), contraction implies
\(b<a\log_2 3<(8/5)a\), proving the bound.

For \(A=10^6\), it is enough to resolve the forward shadow paths for
every \(0\le v\le150014\). All finish at a previously classified state
or an explicit cycle. Exactly 28340 nontrivial paths first reach
\(v=14\); their largest ternary count is 125 and their minimum inverse
slope is \(4/3\). Thus no central contraction exists through this
division budget. The center itself has forward path
\(14,21,5,1,0\) in \(v\)-coordinates, so it has no return cycle.
The finite exclusion is reproducible but not an all-depth pointwise
theorem, and the capacity proof does not depend on it.

## The digit-count interface

A candidate digit-count route can be tested at the statement level without
using it as a proof premise. Specializing
[[../library/stewart_1980_two_bases/theorem_1|Stewart's two-base statement]]
to \(N=3^m\), bases 2 and 3, and distinguished digits zero, leaves one
nonzero ternary digit. Its asserted binary nonzero-digit lower bound has
order \(\log m/\log\log m\), hence order \(h/\log h\) when \(m\) has
exponential scale in \(h\). The literal payment depth has scale \(2^h\).
More fundamentally, a total count of nonzero digits supplies no statement
about the actual consumed locations or a priced companion meeting. This
interface therefore does not close the link; no equivalence to a different
open problem or impossibility of all digit methods is asserted. The cited
source's proof is not imported into any new result here.

## Evidence and remaining scope

The [[research/cofactor_approximation/separation_and_comparison/evidence/_index|finite
evidence]] recomputes the Padé table, the residue counterexample, all
195 actual comparisons, the five literal meetings and the control
fixtures. It also retains the exact first block reduction for the open
[[theory/models_computation/L9252_binary_block_positive_exclusion/_index|GE_bin
target]], checking every residue modulo 128 for each block. These
checks do not promote finite tests to a uniform conclusion. The
all-original occurrence gap still includes aperiodic GE_bin codes.
