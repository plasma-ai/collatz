---
name: research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/other_repairs
desc: |
  Pell descent, full-unit norm tests, signatures, cubic chords and overlap calculations with exact failure points.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/other_repairs

***

These are tested alternatives to the completion growth supplier. Their
failures concern the stated intermediate inputs, not the periodic-point target.
The [[theory/g0_cycles/unit_support/L7850_integral_completion/evidence/_index|shared exact evidence]]
retains all literal equations and finite domains used here.

## Pell descent: valid local operation, missing source count

The actual ordinary edge $3\cdot391757527+1=2\cdot587636291$ has
neighbor entries $21\cdot7481^2$ and $22\cdot7309^2$, neither a square.
It has Pell index five and descends to $7\to11$; the proof and index
certificate are in
[[theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction/_proof|L7855's local example]].
Thus an index at least two does not force a square entry.

For odd $j$, both $(T_j(x)-1)/(x-1)$ and $(T_j(x)+1)/(x+1)$ are
integer squares as polynomial expressions in integral $x$. This follows from
$T_j((z+z^{-1})/2)=(z^j+z^{-j})/2$ by pairing reciprocal terms in the
geometric sums. An admissible odd-index divisor descent therefore preserves
support. The small ordinary scan over odd $n<2000$ with $3\nmid n$
has $649$ index-one and $18$ index-two cases, and no proper ordinary
descendant. The index-five witness lies outside that range.

Inflation by power five on the multiplier-$3$ controls and by power seven on
the multiplier-$5$ controls gives actual odd-input equations whose inverse
descent retains support and each $2$-adic exponent. All original/inflated
choices were checked for an input-output multiset match: T1,M5,M17,F13,F17,F1
have respectively $2,4,128,8,8,4$ choices, and only the unchanged choice
closes. On the offset-$47$ clearing the corresponding first inflation has
denominator $47^4$; clearing it changes the offset.

[[theory/g0_cycles/unit_support/L7855_monotone_rematching_obstruction/_index|The strict product comparison]]
proves that even arbitrary rematching cannot close a proper componentwise
descent with the same edge count and total exponent. The count route can use
nonclosing descendants, but it still lacks a source-specific lower bound on
their number. No known premise forces nontrivial Pell indices on every
hypothetical ordinary source. Operations changing the exponent total are
outside this obstruction and have no supplied construction here.

## Distribution is not a full field norm

The identity $\prod_{j=0}^2u_{9,t+3j}=u_{3,t}$ is a partial product.
For the trivial source, put

\[
 L_9=\mathbb Q(\zeta_9,2^{1/9},3^{1/9}),\qquad
 L_3=\mathbb Q(\zeta_3,2^{1/3},3^{1/3}).
\]

The independent-rotation proof in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/radical_rank|the rank analysis]]
gives degrees $486$ and $18$, so the relative degree is $27$.
Its automorphisms are indexed by $s,a,b$ modulo three, sending
$\zeta_9$ to $\zeta_9^{1+3s}$ and the two prime radicals to
$\zeta_9^{3a}2^{1/9},\zeta_9^{3b}3^{1/9}$. On
$u_{9,0}=2^{2/9}-3^{1/9}$ the relative phases $0,3,6$ occur nine times
each, and the product of scalar roots of unity is one. Hence

\[
 N_{L_9/L_3}(u_{9,0})=u_{3,0}^{9}.
\]

The generated factor subgroup has only the product relation at level three,
so its ninth-power subgroup is proper. In the smaller ratio fields
$\mathbb Q(\zeta_m,(B/A)^{1/m})$, the analogous full norms give cubes
of the level-three ratios. Neither calculation computes the norm image of the
full unit group.

## Necessary conditions for full-unit norms

Let $S$ be the rational radical support and
$L_m=\mathbb Q(\zeta_m,p^{1/m}:p\in S)$. Take $p\in S$ with
$p\equiv2\pmod3$ and $v_3(p^2-1)=1$. Every rational $p$-adic unit
has a unique cube root and ninth root in $\mathbb Q_p$, by bijectivity of
these powers modulo $p$ and Hensel lifting. At level three the radical of $p$
adds ramification degree three, and adjoining $\zeta_3$ gives residue field
$\mathbb F_{p^2}$. At level nine the ramification degree is nine, while
adjoining $\zeta_9$ is unramified. The relative tame ramification index is
therefore three. For a unit norm the inertia product cubes its residue, and
the remaining residue-field norm preserves being a cube. This gives a
necessary condition for the **full** unit norm image, without a unit basis.

Keep the literal orientation $A_i=\mu n_i$, $B_i=2^{a_i}n_{i+1}$,
$B_i-A_i=c$. Put $e_i=(B_i^{1/3}-A_i^{1/3})/
(B_i^{1/3}-\zeta_3 A_i^{1/3})$ and $P=\prod_i e_i$.
At a residue prime define $\chi(e)$ by
$e^{(p^2-1)/3}=\zeta_3^{\chi(e)}$. At $p=2$, both signs of the
ordinary controls have odd $A_i$, even $B_i$, so $e_i=\zeta_3^{-1}$
in the residue field and $\chi_2(P)=-k$ modulo three. Thus $P$ is not
a full unit norm on T1,M5,M17. This refutes a closure-and-unit-offset premise
that includes those cycles, not a nontrivial-positive-source-specific premise.

The $p=2$ condition forces the first torsion repair $\zeta_3^kP$ modulo
cubes. Further ramified-support obstructions are: R47/Q47 at $p=5$,
character one; M5 at $p=5$, character two; M17 at $p=5$, character one;
F13 at $p=11$, character two; F1 at $p=5$, character one. No obstruction
in the tested tame rows decides the twist on T1 or F17. The wild prime three
and other possible conditions are not supplied. Rows at primes outside $S$
are explicitly marked in the data; their nonzero characters are **not** norm
obstructions.

Ordering both entries as big/small creates an apparent sign difference at
$2$, but the literal orientation removes it. With $u_j=B^{1/3}-\zeta^jA^{1/3}$,
$e_0=u_0/u_1$ and $e_1=u_1/u_2$, swapping $A,B$ sends $e_0$ to
$\zeta^{-1}e_0e_1$. Since $e_1/e_0=u_1^3/c$ and $c=\pm1$ is a cube,
the swapped class modulo cubes is $\zeta^{-1}e_0^{-1}$. An unmarked unit
group loses that orientation distinction.

The common radical automorphism $\sigma$ rotating $\mu^{1/3}$ and fixing
the state primes gives $P=U/\sigma U$, for $U=\prod_i u_{i,0}$, and
$P\sigma(P)\sigma^2(P)=1$. This holds without successor linking. It is
a norm-one relation in a different subextension, not membership in the next
tower's unit-norm image; T1 separates these assertions. Nor can an automorphism
fixing rational numbers rotate distinct rational state radicals: cubing
$\sigma(n_i^{1/3})=n_{i+1}^{1/3}$ would force $n_i=n_{i+1}$.

## A pointwise residue potential does not supply the missing norm

At $p=5$, consider a proposed identity

\[
 \chi_5(e(n))=F(n_{\rm next})-F(n)+aC+D
\]

on all ordinary edges with both endpoint residues nonzero, where $F$ takes
values in $\mathbb F_3$. For any fixed allowed residue of $n$, every
positive exponent $a$ occurs on actual positive odd inputs prime to three,
by the Chinese remainder theorem. Varying $a$ forces
$F(2x)-F(x)=C$ on $\mathbb F_5^*$. Since $2$ has order four, $C=0$
and $F$ is constant. But the exact characters at residues $n=1,2,4$
are respectively $0,1,2$. This disproves the potential, even with the constant
torsion correction. Twelve retained ordinary witnesses cover each of those
residues and $a=1,2,3,4$. A global positive-unit-specific cycle norm statement
remains unknown; this local repair does not provide it.

## Quadratic signs retain no sign separation after normalization

For unit offset $c=\pm1$, put $v_i=\sqrt{B_i}+\sqrt{A_i}$,
$V=\prod_i v_i$, $N=\prod_i n_i$ and $W=V/\sqrt N$.
Each $v_i$ is a unit with inverse $(\sqrt{B_i}-\sqrt{A_i})/c$.
Fixing $\sqrt2,\sqrt\mu$, change state-root signs by $s_i$ whenever
allowed by the actual square-class relations. The sign of $v_i$ is
$s_{i+1}$ for $c>0$ and $s_i$ for $c<0$, determined by its larger
summand. In either case the sign of $V$ is $\prod_i s_i$, so $W$
is positive under every allowed embedding. This signature consumer cannot
distinguish the two signs.

The formal average over all $2^k$ sign assignments is
$2^{E/2}+\mu^{k/2}$: expanding $V$ by choosing the $A$-summand on a
subset $I$, its normalized sign character at vertex $i$ is
$1_I(i)-1_I(i-1)$ modulo two. Only the empty and full subsets survive.
This is a field-embedding average only when the sign assignments are
independent. Moreover $V$ is a unit and $W$ has negative valuation at every
prime above a divisor of $N$ when $N>1$, so normalization loses integrality.
All formal assignments on the six integer controls were checked, including
the $128$ assignments on M17.

## Cubic chords and overlap

For rational cubes $X,Y$ of helix vertices, integral outside
$S=\{2,\mu\}$, a noncube ratio $X/Y$ gives three relative radical phases.
Their difference product is $X-Y$ up to a root of unity. Hence the difference
is an $S$-unit exactly when $X-Y$ is an $S$-unit, using integrality outside
$S$ for the reverse direction. If $X/Y=r^3$ rationally, the relevant cube
is instead $Y(r-1)^3$. That exceptional case cannot be discarded.

For all phase pairs and windings $-3$ through $3$, the rational, cleared,
negative-offset and multiplier-$5$ controls have no extra nonadjacent chords
in this screen. T1 has extra chords at windings $\pm3$, with cubes $-1/9$
and $3/64$ in the retained orientation. Thus a universal no-extra-chord
assertion is false. No source-forced large clique or forbidden residue
configuration has been constructed; the finite test is not an all-winding
theorem.

Iterating actual adjacent equations gives the overlap identity

\[
 2^{a_i+\cdots+a_{i+j-1}}n_{i+j}-3^j n_i
 =\sum_{t=0}^{j-1}3^{j-1-t}2^{a_i+\cdots+a_{i+t-1}}.
\]

The common divisor of the endpoint integers divides the right side; offset
$q$ multiplies the right side by $q$. This does not by itself prove a rank
lower bound. The list $5,7,25,49$ has cyclic adjacent coprimality and rank
two; it is not a Collatz cycle or a model of all overlap identities.

The exact primitive-word census takes lengths one through seven and the two
least totals $E$ with $2^E>3^k$, identifying rotations. Of $304$ words,
$302$ at lengths two through seven have rank $k+3$ for generators
$2,3,q,n_1,\ldots,n_k$. The two one-state words have ranks two and three.
Only word $(2)$ has $q=1$. This sample implies no general support budget
for a hypothetical nontrivial ordinary cycle. The single-pair height template
also retains an unknown state ratio in its own height, without an opposing
bound. No height or overlap consumer closes the quantitative gap.
