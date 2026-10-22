---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/carrier_control
desc: |
  An explicit positive integer construction with H1 support, the same
  coefficient 2- and 3-adic valuations, subexponential coefficients,
  real convergence and 2-adic value -32. Its changed zero-step carrier
  refutes valuation-only selection of short conditioned odd auxiliaries.
tags: []
sources: []
created: 2026-10-21T01:05:49Z
updated: 2026-10-21T01:05:49Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/carrier_control

***

This author-recorded control by Plasma AI decides a proposed supplier
for the [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/real_tail_conditioning/_index|conditioned-auxiliary sketch]].
It is **not a shortcut Collatz orbit**. Its even-step carrier is changed
explicitly. It preserves positive integer states and the whole H1 support,
so a gap-and-valuation argument cannot silently recover the literal
carrier from those properties.

## The infinite integer construction

Take the specified word
\[
w=1^5 0\,1^6 0\,1^7 0\cdots,
\qquad d_j=5+j,\qquad
k_j=5+7j+j(j-1)/2.
\tag{1}
\]
Start with \(y_0=32\), corresponding to the positive integer 31.
During each run of \(d_j\) ones use \(y\mapsto3y/2\).
At its following zero, let \(Y_j\) be the current odd integer, put
\[
L_j=2^{d_j+3},\qquad
r_j=[2^{d_j+2}-Y_j]_{L_j},
\]
and choose \(u_j\) to be the smallest positive member of
\(\{r_j,r_j+L_j,r_j+2L_j\}\) not divisible by three. Use
\[
y\longmapsto (y+u_j)/2                    \tag{2}
\]
at that zero. The residue \(r_j\) is odd and nonzero, and the
three candidates cover all residues modulo three. Thus the operation
exists, with
\[
u_j>0,\quad u_j\text{ odd},\quad 3\nmid u_j,
\qquad u_j<3\,2^{d_j+3}.
\tag{3}
\]
The choice of residue ensures
\[
(Y_j+u_j)/2\equiv2^{d_j+1}\pmod{2^{d_j+2}}.
\]
This is exactly depth \(d_{j+1}=d_j+1\) for the next run.
Induction therefore gives positive integer states for the entire
specified infinite word, with every stated run depth exact. The
first carriers are
\[
397,\ 707,\ 197,\ 1303,\ 7201,\ 5129,\ 557,\ 44117.
\]

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|whole-future score calculation for this ramp]]
proves H1: at offset \(h\) in the run of depth \(d\), pd holds
exactly when \(5h\leq2d-1\). No zero is pd, and the minimum pd
depth in each run tends to infinity. This uses all future scores,
not a finite lookahead. It is the positional H1 predicate attached
to the specified word, not a claim about iterating the actual map
from 31.

## The series retains the two valuation profiles

Define
\[
\widetilde F(X)=\sum_{j\geq0}3^j u_jX^{k_j}.
\tag{4}
\]
Every nonzero coefficient is positive and odd, and its exact ternary
valuation is \(j\). Its reduction modulo two is therefore identical
to that of the ordinary ramp zero series. It has the same infinite
set of odd leading Hankel orders. The elementary Hankel argument
in the [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|coefficient construction]]
applies because the common support word is not eventually periodic.

The number of nonzero coefficients below degree \(M\) is
\(O(\sqrt M)\). Equation (3) gives
\[
3^j u_j<768\,6^j,
\qquad
\log\max_{k<M}(1+|[X^k]\widetilde F|)=O(\sqrt M).
\tag{5}
\]
In particular the coefficient size is subexponential in the contact.
At \(q=2/3\), the successive majorant terms
\(768\,6^jq^{k_j}\) have ratios
\[
6q^{k_{j+1}-k_j}=6q^{j+7}\leq6q^7<1.
\]
Hence \(0<\widetilde F_{\mathbb R}(q)<\infty\).

This model also has a quantitative tail bound in its whole-future
pd floor \(\widetilde m(t)\). Let \(j\) be the first zero index
with \(k_j\geq t\). The next run begins at \(k_j+1\), is pd,
and has depth \(j+6\). Hence \(\widetilde m(t)\leq j+6\).
The decreasing successive-term ratio and
\(36q^{13}<1\) give
\[
\widetilde\epsilon_t
 \leq \frac{768\,6^jq^{k_j}}{1-6q^7}
 \leq \frac{768q^5}{1-6q^7}\,q^{j^2/2}.
\]
For \(\widetilde m(t)\geq6\), this is at most a fixed constant
times \(q^{(\widetilde m(t)-6)^2/2}\). It is stronger than
exponential decay in the future depth floor. Thus that real-tail
rate, as well as convergence, cannot distinguish this control
from the hypotheses of a proposed coarse height supplier. No
Garcia--Tal theorem is being applied to the changed map.

For the integer construction (2), the same finite telescope as in
the main argument gives
\[
32+\sum_{k_j<t}3^ju_jq^{k_j}
 =2^t3^{-O_t}y_t.                         \tag{6}
\]
The right side is divisible by \(2^t\) in \(\mathbb Z_2\), since
\(y_t\) is an integer. It follows that
\[
\widetilde F_{\mathbb Q_2}(q)=-32.
\tag{7}
\]
The associated formal quotient is positive and integral as well:
\[
\frac{\widetilde F(X)+32}{2-3X}\in\mathbb Z[\![X]\!].
\tag{8}
\]
Indeed its degree-\(k\) coefficient is
\(\bigl(3^k32+\sum_{i\leq k}c_i2^i3^{k-i}\bigr)/2^{k+1}\).
It is positive, and (7) makes its numerator divisible by
\(2^{k+1}\). Thus the obstruction is not a loss of binary integer
normalization.

## A uniform obstruction to the relaxed selection theorem

Let integer \(P,Q\) have degrees at most \(D<M\), odd \(Q(0)\),
and \(Q\widetilde F-P\in X^M\mathbb Z[\![X]\!]\). Normalize the
values to \((a,b)\) as in the main argument, and let
\(H=\max(|a|,|b|)\). Equations (6)--(7) imply
\[
2^M\mid a+32b.                            \tag{9}
\]
The real-tail inequality also applies, since its proof only uses
nonnegative coefficients and real convergence. It rules out an exact
root once \(\epsilon_{M-D}/\theta(Q)\) is small enough.

There is an explicit uniform cutoff for a constant angle. The first
zero at or after position 21 is \(k_3=29\), so
\[
\widetilde\epsilon_{21}
 \leq\frac{768\,6^3q^{29}}{1-6q^{10}}<8.  \tag{10}
\]
Both inequalities are exact; the geometric ratio only decreases
after the first retained term. If \(M-D\geq21\) and
\(\theta(Q)\geq1/4\), then
\[
\theta(Q)>\frac{\widetilde\epsilon_{M-D}}
                  {32+\widetilde F_{\mathbb R}(q)}.
\]
Consequently \(a+32b\ne0\). From (9), for **every** such pair,
\[
H\geq 2^M/33.                             \tag{11}
\]
This is a bound on the entire specified class, not a search miss.
More generally, no sequence can have both
\(\widetilde\epsilon_{M-D}/\theta(Q)\to0\) and \(H=o(2^M)\).

The exact-error option in the main argument has the same height
obstruction without any angle assumption. If the first error
coefficient in degree \(M\) is odd, then
\(v_2(a+32b)=M\), so (11) holds at every such contact. These
rows exist at every odd Hankel order \(r\geq2\): the reversed Hankel matrix
is invertible over rationals with odd denominator; set the constant
coefficient of \(Q\) to one, cancel degrees \(r,\ldots,2r-2\),
and prescribe error one in degree \(2r-1\). Clearing an odd
denominator retains the odd first error. Thus replacing conditioning
by exact nonvanishing does not make a height theorem based only on
the preserved data valid.

The obstruction survives plentiful ordinary short kernel vectors.
Set \(D=\lfloor3M/5\rfloor\). The elementary pigeonhole estimate
for coefficient cancellation, using (5), supplies a nonzero integer
kernel vector with coefficients \(\exp(O(\sqrt M))\). Explicitly,
there are \(D+1\) coefficient variables and \(M-D-1\) equations.
For coefficient bound \(B\), their images have at most
\(((D+1)C_MB+1)^{M-D-1}\) possibilities, where
\(C_M=\max(1,c_0,\ldots,c_{M-1})\). Since the excess of variables
over equations is \(M/5+O(1)\) and \(\log C_M=O(\sqrt M)\),
choosing \(B=\lceil\exp(C\sqrt M)\rceil\) with a sufficiently
large fixed \(C\) makes this less than \((B+1)^{D+1}\).
Subtract two vectors with the same image. Its raw
evaluated pair has height at most
\[
3^{3M/5}\exp(O(\sqrt M))=o(2^M),
\tag{12}
\]
because \(3^3<2^5\). Here the real bound
\(|P(q)|\leq\widetilde F_{\mathbb R}(q)\|Q\|_q\) pays the
numerator without a further coefficient maximum. These small vectors
cannot simultaneously have odd constant and the angle condition in
(11). A nonzero vector may also specialize to zero in both components.
The existence of short vectors and the existence of an odd-Hankel
family do not prove that their useful properties occur on the same row.

## Post-mortem and retained scope

The failed supplier tried to control the coefficient kernel through
its long gaps, its binary support, powers of three in its rows, and
subexponential entry sizes. Those data all survive (1)--(8), while
the desired simultaneous conclusion is impossible by (11).
Real conditioning after denominator clearing can therefore fail for
an arithmetic reason even when a short-vector bound itself is strong.

The missing datum is exact: the ordinary zero series has coefficient
\(3^j\), whereas (4) has \(3^ju_j\). In shifted state coordinates
the ordinary even step is \((y+1)/2\), while (2) is
\((y+u_j)/2\). No source theorem about actual shortcut orbits is
transferred to this model. It is not a counterexample to Collatz,
natural H1 exclusion, or the real-tail estimate for actual orbits.

The next attempt must exploit the exact coefficient units in its
selection law. Increasing the contact census or discarding those units
again does not repair this supplier. The literal-coefficient integer
kernel remains a possible construction, but its uniform joint height
and conditioning estimate is still unproved. The two series' full
integer kernels and maximal-minor contents are not asserted equal;
an exact arithmetic estimate may distinguish them. The obstruction
applies to a supplier that discards the coefficient units, not to every
possible use of a determinant or a lattice theorem.
