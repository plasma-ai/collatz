---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels
desc: |
  Interpolation at increasing odd-run depths has exact triangular
  content. Removing the all-one reference gives nonzero integer
  quotient minors and a ternary congruence. Explicit pd controls
  saturate the resulting size bound; the common-orbit H1 estimate
  remains open.
tags: []
sources: []
created: 2026-10-21T02:00:02Z
updated: 2026-10-21T02:00:02Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/depth_panels

***

This author-recorded construction by Plasma AI tests a different matrix
for the [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|natural H1 exclusion]].
Its columns use the selected depths themselves, so no coincidence with
odd leading Hankel orders is required. The reference-row determinant
saturates exactly. Removing that row retains the integer cores and
gives a nonzero determinant with a useful second-prime congruence.
Neither construction has a contradictory whole-H1 real bound.

## Integer rows and their first zero

Take positive natural states \(y_0,\ldots,y_{r-1}\), \(r\geq1\), with
\[
d_i=v_2(y_i+1),\qquad
0\leq d_0<\cdots<d_{r-1},\qquad
y_i+1=2^{d_i}u_i,
\tag{1}
\]
where each \(u_i\) is a positive odd integer. For the intended use they
are states on one fixed orbit, at increasing pd times selected under
H1. The algebra initially needs neither pd nor a common orbit; every
later use must distinguish those hypotheses.

In the trajectory starting at \(y_i\), let \(Z_i(k)\) count the zeros
before time \(k\), and put
\[
s_i(k)=3^{Z_i(k)}(T^k(y_i)+1),\qquad
c_i(k)=\begin{cases}3^{Z_i(k)},&T^k(y_i)\text{ even},\\
0,&T^k(y_i)\text{ odd}.
\end{cases}
\tag{2}
\]
All these are integers. For \(k\geq1\), \(s_i(k)\) is divisible by
three, and \(s_i(k)/3\) is the corresponding coefficient of the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|positive integral quotient]].
Both branches give
\[
2s_i(k+1)-3s_i(k)=3c_i(k).
\tag{3}
\]
The first \(d_i\) bits are ones, the next is zero, and
\(c_i(d_i)=1\). Thus
\(s_i(k)=(3/2)^k(y_i+1)\) for \(k\leq d_i\).

Set \(e_j=d_j+1\). Define the residual matrix
\[
R_{ij}=\frac{2^{e_j}s_i(e_j)-3^{e_j}(y_i+1)}{3\,2^{d_i}}.
\tag{4}
\]
Telescoping (3) proves
\[
R_{ij}=0\quad(j<i),\qquad R_{ii}=1,
\]
and, for \(j\geq i\),
\[
R_{ij}=\sum_{d_i\leq k<e_j}
 c_i(k)2^{k-d_i}3^{e_j-1-k}
 \ \geq\ 3^{d_j-d_i}.
\tag{5}
\]
In particular \(R\) is an integer upper triangular matrix with
diagonal one. The equality case in (5) means there is no second zero
in that sampled interval. Its entries retain all intervening zeros,
including consecutive zeros.

## The all-one reference spends the entire depth factor

Form the \((r+1)\)-square integer matrix with first row
\[
(1,3^{e_0},\ldots,3^{e_{r-1}})
\]
and row \(i+1\)
\[
(y_i+1,2^{e_0}s_i(e_0),\ldots,2^{e_{r-1}}s_i(e_{r-1})).
\tag{6}
\]
Subtracting \((y_i+1)\) times the first row leaves the lower block
\(3\operatorname{diag}(2^{d_i})R\). Hence its determinant is exactly
\[
3^r2^{\sum_i d_i}.
\tag{7}
\]
This includes every depth, but after exact binary and ternary removal
the absolute value is one.

Primitive row reduction does not hide another saving. The content of
row \(i+1\) is exactly
\[
2^{d_i}\gcd(u_i,3).
\tag{8}
\]
To see this, divide that row by \(2^{d_i}\). Its first entry is
\(u_i\), and its entry in column \(i+1\) is
\(3^{e_i}u_i+3\). Their gcd divides three. If three divides \(u_i\),
it divides every entry, and the indicated diagonal entry has ternary
valuation one. The first entry is odd, so no further two divides the
row. The primitive determinant is therefore
\(3^{r-\sum_i v_3(\gcd(u_i,3))}\); stripping that content again
leaves one.

**Post-mortem.** Aligning every column with a selected depth gives
exact rank and content, but the all-one reference removes the cores
with the geometric part. The determinant is independent of their
values. More rows in this triangular construction cannot make its
normalized absolute value smaller than one. This statement applies
to the displayed matrix, including matrices of arbitrary order; it
does not rule out other mixed interpolation.

## Removing the reference retains an integer core expression

Instead consider
\[
J_r=\det\left(\frac{s_i(e_j)}3\right)_{0\leq i,j<r}\in\mathbb Z.
\tag{9}
\]
Define integers \(C_j\) recursively by
\[
C_0=1,\qquad
C_j=3^{d_j-d_0}-\sum_{i<j}C_iR_{ij},
\qquad W_r=\sum_{i<r}C_i u_i.
\tag{10}
\]
Then the exact determinant identity is
\[
2^rJ_r=1+3^{d_0}W_r.
\tag{11}
\]
For a proof, the matrix obtained by multiplying column \(j\) of
\((s_i(e_j))\) by \(2^{e_j}\) is
\[
3\operatorname{diag}(2^{d_i})R
 +(2^{d_i}u_i)_i(3^{e_j})_j^{\mathsf T}.
\]
The determinant of a matrix plus one outer product is its original
determinant times one plus the corresponding inverse pairing:
multilinearity leaves only the terms with zero or one replaced column.
Here \(\det R=1\), and the recursion in (10) says
\((C_0,\ldots,C_{r-1})R=(3^{d_0-d_0},\ldots,3^{d_{r-1}-d_0})\).
Canceling the column factors, using
\(\sum e_j=\sum d_j+r\), gives (11).

The coefficients carry additional exact divisibility:
\[
2^j\mid C_j\quad(j\geq0),\qquad 3\mid C_j\quad(j\geq1).
\tag{12}
\]
Indeed, with \(\delta_j=d_j-d_{j-1}\), (5) gives, for \(i<j\),
\[
R_{ij}-3^{\delta_j}R_{i,j-1}
 =\sum_{k=d_{j-1}+1}^{d_j}
 c_i(k)2^{k-d_i}3^{d_j-k}.
\tag{13}
\]
Every term is divisible by \(2^{j-i}\), since the depths are
strictly increasing integers. Subtracting the recursion for
\(3^{\delta_j}C_{j-1}\) from that for \(C_j\) yields
\[
C_j=-\sum_{i<j}C_i
       (R_{ij}-3^{\delta_j}R_{i,j-1}).
\tag{14}
\]
Induction proves the binary assertion. Every zero counted in (13)
is after the first zero of row \(i\), so its coefficient \(c_i(k)\)
is divisible by three. This proves the ternary assertion. In
particular \(W_r\) is odd.

For \(d_0\geq1\), (11) has the unconditional consequences
\[
J_r\ne0,\qquad v_3(J_r)=0,\qquad
2^rJ_r\equiv1\pmod{3^{d_0}},\qquad
|J_r|\geq\frac{3^{d_0}-1}{2^r}.
\tag{15}
\]
Here \(W_r\) is a nonzero integer, so
\(|1+3^{d_0}W_r|\geq3^{d_0}-1\). The binary content is exactly
\[
v_2(J_r)=v_2(1+3^{d_0}W_r)-r;
\tag{16}
\]
it need not be zero and must be computed, not counted again. After
division by this power of two, the determinant is coprime to six.

The immediate real upper bound is
\[
|J_r|\leq 2^{-r}
 \left(1+3^{d_0}\sum_{i<r}|C_i|u_i\right).
\]
It cannot contradict (15): \(C_0=1\) and \(u_0\geq1\), so its
right side is at least \(2^{-r}(1+3^{d_0})\), already greater
than the proposed lower threshold. This failure is unconditional,
including for a selection on one orbit. Any successful determinant
estimate must retain the signed core cancellation or add another
relation; bounding the summands separately cannot close this test.

The restriction \(d_0\geq1\) matters. On the actual orbit of 4,
the states at times 0 and 2 are 4 and 1, with depths 0 and 1.
Both are pd, but (9) is zero. Their matrix is
\(\left(\begin{smallmatrix}3&6\\1&2\end{smallmatrix}\right)\).

## What an infinite depth chain supplies

For an infinite sequence satisfying (1) with \(d_0\geq1\), the
construction of \(C_j\) is independent of how many later rows are
included. Equation (12) therefore gives a convergent binary series,
and (11) implies
\[
u_0+\sum_{j\geq1}C_j u_j=-3^{-d_0}
\quad\text{in }\mathbb Z_2.
\tag{17}
\]
There must be infinitely many nonzero \(C_j\). Otherwise the left
side is an ordinary integer, whereas \(-3^{-d_0}\) is not. This
uses the ordinary integer cores; arbitrary positive rational cores
would not justify it.

There is also growing ternary content:
\[
v_3(C_j)\longrightarrow\infty,
\qquad B_j:=C_j/2^j\in\mathbb Z,
\qquad v_3(B_j)\longrightarrow\infty,
\tag{18}
\]
with \(v_3(0)=\infty\) in this statement. This follows from (14),
without H1. For each fixed row \(i\) and each integer \(N\), all
sufficiently late nonzero \(c_i(k)\) are divisible by \(3^N\):
their exponents count preceding zeros. If a word has only finitely
many zeros, all later coefficients vanish, which gives the same
conclusion. Since \(d_{j-1}\to\infty\), the difference in (13)
therefore tends to zero ternarily for each fixed \(i\).

Induct on \(N\). The assertion for \(N=0\) is integrality.
Suppose \(3^N\mid C_i\) for every sufficiently large \(i\).
In (14), these later indices contribute multiples of \(3^{N+1}\),
because every difference in (13) is divisible by three. There are
only finitely many remaining early indices; each one's difference
is divisible by \(3^{N+1}\) when \(j\) is large enough. This
proves the induction step. Dividing by \(2^j\) changes no ternary
valuation.

Consequently the ordinary integers \(B_j\) are unbounded on every
infinite natural-state collection in (1), even one with no common
orbit. Indeed a bounded integer sequence tending to zero ternarily
must be eventually zero, contrary to (17). This is a lower-bound
conclusion, not an H1 upper bound. It prevents boundedness from
being inferred from integrality alone.

Even requiring every row to be pd does not supply boundedness. The
states \(y_i=2^{i+1}-1\) have strictly increasing depths and are all
pd: substituting \(y_i+1=2^{i+1}\) into the future-score bound makes
every positive-time score strictly smaller than its initial score.
The preceding argument makes their \(B_j\) unbounded. This is a
collection of states, not an increasing-time selection on one orbit,
and it makes no H1 assertion.

Natural H1 and the
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|attained future-score bound]]
supply an infinite chain of increasing pd depths, hence this family.
Its nonvanishing and (17) require no Hankel-order alignment and no
uncontrolled odd clearing denominator. They do not supply a real
upper bound. Two sufficient estimates, neither proved, are:

- Some finite selection on every natural H1 orbit satisfies
  \(2^r|J_r|<3^{d_0}-1\), contradicting (15).
- Some infinite selection on every natural H1 orbit satisfies
  \(|C_j|\leq A2^j\) for one finite constant \(A\). Equation (18)
  would make the normalized integer coefficients eventually zero,
  contradicting (17).

The second estimate is about these controlled integer coefficients,
not a short vector in the fully saturated evaluation lattice. It
replaces the normal-order and target-nonvanishing obligations by a
different explicit norm problem. No real convergence of (17) is
asserted or needed. The whole-H1 norm problem remains unresolved.

The common-orbit interface can be written without changing any
normalization. If \(y_i=x_{t_i}\), let \(Z(t)\) count the zeros of
the original orbit before \(t\), and let \(c(k)\) and \(g_k\) be
its zero-series and positive-quotient coefficients. Then
\[
c_i(k)=3^{-Z(t_i)}c(t_i+k),\qquad
\frac{s_i(e_j)}3=3^{-Z(t_i)}g_{t_i+d_j},
\]
\[
J_r=3^{-\sum_i Z(t_i)}
       \det(g_{t_i+d_j})_{0\leq i,j<r}.
\tag{19}
\]
These follow directly from the zero counts and the literal endpoint
\(+1\). In particular (15) identifies the ternary content of the
last determinant exactly as \(\sum_i Z(t_i)\). This is a sparse
minor of one quotient sequence, not a collection of independent
rows. Substitution gives a concrete common-orbit matrix to estimate;
it does not itself bound the minor or the coefficients in (10).

The unit diagonal is an exact use of the literal zero-step carrier.
To isolate it, replace the forcing in (3) by integer coefficients
\(\widetilde c_i(k)\), whose first nonzero term is
\(\widetilde c_i(d_i)=\alpha_i>0\), with \(\alpha_i\) coprime
to six. Keep positive integral rows and the same first-zero positions.
The same calculation now gives \(R_{ii}=\alpha_i\), not one,
and the reference determinant is
\[
3^r2^{\sum_i d_i}\prod_i\alpha_i.
\]
For the core determinant the row solving \(CR=(3^{d_j-d_0})_j\)
instead satisfies
\[
C_0=\alpha_0^{-1},\qquad
C_j=\frac{3^{d_j-d_0}-\sum_{i<j}C_iR_{ij}}{\alpha_j},
\]
\[
2^rJ_r=\left(\prod_i\alpha_i\right)
       \left(1+3^{d_0}\sum_i C_i u_i\right).
\]
The same first-coefficient binary and ternary valuations therefore do
not give the integral coefficient construction (10). New denominators
must be paid even though the quotient rows remain integral. In the
actual map every \(\alpha_i=1\), which is why (10) needs no such
clearing. This distinction identifies a literal-coefficient input to
the construction; it is not an upper bound on its natural-orbit norm.

## Exact size controls and their scope

Three actual same-orbit pd selections give

| Seed | Times | Depths | \((C_i)\) | \(W_r\) | \(J_r\) |
| --- | --- | --- | --- | --- | --- |
| 25 | \(0,2\) | \(1,2\) | \(1,0\) | 13 | 10 |
| 27 | \(9,11,14,18\) | \(1,2,3,4\) | \(1,0,0,-24\) | -203 | -38 |
| 523 | \(0,27\) | \(2,4\) | \(1,-12\) | -1 | -2 |

Their whole-future pd status is certified from their exact terminating
orbits and the subsequent \((1,2)\) cycle, not a guessed lookahead.
They fail H1. The last row attains equality in (15), on an actual
single orbit.

There is also an unbounded-depth control at the level of individual
pd states. For every multiple \(D\) of four, set
\[
y_0=131\,2^{D+2}-1,\qquad
y_1=11\,2^{D+4}-1.
\tag{20}
\]
For \(D\geq128\) both are pd. To verify that infinite-tail statement,
the bound used in L825 gives
\(2^{3d(T^k(y))-2k}\leq(y+1)^3(27/32)^k\).
The exact comparison
\(32^{128}>393^3 27^{128}\), together with each initial odd run
having length at least 128, places every later score below its initial
score. Scores inside that run decrease by five at each step.

In the first row of (20), the first zero is at \(D+2\), followed
by a one and another zero. This follows from
\(3^{D+2}\cdot131\equiv3\pmod8\). Consequently, for every such
\(D\),
\[
R=\begin{pmatrix}1&21\\0&1\end{pmatrix},\quad
(C_0,C_1)=(1,-12),\quad W_2=-1,
\]
\[
J_2=\frac{1-3^{D+2}}4,
\qquad v_2(J_2)=1,
\qquad \frac{|J_2|}{2}=\frac{3^{D+2}-1}{8}.
\tag{21}
\]
The binary valuation follows from \(3^{D+2}\equiv9\pmod{16}\).
Thus (15) remains exactly sharp at arbitrarily large depths, even
with positive integral quotients and a proved whole-future pd
condition on every row. The two states of (20) are **not asserted to
lie on one orbit**, and no H1 assertion is made about either. This
does not refute an estimate that consumes the common orbit and its
entire H1 tail. It rules out deriving a strict gain from their
individual pd conditions and a common large depth alone.

The coefficient estimate has a different positional control. On the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls|whole-H1 ramp]]
\(\prod_{i\geq0}1^{5+i}0\), take all its run starts, so \(d_i=5+i\).
The construction (5), (10) is defined directly from its zero
coefficients without assuming a natural decoder. It gives
\(C_0=1\), \(C_1=\cdots=C_6=0\), \(C_7=-3\cdot2^7\).
In fact infinitely many coefficients are nonzero, and every nonzero
\(C_j\), \(j\geq1\), has \(|C_j|\geq3\cdot2^j\). Together
with (18), infinitude implies that \(C_j/2^j\) is unbounded.

To prove infinitude, write \(B_i=C_i/2^i\). For consecutive depths,
(14) reduces to
\[
B_j=-\sum_{i<j}B_i c_i(5+j).
\tag{22}
\]
If only finitely many \(B_i\) were nonzero, (22) would be a nonzero
constant-coefficient relation between finitely many shifts of the
global zero sequence. Indeed the run start is
\(t_i=6i+i(i-1)/2\), and
\(c_i(k)=3^{-i}c(t_i+k)\). The largest nonzero shift could be
solved for as a fixed finite recurrence on a tail. A sufficiently
long zero block in that tail would propagate to all subsequent
coefficients. The ramp has arbitrarily long zero blocks in its
coefficient sequence and infinitely many nonzero coefficients, a
contradiction. Divisibility (12) proves the size assertion.

**Post-mortem and next discrimination.** Removing the reference
retains the cores and yields a genuinely nonzero integer with a
second-prime congruence. The sharp controls show why merely raising
the individual pd depths cannot bound its norm. The canonical ramp
selection also defeats the proposed eventual coefficient bound from
positional H1 alone. Neither control is a natural H1 counterexample,
and neither excludes another selection on a common natural H1 orbit.
The remaining estimate must use the common-orbit relations among the
cores and the residual rows, together with the whole future tail;
independent positive pd rows or a common depth increase are insufficient.
The exact formulas (10)--(18) make those relations available without
uncontrolled odd denominator content, but no bound exploiting them is
established.
No whole-H1 exclusion link has been proved by this replacement.
