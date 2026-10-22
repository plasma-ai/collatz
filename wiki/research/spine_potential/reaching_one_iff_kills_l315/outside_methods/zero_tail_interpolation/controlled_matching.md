---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/controlled_matching
desc: |
  A finite norm identity forces bounded-defect two-place matches to
  lose real conditioning. Integral unit-defect interpolation can
  avoid target roots, but its exact image and Bezout cost supply no
  whole-H1 upper bound. Two natural controls retain full content.
tags: []
sources: []
created: 2026-10-21T05:17:19Z
updated: 2026-10-21T05:17:19Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/controlled_matching

***

The target is the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|positive-natural H1 exclusion]].
These author-recorded arguments by Plasma AI test a controlled repair of
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_matching|the two-place matching operation]].
The first attempt bounds the polynomial before unrestricted odd clearing.
The replacement prescribes a nonzero difference between the two values,
so that ternary arithmetic can prove target nonvanishing. Neither attempt
supplies the required real upper bound. No external approximation theorem
is used.

## A finite conditioning identity

Use the literal zero series, \(q=2/3\), a positive integer \(a=n+1\),
and an integer approximation pair satisfying

\[
F(X)=\sum c_kX^k,\qquad c_{k_j}=3^j,\qquad
\deg P,\deg Q\leq D<M,\qquad QF-P\in X^M\mathbb Z[\![X]\!].
\]

Let \(Z(s)\) count zeros before \(s\). Define

\[
A=3^DP(q),\quad B=3^DQ(q),\quad S=A+aB,\quad
\tau=2P(1)+Q(1),\quad \delta=S-\tau,
\tag{1}
\]
\[
V_s=a+\sum_{k<s}c_kq^k,\qquad r_s=3^{Z(s)}q^s,
\qquad W=\sum_{j=0}^D|Q_j|q^j>0,
\qquad \theta=|Q(q)|/W.
\tag{2}
\]

The complete formal contact, including the vanishing coefficients above
degree \(D\), gives two exact finite expressions:

\[
\frac{S}{3^D}=\sum_{j=0}^D Q_jq^j V_{M-j},\qquad
\tau=q^{-M}\sum_{j=0}^D Q_jq^j r_{M-j}.
\tag{3}
\]

The second equality is the literal trace formula
\(\tau=\sum_jQ_j3^{Z(M-j)}\). To prove the first, truncate \(QF\)
below degree \(M\), which gives exactly \(P\), then sum its coefficients
at \(q\) and add \(aQ(q)\). No identification of infinite values in
different completions is involved.

Put

\[
\eta=1-\frac{V_{M-D}}{V_M},\qquad
R=\max_{M-D\leq s\leq M}r_s,\qquad
\kappa=\frac{3^{M-D}}{2^M}.
\]

Since \(V_s\) is positive and increasing, (3) proves

\[
\boxed{\quad
\theta\leq\eta+\kappa\frac{R}{V_M}
       +\frac{|\delta|}{3^DV_MW}.
\quad}
\tag{4}
\]

Indeed the difference between \(S/3^D\) and \(V_MQ(q)\) has
absolute value at most \(\eta V_MW\), and
\(|\tau|\leq q^{-M}RW\). Substitute \(S=\tau+\delta\).
For an actual natural orbit, the completion identity additionally gives

\[
V_s=r_s(x_s+1),\qquad
\frac{R}{V_M}\leq
\frac1{\min_{M-D\leq s\leq M}(x_s+1)}.
\tag{5}
\]

All quantities in (4) can thus be checked on the same finite prefix.

Suppose now that \(F_{\mathbb R}(q)<\infty\). Along any sequence
with \(M-D\to\infty\), \(D\geq M/2\), and bounded **raw** defect
\(|\delta|\), equation (4) implies

\[
\theta\longrightarrow0.
\tag{6}
\]

Here \(\eta\to0\). Also \(r_s\) is bounded: at a zero it is a
term of the convergent positive series; just after that zero it doubles,
and during the following ones it decreases by the factor \(q\).
Finally
\(\kappa\leq(\sqrt3/2)^M\to0\), and a nonzero integer
polynomial \(Q\) has \(W\geq q^D\), so the last term in (4) is
at most \(|\delta|/(2^DV_M)\), which tends to zero.

This covers the exact match \(\delta=0\) and unit defects
\(\delta=\pm1\). It rules out a uniformly positive real angle for
these matched families in the stated degree range. It does not cover a
bounded defect obtained only **after** division by an unbounded odd
clearing factor; the raw defect term in (4) must then be restored.
It also does not rule out an exact-error construction that needs no
angle bound.

For the intended natural-H1 application, the
[[theory/g1_tower/L601_tape_infinitude_form/_index|author-tier-0 natural-realizer implication]]
gives divergence, and
[[theory/spine_potential/L683_garcia_tal_floor/_index|the tier-0 reciprocal-sum statement]]
gives real convergence. The elementary transfer is
\(V_t/a=\prod_{s<t,\,w_s=0}(1+1/(x_s+1))\).
The finite inequality (4) needs neither input, and (6) is explicitly
conditional on real convergence; neither source supplies a height bound.

**Post-mortem.** Exact matching cannot repair the norm problem by
retaining a constant real angle: its finite trace forces cancellation
at \(q\). This is a quantitative restriction before arbitrary clearing,
not just the earlier saturated-image calculation. A replacement can
instead use ternary arithmetic to prove nonvanishing, thereby avoiding
the angle requirement. That is the next operation.

## Prescribe a unit defect before removing content

Let \(b=Z(M-D)\). The literal trace has \(3^b\mid\tau\), and a
compatible natural target has \(2^M\mid S\). Therefore

\[
S-\tau=1,\qquad b\geq1
\quad\Longrightarrow\quad
S\equiv1\pmod{3^b},\quad S\ne0.
\tag{7}
\]

This is a different nonvanishing mechanism from an odd first formal
error. More generally, for a nonzero prescribed defect \(\delta\),
\(v_3(\delta)<b\) implies
\(v_3(S)=v_3(\delta)\), hence \(S\ne0\).

Full evaluated content still matters. Set \(g=\gcd(A,B)>0\). Under
this latter condition the primitive value \(S/g\) is nonzero and has
the guaranteed divisibility

\[
2^{\max(0,M-v_2(g))}
3^{v_3(\delta)-v_3(g)}\ \mid\ S/g.
\tag{8}
\]

The ternary exponent is nonnegative because \(g\mid S\).
For a unit defect it is zero, so the ternary relation proves
nonvanishing rather than an extra prime-power divisor. A sufficient
contradiction would be

\[
\frac{|\tau|+|\delta|}{g}
 <2^{\max(0,M-v_2(g))}3^{v_3(\delta)-v_3(g)}.
\tag{9}
\]

No such whole-H1 estimate is proved. A still stronger, simple test for
a unit defect is \(|\tau|+1<2^M\), directly contradicting the
nonzero integer \(S\). Equation (4) shows why a bounded-defect
construction cannot simultaneously retain the former constant-angle
condition; (7) is intended to replace that condition.

Existence is itself an integer problem. The possible denominator vectors
are the saturated integer kernel

\[
\mathcal K_{D,M}=
\left\{Q\in\mathbb Z^{D+1}:
 \sum_{j=0}^D Q_jc_{k-j}=0\quad(D<k<M)\right\},
\tag{10}
\]

with \(c_v=0\) for \(v<0\), and \(P=[QF]_{\leq D}\).
The defect is an integer linear functional on this kernel. Its image
is \(h\mathbb Z\), where \(h\geq0\) is the gcd of its values on
an integer basis. A unit defect exists exactly when \(h=1\).
Clearing denominators in a rational basis does not establish that image.

One exact construction of an integer basis starts with the standard
basis and imposes the rows of (10) successively. For two nonzero
current images \(u,v\), an extended-gcd identity \(eu+fv=g\)
gives the column transformation

\[
\begin{pmatrix}e&-v/g\\ f&u/g\end{pmatrix},
\qquad \det=1.
\]

It sends their images to \((g,0)\). After combining every nonzero
image into one column, deleting that column leaves precisely the
integer kernel of the additional row. Thus integrality and saturation
are preserved inductively. Extended gcd on the final defect images
constructs a pair with defect \(h\). This proves existence at that
index, with no bound on the resulting coefficients or trace.

## Two exact natural controls

For \(n=72\), \(a=73\), \(D=3\), \(M=5\), the coefficients are
\((1,3,9,0,27)\). The only constraint above degree three is

\[
q_3=-9q_0-3q_2.
\]

Direct substitution gives

\[
S=288(-11q_0+5q_1-3q_2),\qquad \tau=27q_1.
\tag{11}
\]

For each fixed \(q_1\), the other two integers make the first
parenthesis arbitrary, since \(\gcd(11,3)=1\). Thus the exact
joint image is \(288\mathbb Z\times27\mathbb Z\), and the
defect index is nine. A unit defect is impossible in this entire
integer approximation space, not just in a chosen companion basis.

A minimal-defect pair is

\[
P=9+16X-3X^2-180X^3,\qquad
Q=9-11X-51X^2+72X^3.
\]

It has \((A,B)=(-945,9)\), \(S=-288\), \(\tau=-297\), and
defect nine. The full content is nine. After its removal the
primitive row is \((-105,1)\), with value \(-32\), and the
normalized trace is \(-33\). The exact trace content in (11) is
27, stronger than the general floor \(3^{Z(2)}=9\). This retained
factor proves nonvanishing after normalization. The value attains the
binary lower bound; its real size is not smaller.

For \(n=3\), \(a=4\), \(D=4\), \(M=7\), an integer basis of
(10), displayed as \((P,Q)\), is

\[
\begin{aligned}
&(-X^2-4X^3-9X^4,\ -1-X+3X^2),\\
&(-X^4,\ -X^2+3X^3),\\
&(X^3,\ X-3X^2+27X^4).
\end{aligned}
\]

Its two constraint rows have a two-column minor equal to \(1\);
the basis parametrizes every integer solution. If its coordinates
are \(u,v,w\), then

\[
S=128(-3u+v+12w),\qquad \tau=27(-u+w).
\tag{12}
\]

The joint image is \(128\mathbb Z\times27\mathbb Z\), so the
defect index is one. Taking \(u=19,v=53,w=0\) gives

\[
P=-19X^2-76X^3-224X^4,\qquad
Q=-19-19X+4X^2+159X^3,
\]

with \((A,B)=(-6092,1395)\), full content one, \(S=-512\),
and \(\tau=-513\). This is a genuine integer unit-defect pair.
It also attains the least possible absolute **raw target value**
among all unit-defect pairs at these degrees: (12) forces
\(S/128\equiv-4\pmod{27}\), whose least absolute representative
is \(-4\). This is not a claim of optimal polynomial coefficient norm
or primitive height. Both controls are terminating natural orbits,
not H1 examples.

## Independent multipliers expose the remaining cost

For a finite family of degree-at-most-\(D\) integer pairs with the
same formal contact \(M\) and compatible natural target \(a\), permit
independent linear multipliers and use degree \(D+1\) for evaluation.
Writing \(e_i=3u_i+2v_i\), \(\ell_i=u_i+v_i\) gives a unimodular
change of integer coordinates, so the two new values are independently

\[
S_* =\sum_i e_iS_i,\qquad
\tau_* =\sum_i\ell_i\tau_i.
\tag{13}
\]

When both image gcds \(\sigma=\gcd_iS_i\) and
\(\gamma=\gcd_i\tau_i\) are positive, this operation has exact
image \(\sigma\mathbb Z\times\gamma\mathbb Z\). Its least
positive defect is \(\delta_0=\gcd(\sigma,\gamma)\). Put
\(\mu=\sigma/\delta_0\), \(\nu=\gamma/\delta_0\). Prescribing
that defect is precisely

\[
\mu e-\nu\ell=1,\qquad
S_*/\delta_0=\mu e,\qquad
\tau_*/\delta_0=\nu\ell.
\tag{14}
\]

If \(\nu>1\), this guarantees nonvanishing. If \(\nu=1\),
the root choice \(e=0,\ell=-1\) is available. In the nonzero case
the normalized value has magnitude at least \(\mu\); because
\(2^M\mid\sigma\), it still contains the binary factor
\(2^{\max(0,M-v_2(\delta_0))}\). Equation (14) divides the scalar
target value by \(\delta_0\); it is not a primitive reduction of the
evaluated pair. That reduction still requires its actual full gcd.
Bezout existence supplies no upper bound below this integer scale, or
on the polynomial cost of representing the chosen value.

**Post-mortem and remaining obligation.** The inhomogeneous operation
does repair nonvanishing in its stated arithmetic cases. Its exact
integer image can forbid the unit defect, and even a successful unit
defect can have a large compulsory trace. Independent multipliers make
the construction explicit but reduce its size question to (14), without
a new primitive norm advantage. The finite controls establish these
failures of automatic availability and automatic smallness, not failure
of a whole-H1 estimate.

The changed test of that estimate is the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_carrier|two-place positive integral control]].
It preserves H1, both exact rational evaluations, and their valuation
bounds while changing the literal coefficient units. Therefore those
data cannot supply the missing primitive-height margin by themselves.
A successful estimate must use the exact prefix units, not only the
two limiting values or their divisibility. The original same-companion
and common-orbit signed bounds remain open; this construction proves
no natural H1 exclusion.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/evidence/_index|exact evidence]]
reconstructs both natural prefixes, checks the complete integer bases
and joint-image generators, verifies every content factor, and tests
(3)--(5) on the basis pairs and the two retained defect witnesses.
It supplies finite controls, not an H1 upper estimate.

## Transport the relation from later natural tails

The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/two_place_carrier|cofinal-tail distinction]]
leaves a stronger possible operation: use the literal ternary target
at many actual tails and transport their approximations to one seed.
The direct transport has exact content that must be removed first.

Fix an actual prefix of length \(t\), with \(Z\) zeros and \(O=t-Z\)
ones. Write \(a=n+1\), \(a_t=x_t+1\), and let \(F_t\) be the
zero series restarted at that tail. The literal identities are

\[
F=F_{<t}+3^ZX^tF_t,\qquad
2F_{<t}(1)+1=3^Z,\qquad
a+F_{<t}(q)=3^Zq^ta_t.
\tag{15}
\]

For a local pair \((P_t,Q_t)\) of degree at most \(d<m\) and
contact \(m\), put

\[
P=3^ZX^tP_t+F_{<t}Q_t,\qquad Q=Q_t.
\tag{16}
\]

This is an integer pair of degree at most \(D=t+d\) and contact
\(M=t+m\). Let \(A_t,B_t,S_t,\tau_t\) denote its local values,
using \(d,a_t\) in (1). The transported values are exactly

\[
\begin{aligned}
S&=2^t3^ZS_t,& \tau&=3^Z\tau_t,\\
A&=3^Z(2^tS_t-a3^OB_t),&
B&=3^Z3^OB_t.
\end{aligned}
\tag{17}
\]

Consequently the complete evaluated content is

\[
g=3^Z\gcd(2^tS_t,\,3^OB_t).
\tag{18}
\]

Every extra ternary factor \(3^Z\) from moving the tail back to
the initial seed divides both evaluated coordinates. Counting it
again as an independent divisor after primitive reduction is invalid.
This conclusion uses the literal finite units, including the equal
ternary targets at both tails.

The inhomogeneous defect also changes:

\[
\frac{S-\tau}{3^Z}
 =(2^t-1)S_t+(S_t-\tau_t).
\tag{19}
\]

Thus a local unit defect is not a unit defect after direct transport
unless the resulting expression has that value. For the local
seed-3 witness above, viewed as the one-step tail of seed 6, the
transported full content is three, its primitive target value is
\(-1024\), and its trace after that division is \(-513\). The
defect is \(-511\), while the local defect was one. The seed-72
witness transported from seed 144 has content 27 and primitive
target value \(-64\). A third retained transport, from seed 25
to its tail 19 after two steps, includes an odd prefix step and
checks both the \(2^t\) and \(3^O\) factors.

**Post-mortem.** Reusing the exact ternary target at later tails is
stronger than retaining its single global value. Direct prefix
transport still pays for its added ternary factor in common content,
and does not preserve the controlled defect. Re-matching requires a
new joint norm calculation. These identities do not rule out signed
combinations or mixed determinants of several transported rows;
no such whole-H1 bound is supplied here.
