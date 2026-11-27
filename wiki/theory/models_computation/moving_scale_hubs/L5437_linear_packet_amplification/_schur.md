---
name: theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_schur
title: "Packet Gram bounds and identical futures"
desc: "Positive diagonal Schur weights retain original packet squares but cannot reduce the row coefficient below a group of identical visit signatures."
created: 2026-10-27T22:21:40Z
updated: 2026-10-27T22:21:40Z
---

# Packet Gram bounds and identical futures

This supports the
[[theory/models_computation/moving_scale_hubs/L5437_linear_packet_amplification/_clocked|exact-age linear-collapse counterexample]]
with a valid quadratic repair and a scoped obstruction to diagonal row bounds.
The argument and finite tests are author-recorded only.

For \(N=2A-1\) original integer sources, let packet \(i=(r,u)\) contain
the \(p_i\) sources whose first dip below \(Y\) is at age \(r\), root
\(u\). At horizon \(t\), its exact visit signature is

\[
 S_i=\{(s,T^{s-r}u):r\le s\le t,\ A\le T^{s-r}u<2A\}.
\]

Remove packets with empty signature, and put \(V_i=|S_i|\),
\(K_{ij}=|S_i\cap S_j|\). The exact dipped population satisfies
\(h_s(a)=\sum_i p_i1_{(s,a)\in S_i}\), hence

\[
 E=\sum_{s,a}h_s(a)^2=p^TKp,\qquad D=\sum_i p_i^2V_i.
\]

For any positive weights \(w_i\), symmetry gives

\[
 E\le B(w)=\sum_i\frac{p_i^2}{w_i}\sum_jK_{ij}w_j,
\]

because

\[
 B(w)-E=\sum_{i<j}K_{ij}
 \left(p_i\sqrt{w_j/w_i}-p_j\sqrt{w_i/w_j}\right)^2\ge0.
\]

If \(Kw\le\Lambda Vw\) coordinatewise, then \(E\le\Lambda D\).
Choosing \(w_i=p_i\) gives equality in the first majorant, but does not
supply an upper theorem: its total cost is the original unknown quadratic
quantity. Actual-mass weights coarsened by root residue and size can still
improve a crude uniform row bound.

Suppose \(d\) packets have the same nonempty signature. Choose a packet
with minimum weight in that group. Its row ratio is at least
\(\sum_{j\text{ in group}}w_j/w_i\ge d\). Thus every positive diagonal
row certificate has \(\Lambda\ge d\), even if its weights can use the
exact integer roots, ages and futures. This is an obstruction to that uniform
row certificate, not to a bound exploiting the actual mass vector.

The exact checks use \(t=8\log_2 A\), \(Y=\lfloor A^{3/4}\rfloor\),
and the cell \((u\bmod q^2,\lfloor\log_2 u\rfloor)\). Integral positive
cell vectors are proposed inputs; every row ratio and majorant is replayed
rationally. The source-sensitive vector is the average actual \(p_i\) in
each cell. No optimizer convergence or independence is assumed.

| Map | A | E | D | Maximum packet overlap M | Identical signatures d |
|---|---:|---:|---:|---:|---:|
| 3x+1 | 1024 | 57369 | 8275 | 15 | 15 |
| 3x+1 | 4096 | 183189 | 10785 | 42 | 42 |
| 3x-1 | 1024 | 211 | 211 | 1 | 1 |
| 3x-1 | 4096 | 26350 | 10440 | 8 | 8 |
| 5x+1 | 1024 | 10217 | 4385 | 8 | 8 |
| 5x+1 | 4096 | 77552 | 21692 | 14 | 13 |

At plus \(A=1024\), fifteen packets share the five visits
\((40,1079),(41,1619),(44,1822),(46,1367),(51,1154)\); their masses sum
to 21 and their squares to 39. At plus \(A=4096\), forty-two packets share
just \((56,4616)\); their masses sum to 96 and their squares to 330.
Here \(d=M\), and \(w=1\) attains row coefficient \(M\), so it is
the exact optimum among all positive diagonal row weights. Collapsing an
identical-signature group must keep its summed mass squared; replacing it by
one source unit loses the same cost.

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]]
with `--scale-only` reconstructs every packet, its complete finite signature,
the independent full-minus-undipped population, and the rational majorants.
`assets/packet_schur_vectors.json` holds only proposed exact vectors and named
invariants; it is not a cached success report. The finite horizons do not
resolve eventual quinary behavior. A uniform bound on the actual weighted
cost and its extension to the required long clock remain open in the
[[research/models_computation/moving_scale_hubs/clocked_hubs|clocked hub sketch]].
