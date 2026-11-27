---
name: theory/g2_divergence/L4886_nonzero_carry_potential_return/_proof
title: "Potential growth with a nonzero carry and its selection"
desc: "Integrality turns a common odd segment into a large residual, while a finite locking delay excludes zero carry on offending runs."
tags: []
sources: []
created: 2026-10-28T03:35:00Z
updated: 2026-10-28T03:35:00Z
---

# Potential growth with a nonzero carry and its selection

***

For the [statement's tracks](_index.md), completion gives nonnegative
finite \(\tau_x(t)=P_t\Lambda_x-(x_t+1)\). An odd step sends
\(\tau\) to \(3\tau/2\); an even step sends it to \((\tau-1)/2\).
The exact completed pair identity is

\[
c_t=p_t\tau_Y(t)-q_t\tau_X(t)+q_tG_t\Delta,
\]

where \(G\) is the multiplier of \(X\) from clock zero. Under
\(\Delta=0\), at nonzero carry,

\[
2^{v_2(c_t)}\leq|c_t|\leq3^K(\tau_X(t)+\tau_Y(t)). \tag{1}
\]

During \(j\) common odd steps, the lag stays fixed and
\(c_e=3^jc_t/2^j\). Since the carry is an ordinary nonzero integer
at both ends, \(2^j\mid c_t\) and \(|c_e|\geq3^j\). Apply (1)
at the endpoint to obtain the stated potential lower bound.

For either track put \(A=x_e+1\). The normalized plus-coordinate is
unchanged at odd steps and multiplied by \(1+1/(x_i+1)\) at even
steps. Thus exact completion and positivity give

\[
\log\left(1+\frac{\tau_x(e)}A\right)
=\sum_{\substack{i\geq e\\x_i\ \mathrm{even}}}
\log\left(1+\frac1{x_i+1}\right)
\leq\sum_{\substack{i\geq e\\x_i\ \mathrm{even}}}\frac1{x_i+1}.
\]

Using \(\log(1+z)\geq z/(1+z)\) proves
\(\sum A/(x_i+1)\geq A\tau/(A+\tau)\geq\min(A,\tau)/2\).
This controls a total weighted future return, not a particular value
below \(n\).

## Selecting nonzero segments

Suppose now that \(n\) is a least divergent H2 source and lag is
eventually bounded. L4873 makes \(h\) divergent. Minimality excludes
H2 for \(h\), so L4506 gives \(D_Y(t)\to\infty\), in the extended
reals, whereas cofinal input cuts satisfy \(D_X(t)\leq W\).

The elementary locking-delay lemma of L4878 bounds the first lock
within any \(Y\)-odd run by a constant \(L_K\). It follows by
reversing the integer recurrence from zero into a finite central set;
it does not use the number-theoretic phase estimate. If a run starting
at \(t+u\) locks after \(\ell\leq L_K\) steps, the remaining
\(d-\ell\) output odd steps are common odd steps. Hence

\[
3d-2u\leq D_X(t)+5\ell\leq W+5L_K. \tag{2}
\]

This includes a lock at the final step. Therefore runs responsible for
arbitrarily large \(D_Y(t)\) at these input quiet cuts cannot lock.
Their lengths tend to infinity. During one output odd run the lag can
drop at most \(2K\) times, so at most \(2K\) steps are input-even.
One of its at most \(2K+1\) common odd segments has length at least
\((d-2K)/(2K+1)\). The carry is nonzero throughout that segment.
The quiet cuts tend to infinity, so the segment starts do too. This
proves the selection assertion, still subject to the separate zero
completion defect needed for the potential conclusion.

## Why zero carry must be excluded

Use the literal formal carry recurrence from \((a,c)=(1,0)\). Let
\(B=1\), \(A=010000000111\), and \(P=B^{10}A\). Both \(A\)
and \(P\) return to \((1,0)\), and \(B\) is a self-loop there.
The input \(B^jAP^\infty\) therefore has a common initial odd
segment of length \(j\) at zero carry. Its bounded-lag formal
completion has zero defect and finite potentials. At the end of that
segment they are, independently of \(j\),

\[
\tau_X=116385579/84095,\qquad\tau_Y=38795193/84095.
\]

To calculate these values, for a word \(w\) define its plus carry by
\(C_+(\varnothing)=0\), updating \(C\) to \(3C\) on a one
and to \(C+2^i\) on a zero in position \(i\). The tail potential
of the expanding periodic word \(P\) is
\(C_+(P)/(3^{|P|_1}-2^{|P|})\); prepend \(A\) by
\((C_+(A)+2^{|A|}\tau_P)/3^{|A|_1}\). Apply the same formula
to the output word forced by the carry. This gives the displayed
fractions and their ratio three. Already at \(j=10\), both are
below \(3^j/(2\cdot3^2)\). The unguarded potential claim is false.

This is a formal control, not an ordinary divergent H1/H2 pair.
The positive \(3x-1\) cycle and quinary histories do not contradict
the conditional inequalities: neither the potential inequality nor
the elementary locking lemma alone asserts convergence. Ordinary
integrality is used precisely for \(2^j\mid c_t\), ordinary
completion, divergence transfer and the least-source selection.
