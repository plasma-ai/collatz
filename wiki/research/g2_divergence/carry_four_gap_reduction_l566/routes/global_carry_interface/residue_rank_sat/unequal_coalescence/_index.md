---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence
desc: |
  Compatible congruences give actual smaller capped predecessors at
  longer horizons for every B>=2. A terminal-spacer obstruction and
  complete endpoint counterexamples leave adaptive arrival and
  contraction on one fixed divergent orbit as the missing supplier.
tags: []
sources: []
created: 2026-10-21T20:38:45Z
updated: 2026-10-21T20:38:45Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/evidence/_index|evidence/]]: Complete smaller-start forward forests certify three endpoint
obstructions at every horizon. Modular and actual-word controls
check positive cone lifting, long capped blocks and carry boundaries.

***

The attempted theorem is: for every finite cap B and every least
positive start n of a hypothetical capped divergent class, some
future endpoint `T^b(n)` has a positive predecessor m<n with a
fully capped finite path to that endpoint. Well-ordering would then
exclude that class. The deciding test for the proposed positive
integral construction is simultaneous size decrease, divisibility,
actual parities and every cap guard. A rational cone point alone
does not pass. A smaller predecessor of a later value x that is
still greater than n does not pass either.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling|local
ordered coupling fails]] because it cannot choose different input
states for different future continuations. This replacement uses
actual positive integers and a longer path, rather than a relation
between all internal matrix states. It escapes
[[theory/g2_divergence/L920_capped_same_horizon_predecessor_obstruction/_index|L920's
same-horizon obstruction]], but does not supply the theorem above.

## A constructed integral supplier for every B>=2

[[theory/g2_divergence/L964_capped_unequal_horizon_coalescence/_index|L964]]
proves a parameterized construction at author tier 0. Put

\[
 a=3^B-2^B,\quad d=3^B-2^{B+1},\quad
 c=a/d,\quad \lambda=3^B/2^{B+1},\quad
 H=(B+1)r,\quad K=Br.
\]

The maximal block `1^B0` sends `x+c` to `lambda(x+c)`.
Choose e=`2*3^(K-1)` and j with `lambda^j>2^e`.
Writing `h=a(2^e-1)/3^K`, choose U by

\[
 U=0\pmod{2^S},\qquad
 2^HU=a\pmod d,\qquad
 2^eU=h\pmod{3^{Bj}},\qquad S\ge B+1.          \tag{1}
\]

These are compatible coprime congruences. For sufficiently large
positive U in their class, define

\[
 \begin{split}
 A&=(2^eU-h)/3^{Bj},\\
 n&=(2^HU-a)/d,\quad y=(3^KU-a)/d,\\
 m&=(2^{(B+1)(r+j)}A-a)/d.
 \end{split}                                  \tag{2}
\]

They are positive integers, `1<m<n`, with actual capped paths

\[
 n\xrightarrow{(1^B0)^r}y,
 \qquad
 m\xrightarrow{(1^B0)^{r+j}0^e}y.              \tag{3}
\]

The complete proof checks both divisibilities, exact depths during
every maximal block, the final even steps and the shared endpoint.
It gives an infinite arithmetic progression of starts for every
choice of the parameters. The exact contraction estimate is

\[
 \frac{m+c}{n+c}
 =\lambda^{-j}\left(2^e-
       \frac{a(2^e-1)}{3^KU}\right)
 <2^e\lambda^{-j}.                            \tag{4}
\]

Increasing j can make the last bound arbitrarily small, while
also strengthening the congruence modulo `3^(Bj)` in (1).

**Post-mortem of the rational relaxation.** Positivity and the
gain inequality alone left an unpaid integrality and word-lifting
step. Equations (1)--(3) supply that step for chosen starts, uniformly
in B. They do not supply it on a previously fixed positive orbit.
The construction is retained as a real supplier, with its selected
domain visible; changing a rational cone's coefficients cannot
turn its existence assertion into an arrival theorem.

## The specified power-of-two control has successful subclasses

At B=2 the coordinate is `x+5`. Fix r>=1, set
`e=2*3^(2r-1)`, and choose j with `(9/8)^j>2^e`.
The original control

\[
 n=2^{S+3r}-5,\qquad y=9^r2^S-5               \tag{5}
\]

has the longer predecessor in (3) whenever

\[
 2^{S+e}=\frac{5(2^e-1)}{9^r}\pmod{9^j},      \tag{6}
\]

and S is sufficiently large. The right side is a unit modulo
three. The same binomial valuation used in L964 shows that two
generates the units modulo every power of three: its order modulo
`3^q` is `2*3^(q-1)`. Hence (6) has an arithmetic progression
of exponents S, and arbitrarily large members work.

This is an exact positive lift for the prescribed family, not
merely a feasible real ratio. Its finite control at r=1, e=6,
j=36 checks (6) by modular exponentiation. The resulting S is
very large; the checker does not construct the integer `2^S` or
pretend to have traversed its orbit. The written argument proves
the lift. The separate L964 controls use moderate integer starts
and replay all actual steps directly.

## A single terminal spacer cannot cover the control family

The construction just given cannot be made uniform in S merely
by searching longer words of the form `(110)^k0^e`. For (5) with
S>=3, suppose that such a positive integral predecessor m<n
exists, at arbitrary k,e>=0. Necessarily k=r+j with j>=1:
at e=0 and k<=r the ratio `(m+5)/(n+5)` is
`(9/8)^(r-k)>=1`, and increasing e only increases m.

The exact predecessor is

\[
 m+5=8^k\frac{2^e y+5}{9^k}.                 \tag{7}
\]

The positive integer quotient in (7) is at least one. Thus
`m+5<n+5=8^r2^S` forces `3j<S`. To have divisibility by
`9^(r+j)`, write its numerator as

\[
 2^e9^r2^S-5(2^e-1).
\]

The first summand has three-adic valuation exactly 2r. For their
difference to have greater valuation, the second must have exactly
that valuation too. Hence e>0 is even,
`v_3(e)=2r-1`, and

\[
 e\ge2\,3^{2r-1}.                             \tag{8}
\]

As `9^r2^S>10`, the exact size comparison also gives
`2^(e-1)<(9/8)^j`. The strict inequality `9^5<2^16`
then yields `5(e-1)<j`. Combining these conditions proves

\[
 S>15\left(2\,3^{2r-1}-1\right).              \tag{9}
\]

In particular S=8 admits no smaller predecessor of this form for
any r, k or e, however long the allowed horizon. This is a
parameterized obstruction to the single terminal-spacer supplier,
not a statement about arbitrary longer paths or divergence.

**Post-mortem.** More terminal halvings buy the required three-adic
divisibility only at an exponential cost in the length of the
original maximal run. Their real expansion exceeds what an
integral smaller start can repay. The successful subclasses in
(6) have sufficiently large S to pay that cost. To cover the
failed controls one must change the endpoint, distribute the
spacers, or use a property of the entire future; increasing the
horizon inside (7) does not help.

## Arbitrary paths still need an appropriate endpoint

A complete finite-start check settles three exact endpoint tests:

| Start n | Chosen endpoint y | Smaller starts checked | Outcome |
| --- | --- | --- | --- |
| 2043 | `T^3(n)=2299` | 1 through 2042 | None reaches y along a capped positive path, at any horizon. |
| 59 | `T^3(n)=67` | 1 through 58 | None reaches y along a capped positive path, at any horizon. |
| 7163 | `T^11(n)=7651` | 1 through 7162 | None reaches y along a capped positive path, at any horizon. |

For each smaller start the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/unequal_coalescence/evidence/_index|checker]]
follows the actual map until one or the first forbidden residue.
Every path completes. After one the only values are one and two;
after a forbidden value no capped continuation is possible. This
exhausts arbitrary horizons for those finite start sets. It is not
an inverse search stopped at a length cap.

The orbit of 2043 later leaves the cap. The complete orbits of
59 and 7163 respect depth two and reach one, as directly checked.
For 7163, the maximal-block starts and outputs are

\[
 7163\xrightarrow{110}8059
 \xrightarrow{110}9067
 \xrightarrow{110}10201
 \xrightarrow{10}7651.                        \tag{10}
\]

Thus even the endpoint immediately after the first nonmaximal
block need not have a smaller capped ancestor. Merely knowing
that a maximal run must eventually end does not supply the surgery.
The examples are finite convergent or exiting controls; none is
a counterexample under a divergent-orbit hypothesis.

**Post-mortem.** The broader path language cannot repair a chosen
endpoint whose entire positive ancestor tree has no smaller capped
seed. Moving to the first nonmaximal block was a genuinely different
endpoint rule, but (10) defeats it on a whole capped orbit. A
successful rule must select a later endpoint with additional
arithmetic information. The example later descends, so it does
not refute a supplier using an unrestricted future endpoint.

## The fixed-endpoint criterion needs no extra binary congruence

The selected progressions in L964 are a construction device. They
are not necessary conditions on a future orbit endpoint. Fix B>=2,
a positive endpoint y with `v_2(y+1)<=B`, and integers k>=2 and
e>=0. There is a positive integral predecessor with actual word
`(1^B0)^k0^e` ending at y if and only if

\[
 3^{Bk}\mid d\,2^e y+a.                       \tag{11}
\]

When (11) holds, put

\[
 A=\frac{d\,2^e y+a}{3^{Bk}},\qquad
 m=\frac{2^{(B+1)k}A-a}{d}.
                                                               \tag{12}
\]

The positive integer A is at least one. Reducing its defining
equality modulo d, using `3^B=2^(B+1) mod d`, proves that m is
integral. As k>=2, `2^((B+1)k)>a+d`, so m>1. Its first k
blocks have exact depth B by the same binary congruence as in
L964's proof. They reach `2^e y`, and the final e even steps
reach y. All intermediate depths are at most B. Conversely,
composing the stated actual word gives (12); integrality of m
and coprimality of three with `2^((B+1)k)` imply (11).

For any given threshold n, this predecessor lies below n exactly
when

\[
 \lambda^{-k}(2^e y+c)<n+c.                   \tag{13}
\]

This uses `m+c=lambda^(-k)(2^e y+c)` and is an exact equivalence,
not only a sufficient contraction estimate. It requires neither
a chosen maximal-run prefix from n to y nor `U=0 mod 2^S`.
The restriction k>=2 makes positivity automatic uniformly in B;
no assertion about all shorter predecessor words is needed.

For a fixed endpoint with 3 not dividing y, (11) is a single
exponent class modulo `2*3^(Bk-1)`, since two generates the units
modulo `3^(Bk)`. If three divides y, (11) is impossible. Thus
divisibility alone always has exponent solutions in the unit case,
but the least such exponent may be far too large for (13).
Replacing an exponent by another member of its class only increases
the real size once the least nonnegative representative is chosen.
No estimate making these representatives small on an actual capped
divergent future has been proved.

There is also a finite height window for this particular path
language. Fix n>1 and let k_max be the largest nonnegative integer
with `2^((B+1)k_max)<=d(n-1)+a`. If (12) gives m<n, then
`2^((B+1)k)A=dm+a<=d(n-1)+a`, so k<=k_max. Equation (13)
therefore implies

\[
 y<\lambda^{k_{\max}}(n+c)-c.                 \tag{14}
\]

This bound is independent of e and of the proposed forward horizon
from n. After a divergent orbit remains above (14), this path
language cannot reach it from a start below n. For fixed n there
are only finitely many k to test; at each k only the least
nonnegative exponent in the congruence class can help. L964's
arbitrarily strong gain is obtained by choosing new starts, not
by increasing j without limit for one fixed n.

**Post-mortem of unrestricted terminal-spacer extension.** Removing
the artificial binary congruence broadens the supplier, but does
not remove its height constraint. Any successful theorem using
only these paths must force a useful endpoint within (14).
A route that relies on arbitrarily late large endpoints must instead
allow intervening nonmaximal blocks, or construct a different
positive path. No such arrival theorem is supplied here.

## Current argument and exact remaining link

The well-ordering consumer is valid, and L964 supplies positive
integral lifts on selected classes for every finite B>=2. The
unconditional arrival step is still missing. The broader exact
supplier (11)--(13) needs a future y of the original least seed n
and the same k,e satisfying both conditions. For the particular
L964 construction at a future start x, a sufficient estimate is

\[
 2^e\lambda^{-j}(x+c)<n+c,                    \tag{15}
\]

at the same actual occurrence where (1) holds. Larger j makes
(15) easier and the congruence more restrictive. The general
criterion avoids that selected binary class but still couples a
ternary exponent condition to real size. No lower recurrence,
independence of residues, or ability to choose x from its residue
class is available. H2, global NT and the upper Cesaro bounds do
not provide this joint arrival and size statement.

The next mathematical decision is between direct whole-word
comparison, which remains outside the failed local coupling, and
an adaptive positive-path construction that supplies (11) and
(13), or an alternative smaller predecessor, on one fixed capped
divergent future. The latter is an open supplier, not a claim that
the CRT construction has reduced the hardest orbit question to an
easier recurrence theorem. No finite B>=2 divergent class or growth
case is excluded. The SAT sketch and its owner of the combined
CARRY argument retain the all-cap and separate DEEP/CT obligations.
All retained arguments and checks here are author-recorded by
Plasma AI.

The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/_index|mixed-block
replacement]] proves all inverse guards but finds a finite height
ceiling even for a bounded number of arbitrarily long nonmaximal
strings at B=2. A successful arbitrarily late construction must allow
unbounded interruptions. The proposed real-height and finite-valuation
budget for those interruptions fails uniformly: every finite collection
of polynomial p-adic observations and a fixed modulus can be preserved
by actual positive expanding segments. Thus adding more such valuations
does not supply the missing joint arrival and size estimate. Ordered
unit digits and a restriction proved on the whole future remain outside
that obstruction.
