---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/height_geometry
desc: |
  Second minima and the exact-error coset of the fully saturated
  congruence lattice detect rationality. A positive natural target
  gives a sharp height floor, separating exact nonvanishing from
  the missing H1-specific real-height estimate.
tags: []
sources: []
created: 2026-10-21T00:50:07Z
updated: 2026-10-21T00:50:07Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/height_geometry

***

This author-recorded argument by Plasma AI concerns the value lattice
obtained by
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|odd saturation of the companion pairs]].
It does not exclude a natural H1 seed. It shows exactly what is lost
when auxiliary coefficient bounds are discarded.

## A sharp floor at a natural target

Fix a positive natural seed \(n\), put \(a=n+1\), and suppose
\[
(A_i,B_i)\in\mathbb Z^2,\qquad
A_i+aB_i\equiv0\pmod{2^M}\quad(i=0,1),
\]
with the two rows independent over \(\mathbb Q\). At least one
value \(A_i+aB_i\) is a nonzero multiple of \(2^M\). Therefore
\[
\max_i\max(|A_i|,|B_i|)\geq\frac{2^M}{a+1}.
\tag{1}
\]
This is a lower bound for every independent pair in the full lattice,
not just for a chosen interpolation basis.

It is asymptotically sharp. Write \(2^M=(a+1)b+s\), with
\(b\geq0\) and \(0\leq s\leq a\). The rows
\[
(-a,1),\qquad(b+s,b)
\tag{2}
\]
have determinant \(-2^M\) and their target values are zero and
\(2^M\). For sufficiently large \(M\), their maximum height is
at most \(2^M/(a+1)+a\). Thus even a best choice from the full
lattice has a height of order \(2^M/(n+2)\) at a fixed natural
target. The strict inequality needed for exclusion must use something
which H1 proves incompatible with this target; saturation alone cannot
provide it.

## The second-minimum criterion is a rationality criterion

For any \(\alpha\in\mathbb Z_2\), define
\[
\mathcal L_M(\alpha)=\{(A,B)\in\mathbb Z^2:
                            A+\alpha B\equiv0\pmod{2^M}\}.
\]
Here \(M\geq1\) is an integer. Its determinant is \(2^M\), from the basis
\((2^M,0),(-\alpha_M,1)\), where \(\alpha_M\) is the residue
in \([0,2^M)\). Let \(\lambda_1(M)\) be the length of a shortest
nonzero row in the Euclidean norm, and let \(\lambda_2(M)\) be
the least radius containing two independent rows. Then
\[
\frac{2^M}{\lambda_1(M)}
 \leq\lambda_2(M)
 \leq\frac{2}{\sqrt3}\frac{2^M}{\lambda_1(M)}.
\tag{3}
\]

Here is a direct two-dimensional proof. A shortest row \(u\) is
primitive as an element of the lattice, since otherwise its quotient
would be shorter. It can be extended to a lattice basis \((u,v)\).
Subtract an integer multiple of \(u\) from \(v\) so that its
component parallel to \(u\) has length at most \(|u|/2\). Its
perpendicular component has length \(2^M/|u|\). Since \(v\) is
not shorter than \(u\), this gives
\[
|u|^4\leq\frac43\,2^{2M},\qquad
|v|^2\leq\frac{|u|^2}{4}+\frac{2^{2M}}{|u|^2}
          \leq\frac43\frac{2^{2M}}{|u|^2}.
\]
This proves the upper bound in (3). For the lower bound, at least one
member of any independent pair of radius \(\lambda_2\) is independent
of \(u\). Their determinant is a nonzero integer multiple of
\(2^M\), and is at most \(|u|\lambda_2\).

Consequently
\[
\alpha\notin\mathbb Q
\quad\Longleftrightarrow\quad
\frac{\lambda_2(M)}{2^M}\longrightarrow0.
\tag{4}
\]
For the forward implication, finitely many bounded integer pairs exist,
and no nonzero one has \(A+\alpha B=0\). Their finite valuations
show \(\lambda_1(M)\to\infty\); now use (3). For the converse,
write \(\alpha=a/b\) in lowest terms with \(b\) odd. The fixed
row \((-a,b)\) lies in every lattice. At least one row of any
independent pair is independent of it, and their determinant is a
nonzero multiple of \(2^M\). Thus
\[
\lambda_2(M)\geq\frac{2^M}{\sqrt{a^2+b^2}}.
\]
The same equivalence holds along any unbounded subsequence of orders.
Changing from the Euclidean norm to maximum-coordinate height changes
only fixed factors.

## The exact-error coset has the same boundary

Let \(\rho_M(\alpha)\) be the least Euclidean norm in
\[
\mathcal C_M(\alpha)=\{(A,B)\in\mathbb Z^2:
 B\text{ odd},\quad A+\alpha B\equiv2^M\pmod{2^{M+1}}\}.
\tag{5}
\]
This coset is nonempty: it contains
\((2^M-\alpha_{M+1},1)\). Its difference lattice is exactly
\(2\mathcal L_M(\alpha)\). Indeed differences have even second
coordinate and target value divisible by \(2^{M+1}\); their first
coordinate is then even too, and division by two gives
\(\mathcal L_M\).

For the basis \((u,v)\) used in the proof of (3), round the two
coordinates of any coset representative in the basis \((2u,2v)\).
The resulting member of the coset has norm at most \(|u|+|v|\).
Therefore
\[
\rho_M(\alpha)\leq\lambda_1(M)
              +\frac{2}{\sqrt3}\frac{2^M}{\lambda_1(M)}.
\]
If \(\alpha\) is irrational, division by \(2^M\) tends to zero,
using \(\lambda_1\to\infty\) and
\(\lambda_1^2\leq(2/\sqrt3)2^M\). If \(\alpha=a/b\) in lowest
terms with \(b\) odd, every member of (5) instead satisfies
\(v_2(bA+aB)=M\), and so
\[
\rho_M(\alpha)\geq\frac{2^M}{\sqrt{a^2+b^2}}.
\]
Consequently
\[
\alpha\notin\mathbb Q
\quad\Longleftrightarrow\quad
\rho_M(\alpha)/2^M\longrightarrow0,
\tag{6}
\]
also along any unbounded subsequence. Thus imposing exact nonvanishing
does not make unrestricted coset minimization an independent
irrationality argument.

For a natural target \(a=n+1\), the maximum-coordinate height in
(5) is at least \(2^M/(a+1)\). Choose an odd integer \(B\) within
one of \(2^M/(a+1)\), and set \(A=2^M-aB\). This is a primitive
row in (5), since any common divisor divides \(2^M\) while \(B\)
is odd. For sufficiently large \(M\), its height is at most
\(2^M/(a+1)+a\). The same sharp asymptotic floor therefore applies
even after exact valuation and primitivity have been imposed.

## Consequence for the whole-H1 attempt

The companion construction has proved independence and exact target
nonvanishing. Its determinant proves that unrestricted odd saturation
is the whole value lattice, with its specified exact-error coset.
Once only those saturated values are retained, an unbounded
height margin is exactly a rationality question by (4) and (6).
It has not turned the hard arithmetic into a consequence of formal
contact or lattice reduction. An unconditional assertion of this margin
for every positional H1 word would assert irrationality of every such
decoder, a stronger conclusion than exclusion of positive natural seeds.

**Post-mortem of full saturation.** Removing the large odd index is a
valid finite repair, and the retained examples quantify its improvement.
But this operation forgets the cost of the coefficient combinations and
leaves precisely the usual rational-target obstruction (1). Replacing
the old height problem by the second minimum of this unrestricted
lattice would merely rename a rationality problem. This is not an
obstruction to bounded coefficient constructions, extra relations, or
an H1-specific estimate on the actual normalized rows.

The remaining research obligation is therefore to prove a quantitative
bound for controlled exact-error auxiliaries using the whole future pd
condition and the exact positive integral quotient. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/quotient_determinants|mixed quotient identity]]
also permits a bound on their actual values, retaining cancellation
which a coefficient-height majorant loses. Neither their
existence nor a short row on a finite H1 control discharges that
obligation. The natural-seed exclusion remains open.
