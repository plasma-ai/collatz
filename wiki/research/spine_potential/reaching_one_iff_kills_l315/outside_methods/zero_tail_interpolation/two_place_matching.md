---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_matching
desc: |
  The literal zero series has ternary value -1/2 at one. Matching this
  evaluation with the binary target supplies an exact second-place
  relation, but companion content consumes its guaranteed divisor.
  One extra degree and odd clearing recover the original full binary
  congruence image; a controlled joint norm remains unproved.
tags: []
sources: []
created: 2026-10-21T03:54:06Z
updated: 2026-10-21T03:54:06Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_matching

***

The target is the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|positive-natural H1 exclusion]].
This author-recorded construction by Plasma AI attempts to add a
ternary divisor to the binary companion's integer value. It uses the
literal coefficients, not only their valuations. The relation is
proved, but the tested matching operations do not give a new primitive
height advantage. No outside approximation theorem is used.

## A second rational value supplied by the literal coefficients

Let \(Z(s)\) count the zeros before position \(s\), and let

\[
F(X)=\sum_{j\geq0}3^jX^{k_j}=\sum_{k\geq0}c_kX^k,
\qquad q=2/3.
\tag{1}
\]

If there are infinitely many zeros, the series converges at \(X=1\)
in \(\mathbb Q_3\), independently of their positions, and

\[
F_{\mathbb Q_3}(1)=\sum_{j\geq0}3^j=-\frac12.
\tag{2}
\]

A positive natural orbit has infinitely many zeros, since an all-one
tail would require a positive integer's \(x+1\) to be divisible by
every power of two. Thus (2) applies to the hypothetical natural H1
orbit. Its binary value is separately \(F_{\mathbb Q_2}(q)=-a\),
where \(a=n+1\). These are evaluations at different points in
different completions; their values are not identified.

There is a finite, exact form of (2). Suppose

\[
P,Q\in\mathbb Z[X],\qquad \deg P,\deg Q\leq D<M,
\qquad QF-P\in X^M\mathbb Z[\![X]\!].
\]

Summing the coefficients below degree \(M\), and using
\(1+2\sum_{k<s}c_k=3^{Z(s)}\), gives

\[
\tau(P,Q):=2P(1)+Q(1)
 =\sum_{j=0}^D Q_j3^{Z(M-j)},
\qquad 3^{Z(M-D)}\mid\tau(P,Q).
\tag{3}
\]

The equality holds for every finite prefix of the specified form;
the infinite ternary evaluation explains its limit. It is an exact
use of \(c_{k_j}=3^j\). Arbitrarily changing the units of those
coefficients does not preserve (2) or (3).

Put

\[
A=3^DP(q),\quad B=3^DQ(q),\quad S=A+aB,
\quad g=\gcd(A,B)>0.
\tag{4}
\]

Natural compatibility gives \(2^M\mid S\). If one constructs a
pair with the additional matching condition \(S=\tau(P,Q)\),
then \(S\) also has the divisor \(3^b\), where \(b=Z(M-D)\).
For a nonzero primitive target value \(S/g\), the guaranteed integer
lower bound is consequently

\[
2^{\max(0,M-v_2(g))}3^{\max(0,b-v_3(g))}.
\tag{5}
\]

An odd first formal error gives exact binary valuation before
primitive reduction. In every case the full common content \(g\)
must be paid. A real bound for this same nonzero value below (5)
would prove a contradiction. Neither the existence of the matching
relation nor a bound for a different auxiliary proves it.

## Matching the companion pair consumes its ternary divisor

At an odd Hankel order \(r\), use the integer
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/companion_pairs|normal and exact-error companion pairs]]
\((P_i,Q_i)\), \(i=0,1\), with common positive odd clearing factor
\(h\). Their degrees are at most \(r-1,r\), their contacts are
\(2r,2r-1\), and, writing \(M=2r-1\),

\[
P_0Q_1-P_1Q_0=h^2X^M.
\tag{6}
\]

Define \(A_i,B_i,S_i\) by (4) with degree \(r\), and put
\(\tau_i=2P_i(1)+Q_i(1)\). Then

\[
\Delta:=A_0B_1-A_1B_0=3h^2 2^M,
\qquad
\tau_0Q_1(1)-\tau_1Q_0(1)=2h^2.
\tag{7}
\]

The traces cannot both vanish. With \(v_3(0)=\infty\), set
\(V=\min_i v_3(\tau_i)\). Equation (7) implies

\[
V\leq2v_3(h),\qquad v_3(\Delta)\geq V+1.
\tag{8}
\]

Both traces have at least the floor \(b=Z(r-1)\) from (3), so
\(V\geq b\). The case \(r=1\) has \(b=0\), directly.

The direct matching combination is

\[
(P_*,Q_*)=(S_1-\tau_1)(P_0,Q_0)
             +(\tau_0-S_0)(P_1,Q_1).
\tag{9}
\]

Its two values agree exactly:

\[
S_* = \tau(P_*,Q_*)=S_1\tau_0-S_0\tau_1.
\tag{10}
\]

However its cleared evaluation has the explicit coordinates

\[
A_* = a\Delta+\tau_0A_1-\tau_1A_0,
\qquad
B_* =-\Delta+\tau_0B_1-\tau_1B_0.
\tag{11}
\]

Equations (8) and (11) show that **both coordinates are divisible by
\(3^V\)**. If the evaluated row is nonzero, its common content
therefore contains \(3^V\), including the whole guaranteed trace
factor \(3^b\). The second-place divisor in this construction is
removed by primitive normalization. Additional valuation of the
particular value \(S_*\) remains possible, but (3) gives no unpaid
factor beyond this common content.

Matching also need not retain nonvanishing or the full binary contact
after reduction. Exact natural controls are:

| \(n,r\) | \((\tau_0,\tau_1)\) | \(V\) | Primitive matched row | Its value at \(a=n+1\) |
| --- | --- | ---: | --- | ---: |
| \(2,1\) | \((3,4)\) | \(0\) | \((5,-1)\) | \(2\) |
| \(1,2\) | \((0,1)\) | \(0\) | \((2,-1)\) | \(0\) |
| \(72,3\) | \((729,729)\) | \(6\) | \((583,-7)\) | \(72\) |
| \(48,4\) | \((6561,6561)\) | \(8\) | \((261,-5)\) | \(16\) |
| \(19,6\) | \((0,-81)\) | \(4\) | \((20,-1)\) | \(0\) |

For \(72\), the common content is \(8748=2^2 3^7\): the
binary exponent drops from five to three as well. All controls are
actual natural prefixes; none is an H1 example.

**Post-mortem.** The second rational evaluation is genuine, but the
monomial determinant links its trace divisibility to the clearing
factor. The direct combination spends that divisor in the evaluated
row content, and can select the old exact-root branch. A replacement
must change this coupling and retain nonvanishing; simply crediting
both places in the lower bound is incorrect.

## A polynomial multiplier matches the values but leaves the primitive row

There is a simple changed operation that works with one pair instead
of a constant combination of the companions. For its values \(S,\tau\)
from (3)--(4), set

\[
R(X)=(\tau-2S)+(3S-\tau)X.
\tag{12}
\]

Then \(R(q)=\tau/3\) and \(R(1)=S\). With degree bound \(D+1\),
the pair \((RP,RQ)\) has

\[
(A',B')=\tau(A,B),\qquad
S'=\tau'=S\tau.
\tag{13}
\]

If \(S\tau\ne0\), matching and nonvanishing are both obtained.
But the full evaluated content is \(|\tau|g\), and the primitive
pair is the original pair, up to sign. Its binary contact and actual
ternary valuation after primitive reduction are unchanged. If
\(\tau=0\), both evaluations at \(q\) vanish and this operation
does not give an auxiliary. If \(S=0\), it does not avoid the root.

**Post-mortem.** This repair can preserve a nonzero exact-error value,
but buys the trace factor by multiplying the entire evaluated pair.
It cannot improve that pair's primitive height or divisibility.
The next operation permits independent linear multipliers on both
companions instead.

## One extra degree separates the two evaluations exactly

Allow

\[
(P_*,Q_*)=\sum_{i=0}^1(u_i+v_iX)(P_i,Q_i).
\tag{14}
\]

The numerator degree is at most \(r\), the denominator degree at most
\(r+1\), and the formal contact is at least \(M\). Put

\[
e_i=3u_i+2v_i,\qquad \ell_i=u_i+v_i.
\]

This change is unimodular:

\[
u_i=e_i-2\ell_i,\qquad v_i=3\ell_i-e_i.
\tag{15}
\]

Consequently the degree-\(r+1\) cleared evaluation and the trace are

\[
(A_*,B_*)=e_0(A_0,B_0)+e_1(A_1,B_1),
\qquad
\tau_* =\ell_0\tau_0+\ell_1\tau_1.
\tag{16}
\]

The two choices are independent integer coordinates. If the evaluated
row is chosen first, matching is possible with integer multipliers
exactly when

\[
\gamma\mid e_0S_0+e_1S_1,
\qquad \gamma=\gcd(\tau_0,\tau_1)>0.
\tag{17}
\]

An extended-gcd combination constructs the \(\ell_i\). It changes
neither the chosen evaluated row nor its height. The identity in
(7) gives \(\gamma\mid2h^2\), hence \(v_2(\gamma)\leq1\).
Moreover \(u_i\equiv e_i\pmod2\). Thus even \(e_0\) and odd
\(e_1\) preserve an odd constant and an odd first error at degree
\(M\), whenever the coefficients are integral or have odd denominators.

This gives a nonzero matched repair at every eligible order. Take
\(e_0=0\) and \(e_1=\gamma/\gcd(\gamma,S_1)\). This last
integer is odd, since \(v_2(\gamma)\leq1\leq v_2(S_1)\).
Equation (17) then holds, and an integer choice of the \(\ell_i\)
constructs the pair. Its full evaluated content is
\(e_1\gcd(A_1,B_1)\), so primitive reduction returns exactly the
original companion. Nonvanishing is repaired without a new primitive
norm or divisor.

This degree enlargement covers the whole rational approximation
space with these bounds, not just selected examples. If an integer
pair \((P_*,Q_*)\) has numerator degree at most \(r\), denominator
degree at most \(r+1\), and contact at least \(M\), then

\[
L_0=\frac{P_*Q_1-Q_*P_1}{h^2X^M},\qquad
L_1=\frac{P_0Q_*-Q_0P_*}{h^2X^M}
\tag{18}
\]

are polynomials of degree at most one. The numerators vanish to order
\(M\), by the contact identities, and have degree at most \(M+1\).
Their coefficients have odd denominators, since \(h\) is odd.
Equation (6) then proves \((P_*,Q_*)=L_0(P_0,Q_0)+L_1(P_1,Q_1)\).
Thus (14)--(16) describe every such integer pair over
\(\mathbb Z_{(2)}\), with the cost of clearing its odd denominators
still visible.

## The full primitive image still contains every old exact-error row

Fix a compatible positive integer \(a=n+1\), and define

\[
\mathcal L_M=\{(A,B)\in\mathbb Z^2:A+aB\equiv0\pmod{2^M}\}.
\tag{19}
\]

The odd-saturated evaluated image of the matched construction (14)
is exactly \(\mathcal L_M\). In particular every primitive row of
this lattice has a matched integer-polynomial preimage, after an odd
multiple and subsequent full evaluated-content removal.

To prove surjectivity, take any row \(R=(A,B)\in\mathcal L_M\).
The companion determinant has binary valuation exactly \(M\).
Cramer's rule, or the linked companion saturation proof, gives
\(e_0,e_1\in\mathbb Z_{(2)}\) with
\(R=e_0(A_0,B_0)+e_1(A_1,B_1)\). Its target value
\(K=A+aB\) is divisible by \(2^M\). At least one nonzero trace
has binary valuation at most one, by (7). Dividing \(K\) by that
trace therefore gives an element of \(\mathbb Z_{(2)}\), since
\(M\geq1\). Take this as its \(\ell_i\), with the other zero.
Equations (15)--(16) construct the matched rational-polynomial pair.
Clearing one common odd denominator makes the pair integral and
multiplies \(R\) and \(K\) by the same odd number. Removing its
full evaluated content recovers the primitive form of \(R\).
Conversely binary contact survives every allowed odd division, so
the saturated image cannot leave (19).

The same construction preserves the exact-error coset

\[
B\equiv1\pmod2,\qquad
A+aB\equiv2^M\pmod{2^{M+1}}.
\tag{20}
\]

For a row in (20), the normal pair's extra contact bit and the
companion's odd first error force \(e_0\) even and \(e_1\) odd
in \(\mathbb Z_{(2)}\). Equations (15) preserve those parities.
After odd clearing the constructed \(Q_*(0)\) and first error are
odd. Therefore the primitive value is nonzero with exact binary
valuation \(M\), just as for the original coset. No additional
primitive ternary constraint has been obtained.

The retained construction replays all nine existing exact-error
rows, including the four positional-H1 prefixes. Those prefixes
use the positive integer representative \(a\) of their target
residue through \(M+1\), not an asserted natural realization of
their entire word. For example, the matched preimages have the
following exact ternary valuations:

| Input and order | Guaranteed trace floor \(Z(\max(0,r-2))\) | Evaluated common content | Primitive target value |
| --- | ---: | ---: | ---: |
| Natural \(72; r=3\) | \(1\) | \(3\) | \(0\) |
| Natural \(19; r=6\) | \(2\) | \(4\) | \(0\) |
| Ramp \(r=66\) | \(7\) | \(12\) | \(0\) |
| Free valley \(r=65\) | \(14\) | \(19\) | \(2\) |

All numeric entries after the first column are valuations, not the
integers themselves. In particular a zero in the last column means
a nonzero value prime to three. The first floor applies directly
when \(r\geq3\); the smaller orders have the trivial floor zero.

**Post-mortem and remaining obligation.** The extra degree repairs
the constant matching operation and retains exact binary nonvanishing.
It also exposes the limitation: unrestricted odd clearing gives the
same full binary lattice and the same exact-error coset as before.
The apparent second-place gain can reside entirely in the clearing
and evaluated content. A post hoc extended-gcd match changes no
primitive evaluated row, and therefore supplies no new size bound.

A controlled joint selection would still have to bound the integer
coefficients, their two evaluations, and the full common content
together. Such a bound is not inferred from (2), the existence of a
matched preimage, or the finite controls. It would have to use the
literal units and the entire natural H1 tail beyond these algebraic
relations. The original same-companion signed inequality and the
signed common-orbit depth-panel estimate remain open. No whole-H1
exclusion link has moved through these matching operations.
