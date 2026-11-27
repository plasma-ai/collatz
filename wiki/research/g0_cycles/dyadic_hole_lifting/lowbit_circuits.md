---
name: research/g0_cycles/dyadic_hole_lifting/lowbit_circuits
desc: "Canonical lowbit circuits, their exact identities and finite certificates, and the refutation of global selection by sparse rational cycles."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-27T02:21:20Z
---

# research/g0_cycles/dyadic_hole_lifting/lowbit_circuits

***

The [[research/g0_cycles/dyadic_hole_lifting/_index|literal hole-return reduction]]
leaves a uniform integer-source exclusion. This page develops a
sufficient global arithmetic supplier without restricting the return
alphabet, assuming rank rotation, or removing noncoprime cells, and
records why it fails. The supplier,
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|L2289]], is
refuted by explicit closed rational cycles whose states are sparse near
their minimum. These cycles admit four-point certificates in the same
kernel, so the refutation does not extend to every larger family.
The exact identities and finite facts below do not supply a uniform
selection theorem for that repair.

## Canonical family and integrality

Take a primitive positive rational 3x+1 odd cycle with min x_i>1. Set
H=max floor(log_2 x_i), t_i=H-floor(log_2 x_i), l_i=2^t_i and u_i=l_i*x_i.
Thus all u_i lie in one dyadic annulus and all x_i have odd numerator
and odd denominator. In an ordinary integer orbit l_i is the literal
lowbit of u_i. No independent heights or congruence edges are introduced.

For each unordered triple, sort by u and divide
(l_j-l_k,l_k-l_i,l_i-l_j) by its gcd. These are primitive integer
coefficients c that annihilate constants and lowbits. If all heights
coincide, use the explicit fallback (1,-2,1) in that numerical order.
The canonical value is Z=sum(c_i*u_i). Its odd-coordinate coefficients
b_i=c_i*l_i sum to zero; their gcd is a power of two, which can be
removed without changing the norm.

For nonzero rational z define N(z)=|z|*|z|_2*|z|_3. Strip all powers of
two and three from its reduced numerator and denominator to calculate
this exactly. A nonzero ordinary integer has N>=1. Hence 0<N(Z)<1
excludes simultaneous ordinary integrality. A zero value is neither a
certificate nor a positive lower bound. When a common denominator D is
prime to six, N(Z)=strip23(sum(c_i*U_i))/D for u_i=U_i/D, whether or not
the numerator shares factors with D. For general affine controls the
reduced-fraction definition remains the safe formula.

The proposed selector says that every such primitive rational word
has either an odd-coordinate pair difference or a canonical circuit
with nonzero norm below one. It would have implied L526, since a
nontrivial positive integer cycle cannot contain one. It is false, as
shown in the section on sparse cycles below; the counterexamples are
rational and do not touch the integer target.

## Finite selection and nonvanishing

[[theory/g0_cycles/L2286_nonlocal_lowbit_certificates/_index|L2286]] gives
exact certificates on three held 306-step words, each of which passes
every full pair test. The odd-coordinate combinations are
2*x_189-3*x_197+x_194 for seed_2,
-x_270+21*x_262-20*x_257 for L2171, and
-7*x_144+31*x_204-24*x_171 for the L1057 input. Their respective norms
are strictly below 1/1000, 1/3 and 1/1000. These are finite successes;
neither their existence nor a count of successful triples proves selection.

A targeted deformation test swaps the 48 unequal adjacent exponent pairs
nearest the L2171 orbit minimum, ordered by cyclic distance and then index.
All words remain primitive at K=306,E=485 with minimum above one. Of these,
45 pass all full-pair tests; each has a checked canonical triple of norm
below one. The other three have an exact pair certificate. The retained
asset `evidence/assets/circuit_deformations.json` contains only the swap
positions and certificate triples; the checker reconstructs each orbit
and recomputes every pair decision. This finite perturbation test supplies
no uniform selector, but avoids treating a successful base word as stable
without testing its neighboring exponent words.

There is a limited uniform nonvanishing fact. For a primitive positive
3x+1 rational cycle with min x_i>1 and K>=5, at least one canonical
circuit is nonzero. Here is an elementary proof. A normalized row has

\[
 2^{d_i}u_{i+1}=3u_i+l_i,
 \quad d_i\in\{1,2\},\quad t_{i+1}-t_i=a_i-d_i\ge-1.
\]

If all K heights were distinct, their range would be at least K-1.
Traversing back down needs at least K-1 steps, each of size one. Thus
there would be exactly one upward jump of size K-1 and K-1 downward
steps, the latter with a=1,d=2. Since
2^E=product(3+1/x_i)<4^K, the upward row has d=1,a=K. The word is a
rotation of (1^(K-1),K), whose minimum is

\[
 \frac{3^K-2^K}{2^{2K-1}-3^K}<1\qquad(K\ge5),
\]

using 2*3^K<2^(2K-1). This contradicts the assumed minimum. Therefore
some height repeats. If another height occurs, use two states at the
repeated height and one at the other height; their circuit is a nonzero
pair difference up to sign. If all heights agree, take four increasing
u-values: the fallback circuits on the first two and respectively the
third or fourth cannot both vanish. This proves existence of a nonzero
circuit, with no upper bound on its norm. It gives no justification for
treating every circuit as nonzero.

## Exact exchange and the failure of descent

Use the oriented raw determinant

\[
 \Delta_{ijk}=(l_j-l_k)u_i+(l_k-l_i)u_j+(l_i-l_j)u_k.
\]

For s=i+1 the literal rows give
2^d_i*u_s=3u_i+l_i and l_s=2^(a_i-d_i)*l_i. Substitution yields

\[
 2^{d_i}\Delta_{sjk}-3\Delta_{ijk}
 =l_i\big[(3-2^{a_i})(u_j-u_k)+(l_j-l_k)\big]
 +(2^{d_i}-3)(l_ku_j-l_ju_k).
\]

For an anchor line u=alpha*l+beta and residual
r_i=u_i-alpha*l_i-beta, the same identity becomes

\[
 2^{d_i}r_s-3r_i
 =[1+(3-2^{a_i})\alpha]l_i+(3-2^{d_i})\beta.
\]

Neither extra term has a uniform sign. Also, for ordered heights
a<=b<=c, not all equal, the raw coefficient gcd is

\[
 g=2^a\big(2^{\gcd(b-a,c-a)}-1\big).
\]

This follows from the Euclidean algorithm on the exponents in
gcd(2^(b-a)-1,2^(c-a)-1). Its odd factor need not be a power of three,
so primitive reduction cannot be discarded as multiplication by a
two-prime unit. If all transported exponents and normalizations agree,
the circuit norm is merely preserved; mixed rows introduce the terms
above and can substantially increase it.

[[theory/g0_cycles/L2287_proper_support_exchange_trap/_index|L2287]]
settles a stronger repair than successor transport. The L2171 triangle
(258,250,247), with heights (28,27,26) and coefficients (1,-3,2), has
norm in (1,5/4), but all 138168 other triangles sharing any of its
vertices have strictly larger norm and nonzero value. Thus neither
arbitrary one-vertex nor two-vertex nonincreasing exchange works, even
with equal-norm plateaus. Every successful triangle is disjoint from
this trap. A different potential or a global nonmonotone argument
remains possible. Extending the neighborhood only up to proper
support does not repair this descent.

Two proposed global anchors fail as well. On L2171 the minimum is at
index 252; all 46360 triangles containing it have norm greater than
2.6887. On the L1057 input, the minimum pair norm is about 1.6497865,
attained at (159,171), (160,172), (161,173), (162,174), (163,175),
(164,176). Every one of the 1824 distinct triangles extending these
pairs has norm at least that same pair minimum. Their pair heights
agree, so a third unequal-height state has zero coefficient and adds
no certificate; the same-height fallback also fails in this example.
The replay verifies exact comparisons, not these decimal descriptions.

## Integer generation is not sparse selection

Suppose at least two heights occur. Since the minimum height is zero
and every downward step is at most one, height one occurs. Choose
anchors p,q with l_p=1,l_q=2 and set, for every other index k,

\[
 Z_k=(2-l_k)u_p+(l_k-1)u_q-u_k.
\]

The anchor minor is one and each displayed vector is primitive.
For every integer vector c with sum(c)=sum(c*l)=0, elimination of its
two anchor coordinates gives

\[
 \sum_i c_i u_i=-\sum_{k\notin\{p,q\}}c_kZ_k.
\]

Hence these K-2 canonical circuits, up to orientation, generate the
whole integer kernel. The case of all equal heights is outside this
argument. For seed_2, L2171 and L1057, their common-denominator
numerator gcds are 4,2,4 respectively. After inverting two and three,
the value ideal is (1/D) Z[1/6] in each case. This gives an integer
combination of small norm; it does not bound its support.

[[theory/g0_cycles/L2291_nonsparse_circuit_certificate/_index|L2291]]
exhibits the missing compression implication on four positive rational
states with literal heights and a common reduced denominator. Every
pair and canonical triangle passes, while the four-point primitive
vector (-6,13,-9,2) gives norm 1/5. These states are explicitly not a
closed orbit. Therefore an orbit-aware compression theorem remains
possible, but a proof based only on the kernel and its value ideal fails.

A related pair-ideal fact makes the same distinction. Write a rational
3x+1 cycle in its common reduced denominator as x_i=n_i/d. If exponents
one and two occur, any odd common divisor G of all n_i-n_j makes the
n_i equal to some n modulo G. The two rows give 2n=3n+d and
4n=3n+d modulo G. Thus n=0 and d=0 modulo G, forcing G=1 because the
fractions are reduced. The pair numerator gcd is a power of two, and
its localized ideal is (1/d) Z[1/6]. The same proof works with offset
-d. On ordinary integer controls d=1 it gives threshold one, not a
strict exclusion. Saturation of a pair or circuit ideal is insufficient.

## Sparse cycles refute bounded selection

[[theory/g0_cycles/L2289_global_lowbit_selector/_refutation|The refutation]]
holds two primitive positive rational cycles with K=306 and exponent
total 485, minimum about 1431 and 1258, and a 476-bit denominator. On
both, every pair and every canonical triangle has norm at least one.
On the second, so does every primitive zero-sum three-term combination
with coefficients in [-3,3], in odd coordinates; the least such norm is
exactly one, at a row relation that holds on every orbit.

Three exact facts explain the construction. First, a norm is
intrinsic to a rational combination z: N(z)<1 means that the 2- and
3-adic valuations of z beat its real size, 2^v_2(z)*3^v_3(z)>|z|. It
does not depend on how large the denominator is. Second, the product
of the rows gives

\[
 \sum_i \log\Big(1+\frac1{3x_i}\Big)=E\log2-K\log3 ,
\]

so near-critical (K,E) forces large states; for (306,485) the right
side is about 0.0010222. Third, local relations certify nothing. A
zero-sum combination of a window of consecutive states that removes
the leading state equals 2^(-k) times an integer, so it is zero or of
norm at least one; for instance a_3=2,a_4=1 give
3x_3-x_4-2x_5=-2. This only rules out combinations whose
leading-state coefficient vanishes. It does not require successful
certificates to use distant states: adjacent states (19,31,49)/5 on
the literal word (1,1,3) already have difference 12/5 of norm 1/5.
The larger-family certificates below also include one supported in a
short cyclic window.

Runs of exponent one are the main local source of such coincidences.
If a_0=...=a_(r-1)=1 and a_r>1, then v_2(x_0+1)=r+1, and each of the r
consecutive pair differences in the run has norm

\[
 \frac{x_0+1}{2^{r+1}\,3^{v_3(x_0+1)}} .
\]

This is below one exactly when x_0+1<2^(r+1)3^(v_3(x_0+1)). The
refuting words climb from the minimum by runs whose length grows with
the height, separated by single twos, then descend by exponents three
to six. The orbit thus has about two states per binade near its
bottom. Repeated windows in a word also give high common valuations,
since states with equal future exponent sums or equal pasts agree
modulo the corresponding powers of two or three. Varied run lengths
keep those windows short.

A heuristic count shows what goes wrong in general. Treat the 2- and
3-adic valuations of a combination of real size t>1 as random. Then the
chance that a nonzero value has norm below one is of order (log t)/t.
A three-term family with bounded coefficients has O(m^3) combinations
supported on m states within a bounded factor of x. If their real
values are also comparable to x and their valuations have the stated
random behavior, the heuristic contribution is of order
m^3(log x)/x. Support s gives m^s instead. Cross-binade cancellation,
small real values, exact zeros and dependent valuations are not
controlled by this estimate; one cannot sum it into a proved bound
for the full family. In exploratory sampling,
dense random words with (K,E)=(41,65) carried many certificates, while
sparse 306-step shapes carried a few, which local exchanges removed.
Those samples are not retained and support nothing beyond the
heuristic, which is not a theorem. The retained counterexamples decide
the stated families only. They do not establish that every fixed
support and height fails on some sparse cycle. A nontrivial integer cycle can
never carry a certificate.

Removing the coefficient bound gives an exact but insufficient ideal
calculation. Write x_i=n_i/d in
lowest common terms and let G' be the gcd of all n_i-n_j. The least
norm of a nonzero zero-sum integer combination is exactly
strip23(G')/d. The
[[research/g0_cycles/dyadic_hole_lifting/affine_lattice|affine-lattice page]]
proves that strip23(G') divides 2^h-1, where h=gcd(a_i-1). So when h=1
and d>1, a certificate of norm 1/d exists, with coefficients obtained
from the gcd itself. That existence uses d>1 and gives no mechanism
that establishes strictness on an integer cycle, where d=1. It does
not preclude a different global theorem forcing a certificate.

## Four-point repair and the nonzero-value obligation

The two refuting words W1 and W2 have the following exact four-point
vectors, with indices in their held temporal order. Each vector c is
primitive and satisfies sum(c)=sum(c*l)=0. Its odd-coordinate vector
b is c*l divided by a power of two, so the two norms agree.

| Word | Indices | Heights | c | b | Strict norm bound |
| --- | --- | --- | --- | --- | --- |
| W1 | (0,1,2,5) | (127,126,126,125) | (3,-7,-2,6) | (6,-7,-2,3) | 3/5 |
| W2 | (0,4,1,10) | (125,124,125,120) | (-14,31,-1,-16) | (-28,31,-2,-1) | 1 |

These are combinations of two canonical vectors, up to orientation, with two shared
anchors. In the displayed coordinate order, W1 uses
P=(0,-1,1,0), R=(1,-3,0,2), with c=-2P+3R. W2 uses
P=(-1,0,1,0), R=(15,-31,0,16), with c=-P-R. Here P is
a degenerate canonical triangle representing a same-height pair;
R is a three-point circuit. Each separate input has norm at least
one on its word. Their combination has a nonzero value of norm
below one. This is a finite first test of a pair-plus-triangle repair,
not uniform selection or a norm-decreasing exchange theorem.

The two words refuting the distinct-small-norm condition also have
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_refutation|bounded
pair-plus-triangle certificates]]: W3 uses
3e_0-4e_2+2e_3-e_5, of norm below 49/50, and W4 uses
17e_1-3e_2-30e_4+16e_9, of norm below 3/40. Their primitive
multiplier directions are (3,-1) and (3,-2), respectively. Hence
neither the single-member refutation nor the distinct-small-norm
refutation settles the global bounded enlargement.

For a same-height pair P and a canonical triangle R sharing exactly
one label, primitive reduction adds no nonunit gain when
0<|p|,|q|<=3. The coefficient of pP+qR at the pair's label outside
R is plus or minus p. Its coefficient gcd therefore divides |p|,
and is a unit in Z[1/6]. Thus the primitive and raw combinations
have the same two-prime norm. A test of this four-label family can
use raw values without overlooking a strict value caused by a
nonunit primitive divisor. This observation supplies no uniform
bound on those raw values.

There are simpler certificates in the larger odd-coordinate family.
On W1, x_17+x_22-x_8-x_16 has norm below 3/4. On W2,

\[
 Z=x_0+x_{305}-x_4-x_5,\qquad
 3Z=2x_1-5x_5+3x_{305},\qquad 0<N(Z)<1/3.
\]

Thus the second word's height-three obstruction does not extend even
to height five. The W2 indices lie within the seven cyclic positions
305,0,...,5. These odd-coordinate examples need not satisfy both
annular kernel equations; the table supplies the genuine kernel
certificates separately. All assertions are replayed by the
[[theory/g0_cycles/L2289_global_lowbit_selector/evidence/_index|refutation evidence]].

A pigeonhole or short-vector repair must also retain nonzero values,
not merely nonzero coefficients. On both words a_0=a_1=1, and

\[
 3x_0-5x_1+2x_2=0.
\]

This follows by subtracting the two rows 2x_1=3x_0+1 and
2x_2=3x_1+1. More generally any two rows with the same exponent
give a zero-sum integer coefficient vector of value zero after their
unit forcing is canceled. Local relations therefore provide a
nontrivial kernel for the value map. Counting coefficient vectors
without controlling this kernel does not force a certificate.
After allowing every zero-sum coefficient vector, the quotient's
least nonzero norm is exactly Q/d from the gcd criterion. Proving
Q<d from the cyclic rows is still missing; the h=1 calculation
does not prove d>1.

## Short combinations do not supply norm descent

[[theory/g0_cycles/L2292_short_circuit_descent_traps/_index|The short-addition traps]]
test the next selection mechanism directly. At a primitive vector C,
allow every primitive reduction of pC+qR, with |p|,|q|<=3 and R a
canonical triangle sharing at least two vertices of supp(C). Zeros
are distinguished from certificates and primitive reduction is performed
before computing the norm.

On W2 the unique minimum canonical triangle has temporal-index vector
C_0=-e_1+9e_7-8e_12. The unique steepest choices, up to overall sign,
are

\[
\begin{aligned}
 C_1&=-3e_1+29e_7-54e_{12}+28e_{16},\\
 C_2&=-3e_1+29e_7+e_9-61e_{12}+34e_{16}.
\end{aligned}
\]

Their norms decrease from about 1.619073 to 1.393989 to 1.020700.
All 42280 nontrivial short-addition presentations at C_2 have nonzero
value and norm at least that of C_1. There is no equal-norm plateau
escape. On W1, C=3e_1+e_2-4e_3 is already a short two-circuit
combination and has norm one, while all 12740 neighboring presentations
have nonzero norm greater than two. These are complete finite
neighborhood checks. They refute this nonincreasing selection rule,
not global four-point existence or a different potential.

There is an explicit nonmonotone escape. On W2 set
D=3e_1-29e_7+4e_9+40e_12-34e_16+16e_25 and
E=9e_1-94e_7+27e_9+120e_12-110e_16+48e_25. Then
D=-(C_2+R_(12,9,25)), E=3D-R_(7,9,16), in canonical increasing-u
order. The first move raises the norm to about 1.591341; the second
gives a nonzero norm below 3/50. Thus a short lookahead survives this
first test. No uniform depth, decrease theorem for a lookahead potential,
or global nonvanishing selection follows from the example.

The quotient-lattice repair has an exact limitation too. A repeated-height
pair and a primitive triangle on four vertices generate the full integer
kernel when at least two heights occur. If their common-denominator
numerators are A,B, its least nonzero norm is strip23(gcd(A,B))/d.
On W2's actual four-state subset (0,1,2,4), that minimum is 1/d,
yet all sixteen primitive multiplier directions of height at most three
have nonzero norm greater than 27. Nonzero values are also not automatic:
on W2's first four annular states, (3,-11,24,-16) gives exactly zero.

[[theory/g0_cycles/L2293_bounded_kernel_compression_barrier/_index|A parameterized compression obstruction]]
shows that no fixed multiplier bound follows from the kernel and literal
dyadic placement alone. For every B, four rational states with reduced
denominator five and heights (0,0,1,1) pass all pairs, all canonical
triangles, and every primitive two-circuit combination of multiplier
height at most B. Their full value ideal nevertheless has minimum norm
1/5. These four states are explicitly not closed. The theorem does not
extend the sparse-cycle refutation to every bounded family on closed
orbits; it identifies exactly why a dynamics-free compression proof fails.

There is a useful restriction on a dynamics-aware repair.
[[theory/g0_cycles/L2295_all_exponent_block_compression/_index|All-exponent block
compression]] writes every state in a constant-exponent block as
x_(i+j)=x_i+B_j*(x_(i+1)-x_i), with B_j in Z[1/2]. Every zero-sum
value confined to that block is therefore the adjacent difference times
an element of Z[1/2]. Its nonzero norm is at least the adjacent pair
norm. This holds for every exponent, including those above two. Once
the pair test passes, no coefficient height or support size inside that
block can certify. The result does not force a certificate across blocks.
Compression preserves the odd zero-sum value but can break the annular
equation; two consecutive exponent-one rows supply the proved unit
correction, with no assertion that every cycle contains those rows.

## A closed-cycle obstruction to universal lookahead descent

The uphill escape above suggests minimizing the norm over a short
neighborhood before choosing a move. Such a potential needs a restriction
on its coefficient states.
[[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_index|The closed-cycle padding construction]]
supplies a primitive C on the actual W1 cycle with N(C dot u)=1, for
which every value reached by at most two short canonical additions is
nonzero with norm at least one. The claim allows any canonical triangle,
even without an overlap restriction, and requires the multiplier of the
current state to be nonzero.

The construction is C=6^747 C_*+sum Z_j, where C_*=3e_1+e_2-4e_3
has unit value -2^127 and the seven Z_j are disjoint primitive
zero-value vectors, all in the same annular kernel. Two triangle supports
leave one entire zero block untouched. Its coefficient gcd forces both
primitive normalizers to be two-prime units. After clearing these units,
every possible final value has numerator P*6^747*d*(-2^127)+b, with
P a two-prime unit and |b| below one fixed exact bound. If b=0 the
norm is one; otherwise its fixed valuations and much larger real part
force norm greater than one. The proof covers the entire two-step family
analytically rather than enumerating triangle pairs.

Thus the potential given by the least norm of a vector and its immediate
neighbors can have no strictly decreasing neighbor on a closed cycle.
This is a counterexample to an all-vector decrease theorem.
[[theory/g0_cycles/L2296_canonical_reachable_padding/_index|An exact compressed
path]] also reaches the padded state from a canonical seed through
nonzero noncertificates, sharing two support positions at every move.
Bare canonical reachability therefore does not protect that decrease
theorem. No specified greedy or minimum-seeded algorithm is shown to
follow this path, and later plateau escape is not excluded. W1 still
has its small four-point certificate.

[[theory/g0_cycles/L2297_lifted_formal_annular_module/_index|The fixed-cut formal
quotient]] removes these seven padding directions before imposing the
closing value, and actual unit normalization removes 6^747. It does
not remove every closing zero. The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/closing_values|closing-zero
tests]] distinguish content-dependent successes from raw unit moves
that escape the entire two tested value classes. Unrestricted
two-register arithmetic still reaches only the annular ideal minimum
Q_ann/d. This Q_ann can differ from the ordinary zero-sum Q, as
[[theory/g0_cycles/L2299_annular_content_gap/_index|the six-state cycle shows]].
No proof forces either required strict inequality against d uniformly.

## Standing and continuation

The identities, finite certificates, finite obstructions and the
refutation above are author-recorded. Global selection by pairs and
canonical triangles is false, as is the enlargement to zero-sum
three-term combinations of coefficient height at most three. A certificate
route to the integral exclusion would need a
family whose small norms are forced by the cyclic rows and by
q=3,c=1. The heuristic above suggests an obstruction for further
fixed families but does not prove one. The pair-plus-triangle first
test survives on both refuting words. Its missing input is a uniform
choice of two circuits and integer coefficients giving a nonzero norm
below one, without first assuming d>1. The global minimum, subsequent
nonincreasing canonical addition and a small value ideal do not supply
that choice. A repair needs a global dynamical selection principle,
a different potential or a justified norm-increasing move across blocks.
Strict decrease of the immediate-neighborhood-minimum potential on all
primitive kernel vectors is also false, including the broader class of
canonically reachable noncertificate states. A more restrictive search
needs its own preserved class; the proved formal normalization still
needs a strict dynamical inequality. The
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|distinct-small-norm
condition]], that two different nonzero original-family norms with sum below
six always exist, is refuted by two exact rational words. Its arithmetic
successors remain open, as does the original bounded enlargement.

For the literal q*x+c controls, the exchange identity is obtained by
replacing each multiplier three by q and its forcing term
(l_j-l_k) by c*(l_j-l_k). The four named integer cycles, through 5
and 17 for 3x-1 and through 13 and 17 for 5x+1, retain integral
nonzero circuits of norm at least one. No exclusion follows from this
control-uniform algebra alone.

[[research/g0_cycles/dyadic_hole_lifting/affine_lattice|The residue-restricted literal partial map]]
asks a stronger question: whether some rational cycle with d>1 defeats
every zero-sum norm test at every coefficient height. Its first finite
test is complete, and neither a cycle nor a uniform obstruction is
known. Its answer would not restore the selector.

The research `evidence/main.py` reconstructs the witnesses, all
proper-support replacements, both failed anchors, the three ideals,
and the literal affine controls. The refuting cycles have their own
entry point on the selector's card. The exact input arrays remain at the
paths named in L2286. No success output is an input and no finite count
is promoted to uniform selection. L2292 and L2293 have separate exact
entry points for the short-addition traps and parameterized compression
construction respectively. L2294 checks the closed-cycle lookahead
construction and the universal bound's exact inputs.
