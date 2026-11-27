---
name: theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/_refutation
desc: "Exact word conductors exhaust every short-count improvement at a noncontracting 44-symbol prefix, while a larger nearby source evades both completion tests."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/_refutation

***

Take
\[
 w=(11011011010)^4,\quad n=16199998659579,\quad y=n+4.
\]
The actual word has length \(t=44\), odd count \(O=28\),
carry \(C_w=143216635600885\), and
\[
 A=\frac{22876792454961}{17592186044416},\qquad
 L-n=\frac{143216635600885}{22876792454961}>6.
\]
Every original coefficient prefix is noncontracting. For every
\(0\leq h\leq44\), direct exact iteration gives
\[
 A_h(y)\geq1,\qquad L_h(y)<L,\qquad J_h(y)<J.
                                                               \tag{1}
\]
At time 44 the side clock is \(27A\). This is not a head into
the original endpoint: the endpoints are different.

## Exhaustion of all counts at most 28

For a word \(v\) of length \(M\), odd count \(P\) and carry
\(C_v\), the full positive endpoint guard is
\[
 3^P\mid2^Mx-C_v.                                       \tag{2}
\]
The integer quotient realizes the entire parity word. This
follows backwards: a terminal zero has even predecessor \(2x\);
a terminal one, when integral, has odd predecessor \((2x-1)/3\).
An integral source reaching positive \(x\) is positive, since
the nonpositive integers are forward invariant under \(T\).

For \(P\leq O\), the original relation
\(2^t x=3^O n+C_w\) reduces (2) to
\[
 C_v2^{-M}\equiv C_w2^{-t}\pmod{3^P}.                    \tag{3}
\]
This retains the whole conductor and is independent of the
binary lift \(n+2^{44}j\). A strict gain imposes the finite
length restriction
\[
 3^P2^{44}>3^{28}2^M.                                  \tag{4}
\]
There is no gain with \(P=0\).

Leading zero letters can be removed from a putative improving
head, increasing its clock. Thus it suffices to enumerate words
starting with one. Such a word with \(p>0\) odd letters is
uniquely \(u1\,0^e\) for some \(e\geq0\). If \(q\) is its
normalized carry residue modulo \(3^p\), the residue of \(u\)
is
\[
 q'=\frac{2^{e+1}q-1}{3}\pmod{3^{p-1}},                 \tag{5}
\]
and the numerator must be divisible by three. If \(q=0\pmod3\)
there is no last odd step.

For each \(P=1,\ldots,28\), choose the largest allowed \(M\)
in (4). Recursing by (5) with at most \(M-P\) zeros exhausts
every possible word within that length budget. The base state
\(p=0\) is the empty word. Count decreases at every call,
and all allowed \(e\) are enumerated. The
[evidence](evidence/_index.md) finds no word satisfying (4).
Its state limit is a failure condition, never an exclusion.

A second implementation minimizes length at each of the 28
last-odd suffix residues. The resulting minima, in increasing
count order, are
\[
 2,4,5,7,8,10,11,13,15,16,18,19,21,22,
 24,26,27,29,30,32,33,35,37,38,40,41,43,44.
\]
Each minimum has relative clock at most one. The search bounds
are justified because the corresponding suffix itself realizes
the residue and supplies an upper bound on the minimum length.

Equal clock forces \(M=44,P=28\), by unique prime factorization.
Apply (5) with exactly 16 zeros, count all resulting words,
and maximize their carry. There is exactly one word, \(w\)
itself. A leading zero in an equal-clock word would give a
strict improvement after removal, already excluded. Thus there
is no smaller equal-clock source either. These two conductor
conclusions hold on every fixed binary lift \(n+2^{44}j\).
The side-survival assertion (1) is needed only at the displayed
fixed integer for the refutation.

## Scope and repair

All hypotheses of the card hold, and \(y\) violates its
conclusion. No assertion about heads with \(P>28\) follows.
In particular absence of short-count gain does not prove
\(\kappa(x)=A\).

The base side source crosses \(L\) at time 61, before its
coefficient contraction, so
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_proof|the longer completion certificate]]
proves source order through 44 for the narrower progression
\(n+2^{61}j\). This repairs that comparison instance without
proving a uniform horizon. The separate
[[theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_index|bit-length policy is also false]],
but its witnesses have an original descent at time 46.
Neither obstruction refutes all-start JOIN.
