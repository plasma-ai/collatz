---
name: theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_proof
desc: "Affine transport, prefix optimality, and finite source stabilization for actual noncontracting joins."
tags: []
sources: []
created: 2026-10-26T17:00:00Z
updated: 2026-10-26T17:00:00Z
---

# theory/models_computation/pair_trace/L6012_noncontracting_join_transport/_proof

***

Use the conventions on the claim card. A word of length \(M\), odd
count \(P\), and carry \(C\geq0\), realized by a positive integer
\(y\), satisfies

\[
 x_t=\frac{3^P y+C}{2^M}=ky+\frac C{2^M}.
\]

Consequently \(y\leq x_t/k<x_t/A_t=L_t\). The strict inequality
uses \(k>A_t\); it does not require \(C>0\). After the join the
two trajectories agree. Their homogeneous clocks differ by the
constant \(\gamma=k/A_t\), so, for all \(v\geq0\),

\[
 A_{M+v}(y)=\gamma A_{t+v}(n),\qquad
 L_{M+v}(y)=L_{t+v}(n)/\gamma.
\]

The entire head of \(y\) is noncontracting by hypothesis. Its first
possible contraction is therefore exactly at \(M+\sigma-t\), where
\(\sigma=\min\{u\geq t:A_u(n)<1/\gamma\}\). Since \(\gamma>1\),
\(\sigma\geq S(n)\). These statements include an infinite stopping
time. Since \(M\geq P\),
\(k=3^P/2^M\leq(3/2)^P\), giving the asserted count bound.
In particular,

\[
 A_t\geq(3/2)^{\log_2 L_t+1}
 \quad\Longrightarrow\quad M>\log_2 y+1.
\]

This last sufficient condition does not characterize long words:
initial odd-run identities can themselves have \(2^M>2y\).

## Prefix optimality

Suppose the head attains \(\kappa(x_t)\). Let a prefix end at \(z\)
with clock \(b\), and let its suffix have clock \(c\). A positive
integer head to \(z\) with clock greater than \(b\), followed by that
actual suffix, would have clock greater than \(bc=\kappa(x_t)\).
Thus the prefix attains \(\kappa(z)\). In particular the empty
prefix gives \(\kappa(y)=1\); all nonempty prefixes have clock at
least one. All splices are at an actual positive integer value.

The noncontracting-head qualification cannot be dropped from the
transport of stopping times. The source 54 reaches 122 in 56 steps
with 36 odd inputs, improving on \(81\mapsto122\), but its first
clock is \(1/2\). Removing that first edge gives the better source
27, of length 55 and count 36. The source 71 also improves at 122
with length 50 and count 32, but does not attain its maximum.

## Finite completion and stabilization

Suppose \(n\) is NE. L6001 makes its orbit divergent and hence
nonrepeating. At an odd input \(x_s\),

\[
 \frac{L_{s+1}}{L_s}=1+\frac1{3x_s},
\]

and the ratio is one at an even input. L6000 bounds the sum of
\(1/x_s\); therefore the increasing \(L_s\) has a finite limit
\(L(n)>n\). It also gives \(A_s\to\infty\).

Every attaining improvement is noncontracting and the transport
above has \(\sigma=\infty\); its source is NE and below \(L(n)\).
There are only finitely many such positive integers. Each source
that joins the nonrepeating backbone has a first entrance. Its
relative clock is constant after that entrance. Thus only finitely
many ratios above one can attain \(\kappa(x_s)/A_s\). Together with
the ratio one supplied by \(n\), all of them have entered by some
finite time; the maximum is thereafter constant.

This does not bound the time effectively. A finite list of possible
sources does not decide which source eventually enters.

If any positive joining source \(y\) has \(L(y)<L(n)\), its relative
clock at a common endpoint exceeds one. An attaining head there has
at least that clock, and the preceding argument gives an NE source
with completion at most \(L(y)\). Conversely any strict improvement
reduces completion by the factor \(\gamma\). Hence tightness
\(\kappa(x_s)=A_s\) for every \(s\) is equivalent to minimum
completion within the joining class. Equivalently it suffices to
minimize over the finite set of NE joining sources below \(L(n)\),
which includes \(n\). A minimum-completion source exists because
every source with completion at most \(L(n)\) is a positive integer
strictly below that bound.

## Scope and controls

The positive integral source is used in the finite pool, in prefix
splicing, and in the source-height bound. Noncontracting clocks alone
do not order arbitrary real or rational sources.

Positive carry and the finite transport remain valid for \(5x+1\);
they therefore cannot force convergence. The completion argument
uses the specific \(3x+1\) reciprocal bound. For \(3x-1\), carry
has the opposite sign and the cycle \(5,7,10\) has multiplier
\(9/8\); its repeated heads have no finite maximum. Neither
control is excluded by the finite transport.
