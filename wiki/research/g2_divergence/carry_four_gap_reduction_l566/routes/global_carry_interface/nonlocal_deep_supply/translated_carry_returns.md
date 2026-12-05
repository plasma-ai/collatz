---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/translated_carry_returns
desc: |
  Exact integer carry returns exclude the slow coded word despite its
  literal matching clocks. Quadratic labels defeat pair returns, but
  higher differences and padding exclude the displayed monomial codes
  even with a varying degree.
  Forcing a nonresonant return on the actual orbit remains open.
tags: []
sources: []
created: 2026-10-21T15:26:45Z
updated: 2026-12-05T07:02:38Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/translated_carry_returns

This is an author-level attempt by Plasma AI at the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP forcing link]]. It retains the same positive orbit and uses actual
integer differences, including when its compared parity words differ.
It is not another source-window floor, and no DEEP conclusion is claimed.

## Operation, implication and deciding test

Let two actual intervals start at u<v on the one fixed positive orbit.
Partition each into m blocks of length A, each of weight K. Let their
literal carries be c_i and c'_i. The proposed operation uses a return
for which c'_i-c_i is one fixed integer Delta for 0<=i<m. Write
z_i=x_(v+iA)-x_(u+iA) and delta=2^A-3^K. Then

\[
 2^A z_{i+1}=3^K z_i+\Delta,
 \qquad
 2^{mA}(\delta z_m-\Delta)
       =3^{mK}(\delta z_0-\Delta).
\]

All endpoints are actual integers. For K>=1, delta is odd, so
2^(mA) divides delta z_0-Delta. If the latter is nonzero, its absolute
value is at least 2^(mA). Combining this with the fixed-orbit value
envelope from L926 would exclude returns whose length outruns their
actual endpoint heights and coefficient sizes. Zero is a separate
resonance that needs exclusion; it is not removed by Div alone.

The intended supplier is a common-cofinal family of these nonlocal
returns with unbounded arithmetic surplus. It would contradict the
integer orbit directly, including the absence of mechanical inventory.
The first deciding test applies the exact operation to the coded
slow-depth word in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/drift_records|the
drift-record test]], which defeats every literal matching-height clock.
The further, essential test is whether the Div/H2/global-NT data force
the translated carries on one actual orbit. Excluding only this coded
word would not establish that supplier.

Div makes actual values distinct; H2 permits starting beyond cofinal
shallow checkpoints; global NT supplies the drift scale. Full integer
evolution supplies every branch, carry and divisibility assertion.
None of these observations pays the translated-return occurrence debt.
The following derivations test that debt rather than assuming it.

## Exact integer law for several actual intervals

The two-interval identity extends without changing the map. Let A,m,s
be positive integers. Fix actual starting times u_1,...,u_s,
integer coefficients a_1,...,a_s, and m
blocks on each interval, with the SAME length A and weight K>=1 in
every block. The intervals may overlap. Let c_(j,i) be their actual
carries. Suppose

\[
 \sum_{j=1}^s a_jc_{j,i}=\Delta\quad(0\le i<m).
                                                               \tag{1}
\]

Put P=3^K, Q=2^A, delta=Q-P, and Z_i=sum_j a_j x_(u_j+iA).
Exact composition gives Q Z_(i+1)=P Z_i+Delta, hence

\[
 R_i=\delta Z_i-\Delta,\qquad Q R_{i+1}=P R_i,
 \qquad 2^{mA}\mid R_0.                              \tag{2}
\]

Indeed Q^m R_m=P^m R_0 and gcd(P,Q)=1. If delta does not divide
Delta, then R_0 is nonzero for every integer Z_0. More generally
nonvanishing must be established separately; distinct actual values
do not prevent a linear combination from vanishing or resonating.

For R_0 nonzero, put L=sum_j |a_j| and X=max_j x_(u_j). Then

\[
 2^{mA}\le |R_0|\le |\delta|L X+|\Delta|.             \tag{3}
\]

This is a consequence of actual integer evolution, not a statement
about independently assigned residues. It is compatible with the
endpoint substitution in the existing carry-collapse identity: the
new input is the constant relation (1), whose existence that identity
does not prove. No cycle-exclusion instrument is asserted here.

On the fixed divergent orbit,
[[theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926's
value-tail bound, at author tier 0]], gives
x_t<=C_0 2^(S_t), with S_t=O_t log_2(3)-t and one C_0 depending
on n. Thus a common-cofinal family satisfying (1), R_0 nonzero, and

\[
 mA-\log_2\left(|\delta|L2^{\max_j S_{u_j}}+|\Delta|\right)
       \longrightarrow+\infty                              \tag{4}
\]

would contradict (3). The starts and coefficients belong to the same
family as (1)--(3); common cofinality means min_j u_j tends to infinity.
This conditional consumer permits nonmechanical
words and would also cover absent mechanical inventory. It is not
L887 with a changed source, shift or physical address. L926's
qualitative Garcia--Tal dependence and the standing of Heppner's theorem
behind it, read in print with its proof not independently verified,
remain attached to this use; the finite-word arguments below are
elementary and do not require that source.

## The original slow code has a nonperiodic arithmetic return

Use precisely the slow coded blocks W_j of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/drift_records|drift-record
test]]. Their tiles are A_0=11101110 and A_1=11110110. A tile has
length eight and weight six; its carries are 817 and 745. For indices
of binary length h, every block has

\[
 K_h=7h+18,\quad A_h=\lfloor K_h\log_2(3)\rfloor,
 \quad q=2^{h-2},\quad j_0=2q.                        \tag{5}
\]

For 0<=i<q, the binary labels of j_0+i and j_0+q+i differ only
in their second bit, from zero to one. At physical positions 27,28
of the block this replaces 01 by 10. For those two letters the
carry decreases by one; the preceding positions supply 2^27 and
the following odd letters supply 3^(K_h-22). Consequently

\[
 c(W_{j_0+q+i})-c(W_{j_0+i})
       =-2^{27}3^{7h-4}=:\Delta_h                 \quad(0\le i<q).
                                                               \tag{6}
\]

These are different words, not matching factors. If one positive
integer realizes all blocks through index 2^h-1, its two actual
intervals therefore satisfy (1) for m=q. The integer
delta_h=2^(A_h)-3^(K_h) is coprime to six and has absolute value
greater than one. To check the latter, 3^K-2^A=1 with A,K>=3 is
impossible: for odd K it is 3 modulo 8; for even K the two factors
3^(K/2)-1 and 3^(K/2)+1 would be powers of two differing by two,
forcing K=2. Since Delta_h is a signed {2,3}-unit, resonance is
impossible. This is a direct nonvanishing proof, not an appeal to Div.

There is a uniform elementary bound on each complete block's affine
additive term. Put rho=729/256 and D=19/11. Both tiles send a
positive x to at most rho(x+D)-D. A padding of p tiles therefore
sends it to at most rho^p(x+D)-D. Following the padding by d ones
and e zeros gives total multiplier lambda in (1,2), and additive
term at most

\[
 \lambda D+(1-D)(3/2)^d2^{-e}-2^{-e}<2D<4.             \tag{7}
\]

Every actual block boundary p_j consequently satisfies
x_(p_j)+4<=2^(j-1)(n+4). Also |delta_h|,|Delta_h|<2^(A_h+1).
For the two intervals of (6), positivity bounds their initial
difference by the larger value, at most 2^(3q-1)(n+4).
Equations (2)--(3) give the necessary finite-seed bound

\[
 n+5>2^{(q-1)A_h-3q}.                                \tag{8}
\]

Its exponent tends to infinity. Thus the entire original coded
word has no realization by ONE positive integer. Its bounded
literal power and equal-factor clocks do not capture all integer
constraints. Finite positive completions still exist and satisfy
(8); their starting integers vary. No divergent orbit has been
constructed or excluded by treating those completions as a limit.

## Pair-return forcing fails for quadratic labels

The success of (6) uses the label's linear dependence on the binary
digits. Test whether the word conditions themselves force that
structure. For a binary label b=(b_1,...,b_h), b_1=1, encode all
coordinates b_i and b_i b_j for i<j, in that order, with lexicographic
order within each degree. Let l=h(h+1)/2 be the code length. Replace
the h code tiles in W_j by these l tiles. More generally, the next
section uses all nonempty monomials of degree at most a fixed d,
with code length l=sum_(r=1)^d binomial(h,r).

Choose epsilon_h in {0,1} so that

\[
 K_h=7l+18+\epsilon_h,\qquad
 \{K_h\log_2(3)\}\ge\frac14.                         \tag{9}
\]

Such a choice exists: the two fractional parts differ by
log_2(3)-1 modulo one, and both that number and its complement
exceed 1/4. The comparisons 3^4>2^5 and 3^4<2^7 certify these
two inequalities. Choose zero when it works, otherwise one. This
choice is determined exactly by comparing 3^(4K_h) with
2^(4 floor(K_h log_2(3))+1).

The new block is two A_0 tiles, its l code tiles, then l+6+epsilon_h
ones and enough zeros to make its length A_h=floor(K_h log_2(3)).
Every block has drift in [1/4,1) and nonnegative prefix drift.
Its terminal zero-run has length at least eight. The block starts
have depth three and are whole-future word-pd: other padding depths
are at most four and a depth-four point is at least two steps later;
the marker has depth at most l+7 and begins at distance 8l+16.
For any later marker the same within-block distance alone already
bounds its pd score by nine. Scores decrease through a one-run and
are zero in depth at zero letters.

For each fixed d, block lengths are O((log j)^d). Thus these words
have unbounded depths, global word-NT, and S_t/t tending to zero.
The last assertion follows from (j-1)/4<=S_(p_j)<j and the
increasing block lengths; internal drift is O((log j)^d). Every
length-24 factor contains 111 or 00, so growing eligible mechanical
inventory is absent. Two consecutive complete markers identify
the later block: the intervening padding length identifies h, and
the singleton code coordinates identify j. The same marker argument
as in drift_records
bounds every equal-factor length starting in block j by
O((log j)^d). Hence one constant satisfies all its literal
power-height and nonconsecutive matching clocks. These are infinite
word assertions, not integer realizations.

For quadratic labels, even the additional *aligned pair-return*
operation is absent for m>=2. Here aligned means that every block
is one complete displayed block of the same level h; there is no
claim about all possible physical subdivisions. Changing code digit
t from zero to one changes the carry by

\[
 w_t=-2^{19+8t}3^{K_h-16-6t},\qquad 0\le t<l.         \tag{10}
\]

The carries are an affine function of the code digits. A relation
sum_t e_t w_t=0 with e_t in {-2,-1,0,1,2} forces every e_t=0:
at the first nonzero coefficient, the 2-adic valuation is at most
19+8t+1, strictly less than every later summand's valuation.
Thus equality of two carry differences implies equality of the
coordinatewise code differences.

Those code differences determine their ordered pair of distinct
labels. A differing singleton coordinate determines both bits
there. At any equal coordinate, its product with that differing
coordinate determines their common bit. This recovers every bit
of both labels. Distinct ordered pairs therefore have distinct
carry differences. The pairs (j+i,k+i) for different i cannot
have constant difference. Increasing h also strictly increases K_h,
so different levels do not supply equal-slope aligned blocks.

**First post-mortem.** The pair law (2) is valid and excludes the
original coded model. The proposed occurrence inference from the
word and matching-clock data fails: the quadratic code retains
those data but has no aligned pair-return of two blocks. This is
not an integer-orbit counterexample and does not exclude arbitrary
unaligned returns. It shows exactly why the particular dyadic
supplier was using more structure than H2 and drift. The next
attempt keeps the integer law and uses higher differences rather
than demanding a pair return.

## Higher differences give a distinct nonperiodic replacement

Fix a degree d>=1. At a level h>=d+1, use all nonempty binary
monomials of degree at most d as above. Set

\[
 q=2^{h-d-1},\qquad j_s=2^{h-1}+s q
       \quad(0\le s<2^d),\qquad
 a_s=(-1)^{d-|s|_1}.                                  \tag{11}
\]

The 2^d intervals each contain q consecutive blocks. Their labels
vary all assignments to bits 2,...,d+1, while their lower bits
traverse the same i=0,...,q-1. The alternating d-th difference
of a monomial is zero unless it contains all the selected bits.
Among monomials of degree at most d there is exactly one such
monomial: their product. Its alternating difference is one.
The constant carry term cancels. If t_* is the code coordinate
of that product, then, for every i,

\[
 \sum_{s=0}^{2^d-1}a_s c(W_{j_s+i})=w_{t_*}.           \tag{12}
\]

The right side is the signed {2,3}-unit (10), so delta_h does
not divide it. The general law (2) is nonresonant. In particular
four actual intervals exclude the quadratic word that defeats
all aligned pair returns; eight intervals work for cubic labels.
This is an operation on actual simultaneous intervals whenever a
positive integer is proposed to realize the word.

The additive estimate (7) holds for these blocks too. Put
j_*=2^h-q, the latest interval start. Each start value is below
2^(j_*-1)(n+4), the coefficient norm is 2^d, and |w_(t_*)|<3^K_h.
The latter follows from 2^19<3^16 and 2^8<3^6 in (10).
One convenient weaker form of the resulting seed bound is

\[
 n+5>2^{(q-1)A_h-j_*-d}.                              \tag{13}
\]

For every FIXED d its exponent tends to infinity: A_h grows as
a positive multiple of h^d, whereas 2^h=2^(d+1)q. Thus no positive
integer realizes the entire fixed-degree monomial-coded word.
This includes the quadratic repair, although it satisfies all the
word and literal-clock conditions just proved. Positive finite
completions, with genuine whole-future pd checkpoints, are supplied
by [[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829's
positive completion, author tier 0]], and obey (13). They provide
no compactness passage to one integer.

### Allowing the degree to vary

For these precise word templates, the degree need not remain fixed.
Choose any integer d_h in [1,h] separately at each level, and use
the corresponding code and marker choice. The block-additive bound
(7) is independent of those choices. It still gives
x_(p_j)+4<=2^(j-1)(n+4) on every proposed positive realization.

First suppose d=d_h<=h-2. Put B=2^(d+1), so q=2^h/B>=2.
There are at least B-1 code coordinates: take the nonempty subsets
of a chosen d+1 coordinates of size at most d, and one singleton
outside them. Since log_2(3)>3/2, A_h>=10l>=7B. The exponent
E in (13) therefore satisfies

\[
 E\ge B(6q-7)+q-d
       \ge 2^{h+1}+4-h.                              \tag{13a}
\]

Here 6q-7>=2q for q>=2, and q-d>=4-h. This is uniform over
the entire range 1<=d<=h-2, including growing degrees. It uses
the exact nonresonant carry difference (12).

At d_h=h-1, the comparison q=1 gives no useful bound; d_h=h
lies outside the range of (11). Both cases use a different actual
interval. The first label in the level is
100...0, so its code begins with one and all remaining code bits
are zero. Its padding is exactly A_0 A_0 A_1 A_0^(l-1).
At time v=p_(2^(h-1))+24 there are 2(l-1) consecutive copies
of 1110. Their actual integrality, with period defect -11 and
carry 19, gives

\[
 2^{8(l-1)}\le11x_v+19.
\]

The first three tiles give x_v+4<=rho^3(x_(p_j)+4), with
rho=729/256 and rho^3<32. Hence

\[
 n+4>2^{8(l-1)-2^{h-1}-8}
       \ge 2^{15\,2^{h-1}-32}.                       \tag{13b}
\]

The last inequality uses l>=2^h-2. This is a fixed-seed
padding comparison, not a limit of varying completions. Combining
(13a)--(13b), every positive seed realizing the prefix through
complete level h, for any choices of earlier degrees, satisfies
for h>=3

\[
 n+5>2^{\,2^{h+1}-h}.                               \tag{13c}
\]

Thus no ONE positive integer realizes any infinite word in this
displayed family, even when the degree varies arbitrarily with h.
The finite-degree word and matching-clock properties above remain
at their stated scope; no literal-clock bound is asserted for
every variable-degree word. In particular, the large padding in
(13b) is exactly why those extreme codes do not evade that clock.

**Second post-mortem.** Higher differences repair the demonstrated
pair-return failure. Their apparent growing-degree gap is also
repaired within these templates: (13a) is uniform, and (13b)
handles the cases where a single-block derivative loses its gain.
The unresolved supplier is the occurrence of the physical code,
or a different nonresonant carry array with enough height surplus,
on the target orbit. No such occurrence follows from the tests.
A polynomial representation of an arbitrary finite truth table
does not replace its actual words by these monomial tiles; its
coefficients need not be the signed units (10), and the required
nonresonance and physical alignment are not preserved. Computing
an orbit from its seed supplies none of that structure. These
family exclusions do not classify all absent-inventory schedules.

## Testing linear algebra as an occurrence supplier

A further attempt replaces a label structure by solving for the
coefficients directly. Given s actual equal-slope intervals of m
blocks, form the integer matrix

\[
 D_{i,j}=c_{j,i}-c_{j,0}\quad(1\le i<m).
                                                               \tag{14}
\]

Any integer vector a in its kernel supplies (1), with
Delta=sum_j a_j c_(j,0). Having s>m-1 guarantees a nonzero
kernel vector. It guarantees neither R_0 nonzero nor the bound
on sum |a_j| needed in (4).

The failure of nonvanishing occurs on the actual retained mechanical
controls, without a hypothetical parity stream. In an actual power
w^r, let P=3^K, Q=2^A, c=c_w and compare adjacent copies with
coefficients (P,-Q). For every available block,

\[
 Z_i=P x_{u+iA}-Q x_{u+(i+1)A}=-c,\qquad
 \Delta=(P-Q)c=-\delta c,\qquad R_i=0.                 \tag{15}
\]

This holds even when the original signed lift is nonzero and all
the displayed orbit values are distinct. Div would prohibit an
actual repeated value, not this affine relation. With coefficients
(1,-1) on the same two intervals the residual is nonzero when the
old lift is nonzero; its divisibility is paid by the actual large
endpoint values. The controls therefore distinguish a zero
certificate from a small nonzero one rather than treating either
as a contradiction.

More generally the kernel of (14) may contain a sublattice of
resonant vectors satisfying delta sum_j a_j x_(u_j)=Delta.
Dimension counting or finding a small vector does not show that
the selected vector leaves that sublattice. A sufficient structural
test is delta not dividing Delta; obtaining such a vector with
small coefficients is additional arithmetic. If (14) has rank k,
cofactor vectors on k+1 columns have coefficient norm at most
(k+1)! (2H_c)^k when carries have absolute value at most H_c.
Such vectors span its rational kernel. If the residual functional
a -> delta sum_j a_j x_(u_j)-sum_j a_j c_(j,0) is nonzero on that
kernel, one of these vectors has a nonzero residual. It must obey

\[
 2^{mA}\le (k+1)!(2H_c)^k\bigl(|\delta|X+H_c\bigr).  \tag{16}
\]

For completeness, choose k independent rows and columns. Appending
each other column and taking its signed maximal minors gives the
spanning vectors, and expansion bounds each minor by k!(2H_c)^k.
All other rows are linear combinations of the selected rows.
Equation (16) then follows from (3), including |Delta|<=L H_c.

Even when H_c and |delta| are only of order 2^A, the full-rank
case k=m-1 already costs 2^(mA) before endpoint height is paid.
It supplies no inequality (4). Rank substantially below m could
help, provided the residual functional does not vanish on the
kernel. Neither property is supplied by dimension counting.
This is a limitation of the general estimate, not a lower bound
on all certificates.

**Third post-mortem.** Linear algebra constructs formal carry
relations, but its proposed automatic small nonzero certificate
does not follow. The actual resonance (15) defeats the inference
from a nonzero coefficient vector to a nonzero arithmetic residual.
The generic determinant estimate also leaves no useful height
surplus. Reopening requires a quantitative theorem on the actual
carry matrix that produces a nonresonant vector below the bound
in (4), or a different operation. More intervals, without those
two estimates, are not a repair. No such theorem is held here.

## Contribution, controls and exact remaining link

The exact nonperiodic law (1)--(4) and the monomial-family exclusions
are proved here at author standing. They expose additional
full-integer constraints beyond every literal matching-height
clock in the prior coded test. No general DEEP event supplier
or easier sufficient premise has been proved. In particular no
hard common-cofinal event-supply link is closed.

The local evidence reconstructs the original code, its quadratic
and higher-degree variants, positive finite completions, actual
carry relations and the finite-seed bounds. It checks all 33
positive 11010 controls, all six signed mechanical parents, and
L886's A=1054, K=665, r=3, H=131, C=1 example at its exact
range. That example has an old lift larger than one. Equation (15)
does not supply any new bounded-lift event in its forbidden halo.
The compared intervals keep their actual signs, source carries
and physical positions. The finite checks certify neither a
source constant nor a divergent orbit.

There are now three explicit remaining alternatives. The original
mechanical route still needs actual common-cofinal growing eligible
events and one lift ceiling; L887 consumes only fixed-repetition
subsequences, leaving unbounded repetition and arbitrary sparsity.
The guaranteed-run route of L926 still needs small primitive cores
and polynomial primitive height on the SAME cofinal pair family.
The nonperiodic replacement needs actual arrays satisfying (1),
nonresonance, and the surplus (4) on the SAME cofinal set. No
selection theorem for the last alternative is asserted. This
debt is not claimed easier merely because it has a matrix form.
The examples identify what new algebra would be sufficient and
why the tested suppliers do not establish it.

Absent inventory, no common lift ceiling, positive lower growth,
unbounded repetition and sparsity all remain. No source-window
estimate is extended, no pending outside claim is consumed, and
no SAT, CT, CARRY or whole-L528 conclusion is asserted.
