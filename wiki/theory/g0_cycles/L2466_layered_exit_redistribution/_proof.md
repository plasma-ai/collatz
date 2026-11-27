---
name: theory/g0_cycles/L2466_layered_exit_redistribution/_proof
desc: "Complete cumulative-label construction, primitive rank comparison, and counterexample-and-repair certificates."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2466_layered_exit_redistribution/_proof

***

Write the accelerated odd rows of one positive rational 3x+1 cycle as

    3x_i+1=2^e_i x_(i+1), e_i>=1,
    a_i=sum_(h<i)e_h, K=number of rows, A=sum e_i,
    Delta=2^A-3^K>0,
    T_i=3^(K-1-i)2^a_i, N=sum_i T_i, x_0=N/Delta.

Indices are cyclic. Every rotated numerator is an odd integer. Indeed
the term with prefix zero is odd and the remaining terms are even;
cyclic composition gives 2^e_i N_(i+1)=3N_i+Delta. Since Delta is
coprime to six, divisibility of one N_i by Delta is equivalent to
divisibility of every N_i. It gives positive odd integer vertices and
exactly the specified exponents. The same argument transports
divisibility by g=gcd(N,Delta), but a proper g gives only rational
closure with denominator dividing Delta/g.

## Cumulative width controls every phase

Let e and f be positive exponent words with the same K,A. Set t_0=0,
t_(i+1)-t_i=f_i-e_i and H=max t_i-min t_i. Then t_K=0.
At the cyclic cut i, each numerator term is multiplied by
2^(t_(i+j)-t_i), whose exponent lies in [-H,H]. All terms are positive,
so at every aligned phase

    2^(-H)x_i <= y_i <= 2^H x_i.                         (1)

In particular H<=D=sum_i max(e_i-f_i,0). This comparison requires
neither an ordinary source nor a maximum estimate for the target.
For other odd multipliers and either forcing sign, it remains valid
when the corresponding closed cycles are positive: the common sign
of the numerator and conductor cancels in the ratio.

## All labels and the cyclic seam

Cut immediately after an exit, and partition the source into E blocks
B_j=1^k_j b_j, b_j>=2, allowing k_j=0. Set

    W_j=sum_(i in B_j) T_i > 0,  sum_j W_j=N.

Assign an integer s_j to each block, constant on its constituent rows.
Adding a common constant changes nothing, so normalize min_j s_j=0.
Use the resulting row labels to define

    f_i=e_i+s_(i+1)-s_i.                                (2)

Every source-one row is unchanged. At the exit of block j the exact
legality condition is

    b_j+s_(j+1)-s_j >= 1.                               (3)

These include the last-to-first block. Counts K,A are unchanged and
exits cannot increase. Since the new prefix sum is a_i+s_i-s_0,

    N_target=2^(-s_0) sum_j W_j 2^s_j.                   (4)

Thus the full source-gcd guard is exactly

    g | sum_j W_j 2^s_j,
    equivalently g | sum_j W_j(2^s_j-1).                (5)

The power of two in (4) is invertible modulo the odd g. Formula (4)
is an integer because it is the numerator of the positive word (2).
For an ordinary source g=Delta, (5) makes the complete target ordinary;
local integrality at selected rows is not being substituted for closure.

Conversely assign any positive exponents f at the old exit positions,
with their total fixed at A-K+E, and leave old one rows fixed. Cumulative
sums of f-e give unique normalized block labels satisfying (3), including
the seam. This is a bijection. There are

    binomial(A-K+E-1,E-1)                               (6)

such assignments. Their downward label variation is at most
sum_j(b_j-1)=A-K, hence H<=A-K. This proves coverage of the entire
operation language, without claiming that it contains a nonidentity
admitted target for every source. Edits at old one rows lie outside it.

For a binary source all b_j=2. Each downward jump is exactly -1 and
changes a source two to a target one. A nonconstant cyclic profile has
at least one such jump. If h is their number, then

    E_source-E_target=h,  1<=H<=h<=E-1.                 (7)

Every nonidentity positive composition of 2E among E exit positions
therefore saves exits; all binomial(2E-1,E-1) compositions occur by
height E-1. There is no uniform fixed-height assertion.

## Bit labels and primitive rank

For s_j in {0,1}, every labeling is legal. Put W_S=sum_(s_j=1) W_j.
The bit-selector counts retain both constant labelings; normalization
identifies them as the same identity operation.
Equations (4)-(5) become

    N_target=2^(-s_0)(N+W_S),  g|W_S.                   (8)

The complementary subset is also admitted. Suppose the source is one
primitive positive ordinary cycle, cut at its global minimum m. Its
predecessor is an exit, since an exponent-one step strictly increases
a positive 3x+1 state. For a proper nonempty admitted subset choose
the complement if necessary so s_0=1. Then

    0<W_S<N=m Delta,
    y_0=(m+W_S/Delta)/2 < m.                            (9)

Presented exits do not increase. The target's primitive exit count is
at most its presented count, while the source's presented count equals
its primitive count. Thus (9) strictly improves the lexicographic pair
(primitive exits, minimum), even if the target presentation is a power.
For a binary source every nonconstant legal profile already strictly
reduces exits by (7), independent of its minimum phase.

A nontrivial ordinary plus cycle has all x_i>1, so
2^A=product_i(3+1/x_i)<4^K. Hence A<2K. A same-count target cannot be
a presentation of the trivial odd cycle, whose exponents are all two.
These rank conclusions require one primitive source period. The
algebra applies to repeated presentations, but a presented saving there
requires a separate comparison of repetition factors.

For a general height H, if the source minimum lies in a block labeled H,
nonconstant labels give N_target<N by the strict positive weighted
average in (4). Otherwise nonbinary descent requires an actual exit or
minimum comparison. Complementing labels of height greater than one
can violate (3); the bit-complement argument does not extend to them.

## The endpoint lattice and the affine repair's exact boundary

Define (Mv)_i=2^e_i v_(i+1)-3v_i, so Mx=1. For bit forcing s let
v=M^(-1)s. Cyclic composition gives v_0=W_S/Delta; all entries of
M^(-1) are positive because Delta>0. Thus a proper nonempty s satisfies
0<v_i<x_i. The integer numerator and the units two and three modulo
Delta show that v is integral exactly when Delta divides W_S. In that
case v_i has parity s_i and

    y_i=(x_i+v_i)/2^s_i

is integral and satisfies all rows with exponents (2). Their positivity
and f_i>=1 force every y_i to be odd. Equivalently, bit admission asks
for an integer point of M^(-1)[0,1]^K with block-constant forcing, other
than the two constant forcings. Its volume is 1/Delta. The volume and
the two opposite vertices 0,x do not imply another integer point.

For a mixed binary ordinary source, the global affine trial
v_i=alpha*x_i+beta has forcing alpha-beta on e_i=1 and alpha+beta on
e_i=2. Requiring both values in {0,1} leaves exactly

    0, x, (x-1)/2, (x+1)/2.

For v=(x+1)/2 the labels are s_i=e_i-1, giving f_i=e_(i+1) and
y_i=x_(i+1): a rotation. The complement gives f_i=2e_i-e_(i+1),
which is zero at a 12 boundary. Neither is a useful block-constant
split. The exact formal identities are

    sum_(e_i=1)T_i=(N-Delta)/2,
    sum_(e_i=2)T_i=(N+Delta)/2.                          (10)

This exhausts global affine bit-forcing points, not context-dependent
ones. Additional ordinary integrality here supplies only a rotation
and an illegal zero row, not the missing selector.

## Two finite selectors and a complete failed local repair

The full-donor selector on a binary source marks each two followed by
a one: a_i=1 at those rows and zero elsewhere. Choose donor bits d_i
at old twos with sum d_i=sum a_i, and put f_i=2+a_i-d_i there.
Old ones stay fixed. Identity is d=a. If h unmarked twos donate, exactly
h rows change 2 to 1 and h marked receivers change 2 to 3. Thus the
exit loss is h, the support size 2h, and total transferred divisions h.

Consider the source formed by concatenating 1^s 22 for

    s=(0,1,0,2,1,2,1,2,2,2,2,2,1,2,2,1,1).

It has K58,A92,E34 and full gcd 2435041. Choosing a donor independently
inside each maximal two-run, with its receiver at the last two, covers
131072 choices and admits only identity. Indeed moving the donor from
the final position b to p changes N by
-(1/2)sum_(p<i<=b)T_i; disjoint runs add exactly. Two runs have length
four and thirteen have length two, giving the stated complete domain.

The full donor join instead covers binomial(34,15)=1855967520 choices
and admits 766, including identity. Their profile-width counts are

    H:      0  1   2   3   4   5  6  7
    count:  1  3 105 278 248 109 18  4.

Thus cross-run width-one choices repair this particular local failure.
The complete bit selector on its 34 blocks has 7154 admitted masks,
including the two constants, and hence 3576 complementary targets
lower at the source minimum. These are finite successes only.

## Exact rational failures and their height-two repairs

The first word is

    e=(1,2,1,2,2,1,1,1,2,2,2,1,1,2,1,1,2,1,2,2,2,2,2,2,2),
    K=25, A=40, E=15,
    Delta=252223018333, N=3831574411951, g=35893.

It is primitive. Its 5005 full-donor choices admit only identity;
its 32768 block-bit masks admit only the two constant labelings.

The stronger word is

    e=(1,1,1,1,1,2,2,2,1,2,1,2,2,2,1,2,2,1,2,2,
       1,2,2,2,1,1,2,2,2),
    K=29, A=46, E=17,
    Delta=1738366812781, N=294134303872339, g=39409.

This word starts at its minimum and is primitive. Exact rotations give
169<m<170 and 1291<X<1292<K^3. Every maximal k-run satisfies the
ordinary pin magnitude: x+1>=2^(k+1) for ones and x-1>=2^(2k+1)
for twos. The longest runs have lengths five and three, respectively.
Its vertices and pins are rational, not integer; Delta/g>1.

All binomial(17,7)=19448 donor choices admit only identity. All
131072 bit masks admit only the two constants. Thus positivity,
primitive binary closure, full proper gcd, minimum greater than 33,
polynomial maximum, and pin magnitudes do not force either selector
to have a second solution. This does not refute ordinary-only admission.

For height two, labels are 0,1,2, both extremes occur, and the only
illegal adjacent pair is 2,0. A complete meet-in-the-middle join checks
both cyclic seams and the residue in (5). Independently, with
B_(u,v)=1 if v-u>=-1 and zero otherwise, the profile count is

    trace(B^E)-2^(E+1)+1.

This subtracts the two sets missing an extreme, each of size 2^E,
and restores the all-one labeling. The joins give:

| Source | Legal half sizes | All normalized height-two profiles | Admitted | Lower minimum |
| --- | --- | --- | --- | --- |
| K25,A40 | 987,2584 | 1794963 | 60 | 59 |
| K29,A46 | 2584,6765 | 12489900 | 293 | 280 |

All admitted profiles save exits. One repair of the stronger word has
block labels

    (2,1,1,0,0,0,0,0,0,1,1,1,0,0,0,0,2)

and target

    f=(1,1,1,1,1,1,2,1,1,2,1,2,2,2,1,2,3,1,2,2,
       1,1,2,2,1,1,2,4,2).

Its numerator is 149490625159699, also the least rotated numerator;
its full gcd is 39409. It has 14 exits rather than 17 and a smaller
minimum. Every original and target incident row is checked exactly.
Both cycles retain the same proper rational denominator. Height-two
success on these witnesses does not imply a universal height-two bound.

## Controls and the missing implication

Complete positive redistributions at the native exit positions give:

* For 3x-1 through 5, word (1,2), only identity is ordinary.
* For 3x-1 through 17, word (1,1,1,2,1,1,4), only identity is ordinary.
* For 5x+1 through 17, word (1,3,3), the admitted words are
  (1,3,3), (1,1,5), and (1,5,1); the latter two describe the native
  cycle through 13 at different phases.
* For 5x+1 through 13, word (1,1,5), its one-exit redistribution is identity.

Each control has only the constant admitted bit labelings. For example,
the five-map 17 source has block weights 35,16 modulo conductor 3,
and neither proper subset is zero. Positive integer cyclic equations
alone therefore cannot imply a proper bit split. The height-two
descent from 17 to 13 is retained; neither native cycle is excluded.

The plus-map exclusion would additionally use its one-exit base,
primitive minimal rank, A<2K, and an ordinary-specific supplier of a
nonconstant root of (5) modulo the full Delta, or a different ordinary
contradiction when none exists. That supplier is open. The native minus
17 cycle defeats an all-sign two-exit supplier. H19 nesting, normalized
aliasing, and arbitrary ordinary open continuations are unaffected:
this construction starts with a complete cycle and imposes an explicit
whole-word closure guard. No path-order or post-cut coalescence premise
is used.
