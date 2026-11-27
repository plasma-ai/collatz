---
name: theory/models_computation/pair_trace/L6013_source_order_certificates/_proof
desc: "Exact carry comparison and parity lifting reduce two sufficient source-order tests to fully guarded inequalities and finite equations."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:26:34Z
---

# theory/models_computation/pair_trace/L6013_source_order_certificates/_proof

***

## Carry exclusion

Let a noncontracting head \(v\) from \(y\) reach \(x_t\). Write its
length, odd count, carry, and clock as \(M,P,C_v,k\). Set
\(R_v=C_v/3^P\) and \(\gamma=k/A_t>1\). Its odd positions
\(d_0<\cdots<d_{P-1}\) satisfy \(d_i\geq i\), so

\[
 R_v=\sum_{i=0}^{P-1}\frac{2^{d_i}}{3^{i+1}}
       \geq 1-(2/3)^P.
\]

The actual endpoint equation is \(n+R=\gamma(y+R_v)\), or

\[
 R=(\gamma-1)n+\gamma(y-n+R_v).                    \tag{1}
\]

If \(y>n\), then \(y\) is odd: a first even edge would contract
the head. Since \(n\) is odd, \(y-n\geq2\). Also \(P\geq1\).
Thus

\[
 R\geq(\gamma-1)n+\gamma\bigl(3-(2/3)^P\bigr)
   >3-(2/3)^P\geq7/3.                            \tag{2}
\]

For \(R<3\), this derives the finite count restriction
\((2/3)^P>3-R\); it imposes no count bound for \(R\geq3\).

For an attaining head L6012 gives \(\kappa(y)=1\). An odd source
\(y\equiv2\pmod3\) has the positive odd predecessor \((2y-1)/3\)
of clock \(3/2\), which contradicts that equality. Attaining
nonempty sources therefore lie in residues 1 or 3 modulo 6.
The least allowed positive difference above \(n\) is at least
\(\delta=4\) when \(n\equiv3\pmod6\), and at least 2 otherwise.

Prepending a head attaining \(\kappa(n)\) to the actual prefix
of \(n\) gives \(\kappa(x_t)/A_t\geq\kappa(n)\geq g\), where
\(g=3/2\) if \(n\equiv5\pmod6\) and \(g=1\) otherwise.
Since \(k\leq(3/2)^P\), \(P\geq P_0\). Equation (1) now implies

\[
 R\geq(g-1)n+g\bigl(\delta+1-(2/3)^{P_0}\bigr),     \tag{3}
\]

strictly when \(g=1\). Thus \(R\) at most the right side excludes
larger attainers in that case; for \(g=3/2\) use a strict failure
of (3). If \(\kappa(x_t)=A_t\), the original source already
attains it. Otherwise all attainers are excluded from \(y>n\).
At \(t=0\) the simpler inequality \(ky\leq n\) gives the conclusion.
For even \(n\), this is the only time before \(S(n)=1\).

## Binary progression certificate

Fix the integer data on the card and one integer \(j\geq0\). For a word of length
\(h\leq H\), adding \(2^Hj\) to its source preserves every input
parity, and changes its endpoint by \(3^P2^{H-h}j\). This follows
inductively, or by its affine formula and the integral intermediate
values. Therefore the source \(N=n_0+Bj\) and its nearby sources
\(N+d\) obey, on their specified intervals,

\[
 X_t(j)=x_t+a_tBj,\qquad
 Z_{d,m}(j)=z_{d,m}+b_{d,m}Bj.                    \tag{4}
\]

In particular \(L_t(N)=N+R_t\); the normalized excess is unchanged.
Any strict-gain source satisfies \(y<L_t(N)\) by L6012, so a
larger such source has \(y=N+d\), \(1\leq d<R_t\leq\max R_t\).
Thus \(d\leq D\).

The parity lift also preserves the first contraction of \(N+d\)
at \(S_d\). A noncontracting head must end at \(m<S_d\). A
strict improvement has \(b_{d,m}>a_t\), and equality of the
endpoints in (4) forces exactly

\[
 j=\frac{x_t-z_{d,m}}{B(b_{d,m}-a_t)}.             \tag{5}
\]

This finite list contains every larger noncontracting improving
head, regardless of its originally allowed length. If it contains
no nonnegative integer, there is no such head. Attainment and
noncontracting prefixes from L6008 then give an attaining source
at most \(N\).

A nonnegative integer in the list is a genuine larger improving
head, but does not refute source order: a smaller source could
attain an even larger clock. Equal clocks are outside (5); they
also do not refute the existence of a smaller attainer.

The finite \(S_d\) are hypotheses requiring certificates. There is
no general proof here that every nearby source has a coefficient
contraction. The bound \(H\) is fixed for the entire progression,
and every \(j\) is fixed for its entire trajectory.

## First tests and controls

The [evidence](evidence/_index.md) proves that (5) has no
nonnegative integer solution for the following data.

| \(n_0\) | \(T\) | \(D\) | \(H\) |
| --- | --- | --- | --- |
| 27 | 58 | 2 | 58 |
| 31 | 55 | 2 | 55 |
| 81 | 1 | 0 | 1 |
| 511 | 17 | 1 | 17 |
| 703 | 80 | 2 | 80 |
| 19567 | 42 | 3 | 42 |
| 183067 | 91 | 5 | 91 |
| 311291 | 66 | 6 | 67 |
| 311295 | 66 | 2 | 66 |
| 1065252552699 | 39 | 5 | 78 |
| 1827397567 | 432 | 2 | 432 |

For example \(27+2^{58}j\) has source order through time 58.
This freezes only 58 backbone bits; odd \(j\) changes the next
bit, so the conclusion does not assume 27's contraction at 59.
When \(H>T\), extra backbone bits can incidentally be frozen.
In particular the 39-symbol row does impose a later contraction;
none of these finite-prefix conclusions constructs an NE source.

The carry criterion (3) covers every pre-contraction time of
27, 31, 81, 511, 703, 311291, 311295, and 1827397567.
It leaves times 36 through 39 of 1065252552699 undecided.
The binary certificate covers those times without assuming the
criterion succeeds there.

The gap \(y-n\geq2\) uses ordinary integer sources. Positive
odd-denominator rational sources can have a larger noncontracting
strict-gain source, as the exact rational witness in the evidence
shows. Conversely the binary certificate also holds through time
six for the \(5x+1\) cycle source 13, with \(D=0\). Hence neither
kind of exclusion supplies a strict gain or a cycle exclusion.
The \(3x-1\) control lacks positive carry and finite \(\kappa\)
at its expanding positive cycle.
