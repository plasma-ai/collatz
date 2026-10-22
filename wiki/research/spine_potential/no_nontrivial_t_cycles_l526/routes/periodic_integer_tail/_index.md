---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail
title: Integer tails and periodic carry matching
desc: |
  A least-basin consumer for signed integer tails, an exact backward
  carry lattice, and a ternary bound for repeated retiming templates.
  Stationary templates require whole-conductor integral cycles and
  removable loops. The trajectory from 27 separates shorter equal-count
  joins from arbitrary descent. The unrestricted supplier remains open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T16:41:27Z
---

# Integer tails and periodic carry matching

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/periodic_integer_tail/evidence/_index|evidence/]]: Recomputes full joining words and parity guards, a fractional normalized
carry with an integral terminal guard, periodic endpoint divisibility,
stationary-template failure, and the finite stopping data that prove
the all-horizon fixed-count obstruction at 27.

***

This is author-recorded work by Plasma AI, without independent review.
It transfers an integer-tail construction to the full basin of a
hypothetical nontrivial positive cycle. It proves the consumer and the
arithmetic constraints on periodic retiming; it does not construct a
joining word on every such basin. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|combined
sketch]] keeps its exact integral complement and existing qualifications.
No new period floor, source theorem, or excluded integral class is used here.

## The least basin and its complete prefix

Write \(T(x)=x/2\) for even integers and \(T(x)=(3x+1)/2\) for odd
integers. A binary word acts chronologically. For its one positions
\(a_0<\cdots<a_{O-1}\), put

\[
 C_w=\sum_{j=0}^{O-1}2^{a_j}3^{O-1-j},\qquad
 2^N T^N(n)=3^O n+C_w,
 \quad N=|w|,\ O=|w|_1.                                  \tag{1}
\]

Let \(\mathcal B\) be the positive integers eventually entering any
nontrivial positive cycle. If it is nonempty, take its least member
\(n\). It is odd, \(n\ge3\), and every forward value is at least
\(n\). A positive integer joining its future is also in \(\mathcal B\).
The minimum need not itself lie on a cycle.

Write the actual infinite word as \(Pu^\infty\), choosing the period
to start at an odd cycle value \(c\). Put

\[
 |P|=L,\quad |P|_1=J,\quad |u|=A,\quad |u|_1=K,
 \qquad \Delta=2^A-3^K>0,\qquad C_u=c\Delta.               \tag{2}
\]

For a nontrivial cycle, \(K<A<2K\). Indeed its positive odd states
satisfy \(2^A=\prod(3+1/x_i)\), with every \(x_i>1\).
For \(w=Pu^r\), the endpoint is the same \(c\), and

\[
 N=L+rA,\quad O=J+rK,\qquad C_w=2^N c-3^O n.             \tag{3}
\]

Thus the transient prefix is part of every original denominator and
height comparison. A smaller predecessor of \(c\) alone need not be
smaller than \(n\).

## An integer-tail consumer

Suppose a binary word \(v\) has length \(N\), count \(O+2\), and

\[
             t=\frac{C_v-C_w}{3^O}\in\mathbb Z_{\ge0}.    \tag{4}
\]

Split \(v=hv'\) after exactly two ones, allowing zeros after the
second one, and put \(\ell=|h|\). Concatenation gives

\[
 C_v=3^O C_h+2^\ell C_{v'},\qquad
 y=\frac{n-t+C_h}{2^\ell},\qquad
 3^O y+C_{v'}=2^{N-\ell}c.                               \tag{5}
\]

The displayed \(y\) is an integer: before division, (3)--(4) say
that \(3^O(n-t+C_h)\) is divisible by \(2^\ell\), and the two
bases are coprime. The last equality is the complete endpoint equation
for \(v'\), whose count is \(O\); no denominator has been omitted.

For completeness, an integral endpoint equation makes the entire binary
word actual. Reduction modulo two forces its first bit to equal the
initial integer's parity; taking that integer shortcut step gives the
suffix equation. Induction proves every subsequent parity. Moreover,
the nonpositive integers are forward invariant under \(T\), so the
positive endpoint forces \(y>0\).

If the two one positions of \(h\) are \(b_0<b_1<\ell\), then

\[
 \frac{C_h}{2^\ell}
 =\frac{3\,2^{b_0}+2^{b_1}}{2^\ell}\le\frac54.
 \quad\text{Hence}\quad
 0<y\le\frac n4+\frac54<n.                              \tag{6}
\]

This contradicts the minimum of \(\mathcal B\). It would suffice to
supply (4) for every hypothetical least basin member, on some complete
prefix. There are two zero slots for all sufficiently large \(r\),
but their existence does not supply (4).

Unit forcing is used in (6). For common positive odd forcing \(q\),
the corresponding bound is \(y\le n/4+5q/4\), which gives descent
only when \(n>5q/3\). Scaling a rational cycle to an integer cycle
with forcing \(q>1\) therefore does not transfer this contradiction.

For example, source \(5\) with word \(1000\) and candidate
\(1110\) has \(t=6\). Deleting the head \(11\) gives the
actual join \(1\xrightarrow{10}1\). The formal initial value
\((5-6)/9=-1/9\) of the full candidate is not used as an integer
orbit. Requiring its extra residue modulo nine would incorrectly
discard the valid integer tail.

## The complete signed carry and its dyadic lattice

One sufficient construction of \(v\) retimes the retained ones to
\(b_0<\cdots<b_{O-1}\) and inserts two ones at \(c_1,c_2\).
Choose interior indices \(1\le p<q\le O-1\), with source zero
gaps at those indices, and require

\[
 b_{p-1}<c_1<b_p,\qquad b_{q-1}<c_2<b_q.
\]

All candidate positions must lie in \([0,N)\). Let \(\tau_j\)
be 0, 1, or 2 according as \(j<p\), \(p\le j<q\), or
\(q\le j\), and define

\[
 B_j=3^{2-\tau_j}2^{b_j}-2^{a_j}
       +3\,2^{c_1}\mathbf1_{j=p-1}
       +2^{c_2}\mathbf1_{j=q-1}.                         \tag{7}
\]

The exact full guard is

\[
 t=\sum_{j=0}^{O-1}\frac{B_j}{3^{j+1}},\qquad
 R_0=t,\quad R_{j+1}=3R_j-B_j,\quad R_O=0.              \tag{8}
\]

It is equivalent to an integer starting carry whose recurrence ends
at zero. Signs of intermediate carries are unrestricted. Both inserted
terms and their count indices are necessary.

**Backward lattice lemma.** If (8) is integral, then at every retained
index

\[
                  2^{\min(a_j,b_j)}\mid R_j.             \tag{9}
\]

Indeed

\[
 3^{O-j}R_j=\sum_{i=j}^{O-1}3^{O-1-i}B_i.
\]

All future source positions are at least \(a_j\), all future
retained candidate positions are at least \(b_j\), and each future
insertion position exceeds \(b_j\). Every summand is divisible by
the power of two in (9); the left multiplier is odd. Thus ordering
itself pays for the entire future. No independent bound on every future
shift is needed. In particular, if \(s_j=b_j-a_j\), then

\[
       2^{\max(0,-s_j)}R_j/2^{a_j}\in\mathbb Z.         \tag{10}
\]

This is not a proof that \(R_j/2^{a_j}\) is always integral.
There is a control with the complete terminal guard. Let

```text
u = 10,
w = (10)^41,
v = 11 0000000000 1101111101011011101111010011101101111110011110001010100010011100001000.
```

The 70-symbol final factor is the actual word from 27 to 1, with
41 ones. Both full words have length 82, their counts are 41 and 43,
and \(t=-110586\). Label the insertions by \(p=4,q=6\);
their times are 15 and 18. At \(j=1\),

\[
 a_1=2,\quad b_1=1,\quad R_1=-331766,\qquad
 R_1/2^{a_1}=-165883/2.                                  \tag{11}
\]

All raw carries are integers and \(R_{41}=0\). Equation (9) holds,
but the unscaled normalized lattice fails. This is a control on the
trivial cycle with negative surplus, not a nontrivial-cycle witness
or a counterexample to the positive-gain consumer.

## Repeated templates and the exact terminal obstruction

Consider a block of \(r\) source periods, wholly inside one insertion
phase \(\tau\), with no inserted charge in its rows. The source
period \(u\) starts with one. Write its one offsets as \(\alpha_i\),
and retime them using one fixed binary template \(V\) of length \(A\)
and count \(K\), with one offsets \(\beta_i\), and a fixed integer
shift \(d\). At the \(s\)-th period the positions are

\[
 a+sA+\alpha_i,\qquad a+sA+d+\beta_i.
\]

The complete ordering and boundary-position conditions remain required.
The candidate interval \([a+d,a+d+rA)\) is required to be the literal
word \(V^r\), with no insertion inside its leading or trailing zeros.
Thus this statement does not silently extend a pattern of retained ones
across an insertion boundary.
Put

\[
 U=2^A,\quad H=3^K,\quad
 B=3^{2-\tau}2^d C_V-C_u,\qquad
 z_s=R_{j+sK}/2^{a+sA}.
\]

Summing (7) through one whole period proves

\[
 z_{s+1}=\frac{Hz_s-B}{U},\qquad z_*=-\frac B\Delta.
                                                               \tag{12}
\]

Real contraction \(H/U<1\) is not an integrality assertion. The
backward lemma supplies the required lattice with an explicit cost.
One sufficient common exponent, including the right boundary, is

\[
 D=\max(0,-d),\qquad
 Z_s=2^D z_s\in\mathbb Z,\quad B'=2^D B\in\mathbb Z.    \tag{13}
\]

For \(s<r\), the first candidate time is
\(a+sA+d+\beta_0\), and (9) applies. At the right boundary, all
remaining candidate positions are at least \(a+rA+d\), and all
remaining source positions are at least \(a+rA\). Future inserted
terms obey the same ordering bound. If none remains, the terminal
carry is zero. These facts and the backward sum prove (13).
The chosen \(D\) also satisfies \(D+d\ge0\), so it clears
the denominator of \(B\). Enlarging \(D\) is legal but must be
kept in the ensuing boundary value.

Define the integral defect

\[
                      X_s=\Delta Z_s+B'.
\]

Equation (12) gives the two-place identity

\[
       U^r X_r=H^r X_0,\qquad
       U^r\mid X_0,\qquad H^r\mid X_r.                 \tag{14}
\]

The divisibility uses \(\gcd(U,H)=1\), not real approximation.
The complete 82-symbol control contains the literal candidate block
\((10)^3\) at times 60 through 65, matched to source times 66
through 71. Here \(\tau=2,d=-6,D=6,B'=-63\), and
\((Z_0,Z_1,Z_2,Z_3)=(-513,-369,-261,-180)\).
Its defects \(X_0=-576\), \(X_3=-243\) satisfy (14).
The earned lattice thus permits a nonstationary block; the terminal
divisibility is the additional restriction.
Consequently a nonstationary block satisfies the exact bound

\[
                rK\le v_3(|X_r|)\quad (X_r\ne0).       \tag{15}
\]

In particular \(rK\le\log_3|X_r|\), with the upper-bound
direction explicit. If \(|X_r|<3^{rK}\), the only possibility
is \(X_r=0\); the whole block then already starts at its fixed
point. An injective affine map does not first hit its fixed point
after a nonzero transient.

There is also an exact converse for this arithmetic test. With
\(B',Z_r\in\mathbb Z\) prescribed, reverse (12) for \(r\)
periods. Every \(Z_s\) is integral if and only if
\(H^r\mid\Delta Z_r+B'\). For one step this is the same
condition as \(H\mid UZ_r+B'\), since
\(\Delta=U-H\); induction, or (14) and coprimality with
\(\Delta\), proves the general case. This is a converse only for
the isolated scaled recurrence. It does not assert the candidate-value
lattice, matching to other insertion phases, positivity, insertion
order, or the earlier head's gain.

If the finite suffix following the block is fixed relative to its
right boundary, its backward sum makes \(z_r\) independent of
\(r\). Hence \(X_r\) is a fixed integer: adding periods cannot
repair a nonzero terminal defect after the finite bound (15).
If a boundary or shift is allowed to grow with \(r\), that conclusion
requires a new bound on \(X_r\). For example

\[
 Z_{s+1}=(3Z_s-8)/4,\qquad
 Z_s=-8+3^s4^{r-s}\quad(0\le s\le r)                   \tag{16}
\]

is an integral trajectory of arbitrary length with nonzero defect.
Its right defect is \(3^r\), so (15) is sharp. This is an
arithmetic boundary control, not a constructed admissible joining word.

## Stationarity retains the whole conductor

For the unchanged template \(V=u\), (2) gives

\[
       z_*=-(3^{2-\tau}2^d-1)c,
\]

which is integral after the stated dyadic clearing. For an arbitrary
same-cell template, however, the fixed point is integral in (13) exactly
when

\[
                 \Delta\mid C_V.                        \tag{17}
\]

Indeed \(C_u=c\Delta\), and the coefficient of \(C_V\)
in \(B'\) is the integer \(3^{2-\tau}2^{D+d}\), a unit
modulo the original \(\Delta\). No conductor factor is projected
away. The original source's integrality does not establish (17).
For example \(u=1010\) has \(C_u=\Delta=7\), whereas
\(V=1100\) has \(C_V=5\). At \(\tau=2,d=0\), the
fixed carry is \(2/7\), not an integer. Both words are in the
same positive cell; the source is an actual traversal of the trivial
cycle. This tests that implication, not the nontrivial target.

For a block after the deleted head, the candidate tail is actual.
Subtracting its endpoint equations at the retained-one cuts gives

\[
 R_{j+sK}=2^{a+sA}c
          -3^{2-\tau}2^{a+sA+d}y_s,
\]

where \(y_s\) is its integer value at the start of the candidate
template. Substituting \(X_s=0\) yields
\(y_s=C_V/\Delta\). Thus stationary candidate periods are
actual closed loops; source periods close at \(c\). Deleting any
such paired loops preserves the original source seed, candidate tail
seed, endpoint, count difference, and the earlier head. It creates
no smaller seed that the boundary construction did not already have.
The argument is restricted to periods after that head; no head parity
or count is discarded. A longer initial repeated block can leave its
first two candidate ones in the head and apply this argument afterwards.

For the target cell \(A<2K\), a positive integral \(V\)
would itself have a nontrivial primitive cycle: passing to a primitive
root preserves \(A/K\), whereas the trivial cycle has ratio 2.
Stationarity is therefore not a freely available replacement template.

**Post-mortem.** Backward ordering repairs the normalized-lattice gap.
But periodic contraction then prices the terminal mismatch instead of
forcing it to vanish. A fixed suffix gives a finite ternary limit; a
stationary long block already owes (17) and is removable. This defeats
using unbounded repetitions of fixed templates as a new source of
carry closure. It does not rule out adaptive retimings, changing boundary
words, or a useful finite boundary construction. Any such retry must
control its actual \(X_r\), or change the operation; longer repetition
with the same nonzero boundary is not a repair.

The underlying constraint also applies when a candidate period changes
the count or duration. For any nonempty binary word \(V\), put
\(M=|V|\), \(Q=|V|_1\), \(D_V=2^M-3^Q\). If an actual
integer segment follows \(V^r\) from \(x\) to \(z\), then
\[
 2^{rM}(D_Vz-C_V)=3^{rQ}(D_Vx-C_V).                       \tag{17a}
\]
Thus \(2^{rM}\mid D_Vx-C_V\) and
\(3^{rQ}\mid D_Vz-C_V\). Conversely either integer endpoint
and its respective divisibility test give the integral other endpoint
and every intervening parity. The fixed point is \(C_V/D_V\);
it is zero for an all-zero word, which cannot be a stationary positive
segment. In particular, for \(0<x<n\), a nonstationary initial
block has the explicit bound
\[
       2^{rM}\le |D_Vx-C_V|\le |D_V|(n-1)+C_V.          \tag{17b}
\]
The earlier carry defect is this same state defect multiplied by a
signed power of two and three. It is not an independent congruence.
Changing a fixed repeated block's count therefore does not by itself
remove the boundary problem. Variable words and their intervening
states remain outside this fixed-block statement.

## Equal-count shortening is a genuine restriction

Every tail in (5) has the same odd count as the original source and
strictly shorter time. Ordinary smaller joins need not have those
properties, even on one positive integer source and at arbitrarily
late periodic endpoints.

For a positive integer \(a\) known to reach 1, let \(s(a)\) and
\(o(a)\) be its first hitting time and odd count, and set

\[
                         \delta(a)=s(a)-2o(a).
\]

Any later return to 1 adds equally many copies of length 2 and odd
count 1, so \(\delta(a)\) is unchanged. If two positive integers
join with equal odd counts, and the second joining word is shorter
by \(\ell>0\), completing their common future to 1 proves

\[
                       \delta(y)=\delta(n)-\ell.         \tag{18}
\]

For \(n=27\), the retained actual word gives
\(s(27)=70\), \(o(27)=41\), and \(\delta(27)=-12\).
Exact finite verification of all \(1\le y<27\) gives
\(\delta(y)\ge0\). Therefore **no smaller positive seed has
an equal-count, shorter joining word from any prefix of 27**, even
after arbitrarily many repetitions of its final \(10\) cycle.
Nevertheless

\[
                T^{59}(27)=23,\qquad T^{11}(23)=1,
\]

is a smaller join; the two words to 1 have counts 41 and 4.
The full paths and finite stopping checks, not cached counts, are
recomputed by the [local evidence](evidence/_index.md).

The same argument applies to deleting a head with any positive number
of extra ones, whenever the resulting tail still has the source odd
count and shorter time. Thus merely increasing the insertion count
does not remove this particular restriction. The control is convergent
and its eventual period has \(A=2K\); it is not a counterexample
on a nontrivial least basin with \(A<2K\).

Even the choice of two extra ones can be unnecessarily strict. Source
3 has no word satisfying (4) at any prefix. After it reaches the
trivial cycle, its prefixes ending at 1 have \(N=2O+1\), and
those ending at 2 have \(N=2O\). A tail from either possible
smaller seed 1 or 2, with count \(O\), needs at least \(2O\)
steps to end at 1, or \(2O-1\) to end at 2. The two-one head
leaves fewer steps in both cases. Before time 4, the requested count
exceeds the available slots. Yet a one-extra-one candidate exists:
\(w=11000\), \(v=11010\), \(t=2\); deleting its first
one gives \(y=(3-2+1)/2=1\) with word \(1010\).

**Post-mortem.** These actual integer controls refute replacing the
specific tail supplier by generic eventual periodicity or by existence
of an arbitrary smaller join. They do not refute the supplier under
the hypothetical nontrivial least-basin assumptions. The restriction
must either earn a theorem using those extra assumptions, or be relaxed
to a complete joining word whose odd count may change. Dropping its
remaining ternary denominator is not such a relaxation.

## Current sketch and the remaining supplier

The full logical target remains L526. Existence of a smaller positive
integer join for every hypothetical least nontrivial basin member
contradicts its definition; conversely absence of such basins makes
that universally quantified assertion vacuous. It has no logical slack.
Condition (4) is a sufficient construction restriction, with room to
change the operation, not a proved weakening of the full target. The
fixed-count controls make that distinction explicit on individual sources.

The held links are the full-prefix least-basin consumer (3)--(6), the
backward lattice (9), the exact periodic bound (14)--(15), and the
whole-conductor stationarity test (17). The attempted periodic supplier
has failed at its boundary equations. No hardest exclusion link has
moved and no case has been removed from the integral complement.

A remaining unrestricted joining candidate \(v\), of length \(M\)
and count \(Q\), must satisfy at the fixed actual source endpoint

\[
 Z=2^M T^N(n)-C_v,\qquad
       3^Q\mid Z,\qquad 0<Z<3^Q n.                     \tag{19}
\]

This is a complete consumer, with the integer branch lemma giving
actuality. It is not a new supplier. A credible next construction must
change the early head, retain the whole prefix, and either force a
signed adaptive return beyond the fixed-template obstruction or pay
the different odd count in (19). A residue-state enumeration, unrestricted
optimization over all joining words, or renaming the least-basin
contradiction does not supply a more tractable hard link. No such
unrestricted construction is established here.
