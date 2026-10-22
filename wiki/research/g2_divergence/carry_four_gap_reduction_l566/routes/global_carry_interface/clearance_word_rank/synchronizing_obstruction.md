---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/synchronizing_obstruction
desc: |
  Proof that bounded context replacement and exact constant-block
  synchronization make multiplication costs incompatible with the
  proposed deep-pd clearance rank. A separate specialization rejects
  the universal depth-two guarded both-slope rank.
tags: []
sources: []
created: 2026-10-21T21:23:19Z
updated: 2026-10-21T21:23:19Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/synchronizing_obstruction

This proves the obstruction stated in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/clearance_word_rank/_index|clearance-word
sketch]]. All ranks are read from canonical **finite positive** binary
words, least significant bit first. Padded words occur only inside
explicit comparisons or averages. Their boundary costs are accounted for.
The proof is author-recorded, with no independent verification asserted.

## Bounded contexts and exact synchronization

Use the matrices (2) on the route page. The zero matrix has its unique
greatest diagonal `alpha>1` at state zero; that state can reach every
coordinate. The one matrix has its unique greatest diagonal `beta>1`
at state two, which can reach every coordinate in the opposite direction.
Every initial row is finite.

For every fixed finite initial row and memory, all reachable row
differences are uniformly bounded. Here is the complete argument. A
zero matrix followed by a one matrix, or a one followed by a zero,
has every entry finite. For such a product P, the difference between
coordinates j and zero of `vP` lies between the minimum and maximum
of `P_ij-P_i0`. Only finitely many switch products occur. Between
switches the memory settles and one triangular matrix A repeats.
If its greatest diagonal is gamma and all finite entries have absolute
value at most M, a path in h factors changes state at most twice.
Consequently, for `h>=1`,

\[
 \min_i v_i+h\gamma-2M\le (vA^h)_j
 \le\max_i v_i+h\gamma+4M.                         \tag{7}
\]

The same estimate handles the initial constant block. It gives one
bounded box for all normalized rows `v-v_0`. Rational coefficients put
the normalized rows in a finite lattice, although finiteness is not
needed for the bounds below.

A sufficiently long constant block in fact resets the normalized row
**exactly**. For the steady zero matrix, paths starting above state zero
have slope one, whereas paths starting at zero have slope alpha. Once
the block is long enough, uniformly over the bounded incoming box,
only paths starting at zero can win. Such a path has at most two strict
transitions, and delaying them until the end maximizes its alpha loops.
For all sufficiently large h its output is
`v_0+h alpha+s_0`, with a fixed vector `s_0`. The preliminary digit
which settles the memory changes only the required threshold. The same
argument for ones gives a fixed normalized row and slope beta.
Fix a zero-reset length J valid for every reachable normalized row.

Replacing the incoming normalized row and memory changes the value of
any common suffix by a uniformly bounded amount. For the same memory,
max-plus multiplication is nonexpansive in the sup norm. For different
memories, read the first suffix digit; the memories then agree, and
the two resulting finite rows have bounded difference. A terminal vector
may have some entries `-infinity`, provided at least one is finite:
the same comparison remains valid. This is **bounded context replacement**.

The first-coordinate increment on reading a digit is bounded uniformly.
On zero it is exactly alpha; on one it is the maximum of finitely many
bounded expressions in the normalized row. Terminal readout changes
that first coordinate by a bounded amount. Denote a bound for these
increments and the required context constants by M, increasing it when
necessary. In particular the constant-one word has value `beta h+O(1)`.

## A common mean for fair digits and normal periodic words

Let G be the scalar word readout from any one fixed finite row and
memory, using any fixed terminal vector with a nonempty finite support.
There is a constant c, independent of these fixed boundary choices, such
that on an N-bit word of independent fair digits,

\[
 \mathbb E G(U_N)=cN+O(1).                         \tag{8}
\]

To prove this without an ergodic assumption, couple two readers with the
same random digits. Their normalized states agree after the first
`0^J`. The chance that the first t digits contain no such reset is at
most `(1-2^(-J))^floor(t/J)`, by testing disjoint blocks. One can therefore
start the reader in an infinite fair past: the last reset determines
its state, independently of every earlier state. Its expected increment
is a constant c. The difference from a fixed initial reader has a
summable expected error. Summing the increments and adding the bounded
terminal error proves (8). Fixing a bounded low prefix, such as the
first digit zero, only changes its constant.

There is also a uniform interval form:

\[
 \frac1Q\sum_{z=Q}^{2Q-1}G(z)=c\log_2 Q+O(1),\qquad Q\ge1.       \tag{9}
\]

Decompose `[Q,2Q)` into maximal aligned dyadic intervals. There are at
most two of each length `2^j`. On one such interval the low j bits
are free and its high prefix is fixed. Formula (8), bounded increments
and bounded context replacement show that its average differs from
`c log_2 Q` by at most a constant times `1+log_2 Q-j`. The sum of these
errors, weighted by `2^j/Q`, is uniformly bounded. These are canonical
positive inputs; the fixed high prefix includes the leading one.

For a cyclic word w of length L, let `mu(w)` be its asymptotic growth
per period when it is repeated. This limit exists: its max-plus product
has finite diagonal, and its largest directed-cycle mean gives the
growth of repeated products with finite initial rows. A fixed terminal
support gives the same rate by bounded row differences. Equivalently,
when the period contains a zero reset, the normalized state becomes
exactly periodic. A fixed prefix or suffix changes no rate.

Suppose a sequence of cyclic words has every fixed K-bit pattern with
frequency tending to `2^(-K)`. Then

\[
 \frac{\mu(w)}{|w|}\longrightarrow c.              \tag{10}
\]

Indeed, approximate each increment by starting a reader at a fixed state
K digits earlier. It is the correct increment whenever those K digits
contain `0^J`; otherwise its error is at most `2M`. The approximating
increment is a function of at most K+1 consecutive digits. For fixed K
its empirical average tends to its fair-digit average. The bad-window
frequency tends to at most `(1-2^(-J))^floor(K/J)`. Let K tend to
infinity after the word lengths. This proves (10), including the
order of limits. It is a statement about specified periodic words,
not about the digits of an actual orbit or of powers of three.

## Multiplication forces two incompatible costs

Fix `b=3^r`, where r is a fixed positive integer. Suppose that, for a
fixed real K and every even integer `a>=0`,

\[
 G(b(a+1)-1)\le G(a)+K.                            \tag{11}
\]

Then

\[
 c\ge\beta,\qquad K\ge c\log_2 b.                 \tag{12}
\]

The two conclusions use different exact families; no assertion that
these families lie on one orbit is made or needed for a universal
certificate test.

**Periodic input cost.** For each j, set

\[
 Q=b^j,\quad L=2\cdot3^{rj-1},\quad
 D=2^L-1,\quad w=D/Q.                              \tag{13}
\]

The order of two modulo `3^k` is `2*3^(k-1)`. For completeness,
`v_3(4^(3^t)-1)=t+1`: cubing `1+3^(t+1)u`, with u not divisible
by three, raises this valuation exactly once. Thus four has order
`3^(k-1)`, while two has even order because it is minus one modulo
three. The resulting order equals the number of units, so powers of
two visit every unit modulo `3^k`.

Regard w as an L-bit word, with all padding zeroes retained. Its cyclic
fixed-length block frequencies tend to the fair-digit frequencies as
j tends to infinity. To see this, the ordinary binary expansion of
`1/Q` repeats the high-to-low word w. Its remainders visit all units
`z modulo Q`. A block of K digits has value
`floor(2^K z/Q)`. For each of its `2^K` possible values, the corresponding
interval of length `Q/2^K` contains `(2/3)Q/2^K+O(1)` integers not
divisible by three. Division by `2Q/3` proves the claimed frequency
limit. Reversing a cyclic word reverses each block and preserves this
uniform limit, so it also holds in the low-to-high reading order.
Equation (10) therefore gives `mu(w)/L -> c`.

Iterating (11) j times is legitimate because `b(a+1)-1` preserves
even nonnegative integers. Choose a fixed s with `2^s>Q-1`, and for
each t put

\[
 a_t=2^s\left(w\frac{2^{Lt}-1}{2^L-1}+2^{Lt}\right).             \tag{14}
\]

This is an even positive integer: its exact binary word has s low
zeroes, t copies of w and a final one. Direct multiplication gives

\[
 Q(a_t+1)-1=(Q-1)+2^s\bigl((2^{Lt}-1)+Q2^{Lt}\bigr).           \tag{15}
\]

There is no overflow out of the low s digits. The output core is tL
ones, followed by the complete binary expansion of Q. Thus (11) gives
`beta Lt+O(1)<=mu(w)t+o(t)+jK` for fixed j as t grows. It follows
that `beta<=mu(w)/L`. Now let j grow and use (10): `beta<=c`.
Both the low carry and the full top carry in (15) are retained.

**Growth cost.** Iterate (11) h times and put `Q=b^h`. Average it over
the even inputs

\[
 a=2^N+2u,\qquad 0\le u<2^{N-1},\qquad 2^N>Q.      \tag{16}
\]

The low N bits of a are uniformly distributed over the even residues;
the remaining high digit is one. For `y=Q(a+1)-1`, the low N bits
have exactly the same distribution, since Q is odd. The top integer
`C=floor(y/2^N)` lies in `[Q,2Q)`. Each C occurs within two of
`2^(N-1)/Q` times. Bounded context replacement allows its contribution
to be replaced by G(C), even though C and the low normalized state are
correlated. Hence (8)--(9) give

\[
 \begin{split}
 \mathbb E G(a)&=cN+O(1),\\
 \mathbb E G(y)&=cN+c\log_2 Q+O(1)
                +O(Q(1+\log Q)/2^N).
 \end{split}                                                     \tag{17}
\]

All constants here depend on the reader, not on Q, N or h. The top
integer is positive, so no leading padding is being charged as an
actual digit. First let N tend to infinity for this fixed h. Averaging
the iterated inequality yields `c log_2 Q<=hK+O(1)`. Divide by h
and let h tend to infinity to obtain the second assertion of (12).

This argument uses uniform averages only to test an inequality asserted
on **every** even integer. It makes no almost-all-to-fixed-orbit transfer.

## Actual adjacent pd states contradict the clearance rank

For every positive integer x,

\[
 T(x)+1\le\tfrac32(x+1),\qquad
 2^{3d(T^k x)-2k}\le(x+1)^3(27/32)^k.              \tag{18}
\]

In particular q(x) is attained: beyond an H with
`32^H>(x+1)^3 27^H` every score is negative. This also gives a finite
exact computation of q without assuming convergence.

Fix an odd positive m. Choose H with
`32^H>(3m)^3 27^H`, and take `d>=H+1`. Put `x=2^d m-1`.
During its first d odd steps,
`T^k(x)+1=2^(d-k)3^k m`, so its positive-time scores before H
are `3d-5k<3d`. For every `k>=H`, (18), divided by `2^(3d)`,
gives a strict inequality below its initial score. The same reasoning
applies to `Tx=2^(d-1)(3m)-1`. Therefore

\[
 q(x)=3d,\qquad q(Tx)=3(d-1).                      \tag{19}
\]

These are actual positive states with their entire future included in
q, not merely locally legal reset annotations. Increasing d preserves
the conclusion. This re-derives the deep-reset construction used in
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_index|L825]].

Exact one synchronization supplies a finite row s such that, for every
sufficiently large d, reading the initial d ones of x gives
`beta d+s`. The remaining canonical high word is that of `a=m-1`;
for `Tx` it is that of `3m-1=3(a+1)-1`, with one fewer initial one.
For `a=0` use the empty remaining word.

Bounded normalized rows also imply that for all sufficiently large q
the terminal readout in (3) uses only
`I_*={i:lambda_i=lambda_*}`. The extra penalty of any other slope
eventually exceeds every possible coordinate difference. Let G be the
fixed-context readout from s and memory one, with terminal value zero
on I_* and `-infinity` elsewhere. For each fixed a choose d large
enough for synchronization, (19), and this terminal selection. Then
the proposed weak rank inequality becomes

\[
 G(3(a+1)-1)-G(a)\le\beta-3\lambda_*
 \quad\hbox{for every even }a\ge0.                 \tag{20}
\]

Apply (12) with `b=3`. Its conclusions give

\[
 \beta-3\lambda_*\ge c\log_2 3
                  \ge\beta\log_2 3>\beta,
\]

which is impossible. The proof already works for nonnegative slopes
with `lambda_*=0`. The positive-slope local annotation supplier is
therefore rejected at the stronger, actual-clearance test.

## Nonlinear terminal discounts do not repair the construction

Replace the three linear penalties by arbitrary finite functions
`phi_i(q)` on the nonnegative integers, each nondecreasing, and set
`R(x,q)=max_i(v_i(x)-phi_i(q))`. This still cannot decrease at every
positive shortcut step with actual q.

Normalize the terminal vector at `q=3d` by subtracting its largest
entry, writing
`h_i(d)=-phi_i(3d)+min_j phi_j(3d)`. Its entries lie in
`[-infinity,0]` after adjoining a possible limit `-infinity`, and its
maximum is zero. A subsequence as d tends to infinity converges
coordinatewise to a terminal vector h with nonempty finite support:
first fix an index attaining zero on a subsequence, then successively
take a convergent subsequence for each remaining coordinate.

For every fixed a, (19) holds for all sufficiently large d. Since the
penalties are nondecreasing,
`phi_i(3d-3)<=phi_i(3d)`. Weak decrease would therefore imply

\[
 \max_i\{(sM_{3(a+1)-1})_i+h_i(d)\}
 \le \max_i\{(sM_a)_i+h_i(d)\}+\beta.             \tag{21}
\]

Here `M_a` is the digit product of a from memory one. Pass to the same
terminal subsequence for each fixed a. Maxima of these finitely many
finite row entries converge, including entries whose terminal tends
to `-infinity`. The resulting fixed-context G satisfies (11) with
`b=3`, `K=beta`, again contrary to (12). Thus a nonlinear monotone
terminal discount alone does not evade the obstruction.

## Separate consequence for universal guarded SAT ranks

Take the same word matrices, without a clearance penalty, and suppose
the scalar rank decreases on every positive shortcut step whose input
and output depths are at most B, where `B>=2`. This is a finite-step
domain; it is not the whole-future survivor predicate S_B.

For every positive odd m and sufficiently large S there is the exact
positive segment

\[
 x=2^S m-5\quad\longmapsto\quad
 T^3x=9\,2^{S-3}m-5.                              \tag{22}
\]

Its input depths are two, one and zero, and the terminal depth is two.
Indeed its three intermediate formulas are
`3*2^(S-1)m-7`, `9*2^(S-2)m-10`, and `9*2^(S-3)m-5`.
For `S>=6` their depths have the stated values, and all inputs exceed
one. Every comparison is therefore covered by the assumed guards.

The low-to-high word of `2^S m-5` begins `110`, then has `S-3`
ones, then the word of `m-1`. Taking S still larger makes this one
block synchronize. The terminal state has the same low pattern, three
fewer ones, and high word `9m-1`. Its fixed-context readout G therefore
obeys

\[
 G(9(a+1)-1)-G(a)\le3\beta
 \quad\hbox{for every even }a\ge0.                 \tag{23}
\]

But (12) with `b=9` gives `3beta>=c log_2 9>=beta log_2 9>3beta`.
This rejects the both-slope opposite-triangular universal guarded
certificate, including its two-state version. The result does not
reject a rank whose inequality is proved only on actual S_B survivors,
nor the full class of ordered products without bounded context
replacement and a synchronizing constant block.

## Exact scope of the failure

The construction assumptions are fixed finite matrices of (2), complete
canonical positive words, bounded context replacement as proved from
that support, and a universal step inequality. For the clearance
version the data are the actual q and fixed linear or monotone terminal
discounts; for the SAT specialization the data are the stated finite
depth guards. No NT, Div, H2, general FLOOR, source inventory or window
bound is a hypothesis of these obstructions.

A putative inequality only on one hypothetical divergent orbit does
not apply to the freely chosen mantissas, periodic-core inputs and
arithmetic progressions used above. The proof therefore does not refute
such an orbit-conditioned inequality. A return-only comparison likewise
need not hold at the adjacent deep pd states (19). These are precise
ways to leave the rejected class; neither supplies the missing
fixed-orbit theorem by itself.
