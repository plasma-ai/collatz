---
name: theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_refutation
desc: "CRT fixes long odd side extensions, while a coupled endpoint identity forces an original descent; exact first stopping times refute only the stated forward cutoff."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/models_computation/pair_trace/L6019_bit_length_barrier_policy/_refutation

***

Put \(n_0=16199998659579\), \(N=n_0+2^{44}j\), and
\(Y=N+4\), with one fixed nonnegative integer \(j\).
The first 44 original symbols are \((11011011010)^4\).
Let \(X=T^{44}(N)\), \(Z=T^{44}(Y)\), and
\(A=3^{28}/2^{44}\). Their exact affine relations are
\[
 A_{44}(Y)=27A,\qquad Z+1=27(X-1),\qquad
 L_{44}(N)-J_{44}(Y)=1/A>0.                            \tag{1}
\]
All their prefixes through 44 are noncontracting.

Let \(z_0=T^{44}(n_0+4)\). For prescribed positive integers
\(h,k\), choose \(j\) by the coprime CRT conditions
\[
 z_0+3^{31}j\equiv-1\pmod{2^h},\qquad
 n_0+2^{44}j\equiv3\pmod{3^k}.                         \tag{2}
\]
Then \(Y\) has \(h\) further odd steps. Its \(J\) remains
constant on those steps and its \(L\) remains below that
constant, so (1) preserves both strict side barriers there.
This is a family of separate positive integers, not one
infinite orbit.

The exact first stopping times from the
[evidence](evidence/_index.md) are:

| \(h,k\) | \(\operatorname{bit\_length}(N)\) | Proposed horizon | First side event |
| --- | --- | --- | --- |
| \(8,2\) | 55 | 110 | 116 |
| \(24,4\) | 74 | 148 | 151 |
| \(64,8\) | 120 | 240 | 340 |
| \(96,12\) | 158 | 316 | 357 |
| \(128,16\) | 192 | 384 | 471 |

In the first row \(j=1638\), so \(N=28832200739412987\)
and \(Y=28832200739412991\). The endpoint excess at time
44 is
\[
 L_{44}(N)-N=143216635600885/22876792454961>4.
\]
Every side time through 110 has clock at least one and both
completions strictly below the original terminal thresholds.
This single exact row refutes the card. The additional rows
test the same policy at different source sizes.

## What the same construction forces on the original orbit

Two further odd side steps mean \(Z\equiv3\pmod4\).
Equation (1) then forces \(X\equiv1\pmod4\). The original
next two symbols are therefore \(10\), and
\[
 A_{46}(N)=\tfrac34A<1.
\]
In fact these are actual descents. If \(R=L_{44}(N)-N\),
the same two steps give
\[
 T^{46}(N)=\tfrac34 A(N+R)+\tfrac14<N\qquad(N\geq n_0);
\]
the inequality is an exact rational inequality at \(n_0\)
and its left-minus-right slope is negative. Before time 46
the original coefficient is at least one, so positive carry
precludes an earlier descent. Every listed row thus has first
coefficient contraction and first ordinary descent at 46.

The second condition in (2) also gives \(Y\equiv7\pmod{3^k}\).
Every incoming guard with \(P\leq k\) is then the same as at
7, which has no incoming clock greater than one: positive
carry restricts such a source to \(1,\ldots,6\), and their
complete trajectories avoid 7. This excludes only those
bounded odd counts. Larger incoming conductors remain allowed.

These facts refute neither a joint original-and-side survival
test nor all-start JOIN. They show why prolonging just the
side source is an inadequate obstruction to the desired
construction: the original source already supplies a smaller
value at time 46.
