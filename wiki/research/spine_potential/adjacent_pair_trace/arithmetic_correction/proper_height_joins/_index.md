---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins
desc: Whole-conjecture descent through a proper integer height, exact guarded mixed-word cells, finite-template obstructions and the remaining source-coverage gap.
tags: []
sources: []
created: 2026-10-27T10:35:00Z
updated: 2026-10-28T06:57:49Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/banks|banks]]: Extra-conductor signed banks repair exact odd-capped cells, while complete finite source bounds expose the need for mixed excess stems.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/evidence/_index|evidence/]]: Exact integer generators, retained literal witnesses and complete finite source comparisons for the proper-height and bank arguments.

***

## Target and complete conditional argument

For the shortcut \(3x+1\) map, write \(n+1=2^d q\) with \(q\) odd, and
let \(J(n)=2^d q^9\). The target is that every ordinary positive integer
reaches 1.

[[theory/spine_potential/L1556_proper_height_join_consumer/_index|L1556]]
proves the following complete consumer. If a bad source exists, choose
one of minimum positive integer \(J\). Any positive \(m\) of smaller
\(J\) with a common future is also bad, contradicting minimality.
Equivalently, a lower-\(J\) common future for every \(n>1\) proves the
conjecture, and convergence gives the converse by taking \(m=1\).
This includes cycles and divergent orbits. It needs no reciprocal
bound, H1/H2 split or transfer theorem.

**[GAP 1: original-source coverage].** Construct such a literal donor
for every original source, or for an arbitrary \(J\)-minimum bad source.
The former supplier is equivalent to the conjecture. No strictly weaker
keystone classification is asserted. The tools acting on this form
are exact carry decoding, full-conductor word identities and the
fixed-valuation cylinder inequality below.

A minimum bad source is odd, has \(3\nmid n+1\), and satisfies
\(3v_2(T^t(n)+1)-2t\leq3v_2(n+1)\) at every time. These proved
restrictions do not cover the remaining sources. The full strict
sublevel \(J(m)<B\) is
\[
 m=2^a b-1>0,\qquad b\text{ odd positive},\qquad 2^a b^9<B.
\]
It is finite and sparse, but knowing all possible donors does not
force one of their orbits to meet the original orbit.

## Exact construction tools

A chronological word \(w\) of length \(L\) and \(p\) ones has
\[
 F_w(x)=\frac{3^p x+C_w}{2^L},\quad
 C_w=\sum_{j=0}^{p-1}3^{p-1-j}2^{i_j}.
\]
Endpoint integrality at an integer input forces the entire literal
word by successive reduction modulo two.

At fixed \(p,C_w>0\), there is at most one possible ordered set of odd
positions. Its first is \(i_0=v_2(C_w)\). Subtract
\(3^{p-1}2^{i_0}\), recurse with \(p-1\), and require positive
remainders, strictly increasing positions below \(L\), and a final
remainder of zero. Each term after the first has larger 2-adic
valuation, so this decoder is both necessary and sufficient. It tests
the stated exact-carry class without enumerating \(2^L\) words.

For \(n=2^Dq-1\), same-cofactor donor \(m=2^{D-c}q-1\), \(1\leq c<D\),
and equal-length suffixes \(u,v\), the identities
\[
 p_v=p_u+c,\qquad C_v-3^{p_v}=C_u-3^{p_u}
\]
give a common endpoint after the initial \(D\) and \(D-c\) odd steps.
An integral positive endpoint enforces both complete words, and
\(J(m)=J(n)/2^c\). The decoder exhausts this class by testing all
\(p_v=p_u+1,\ldots,|u|\). It does not exhaust mixed-clock donors.

For arbitrary fixed joining words, the affine donor has
\(m(n)+1=a(n+1)+\beta\), \(a>0\). On a progression preserving all
integrality and literal guards and shifted valuations \(d,e\),
\[
 J(m(n))/J(n)
 =2^{8(d-e)}\left(a+\frac{\beta}{n+1}\right)^9.
\]
[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_index|L1559]]
proves that a paid base point and paid limiting slope pay every later
point of that progression. It supplies four mixed-word progressions
and a uniform odd-part family. In particular,
\(n=435\bmod648\) has a larger donor \((256n+15)/81\) of height
less than \(J(n)/512\).

The complete endpoint comparisons at 435, 1083 and 2379 show that
this height criterion permits an operation even when no head has
clock greater than the original \(3/2\). At 1731, a better-clock
head from 1215 exists; the comparison is not uniform over the
whole progression.

A simpler candidate was redundant: for \(n=3\bmod8\), \(n=4\bmod9\),
the paid donor \((16n-1)/9\) with word \(11100\) at \(T(n)\)
is dominated by \((8n-5)/9\), which reaches \(n\) by \(110\)
and has half the donor height. It is not extra source coverage.

[[theory/spine_potential/L1563_negative_five_join_clock/_index|L1563 classifies every donor with at most two extra odd steps]]
at the endpoint of \((110)^r\) from \(n=8^rs-5\), for odd positive
\(s\). Under \(3\nmid(n+1)/4\), the two heads just displayed are
the entire paid list in that odd-step range and require \(9\mid s\).
The proof uses a literal negative integer suffix and complete finite
stem certificates, with no bound on total donor length.

Three extra odd steps do supply another cell: for \(r\geq2\) and
\(Q=(n+1)/4\equiv22\pmod{27}\), the donor \((32n-3)/27\)
has height ratio \(2((16Q-1)/(27Q))^9<1\). Its literal word is
\(11101110010(110)^{r-2}\). The original prefix \((110)^r\) never
lowers \(J\), and its \(r=2\) progression \(3003\bmod3456\)
is disjoint from the five L1559 families and the two-extra cell.
This repairs source coverage on that explicit progression. There is
still no reason an arbitrary minimum bad source must enter any of
these cells with its original height paid. Growing odd excess or a
different target endpoint remains necessary outside the proved cells.

The same theorem gives a cell with \(3\nmid n\): for \(r\geq3\)
and \(Q\equiv5\pmod{27}\), donor \((256n+293)/27\) has
ratio \(16((16Q+1)/(27Q))^9<1\). It uses the negative stem through
121 and the literal word \(11111101000010010(110)^{r-3}\).
Its \(r=3\) progression \(1531\bmod27648\) is likewise disjoint
from the five L1559 families and has no original-prefix height saving.
This supplies ordinary unit-source cases without resolving the same
universal occurrence gap.

## A paid companion after the negative-five exit

[[theory/spine_potential/L1564_negative_five_exit_companion/_index|L1564 supplies a different-prefix join beyond the shadow endpoint]].
For odd \(r\geq3\), put \(n_r=8^r-5\), \(m_r=4^r-1\) and
\(z_r=(9^r-5)/4\). The literal words \((110)^r00\) and
\(1^{2r}00\) end at \(z_r\) and \(z_r+1\), respectively, while
\(J(m_r)=4^r<J(n_r)\). Thus the original budget already pays the
companion; the remaining obligation is a common future of this adjacent pair.

For \(r\equiv11\pmod{16}\), the further words \(10001\) and
\(01100\) join at \((9^{r+1}+31)/128\). On the infinite subfamily
\(r=75+96h\), every original prefix through that join has height at
least \(J(n_r)\). These sources have shifted depth two and residue
75 modulo 216, outside the five specified L1559 families. Their
cofactors are \(1,19,10\pmod{27}\), outside the displayed negative-five
cells. The result supplies additional literal original-source cases;
it does not supply occurrence on an arbitrary minimum bad source.

**[GAP 2: the remaining exponential adjacent pairs].** Prove a
variable-time common future of \(z_r,z_r+1\) for every odd \(r\),
or construct another original-paid donor on the missing exponents.
No uniform bound on both joining clocks can work: for every \(L\),
choose an ordinary positive odd exponent with
\(9^r\equiv-23\pmod{2^{L+6}}\). Through time \(L\), the pair
shadows the disjoint negative templates starting at \(-7,-6\),
with four residual binary digits excluding every cross-time equality.
The positive source changes with \(L\); this is not a divergent positive
orbit. The restricted bridge would cover this exponential family only;
its strength relative to the full conjecture has not been classified.

## A shifted donor repairs the long negative shadow

[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/_index|L1565 replaces the companion on the long-shadow exponent class]].
For \(r\equiv13\pmod{32}\), the originally paid donor
\(m=2^{2r+2}-1\) joins \(n=8^r-5\) by
\[
 (110)^r00101101,\qquad 1^{2r+2}00001100,
\]
at \((81\,9^r+71)/256\). This covers every sufficiently precise
positive lift of \(9^r=-23\) used to separate the old adjacent pair.
For \(r=13+256h\), \(h\ge1\), every original prefix through the join
still has height at least \(J(n)\).

This decides the next repair on those missing exponents. It does not
make the old adjacent pair's clocks bounded or cover all odd \(r\).
[[theory/spine_potential/L1566_finite_mersenne_catalogue_barrier/_index|L1566 rules out closing that remaining coverage by a finite suffix catalogue]]
even with arbitrary fixed integer shifts in donors \(2^{2r+k}-1\).
At the parameter \(9^r=-39\), the original suffix row enters \(-1\);
parity counts and a magnitude bound exclude every symbolic shifted
Mersenne merger there. Finite parity cylinders then leave arbitrarily
large ordinary odd exponents uncovered.

**Post-mortem.** The bounded adjacent companion and consecutive-odd
inverse repairs were too restrictive: an interspersed-even word and
two extra initial donor odds repair their explicit long-shadow class.
The larger finite Mersenne bank still has a precise uncovered
parameter. The next construction must allow source-dependent suffix
lengths or a donor shape with a genuinely varying odd part. These
possibilities remain open; neither this repair nor its scoped
obstruction supplies arbitrary-minimum-source occurrence in GAP 1.

## Why local or finite completion fails

At source 31 the original budget is \(J(31)=32\). Its orbit reaches
445 at time 20. The local words \(100\) from 445 and \(01\) from 222
meet at 167, with \(J(222)=J(445)/2\). But \(J(222)=223^9>32\).
A local saving has not paid the original source.

The entire strict sublevel of 31 is \(\{1,3,7,15\}\). Complete traces
show that no source in it meets an original endpoint before time 56.
At time 56 the endpoint is 23, reached from 15 by one odd step.
This excludes every earlier donor length and conductor, not just a
bounded inverse search. The mixed progression
\(n=31+2^{60}r\), \(m=15+32\cdot3^{34}r\) pays the original rank
on that exact later cylinder.

For \(n_D=2^D-1\), \(J(n_D)=2^D\), so every paid donor is numerically
smaller. Larger donors alone cannot cover these sources.
[[theory/spine_potential/L1557_finite_postburst_template_obstruction/_index|L1557]]
excludes every finite catalogue with fixed suffixes, fixed exponent
shift and fixed odd cofactor, even though its initial odd burst may
grow. The obstruction is \(D=2^k-1\), whose actual word begins
\(1^D01\,0^k\). It also proves that a finite family of fixed full
mixed-word pairs pays only finitely many Mersenne exponents.

At the first reset let
\[
 z_k=\frac{3^{2^k}-1}{2^{k+2}}.
\]
It is \(5\bmod8\), from \(z_2=5\) and
\(z_{k+1}=z_k(1+2^{k+1}z_k)\). For \(k\geq3\),
\(z_k>2^{2^k-1}=J(n_D)\), and the ratio tends to infinity.
Indeed the ratio at \(k=3\) is \(205/128>1\), and successive
ratios are multiplied by \((3^{2^k}+1)/2^{2^k+1}\), which is
greater than one and tends to infinity. The usual local donor \((z_k-1)/2\)
has height \(((z_k+1)/2)^9\), still greater than the original budget.
No fixed local-factor guarantee alone repairs this loss.

## Variable-length repair and its complete first test

Append the next odd symbol after the reset. The actual suffix is
\(u_k=01\,0^k1\), with \(C_{u_k}-3^2=2^{k+2}-3\).
The exact decoder finds a paid same-centre template for precisely these
values among \(2\leq k\leq256\):
\[
 5,11,15,19,26,29,47,63,68,79,83,89,99,117,119,
 145,167,185,195,221.
\]
The rule fails already at \(k=2,3,4,6\). This is a complete finite
classification within the declared same-length same-centre class,
not an asymptotic density or a statement about all later horizons.

At \(k=5\), \(u=01000001\), \(v=01011100\) give the uniform family
\[
 n=2^Dq-1,\quad m=2^{D-2}q-1,\quad
 3^{D+2}q\equiv-125\pmod{256},
\]
with \(D\geq3\), \(q\) positive odd, and height ratio \(1/4\).
At \(q=1\) its guard is \(D\equiv31\pmod{64}\).
This genuine repair is covered by L1559, but its domain is incomplete.

Complete original-height source pools give the following all-length
finite comparisons:

| \(D\) | Pool size | Reset time | First paid join | Donor |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 2 | 7 | 7 | 3 |
| 7 | 6 | 12 | 21 | 7 |
| 15 | 15 | 21 | 72 | 127 |
| 31 | 67 | 38 | 39 | 536870911 |
| 63 | 858 | 71 | 139 | 144115188075855871 |

The pool traces all complete through the \(1,2\) cycle. The last two
rows have pure dyadic relative clocks; the row \(D=63\) must not be
counted as a mixed-clock example.

## Arbitrary homogeneous horizons and mixed repairs

For convergent \(n_D\), set \(I_D=t_D-2P_D-D\) at its first visit to 1.
[[theory/spine_potential/L1558_homogeneous_mersenne_classes/_index|L1558]]
proves that a join to \(n_E\) with clock ratio \(2^{D-E}\) exists at
some word lengths exactly when \(I_D=I_E\). Thus no homogeneous
repair to an earlier Mersenne exists for \(D=3,7,15\).
For \(D=31,63,127\), the first earlier exponents with the same
invariant are 25, 53, 113. The first equal-suffix templates found
along those original orbits have lengths 8, 76, 58, respectively.
No untested horizon bound follows.

Using the author-recorded L6000 finite distinct-prefix estimate,
L1558 also proves \(D<600-(5/2)I_E\) for any homogeneous join to a
fixed convergent anchor. Its seven complete finite anchor classes
are on that card. This premise is not used by L1556 or L1559.

If all Mersennes converge, the same estimate gives infinitely many
new invariant classes. Therefore a strategy combining homogeneous
descent with finitely many fixed full mixed-word exceptions cannot
provide universal paid coverage: its own coverage would imply
convergence, but the invariant would require infinitely many
exceptions. Power-of-three odd cofactors reduce to earlier Mersennes
under the height budget and do not evade this argument.

The mixed donor from 127 for \(D=15\) and the length-9117 word at
\(D=997\) give whole cylinders outside their earlier homogeneous
classes. For the latter,
\[
 n=2^{997}-1+2^{9119}r,\quad m=1+4\cdot3^{5123}r,\quad
 T^{9117}(n)=m,\quad J(m)\leq2^{-996}J(n).
\]
It was obtained from one completed finite orbit. This proves a case
of the needed mechanism, not termination or coverage of its generator.

## Relationship to clock descent and integrality

The
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/code_bridges/_index|minimum-completion route]]
requires a clock-improving unit head, together with separate cycle
exclusion. The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/banks|signed-bank construction]]
allows additional conductor and repairs exact cells of its
odd-capped hard family. Its unrestricted stem still lacks a
fixed-source supplier. The \(J\) route changes the admissible pool and
covers cycles directly, but does not claim the target has become weaker.

Every positive join retains full divisibility and literal endpoints.
The rank is minimized over one ordinary bad integer, never a family
of words or rational realizers. The negative centres are affine
bookkeeping, not positive orbits.

The minus-map source 7 has no paid common-future donor in its
complete \(J\) sublevel, so the universal supplier fails on that
control. The five-map test is finite and yields no divergence claim.
The long all-odd words also fail their second symbol on both controls
at sources \(3\bmod4\). The L6000-dependent boundary is never
transferred to those maps or to repeated cycles.

## Exact post-mortem and next link

The failed completion steps are: automatic transport of a local
height saving; fixed post-burst templates; stopping at the first
odd reset; arbitrary homogeneous joins plus finitely many fixed
mixed exceptions. Their exact hypotheses and witnesses are retained
above. None excludes a changing-centre, variable-horizon construction.

The surviving next link is a rule generating mixed word cells with
unbounded centre data, with full conductor and \(J(m)<J(n)\) paid
at the original source, together with an argument that every actual
minimum bad source enters a generated cell. The exact carry decoder,
L1559's interpolation inequality and the length-9117 test supply
working components. No credible general coverage estimate is yet
proved. Enlarging a finite table is not that estimate.
