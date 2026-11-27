---
name: theory/models_computation/guarded_mod8/L1224_rees_extension_guarded_comparison/_proof
desc: "Nonnegative crossings through adjacent-11 Rees extensions reduce at highest degree to two-bit windows. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-24T23:53:22Z
---

# theory/models_computation/guarded_mod8/L1224_rees_extension_guarded_comparison/_proof

Use Omega_H and the synchronized finite positive wall defined in the [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_proof|L1222 comparison proof]].

## 1 The class and the boundary data

Write E_b for the 2-by-4 injection sending q to (q,b), and A_b for the
4-by-2 matrix sending (q,l) to q+l*b modulo 2. In row-vector convention,

    R_b=A_b E_b,
    E_a A_b=J^(a*b),

where J is the two-state transposition. Thus R_b is exactly the
adjacent-11 action of L1223, not an arbitrary Rees component.

Consider natural block upper triangular digit matrices. Each diagonal
block is either a permutation action P_b, or P_b tensor R_b, where all
P actions are representations of one finite marked group G=<u,v>.
The plain four-state R block is the trivial P action. Fixed relabelings
of states do not change the class. Every forward off-diagonal block is
arbitrary and nonnegative. Both markers may have support in any blocks.
There is no bound on the finite number of blocks in the final result.
Killed blocks, other Rees sandwich matrices, and other state-dependent
cocycles are not included by this definition.

For a word e_1...e_n, put

    g_t=u/v product through position t,
    H_t=sum_(j=1..t) e_(j-1)*e_j modulo 2,  e_0=0.

In a permutation block set Q_i(t)=P_i(g_t) and E_i(b)=I. In a Rees
extension set Q_i(t)=P_i(g_t) tensor J^(H_t) and
E_i(b)=I tensor E_b. These Q matrices are permutations. Once a path has
taken a diagonal letter, its Rees last-bit coordinate is the actual
last bit of the word. While it remains in that block,

    Q_i(t-1) E_i(e_(t-1)) D_i(e_t)=Q_i(t) E_i(e_t).        (SYNC)

This identity is exact even for an arbitrary entry state: the first
diagonal letter supplies the initial projection A_b. It is the
nonnegative alternative to trying to invert R_b.

Let B be the number of blocks, increased if necessary to cover both
values in a lexicographic pair. Fix the first B and last B bits of the
long numerals. The common mantissa construction of L1222 permits
any chosen canonical leading word; the wall fixes the low bits once
its tail is long enough. A terminal configuration is

    eta=(g_n,H_n) in S x C2,                              (RS-SUP)

where S is the actual arithmetic reader support in L1221. The
last bit is already part of the fixed suffix. L1223 proves the
uniform endpoint law on this WHOLE product, not on a chosen phase
alone: every eta has probability 1/(2|S|)+o(1). The Fourier bound
continues to hold with the prescribed leading word and with the fixed
low tail appended. Appending that tail translates the uniform phase;
it does not restrict it. The group support is still the exact reader
fiber computed from the full integer.

## 2 Exact nonnegative crossing expansion

Expand a matrix product by the block occupied after each letter. A
strict change of block is a crossing; there are at most B-1. A path
with n>=B contains a diagonal step. Separate its initial strict run,
before the first diagonal letter, and its terminal strict run, after
the last diagonal letter. Each has length at most B-1. Their matrices
depend only on the prescribed boundary bits, the involved blocks,
and eta. They are finite, nonnegative boundary factors.

Every other maximal consecutive run of r>=1 crossings is followed by
a diagonal letter. Pack that run and the following diagonal letter
into a window of length ell=r+1. If it starts at t, its ordinary
nonnegative matrix, reduced at both ends, is

    C_t = E_i(e_(t-1)) C_(i,i1)(e_t) ...
                  C_(i_(r-1),j)(e_(t+r-1)) F_j(e_(t+r)),

where F_j(b)=P_j(b) in a permutation block and
F_j(b)=P_j(b) tensor A_b in a Rees extension. Its conjugated matrix is

    Z_t=Q_i(t-1) C_t Q_j(t+r)^(-1).                       (RC)

Every entry of Z_t is nonnegative. Between packed windows, (SYNC)
removes all remaining diagonal letters. Hence a fixed path template
is exactly its left boundary factor, the ordered product of its Z
windows, and its right boundary factor. Summing templates gives the
whole matrix product; there is no subtraction, signed projection, or
discarded boundary path.

For example, the left factor is the initial strict-run product times
F_i(e_s) Q_i(s)^(-1), where s is the first diagonal position. The
right factor is Q_j(t) E_j(e_t) times the terminal strict-run product,
where t is the last diagonal position. For t within B bits of the end,
Q_j(t) is recovered from eta and the known suffix. The first factor
is recovered from the known prefix. This explains explicitly why the
same boundary coefficients apply at all wall endpoints.

A packed window is determined by

    (g_(t-1), H_(t-1), e_(t-1), e_t...e_(t+ell-1)).        (DEC)

For fixed ell there are 4|G|*2^ell such letters. A template with q
packed windows has q freely varying start positions. Replacing
disjoint windows by ordered starts changes its count by O(N^(q-1)),
since every overlap puts two starts within B positions. The same
bound removes windows touching either fixed boundary or the top/tail
junction. Constants may depend on the fixed automaton and B.

The exact finite checker uses Rees / S3 / Rees blocks with nonconstant natural
crossings for every forward block pair. It checks the exact factorization
on all 11,774 nondecreasing block paths for all 255 canonical words
through length eight, including 1,032 positive instances of two
consecutive crossings. It also sums them and checks all 255 full matrix
products. Every reduced kernel is nonnegative. These checks test the
formula and indices; (SYNC) and the block-path expansion prove it.

## 3 The required positional law is proved

Under fair independent input bits, the driving state is

    (g,h,l) --b--> (g*g_b,h+l*b,b).

Uniform measure on its 4|G| states is stationary: each state has two
incoming edges with weight 1/2. It is the unique stationary class.
One way to prove the latter without assuming aperiodicity is to use
the signed energy identity of L1223. It makes every nontrivial
phase Fourier coefficient tend to zero, uniformly for every starting
state. The unsigned coefficient with last bit b is one half the
ordinary group-walk law at time n-1, followed by g_b. The Cesaro law
of that irreducible finite group walk is uniform. Thus from every
starting state the Cesaro limit of the joint walk is uniform on all
4|G| states; this proves irreducibility. Periodicity is harmless.

The Poisson-equation martingale proof in L1222 therefore applies
to this chain and its fixed-window extension. Every letter in (DEC)
has positional rate

    a_c=1/(4|G|*2^ell),                                  (RS-DP)

with expected squared maximum prefix discrepancy O_(G,ell)(N),
uniformly over starting states. The two-piece argument for the actual
arithmetic tops applies unchanged with this larger finite state.
After conditioning on the common leading interval, every required
window count has prefix error at most epsilon R at every endpoint,
outside an event of probability tending to zero. No endpoint
independence and no iid assumption about the rational tail is used.

Consequently the expansion in Section 2 has nonnegative leading
count polynomials, conditional on eta. Its degree is the maximum
number q of free packed windows with an active coefficient. If such
a coefficient is positive, its all-top leading term is positive,
since every a_c in (RS-DP) is positive. If all coefficients of a
given template vanish, its exact contribution vanishes. In
particular, a coefficient cannot leave an uncontrolled lower-order
remainder when all its nonnegative leading terms are zero.

## 4 First window tests: success and an exact obstruction

The joint S3/phase/previous-bit window counts were computed for ell=1
through 10, using the actual rational centers, not a different
multiplicative coset. Counts for successive ell marginalize exactly;
the ell=1 counts reproduce L1223. Rational logarithm bounds
were checked by integer powers.

| Wall | ell | alphabet | joint period | largest count | bracket lower bound |
|---|---:|---:|---:|---:|---|
| K=6 | 2 | 96 | 1091492 | 11545 | 6722941/2182984000 > 0 |
| K=8 | 2 | 96 | 80910060 | 843277 | 19588871/2022751500 > 0 |
| K=8 | 8 | 6144 | 80910060 | 13563 | 318011/11768736000 > 0 |

Here a bracket means log_2(a)/alphabet - m*count/joint_period.
Every window length through eight passes on K=8. Thus (RC) alone
would already give the comparison for at most eight blocks.

The assertion that the K=6 window test automatically extends beyond
ell=2 is FALSE. At ell=3 the decorated word with group identity,
phase 0, previous bit 1 and window 011 occurs 5861 times. Using the
proved upper bound log_2(3^13)<5152/250, its bracket is at most

    (5152/250)/192 - 20*(5861/1091492)
      = -24947/409309500 < 0.

K=8 also fails at ell=9: the identity group, phase 0, previous bit 0,
window 010111010 occurs 6946 times. The upper bound
log_2(3^17)<26945/1000 gives bracket at most
-130140271/3314076057600. All tested lengths 3..10 on K=6 and 9..10
on K=8 have strictly negative brackets for their maximizing letters,
certified with these upper bounds. These refute the stated uniform
window inequalities, not the matrix comparison: a particular matrix
kernel can average favorable and unfavorable letters. The next
argument repairs the general comparison for this component class
without requiring those longer-window inequalities at all.

## 5 Identity-reader loops remove long clusters from the leading degree

Let A=ord_G(u) and C=ord_G(v). Define two nonempty words

    W_0=0^A,
    W_1=(0^A 1^C)^2.                                    (LOOP)

Both read the identity in G, begin with 0, and have internal
adjacent-11 phase zero. They end in 0 and 1 respectively. The
action of W_l in a Rees extension fixes EVERY state whose last
index is l: its P factor is the identity, and the R factor sends
(q,l) to (q,l). W_0 fixes every state in a permutation block.

Take an accepted block path with two consecutive interior crossings.
Choose a positive intermediate state contribution. In a permutation
block insert W_0 between those two crossings. In a Rees extension,
if the chosen state has last index l, insert W_l. Follow only the
diagonal path through the inserted word. The selected intermediate
state returns to itself, so the accepted path still has positive
weight, with the same original individual crossings. Iterating
separates every crossing in every interior cluster.

These insertions preserve the full group reader EXACTLY, since
each inserted word reads the identity. They may change the full
adjacent-11 phase. If the preceding original bit is s, the next
original bit is b, and the inserted word ends in l, the phase
change is (s+l)*b modulo 2. This is allowed by (RS-SUP): BOTH
phases above the unchanged g belong to the actual endpoint support.
The fixed boundary words are preserved when the insertions occur
in the interior. The auxiliary word is used only to establish
coefficient positivity; it is not asserted to be a Collatz wall or
a new trajectory.

The distinction about phase is necessary. In the marked S3 group,
W_1=0011100111. The words 101 and 1000111001111 read the same
group element (01), but their adjacent-11 phases are 0 and 1.
Thus a proof demanding that these particular insertions preserve
each phase separately would be false. Maximization over the full
compatible support, rather than over an artificially fixed phase,
is what permits the repair.

Here is the degree argument in full. Let d be the greatest active
free-window degree over all eta in S x C2. By (RS-DP) and the
endpoint law, every positive degree-d coefficient is realized by
positive path contributions with all its free windows far from the
fixed boundaries, on some sufficiently long word with that eta.
Indeed its all-top count is a positive constant times A_top^d plus
o(A_top^d); endpoint conditioning has a positive limiting atom and
the discrepancy event has probability tending to one.

Suppose a degree-d template contains a cluster of length r>1.
Its total number s of individual interior crossings is then greater
than d. Apply (LOOP) to one of the realized positive paths. The
result has the same fixed boundary words and a terminal configuration
still in S x C2, with s isolated interior crossings. By (RC), its
positive path makes an exact coefficient of free-window degree s
positive at that terminal configuration. This contradicts the
definition of d. Therefore EVERY active degree-d template consists
only of isolated crossings. Each of its packed windows has length
two. Templates with long clusters are of smaller degree.

This argument also shows that if there is no positive free degree
on S x C2, every template with any free window vanishes exactly on
that support. The remaining boundary-only sum is a fixed finite
function of eta and the prescribed boundary words. No hidden
unbounded lower-order term remains.

The loop identities were tested for five marked permutation pairs:
the equal transposition pair, S3, S4, Aff(Z/9), and S3 x Aff(Z/9),
including both Rees last-index slices. The symbolic identities in
(LOOP) prove them for arbitrary finite G. They also apply to the
tensor Rees extensions in Section 1.

## 6 Completed comparison theorem and its precise scope

Assume the actual compatible support S x C2, the boundary matching
above, and a guarded expanding wall satisfying

    log_2(a)/(16|G|) - m*b_(eta,c) > 0                    (RS-JG)

for every TWO-bit decoration c and every compatible tail
configuration eta. Suppose the scalar natural value has a positive
free-degree coefficient on that support. Take its maximum degree d.
By Section 5 its leading polynomial uses only two-bit windows,
with nonnegative coefficients and top rate 1/(16|G|).

For a fixed degree-d sequence of these decorations, its leading
polynomial is the H polynomial from L1222. The directional
derivative log_2(a)*partial_A - m*partial_B replaces one rate
factor by its strictly positive bracket in (RS-JG). Its all-top
term supplies a positive multiple of A^(d-1). Every active leading
polynomial therefore increases by at least c R A^(d-1) between
successive endpoints. The constants depend on the fixed automaton,
the wall and the chosen number of endpoints, which is sufficient.

Maximize over the whole set S x C2. At a later maximizing
configuration, the scalar value exceeds every earlier configuration
on the discrepancy event, after epsilon is small and R is large.
That later configuration has probability 1/(2|S|)+o(1). Exactly the
expected-number-of-increases argument of L1222 gives the
bounded-upper contradiction.

For a natural upper value U in the same class, include all its
permutation actions in G. If U had any positive free degree on the
compatible support, the same argument would produce a strict
increase, contradicting guarded weakness of U. Hence every free
template of U vanishes there, and Section 5 makes U bounded
exactly by its boundary-only finite sum. Apply the bounded-upper
argument to a lower value Y with positive actual free-degree
relevance. This proves the natural-upper extension for this class.
The condition on Y is retained: U=Y=0 still refutes the unqualified
claim that no weak pair exists.

For permutation factors that are representations of the marked S3
pair u=(01), v=(012), K=6 verifies (RS-JG) by the exact 96-letter
counts above. The group support is all S3, and both phases occur.
A different terminal group or phase translates the cyclic labels,
so the largest count 11545 bounds every actual tail configuration.
Thus this is a concrete comparison for ANY FIXED FINITE number of
such permutation or Rees-extension diagonal blocks, with arbitrary
natural forward crossings and arbitrary markers, subject to the
stated positive relevance. The provisional eight-block restriction
from the raw window test is unnecessary. Other finite marked groups
retain the explicit two-bit bracket as an input.

The adjacent-11 Rees
endpoint law has its nonnegative boundary expansion, actual
configuration comparison, and a sufficient exact guarded wall.
It does not close general Rees components, killed boundary relevance,
arbitrary wall supply, or the positive-integer recurrence in L1206.

## Integrality and controls

The inserted words establish coefficient positivity only; they are not
asserted to create a new Collatz trajectory. The comparison still uses
the finite positive guarded numerals from L1215 and L1222. Both cyclic
controls, 3x-1 on 5,7,10 and 5x+1 on 17,43,108,54,27,68,34, remain
uncertified. No general termination conclusion follows.
