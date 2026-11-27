---
name: theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/word_guards
desc: "Exact word and source-digit separation preserves every ternary conductor; the least binary realizer has the least ternary endpoint residue."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/word_guards

***

Let an actual original word \(w=(t,O,C_w)\) take \(n\) to
\(x\), and let \(v=(M,P,C_v)\) be a candidate head into \(x\).
The complete integer guard is

\[
 3^P\mid 2^Mx-C_v.
\]

Multiplying by \(2^t\), which is invertible modulo \(3^P\),
gives the equivalent condition

\[
 2^M3^On+2^MC_w-2^tC_v\equiv0\pmod{3^P}.               \tag{1}
\]

If \(P\leq O\), the source term vanishes, so this is a
condition on the two words alone. If \(P>O\), first require
\[
 2^MC_w-2^tC_v\equiv0\pmod{3^O}.
\]
When it holds, (1) determines exactly one class of \(n\)
modulo \(3^{P-O}\), since \(2^M\) is a unit. These digits
belong to the original fixed integer. They cannot be sampled
again each time a candidate is changed.

Integrality at a positive integer endpoint forces the entire
parity word and a positive source, by the backwards induction
in the refutation. If an incoming head
\(a=(h,Q,C_a)\) must also survive the replacement, the guard is
instead
\[
 3^{P+Q}\mid 2^{h+M}x-3^PC_a-2^hC_v.                  \tag{2}
\]
The local condition (1) alone does not imply (2).

## Canonical binary and ternary residues

For any binary word of length \(t\), let \(0\leq r<2^t\)
be its least binary realizer. Its actual endpoint \(q\) satisfies
\[
 0\leq q<3^O,\qquad 2^tq=3^Or+C_w.                    \tag{3}
\]

Here is a direct induction that includes the all-even boundary.
At length zero \(r=q=0\), \(3^O=1\). Given (3), an extension
of the source is \(r+e2^t\), \(e\in\{0,1\}\), and its
current endpoint is \(q+e3^O\). Exactly one \(e\) gives the
requested next parity. In the even case, division by two
puts the next endpoint in \([0,3^O)\). In the odd case,
\((3(q+e3^O)+1)/2\) is a nonnegative integer less than
\(3^{O+1}\). The extended source is in \([0,2^{t+1})\).
This proves (3) and uniqueness at each length.

It follows that \(q\) is exactly the least residue
\(C_w2^{-t}\pmod{3^O}\). For a positive original source
\(n<2^t\), the canonical \(r\) is \(n\) itself, so its
endpoint is the canonical \(q\); no additional
\(\log t\) margin is required for this identification.

For a noncontracting word put \(R=C_w/3^O\). Its physical
source condition is precisely
\[
 2^tq/3^O=r+R\leq B.                                  \tag{4}
\]
This identity preserves the actual source height. It does not
construct a different head, give an independent random
restriction, or turn the endpoint into a freely chosen
ternary digit.

The equal-count and short-count conclusions in the refutation
use (1). Formula (4) explains why a bounded physical source
cannot be replaced by an arbitrary family of parity words.
