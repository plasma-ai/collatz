---
name: theory/models_computation/pair_trace/L7841_syracuse_block_norm_obstruction/_proof
desc: "Complete argument and precise limits for L7841."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/pair_trace/L7841_syracuse_block_norm_obstruction/_proof

***

## The correct offset object

The affine composition of \(x\mapsto(3x+1)/2^{a_i}\) has offset

\[
S_n=\sum_{m=1}^n3^{n-m}2^{-(a_m+\cdots+a_n)}\pmod{3^n}.
\]

For independent identically distributed exponents, reversing their order
gives the same law as
\(\sum_{j=0}^{n-1}3^j2^{-(a_1+\cdots+a_{j+1})}\).
Descending powers of three **with prefix sums** give a different law.
The correct recursion is
\(S_n=(3S_{n-1}+1)2^{-G_n}\pmod{3^n}\).
Multiplication by three makes the preceding law modulo \(3^{n-1}\)
sufficient. With \(e_q(t)=\exp(2\pi i t/q)\), independence gives

\[
\phi_n(\xi)=\sum_{a\ge1}2^{-a}e_{3^n}(\xi2^{-a})
 \phi_{n-1}(\xi2^{-a}\bmod3^{n-1}).                            \tag{1}
\]

The primary source's definition (1.5), held in
[[../library/tao_2019_almost_all_orbits/_index|Tao's affine-offset source]],
is the same object; no unreviewed analytic estimate from that source is
used in this elementary derivation.

Modulo nine, exact summation over the six-periodic exponent residues gives
the correct probabilities \((0,8,16,0,11,4,0,2,22)/63\).
The descending-power prefix expression instead gives
\((0,188,208,0,395,262,0,152,118)/1323\).
Their half-\(\ell^1\) difference is \(472/1323\).
Numerical Fourier tables for the latter variable are not evidence
about (1).

## Two-step lower bound

Apply \(K_nK_{n-1}\) to the constant one. At \(Q=3^n\),
\(\xi=2^M\), the value is

\[
\mathbb E\,e_Q\left(\xi2^{-a}+3\xi2^{-(a+b)}\right).
\]

On \(a+b\le M\) this phase has an ordinary nonnegative integer
representative at most \((5/4)2^M\). Also
\(\Pr(a+b>M)=(M+1)2^{-M}\). Using
\(|e^{it}-1|\le|t|\) on the first event and the bound two on
its complement yields

\[
|K_nK_{n-1}1(2^M)|
 \ge1-\frac{5\pi}{2}\frac{2^M}{Q}-2(M+1)2^{-M}.               \tag{2}
\]

Choose \(M\) with \(2^M\) comparable to \(\sqrt Q\).
Both error terms tend to zero. Each operator has norm at most one, so
no number below one uniformly bounds these two-step norms.
For a fixed longer block, restrict to the event that its finitely many
geometric exponents sum to at most \(M\). The phase is at most
\(C_\ell2^M\), and the complementary probability is bounded by a
fixed polynomial in \(M\) times \(2^{-M}\). The same choice
of \(M\) gives the fixed-length assertion.

## What remains open

The constant function is an unrestricted operator input; it is not
claimed to be the actual preceding Fourier law. Thus (2) does not refute
an exponential bound for that particular sequence. Such a proof must
use its correlated phases, beyond this block norm.
Even marginal Fourier decay would not by itself control a stopped climb
of one integer source. The actual Syracuse steps \(3\to5\) and
\(13\to5\) have the same offset \(2\pmod3\) but slopes
\(3/2\) and \(3/8\). The stopping event also needs the slope,
all prefix inequalities, the physical source interval and conductor.
A quantitative stopped joint-law bridge is not provided here.

## Verification

Author-recorded direct proof. The shared exact checker sums the two
mod-nine laws and the geometric tail, and uses \(\pi<22/7\)
to check rational lower bounds in (2) at \(n=20,40\). Floating
FFT values and finite sample rates play no role in the claim.
