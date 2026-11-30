---
name: theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_proof
desc: |
  The argument that no affine interpretation over the naturals or the
  arctic semiring, weak on the nine transports and on both block rules,
  makes a block rule strict, for the two-block classes of L9960 and
  L9400: the setting, the arctic case, the natural case, and the second
  class. An author-recorded argument that consumes lemmas from the
  proofs of L1201, L1205 and L1209.
tags: []
sources: []
created: 2026-11-30T17:28:33Z
updated: 2026-11-30T17:28:33Z
---

# theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_proof

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|..]]

This page holds the argument for
[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508]].
It is author-recorded. Section 0 fixes the setting. Part A proves the
arctic case and Part B the natural case, both for the class of L9960;
Part C carries both to the class of L9400. Inside a part, a reference
§n is to section n of that part, and "the arctic proof" and "the
natural proof" are Parts A and B. The
[claim card](_index.md) says which parts were checked by program and
which were read without being derived again.

The argument consumes four pieces of other proofs, each at tier 0:

- the minimum-rate lemma C1 and the interval estimate of section D in
  [[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|the proof of L1201]];
- the identities (D), (Z), (L), (I) of sections 2 to 5 and the
  truncation estimates of section 9 in
  [[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof|the proof of L1205]];
- the carry estimate of section 2 in
  [[theory/models_computation/guarded_mod8/L1209_bounded_automatic_zero_run_obstruction/_proof|the proof of L1209]].

Those proofs concern another rewriting system. What is taken from them
here is stated at each use, with the hypotheses it needs, and those
hypotheses are supplied here for the two block systems.

## 0. The setting

**Numerals.** The symbols are $f, t, 0, 1, 2$ and two markers $L$ and
$R$. A string $L s_1 \cdots s_n R$ is read from the left, starting at
the value 1 of $L$: $f$ sends $v$ to $2v$, $t$ sends $v$ to $2v+1$, and
the digit $i$ in $\{0,1,2\}$ sends $v$ to $3v+i$. A **canonical
numeral** has only $f$ and $t$ between its markers; it is the binary
expansion of its value below the leading one.

**Transports.** The nine rules

$$
f0\to0f,\quad f1\to0t,\quad f2\to1f,\quad t0\to1t,\quad t1\to2f,\quad
t2\to2t,\quad L0\to Lt,\quad L1\to Lff,\quad L2\to Lft
$$

keep the value of a string and move ternary digits to the left until a
canonical numeral remains.

**Block rules.** For the class of
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]],
in the coordinate $g$ with $x = 2g - 5$, the two blocks are
$8u\mapsto9u$ and $8u+7\mapsto9u+8$, and the rules are

$$
fffR\to00R,\qquad tttR\to22R .
$$

For the class of
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400]],
in the native coordinate, the two blocks are
$128u+91\mapsto243u+175$ and $128u+39\mapsto243u+76$, and the rules are

$$
tfttfttR\to20111R,\qquad ftfftttR\to02211R .
$$

**Interpretations.** Fix a dimension $d\ge1$ and one of two semirings:
the naturals with sum and product, or the arctic semiring
$\mathbb N\cup\{-\infty\}$ with maximum and sum. An interpretation gives
each of the seven symbols an affine map of the $d$-dimensional module: a
$d\times d$ matrix and an offset vector. A string is interpreted by
composing the maps of its symbols in reading order: the map of the
first symbol is applied first. In the arctic case
each symbol is required to have a finite top-left matrix entry or a
finite first offset.

A rule $l\to r$ is **weak** when every matrix entry and every offset of
the interpretation of $l$ is at least the corresponding one of $r$. In
the natural case it is **strict** when, in addition, the first offset
of $l$ exceeds that of $r$. In the arctic case it is strict when, in
addition, each of the $d+1$ entries of the first row, the offset
included, is larger for $l$ than for $r$ or is $-\infty$ for both.
Parts A to C call $-\infty$ the bottom entry.

**The statement proved.** For each of the two classes, each semiring
and each dimension: if all nine transports and both block rules are
weak, then neither block rule is strict.

**Why this excludes a certificate.** The value $V(n)$ of a canonical
numeral is the first coordinate of its interpretation at the vector
$(0,-\infty,\ldots,-\infty)$ in the arctic case and at the zero vector
in the natural case. The prefix of a numeral is applied before the
rule's side, and every map is monotone. So a weak rule does not raise
$V$ in any context, and a strict block rule lowers $V$ by at least 1
at each use at the right end (section A1). A rule that is strict
while all others are weak can therefore be used only finitely often
in a run, and a certificate deletes it and goes on with the rest. The
statement says that no stage of this kind can begin.

## Part A. The arctic case for the class of L9960

**Theorem A.** Use the nine forward transports and the two rules
$fffR\to00R,\ tttR\to22R$. Interpret each of the seven symbols by an
arbitrary affine map of any finite positive dimension over
$\mathbb N\cup\{-\infty\}$ with maximum and addition. Compose in reading
order. For every symbol require a finite top-left coefficient or finite
first constant. Compare every composed matrix entry and affine constant
weakly. For a strict block require, in every first-row column including
the constant, a strict inequality or two bottom entries. No such
interpretation weak on all eleven rules makes either block strict.
Consequently no finite sequence of these arctic stages, retaining the
transports, can remove both blocks. There is no bound on finite weights
or on dimensions at successive stages.

### A1. What a strict first stage would imply

Evaluate each canonical numeral at $(0,-\infty,\ldots,-\infty)$ and
take its first output coordinate, denoted $V(n)$. The domain condition
makes it a finite nonnegative integer. Homogenizing each affine map with a
final coordinate 0 and transposing the products gives a row vector $u$,
digit matrices $N_0,N_1$, and a column $v$ such that
$V(n)=uN_wv$, in max-plus arithmetic. Here $w$ consists of the binary
digits below the leading one, in most-significant-first order. The
markers are absorbed into $u,v$. All finite weights are nonnegative.

At $n\ge8$ of residue 0 or 7 modulo 8 the literal block is exposed.
Its rewrite followed by normalization realizes

$$
             n'=(9n+i)/8,\qquad i=0,1,\quad n\equiv-i\pmod8 .
$$

Each normalizing transport is weak in context. If the block is strict,
choose any column attaining the finite first value on its right at the
argument supplied by the prefix. Its left weight is at least one larger.
Thus $V(n)-V(n')\ge1$ on the selected branch and is nonnegative on
the other. This calculation proves the needed weak and strict uses on
the unlabelled rules themselves.

Fix the putatively strict digit $i$. We construct actual positive
segments consisting of a fixed prefix of $J$ blocks and $k$ copies
of $i$. The construction will give $V(x)-V(y)<k$ between their
endpoints for arbitrarily large $k$.

### A2. A finite support calculation

Write $D$ for the number of digit-automaton states and $M$ for the
largest finite digit weight, taking $M=0$ if necessary. Regard a
Boolean support as a relation, with multiplication in reading order.
In the finite monoid of digit supports choose an idempotent $E$ of its
minimal ideal, represented by a nonempty word $e$. To obtain one,
start in a minimal two-sided ideal, append a digit, and take an
idempotent positive power. The set $G=E\mathcal M E$ is a finite group
with identity $E$. Indeed for $h\in G$ minimality gives $E=ahb$.
Sandwiching gives a factorization of the identity in $E\mathcal M E$
through $h$, so $h$ is a unit by finiteness. A zero support for a
digit word is impossible since $V$ is finite on every canonical word.

A component $C$ is a strongly connected component in the union of the
two directed digit graphs. For indices in $C$ a path between them stays
inside $C$. Call $C$ surviving if every digit word has an internal
path. If any word kills $C$, then $E$ kills it as well, because the
two-sided ideal generated by the word contains $E$.

For surviving $C$, let $f_C(w)$ be the maximum finite internal entry
of $N_w$ and let

$$
       \lambda_C=\inf_{t\ge1} 2^{-t}\sum_{|w|=t} f_C(w)/t .
$$

In particular $0\le\lambda_C\le M$. We use the minimum-rate lemma
C1 in the proof of L1201. Its inputs here are precisely two
nonnegative max-plus matrices on a finite strongly connected component
with no killing word. With uniform binary digits of length $t$, for
every $\epsilon>0$ all finite internal entries are at least
$(\lambda_C-\epsilon)t$ except on a set of probability at most
$\epsilon$ for all sufficiently large $t$. The accuracy and
exceptional probability can be specified separately by using their
minimum. This lemma concerns the digit matrices alone. The guarded
steps in the statement of L1201 enter only its separate arithmetic
argument.

Fix a suffix $z$, to be chosen in §4. Consider words below the leading
one of the form $e e h e e z$, and call $g=E\,\mathrm{supp}(N_h)E$
their group element. Write $U=\mathrm{supp}(u)$ and
$B=\mathrm{supp}(N_zv)$. For $g\in G$, call $C$ available if there
are states $a\in U,b\in B,c_0,c_1\in C$ with

$$
            a\xrightarrow{E}c_0\xrightarrow{g|_C}c_1
                         \xrightarrow{E}b .
$$

Here the middle relation is restricted to states in $C$. Put
$\lambda(g)=\max\{\lambda_C:C\text{ available and surviving}\}$,
with empty maximum zero. Let $g_*$ minimize this number over $G$
and set $\lambda=\lambda(g_*)$.

Two observations justify using the same number in an upper and a lower
bound.

1. Suppose a contributing path stays in $C$ throughout an occurrence
   of $e^{D+3}$ in $h$. At the internal cuts between copies it
   repeats a state $c\in C$, so $E_{cc}=1$. This proves $C$
   survives. Cut there. The prefix and suffix supports $A,B'$ from
   the beginning to the end of the whole $e e h e e$ core belong
   to $G$, and $AB'=g$. For the actual entrance and exit states
   we have $a\xrightarrow A c\xrightarrow{B'} b$.
   Since $A^{-1}A=B'(B')^{-1}=E$, choose
   $c\xrightarrow{A^{-1}}c_0\xrightarrow A c$ and
   $c\xrightarrow{B'}c_1\xrightarrow{(B')^{-1}}c$.
   These return paths keep $c_0,c_1$ in $C$. Composition gives
   $a\xrightarrow E c_0\xrightarrow{g|_C}c_1\xrightarrow E b$.
   Thus every such component is available.
2. Conversely, availability lets a path read the first $e$ to enter
   $C$, all of $e h e$ internally, and the last $e$ to exit.
   On any long subinterval of $e h e$, fix that path's two cut
   states. The corresponding internal entry is finite, so one can
   substitute a maximizing internal path with those very endpoints.
   This works simultaneously on disjoint intervals. All omitted finite
   weights are nonnegative.

### A3. Bounds based on finite binary windows

Here and below $\ell$ counts digits below the leading one. Fix an
arbitrary error budget $\eta>0$. The following two bounds have
additive errors of at most $\eta\ell+O(1)$. Constants in $O(1)$
may depend on fixed words, window sizes and the interpretation.

For the upper bound, allow a bounded number of fixed-length pieces in
the digit string. Divide the other pieces into a fixed number of
macroscopic intervals of length at most $\delta\ell+O(1)$, with
lengths tending to infinity. Require that their sliding windows of one
sufficiently large fixed size have frequencies sufficiently close to
uniform. Small $\delta$, the window size and its tolerance may all be
chosen in advance. Each interval then contains $e^{D+3}$. A maximizing
path changes component at most $D-1$ times. Intervals containing such
a change cost at most $DM\delta\ell+O(1)$, including a bounded
contribution from boundary edges. Within every other interval the component is
surviving and available by §2. For each surviving $C$ choose $t_C$
with mean $f_C$ at length $t_C$ at most
$(\lambda_C+\eta/4)t_C$. The weight of the interval path is bounded
by the sum of $f_C$ over its length-$t_C$ sliding windows divided by
$t_C$, plus at most $2Mt_C$. To see this, split into disjoint
length-$t_C$ pieces for each of the $t_C$ offsets and average.
Uniformity of a larger fixed window implies the required shorter-window
tolerance, up to bounded end losses. Taking the tolerances and $\delta$
sufficiently small gives

$$
                         V(n)\le(\lambda(g)+\eta)\ell+O(1).       \tag{1}
$$

The fixed words can be put outside the tested intervals so all the
marker occurrences used in this argument lie in $h$.

For the lower bound suppose the middle contains two disjoint long
pieces, covering all but a bounded number of digits, each with marginal
law uniform or sufficiently close to uniform in total variation.
Simultaneously for all surviving components, C1 gives the required
lower bounds on all finite entries in each piece except on an
arbitrarily small probability, plus the two total-variation errors.
Observation 2 yields, on the good event,

$$
                         V(n)\ge(\lambda(g)-\eta)\ell-O(1).       \tag{2}
$$

If the maximum is empty the inequality follows from nonnegativity.
No independence of the two pieces, or of the endpoint group elements,
is required.

### A4. Rational pullbacks of either branch

The inverse of block $j$ on rationals is $u\mapsto(8u-j)/9$.
It is also an inverse on the specified 2-adic residue class. A suffix
consisting entirely of the target $i$ has fixed point $-i$. For a
prefix $a_0,\ldots,a_{J-1}$ with $a_{J-1}=1-i$, its pullback is

$$
     p=-A/9^J,\qquad A=i8^J+\sum_{j=0}^{J-1}a_j8^j9^{J-1-j}.
$$

The inequality $0<A<9^J$ follows because both inverse maps take $[-1,0]$ into itself, with
the last opposite digit sending $-i$ into the interior. Moreover
$A\equiv8^{J-1}(8i+1-i)\not\equiv0\bmod3$. The full power of 3
in the denominator therefore survives every choice of the earlier
digits. Any specified initial block prefix can be retained while $J$
is increased.

Put $D_0=9^J$, and let $r_j\in[0,2^j)$ be the residue of $p$.
There is a unique $h_j\in(0,D_0)$ satisfying

$$
       D_0r_j+A=2^jh_j,\qquad h_j\equiv 2^{-j}A\bmod D_0 .
$$

The $h_j$ traverse all units modulo $D_0$ periodically. Indeed 2
has order 2 modulo 3, and cubing $1+3^t u$ with $3\nmid u,t\ge1$
increases $v_3((1+3^t u)^3-1)$ from $t$ to $t+1$. Starting with
4 gives order $2\cdot3^{2J-1}$ modulo $3^{2J}$. Since
$r_j=\lfloor2^jh_j/D_0\rfloor$, the top $H$ bits of its padded
$j$-bit representation, for $j\ge H$, equal
$\lfloor2^H h_j/D_0\rfloor$. These are exactly the sliding windows
in sufficiently long padded low residues, read most significant bit
first. In a full period the count in a given $H$-bit cell differs
from $\varphi(D_0)/2^H$ by at most 2, by subtracting the multiples of
3 in an interval of length $D_0/2^H$. In an interval of length
tending to infinity, with $J$ fixed, the incomplete-period error in
frequency tends to zero. Thus arbitrarily accurate fixed-window
frequencies are possible in every macroscopic subinterval.

First use this fact just to obtain one occurrence of $ee$. An initial
run of the prescribed pullback itinerary, long enough to fix that
occurrence in the low $s$ bits, is a fixed block prefix $\beta$
with $s$ a multiple of 3. Write those low bits as $y_0 e e z$.
This fixes $z$, hence the group minimum in §2, before choosing any
probability tolerances. In a second application, extend $\beta$ to
some $J$ blocks ending with $1-i$, choosing $J$ large enough for
all the upper-bound window tolerances in §3. All pullbacks so obtained
still have those same low $s$ bits because a block prefix of $b$ letters
fixes the start modulo $8^b$ by the inverse formula. Keep this $J$
and prefix fixed henceforth.

### A5. Matching actual positive endpoints

Append $k$ target blocks, write $N=J+k,\ m=3N,\ P=9^N$, and let
$r$ be the low $m$ bits of this last pullback. All $r+2^m t$
follow the chosen blocks when positive. Indeed each inverse prescribes
its residue, and forward division consumes three bits of agreement.
The endpoints are

$$
                   x=r+2^m t,\qquad y=c+Pt,\qquad 0\le c<P .
$$

The last inequality follows also from the composite numerator
$Pr+\sum_{j<N}a_j8^j9^{N-1-j}$, whose sum term lies between 0 and
$P-8^N$. Let $r_0$ be the common low-$s$ residue fixed by
$\beta$. Set $\rho=(r_0-c)P^{-1}\bmod 2^s$ in $[0,2^s)$.

Choose $\tau_0$ with binary digits $1ee$ and
$\tau=4\tau_0$ (two slack zeros). Set

$$
       F_0=2m,\qquad t=\tau 2^{F+s}+2^s v_0+\rho,\quad
                   0\le v_0<2^F .
$$

Here $F$ is allowed a bounded increment above $F_0$, specified
below. The two endpoints agree on the low $s$ bits. Both also begin
with $1ee$ whenever

$$
            1\le P\,2^{-\lfloor\log_2 P\rfloor}
                    <(\tau+4)/(\tau+1).
$$

Indeed $t+c/P$ belongs to the half-open dyadic block with top integer
$\tau$, as does $t+r/2^m$ at the same scale $2^{F+s}$.
The inequality keeps the scaled top in $[\tau,\tau+4)$.
There are arbitrarily large such $k$, since $\log_2 9$ is
irrational and its multiples are dense modulo one. All the numerals
in the segment exceed 8, since $x$ is large and the maps expand.

Write $r$ in $m$ padded bits as $\xi e e z$, and write
$\rho$ in $s$ padded bits as $b_\rho$. For $x$ the group element
is $E\,\mathrm{supp}(00\,v_0\,b_\rho\,\xi)E$, using padded binary
words in this expression. Each $g\in G$ has a word $d_g$ with
$E\,\mathrm{supp}(d_g)E=g$. For any word $w$ of length $F_0$,
use $v_0=w e d_g e$, choosing $g$ so that

$$
       (E\,\mathrm{supp}(00w)E)\,g\,
       (E\,\mathrm{supp}(b_\rho\xi)E)=g_* .
$$

This is possible by the group law. Take
$K=2|e|+\max_g |d_g|$. In the experiment choosing $F$ uniformly
from $F_0,\ldots,F_0+K$, and then $v_0$ uniformly among $F$-bit
words, the event $g(x)=g_*$ has probability at least

$$
                         \gamma=2^{-K}/(K+1)>0 .
$$

The constructed choices for different $w$ have different first
$F_0$ digits. This bound is independent of $J,k$ and of the
prescribed intervening support.

For $x$, its long digit pieces are the $F$ uniform bits and the
padded $m$-bit residue with its fixed low suffix omitted. In each
macroscopic interval uniform bits have the required finite-window
frequencies with probability tending to one. This follows by the
variance bound $O_H(F)$ for counts of fixed $H$-bit words, since
disjoint windows are independent, followed by a finite union. The
other long piece has the deterministic frequencies in §4. Thus (1)
holds with probability tending to one.

For $y$, write $H_1=\lfloor y/2^{F+s}\rfloor$. Bits in positions
$[s,F+s)$, numbering positions from zero, are exactly uniform by
invertibility of $P\bmod2^F$. Furthermore

$$
       H_1=\tau P+\left\lfloor Pv_0/2^F+(P\rho+c)/2^{F+s}\right\rfloor .
$$

The second summand inside the floor lies in $[0,P/2^F)$.
Couple $v_0=\lfloor 2^F U_0\rfloor$ with uniform $U_0\in[0,1)$.
Then $H_1$ differs from $\tau P+\lfloor P U_0\rfloor$ only if
$P U_0$ lies within $P/2^F$ of an integer, an event of probability
at most $2P/2^F$. The comparison variable is uniform on $P$
consecutive integers. For $b=\lfloor\log_2 P\rfloor-\Delta$, its low
$b$ bits have total variation distance from uniform at most $2^b/P$.
These bits give the second long piece, disjoint from the first.
Choosing the fixed $\Delta$ sufficiently large keeps both pieces
inside $e h e$, and makes this last error arbitrarily small. Only
$O(1)$ bits are omitted. Also $P/2^{F_0}\to0$. Apply (2) with
total failure probability less than $\gamma/3$ for all large $k$.
The individual C1 thresholds may depend on $\gamma$. Since the bad
probability for (1) is also below $\gamma/3$, some $v_0,F$ satisfy
(1), (2) and $g(x)=g_*$ simultaneously.

### A6. Contradiction and scope

For these positive endpoints $\ell_y\ge\ell_x$ and
$\ell_x,\ell_y\le 11N+O(1)$, by $F=6N+O(1)$ and $P<2^{4N}$.
By minimization, $\lambda(g(y))\ge\lambda\ge0$. Consequently

$$
   V(x)-V(y)
       \le \lambda(\ell_x-\ell_y)+\eta(\ell_x+\ell_y)+O(1)
       \le 22\eta (J+k)+O(1).
$$

Use, for instance, $\eta=1/100$ from the outset, fix all constants,
then take sufficiently large allowed $k$. The bound is strictly
less than $k$. There are exactly $k$ selected uses in the tail,
and all prefix steps are weak. Section 1 gives $V(x)-V(y)\ge k$, a
contradiction for either choice of $i$. This rules out the first
arctic stage, which suffices for the stated all-arctic obstruction.

The long segments use different positive starting integers. The fixed
negative rational is used solely to compute their finite residues.
The lower bound (2) is a max-plus statement. Natural sum-product stages
can have much larger values on digit words, and are outside this result.

**Where the argument uses the class.** For a pair of blocks whose
common multiplier is below 1, the inequality $\ell_y\ge\ell_x$ of this
section fails on long segments, and the argument gives nothing; such a
pair can have a certificate. Section A4 needs an opposite digit. A
system with one of the two blocks alone has only its selected digit,
and the argument does not apply to it.

## Part B. The natural case for the class of L9960

**Theorem B.** In every finite positive dimension, arbitrary
natural-number affine interpretations weak on all nine forward transports
and on both $fffR\to00R,\ tttR\to22R$ fail to strictly orient either
block. Weakness compares every matrix entry and offset in reading-order
composition. Strictness additionally requires a larger first offset.
No positive-diagonal or triangularity condition is imposed. Together
with Theorem A this excludes every first stage of a staged certificate
in these two semirings, including the start of a sequence allowed to
switch semirings.

We work with a finite nonnegative integer digit automaton
$V(n)=uN_wv$ on the digits below the leading one. Such an automaton
comes from the homogeneous matrices of the proposed stage by
transposition, with the two markers absorbed into the boundary vectors.
Add a constant 1 by direct sum with a one-state automaton. Thus $V\ge1$
and its differences remain the same. Weak transports and a strict
terminal block imply a loss of at least one per selected use, as in
§1 of the arctic proof. Fix its branch $i$.

### B1. Comparing exponential rates

Use the support monoid, $E,e,G$, the fixed numeral form $eeh ee z$,
and availability of a component at $g=E\,\mathrm{supp}(h)E$ from
§2 of the arctic proof. The suffix $z$ is fixed by its §4 construction.
In this proof the size of a nonnegative matrix is the sum of its entries.
For a surviving component $C$ put

$$
       L_C=\inf_{n\ge1}\frac1n\,\mathbb E\log\|N_w|_C\|,\quad |w|=n
$$

under fair independent bits. These expectations divided by length converge
to their infimum by subadditivity. Their summands are nonnegative.

**Minimum-entry estimate.** For each $\epsilon>0$, on a uniform word
of length $n$ all finite logarithms of positive internal entries are
at least $(L_C-\epsilon)n$ with probability tending to one.
Here is a reduction to the binary max-plus lemma L1201 C1. Choose an
arbitrarily large block length $H$ coprime to the period of the support
graph of $C$, for instance one more than a multiple of that period.
Use states consisting of a state of $C$ and a buffer of fewer than $H$
bits. Unfinished buffers accumulate weight zero. On finishing a word
$v$ of length $H$, a transition from $a$ to $b$ of positive
matrix entry emits $\lfloor\log (N_v|_C)_{ab}\rfloor$ and clears the
buffer. Delete buffers that cannot complete a positive transition.
The empty-buffer states communicate because the lengths of walks from $a$
to $b$ include every sufficiently large length in their graph-period
class, including multiples of $H$. Every retained buffer is on a path
between empty buffers. The expanded binary graph is strongly connected,
and no word kills it since one can pad to a multiple of $H$ and use
survival of $C$.

Let $l_H$ be its C1 rate. The maximum arctic entry on uniform words
is at most $(l_H+\delta)n$ with probability tending to one for any
$\delta>0$, by splitting into independent blocks of a fixed length
attaining the infimum within $\delta/2$ and applying the bounded-variable
law of large numbers. On words of length divisible by $H$, each positive
ordinary entry is a sum over at most $D^{n/H}$ choices of intermediate
states, where $D$ is the original dimension. The largest log summand
lies between the corresponding expanded empty-buffer entry and that
entry plus $n/H$. It follows, also taking expectations using a
uniform linear bound on the logs, that

$$
                  L_C\le l_H+(1+\log D)/H .
$$

The difference between log size and maximum log entry is at most
$2\log D$. Conversely C1 lower-bounds every finite empty-buffer entry
by $(l_H-\delta)n$ with arbitrarily small fixed exceptional
probability for large $n$. Up to $H-1$ extra bits preserve the lower
bound with an $O(H)$ loss by splitting a positive path at the preceding
multiple of $H$. Choose $H$ first to make $(1+\log D)/H$ small.
This proves the estimate. The exceptional probability can be made
arbitrarily small independently of the required accuracy.

**Zero rate.** If $L_C=0$, every entry of every internal product in
$C$ is at most 1. An internal entry at least 2 could be closed with
a path of positive weight, giving a word with a diagonal entry at least
2 at some state $j$. In the internal support monoid take a nonempty
minimal idempotent $T$ with word $t$. For each $T$-reflexive
state $a$, choose paths $a\to j\to a$ with the heavy loop at $j$
in between. Sandwich the resulting word with $t$, then take a
positive power giving support $T$ in the corner group. Its $aa$
entry is at least 2. Concatenate one such word for every reflexive state
and sandwich again by $t$. The resulting word $v_C$ has support
$T$ and *every* positive entry at least 2. Indeed every edge of
$T=T^k$ factors through a reflexive state, by repetition on a long
factorization, and every other factor with support $T$ has a positive
loop at that state. Any path through disjoint occurrences of $v_C$
can thus be given multiplicity at least $2^{\#\text{occurrences}}$.
Since there is always at least one path in $C$, testing disjoint slots of
length $|v_C|$ in uniform bits gives $L_C\ge
2^{-|v_C|}\log(2)/|v_C|>0$. This contradiction proves the assertion.

For a group element $g$ take $L(g)$ to be the maximum $L_C$ of
its available surviving components, with empty maximum zero. The
upper/lower comparison in §§3–5 of the arctic proof applies to
$\log V$ with these rates. For clarity, on the source expand paths
by the at most $D-1$ changes of component, their positions and their
incident states. There are $O((1+\ell)^D)$ possibilities and fixed
bounded crossing factors. In the logarithm this costs $O(\log(2+\ell))$.
For one itinerary a segment in a single component contributes at most
the logarithm of its internal product size. On the fixed macroscopic
intervals without crossings, the same marker factorization proves
availability and survival, and averaging offsets of a fixed block size
gives the upper bound by submultiplicativity of matrix size on each
component. Intervals meeting a change, and the bounded pieces, have
log size $O(1+\text{length})$. On the output an available surviving
component contributes the product of two internal entries from its
long digit pieces. The minimum-entry estimate gives the lower bound.
All other factors along the joining path are positive integers.

The endpoints in §5 of the arctic proof have
$\ell_y-\ell_x=N\log_2(9/8)+O(1)$, $\ell_x+\ell_y\le22N+O(1)$.
Choose the source group element minimizing $L(g)$. If its minimum
were positive, choose the two errors sufficiently small in comparison
with $L(g)\log_2(9/8)$ and then take $N$ large. The estimates give
$\log V(y)>\log V(x)$, contradicting weakness. We have found a
$g_s\in G$ for which all available surviving internal products are
0/1. The positive expansion margin is used here.

### B2. An identity word forcing every accessible heavy loop

For each $g\in G$, form the natural series in the variable word $h$

$$
     S_g(h)={\bf1}_{E\,\mathrm{supp}(h)E=g}\,uN_{eeh ee z}v .
$$

It is represented by the product of the digit automaton with the
deterministic finite automaton computing the support test. Absorb the
fixed words into the boundaries and trim to reachable and coreachable
states. Call $g$ heavy if some word has diagonal entry at least 2
in this trimmed representation. Otherwise call it light. In a light
representation every internal component product is 0/1 by closing a
positive return path. Counting crossing positions gives a polynomial
bound on every value.

For every integer $t\ge1$ there is a binary word $W_t$ of length
$O(t+1)$ such that forcing $W_t$ at an interior position of $h$
makes $V\ge2^t$ whenever the *whole* core has heavy type. Constants
are fixed by the automaton. Here and below the value on the whole core
includes the original boundary vectors and suffix $z$.

For a heavy $g$ choose words $s,w,d$ realizing entrance, heavy
loop, and exit in its masked automaton. Thus the interior word $s w^t d$
has type $g$ for every $t$. In the original state graph there is
an entrance from $u$ across $ee s$ to a state $j$, an exit
across $d ee z$ to $v$, and $(N_{w^t})_{jj}\ge2^t$.
For each $a,b\in G$ with $ab=g$ heavy, make a word of support $E$
by concatenating a representative of support $a^{-1}$, the word
$ee s w^t d ee$, and a representative of support $b^{-1}$.
Any corner group element has a representative starting and ending in
$e$ by sandwiching. The support is $a^{-1}gb^{-1}=E$.
Concatenate all these words in fixed order, putting a copy of $e$
at either end of the concatenation. This is $W_t$ (if there are no
heavy types, the lower-bound requirement is vacuous).

In an occurrence, let $a$ be the prefix support from the start of the
core through the first $e$ of $W_t$, and $b$ the suffix support
from its last $e$ through the end of the core. Both belong to $G$,
and $ab$ is the total type. All intervening identity factors keep
these group elements. At the factor for this pair the prefix extended
by $a^{-1}$ and the suffix preceded by $b^{-1}$ both have support
$E$. The previous entrance to $j$ and exit from $j$ remain
possible since $E^2=E$ and the heavy subword itself begins and ends
in $ee$. The multiplicity $2^t$ is retained between the same
states. This proves the uniform assertion even for noncommuting groups.

### B3. A light type exists

Use the arithmetic of the arctic proof with a fixed rational source
tail whose period contains $e^{D+3}$, retaining the fixed low
$ee z$. Choose it by §4 there. Along its length-$m$ truncations
the gaps between these markers are bounded, independently of $m$.
Take the free-bit length $F=5m+O(1)$ and prescribe $W_t$ in the
output at bit $s+2m$ (positions counted from the low end). The
bits are prescribed in the order in which the automaton will read
them. We use $t=\lceil A\log_2(m+2)\rceil$, with $A$ fixed later.

Here are the conditional digit laws, also needed below. Write
$j=2m,\ q=|W_t|,\ v_0=u_0+2^j v_1+2^{j+q}h_0$ with respective
widths $j,q,F-j-q$. After removing $s$ low bits the output is
an affine function $Pv_0+b_0$ modulo $2^F$, $P=9^{m/3}$ odd,
with $b_0$ fixed. Prescribing the output window fixes

$$
        v_1=P^{-1}\bigl(w-\lfloor(Pu_0+b_0)/2^j\rfloor\bigr)
                   \pmod {2^q}.
$$

For each $u_0,h_0$ there is one choice, so those two words remain
independent and uniform. The marginal of $v_1$ has total variation
distance from uniform at most $2^q/(2P)+(P+2)/(2\cdot2^j)$ by
L1209 proof §2 (the cell count for an interval of length $P$).
This tends to zero exponentially for every fixed $A$. Window
prescriptions will always be sampled *after* choosing the block
schedule and free length, preserving the stated law of the schedule.

The cell estimate is uniform in $b_0$, including its dependence on
the whole prescribed schedule.

One may steer the source group element to $g_s$ on a conditional
fraction bounded below independently of $A,m$. In the variable
length experiment of the arctic proof, insert $e d_g e$ at the
*top* of $v_0$, above all the prescribed bits, leaving $5m$
ordinary free positions below it. For any fixed lower free choices
choose $g$ to make the total
$(E\,\mathrm{supp}(00)E)\,g\,(E\,\mathrm{supp}(\text{rest})E)=g_s$.
The output prescription in lower positions is independent of the added
top bits. The same counting bound
$2^{-K}/(K+1)$ holds conditional on the prescribed word.

In each of the two uniform source pieces every interval of length
$c_0\log(m+2)$ contains $e^{D+3}$ with probability tending to one,
for $c_0$ sufficiently large and independent of $A$. This follows
from testing disjoint slots and a union bound over $O(m)$ positions.
The same holds in the nearly uniform $O_A(\log m)$-bit bridge, with
the same $c_0$. Include the bounded-gap fixed periodic piece and
the bounded joins. The maximum marker-free gap is then at most
$c_1\log(m+2)+O(1)$, with $c_1$ independent of $A$.
On the event of type $g_s$, a contributing path can spend more
than this time in a component only if it contains a whole marker
internally, in which case §1 and the support calculation give an
internal product of entries at most 1. All other sojourns cost at
most $(1+D\max N_b)^{c_1\log(m+2)+O(1)}$ each. Counting the bounded
number of crossings and their possible positions gives

$$
                           V(x)\le C_A(m+2)^p
$$

on a positive conditional fraction, with $p$ independent of $A$.
Take $A>p+1$. Choose $k$ along the mantissa subsequence so that
both endpoints have the required top and bottom markers. If all types
were heavy, §2 would give $V(y)\ge2^t>V(x)$ for large $k$, in
contradiction with weakness. At least one type is light.

### B4. Finite segments with controlled source windows

The final comparison uses a different distribution of *finite* schedules.
Retain any specified initial native block prefix. Append $k$ independent
packets. A packet is $0^a b$, where $a,b$ are two independent fair
bits, and different packets use independent bits. Thus its native length
is 1 or 2. Write $N$ for total native length, $m=3N$ and $P=9^N$.
With probability tending to one there are at least $k/3$ uses of the
chosen branch, just by counting the $b$'s. Always
$\ell_y-\ell_x=N\log_2(9/8)+O(1)$ and both lengths are $O(k)$.

The following two properties of the padded input residue $r$ are
needed for the polynomial comparison.

* Its fixed sliding-window frequencies can be made arbitrarily close to
  uniform with arbitrarily high probability for all sufficiently large
  $k$.
* For each fixed nonempty binary marker $p$, the expected number of
  beginnings of $p$-free length-$l$ intervals is at most
  $C(k+1)(l+1)\exp(-cl)$, with fixed positive $c,C$, after adjusting
  constants for the initially fixed low digits.

We verify the transfer of the interval smoothing in L1201 proof §D.
The exact residue for native digits $b_j$ here is

$$
                   r=-\sum_{j=0}^{N-1} b_j\,8^j9^{-j-1}\pmod {8^N}.
$$

Fix the contents of any bounded number of final packets. Given an
arbitrary old prefix, allow many fresh packets, followed by $I$ fresh
packets with distinguished terminal bits, then $T$ fresh spacer
packets, before the fixed final packets. Conditional on the lengths in
the last three groups, the distinguished bits are independent fair
coins. Ignore all but the top $V_0$ bits of the residue, with $V_0$
fixed large enough to include all of those groups (use six bits per
packet). Flipping one distinguished bit translates the retained residue
modulo $2^{V_0}$ by

$$
        2^{\,V_0-3(N-j)} u_j\,w,\qquad
                  w=9^{-S}\pmod {2^{V_0}},
$$

where $S$ is the number of native steps in the fresh early packets.
The odd $u_j$ are fixed after conditioning on the old prefix and late
lengths. There is no floor error because all changes are multiples of
the discarded power of 2. The displayed valuations are distinct. By
choosing $T$ large they are all at most $V_0-H-b-3$, where $H$
is the desired number of top bits and $b$ is a fixed slack. For
$l$ fresh early packets, $S=l+\operatorname{Binomial}(l,1/2)$.
Modulo the fixed order of 9 the binomial tends to uniform, uniformly
in additive shifts. For instance a fixed group of sufficiently many
trials gives positive probability to every residue, and convolution
contracts total variation thereafter. Repeated squaring gives
$v_2(9^{2^t}-1)=t+3$, hence $w$ tends to uniform on $1\bmod8$.
An arbitrary translation of the coin sum can depend on these early
digits.

Here are the interval estimates that remove the translation. Write
$n_0=2^{V_0}, h_0=n_0/2^H, h_1=h_0/2^b$, and $l_0=h_0+h_1$.
For the distribution $\mu_w$ of the coin sum, put

$$
 Q(\mu_w)=\sum_x
   \left(\mu_w(x+[0,l_0))-\frac{l_0}{n_0}\right)^2 .
$$

The intervals are cyclic integer intervals. This expression is
translation invariant. Expanding the square expresses it as the
expected overlap of two translated length-$l_0$ intervals minus
$l_0^2/n_0$, using two independent coin sums. If the choices differ,
the first unequal coin in order of increasing valuation fixes the
valuation of their difference before multiplication by $w$. Under
uniform $w$ the difference is uniform on a coset of a subgroup of
step dividing $h_1$. The mean overlap on this coset is $l_0^2/n_0$
since $l_0$ is divisible by that step. Identical choices have
probability $2^{-I}$. Consequently

$$
        \mathbb E_w Q(\mu_w)=2^{-I}(l_0-l_0^2/n_0).
$$

The deviation from uniform of the top $H$ bits in any translate
satisfies the interval-to-cell estimate of L1201 §D,

$$
 \sum_{\text{cells }B}|\mu(B)-2^{-H}|
 \ \le\ 2^{1-b}+\frac{Q(\mu)}{\nu(h_1+1)}+2^H\nu
                  \qquad(\nu>0).
$$

It follows by averaging over the $h_1+1$ length-$l_0$ intervals
covering each cell and using $|x|\le x^2/(2\nu)+\nu/2$.
Choose $b,\nu,I$ in that order to make the bound in expectation as
small as required, then $T,V_0$, and finally the early packet count.
This proves that the top $H$ added digits are arbitrarily close to
uniform, conditional on any old prefix and any bounded fixed terminal
packet string. All parameters are fixed before the total length grows.

For the first property divide the schedule into chunks of a large fixed
number of packets. With a chunk fixed, apply the preceding fact at its
known bit length to the top digits of the residue through
that chunk, using preceding fresh packets. By nesting these are exactly
its added digits. The variance bound for fixed windows of independent
bits makes the expected fraction of bad chunks arbitrarily small.
Markov's inequality controls their proportion, and chunk-boundary and
initial-chunk losses are arbitrarily small. Lengths differ by at most
a factor two. For the second property, choose a fixed number of terminal
packets holding at least $|p|$ bits and enough fresh packets before
them that the probability of seeing $p$ in their top bits is at least
$2^{-|p|-1}$, conditional on the entire old prefix. In consecutive
disjoint groups of this fixed size, $j$ consecutive failures have
probability at most $(1-2^{-|p|-1})^j$, by iterated conditioning.
An interval of $l$ digits covers at least $\lfloor l/B\rfloor-2$
such groups for a fixed maximum digit length $B$. Charge starts to
their initial group, with at most $B$ starts per group. This proves
the bound, including fixed ends by adjustment of constants.

### B5. The polynomial reader and its endpoint configurations

On the variable interior $h$ define the natural digit series

$$
                          Y(h)=1+\sum_{g\ {\rm light}} S_g(h).
$$

Use the disjoint union of the trimmed light representations and a
constant state. Every internal component product is 0/1 by construction.
There are constants $A_0,d_0$ such that
$Y(h)\le A_0(1+|h|)^{d_0}$ on every word, by counting the changes
of component. On light endpoints $Y=1+V$.

We specify the polynomial comparison consumed from the proof of L1205.
This is important because its hypotheses on the guarded steps of its
own system only established
its own internal 0/1 bound and arithmetic input. Both have been
supplied anew here. In a natural automaton with 0/1 internal products
take the finite monoid of block-diagonal internal products on its
surviving components. Choose a marker $p$ whose internal image is a
minimal idempotent, killing every other internal component. Put
$P_0=p^{D_Y+1}$, where $D_Y$ is the reader dimension. On words

$$
                h=P_0\,u'\,P_0 z',\qquad
                s'=\mu_{\rm int}(P_0u'P_0),
$$

the following conclusions are the deterministic identities (D), (Z),
(L), (I) of L1205 proof §§2–5, with its truncation estimates in §9.

1. There are nonnegative constants $C_d(s')$ for $0\le d<D_Y$.
   If $C_d(s')=0$, the entire degree-$d$ term is identically zero
   on that configuration. If all positive-degree coefficients vanish
   the value is exactly the fixed degree-zero constant on every such
   word.
2. If $d\ge1$ is the largest degree with $C_d(s')>0$, then for any
   $\epsilon>0$ the upper estimate
   $Y(h)\le(C_d(s')+\epsilon)|h|^d$ holds on the source good events
   described below. The lower estimate
   $Y(h)\ge(C_d(s')-\epsilon)|h|^d$ holds on the output good events.
   These estimates are simultaneous over the finitely many possible
   configurations and are uniform in the entering finite states.

For precision, the cited expansion splits paths at their component
changes. The long sojourns contain $p$. Each intervening detour
has a finite label formed from indices and internal support products and
a range extending through the next $p$. Degree counts detours. In
(D) the terms are ordered, nonoverlapping detours with nonnegative
coefficients depending on $s'$ and their labels. A detour weight of
range $r$ is at most $C(r+1)^d$ for fixed constants and requires
a $p$-free subinterval of length at least $r/C-1$. Its label's
stationary mean $Q_\lambda$ is obtained by summing over ranges on
uniform bits. For a recurrent label, zero mean kills every occurrence
exactly, giving (Z). The leading coefficients are sums of products
of these means times the finite configuration coefficients, divided by
the factorial of the degree. For each fixed range truncation, (L)
compares all prefix sums with these stationary means using fixed
sliding-window frequencies and the finite-state mean-square law.
Ordered summation by parts (I) produces the stated powers of length.
For a lower bound keep only bounded ranges and discard their $O(1)$
boundary gaps. For an upper bound one must also bound the total weight
in omitted long ranges. This last requirement is checked below.
We use this comparison for the reader $Y$ with globally bounded
internal products.

Arrange for the *same* marker to track the original type. Take the
joint finite monoid of the original Boolean supports and the internal
monoid just described. Choose a word in its minimal ideal, include the
concatenated killing words of the other components of $Y$, sandwich
by the original $e$, and take an idempotent positive power. This
word is $p$. Its joint image $J_0$ belongs to the minimal ideal,
its projection to the internal monoid is a minimal idempotent there
(the projection is onto), and its original projection is an idempotent
in $G$, hence $E$. The constant state ensures a surviving component.
Writing $\mu$ for the joint morphism, the joint configurations

$$
                  s=\mu(P_0 u' P_0)\in G'=J_0\mu(\{0,1\}^*)J_0
$$

constitute a group. Surjectivity of its projection onto $G$ follows since any
$E\,\mathrm{supp}(w)E$ is the projection of $J_0\mu(w)J_0$.
The polynomial configuration is the internal projection of $s$.
The original type equals
$\mathrm{proj}_{G}(s)\,(E\,\mathrm{supp}(z')E)$.
In particular there are joint configurations of light type for
every fixed $z'$.

Choose the common top to be $1eeP_0$ with the two slack zeros at
the source, and extend the fixed arithmetic prefix until its fixed
low bits contain $P_0$ above the old fixed $ee z$. Section 4 of the
arctic proof produces the required occurrence after any fixed prefix
by extending it through an opposite final digit and taking a sufficiently
long period truncation. This fixes a suffix $P_0 z' ee z$ independently
of subsequent random packets. Increase the fixed low modulus $2^s$
of the arithmetic formula to include that suffix (in that formula
only, $s$ denotes a bit count). Use §4's random packets after this
new prefix. The near-one mantissa event giving the common top has a
fixed positive probability. Indeed the lengths of a fixed number
$L$ of last packets take every value $L,\ldots,2L$ with positive
probability. A sufficiently long initial segment of the irrational
rotation by $\log_2 9$ meets the required open arc from every phase.
The resulting minimum probability is independent of $k$.

Choose a desired light joint configuration at the source. The group
steering of §3 applies with $P_0,G'$ and the variable interior
starting and ending at the two $P_0$'s. It gives a fixed positive
conditional fraction for the source configuration at every schedule.
The added steering word can be above all forced output positions.
Use $F=5m+O(1), j=2m$ as previously and force the original
$W_t$ inside the output with $t=\lceil(d_0+2)\log_2(m+2)\rceil$.
On a light source $V(x)\le A_0(1+|h_x|)^{d_0}$. A heavy output
would have $V(y)\ge2^t>V(x)$ for large $m$, contradicting the
assumed weak descent. Thus on these actual segments with a common
top, every light source has a light endpoint. No weakness of the
masked reader on intermediate steps is being assumed.

### B6. Verifying the polynomial estimates on these segments

Choose the schedule first, then choose the length mixture and the
uniform source bits conditionally on the prescribed output window.
The source has the growing pieces $h_0,v_1,u_0$ from §3 and the
Terras residue from §4. The outer fixed words and the low correction
have bounded total length. The upper and lower long free pieces are
exactly uniform, and the bridge has exponentially small total-variation
error. The arithmetic residue has §4's fixed-window frequencies. These
properties give (L) for any fixed truncation, also across finitely many
joins with $O(1)$ boundary loss. Alternatively the $O(\log m)$-bit
bridge can simply be omitted when testing bounded windows.

For long detours use their $p$-free subinterval and polynomial range
weight from §5. A detour of range $r$, above a fixed threshold,
has an entirely internal $p$-free subinterval of length at least
$r/C'-O(1)$ in one of the four growing pieces. This follows by
splitting at the boundedly many joins, including the bounded zones.
At most $r+1$ beginnings of a detour can charge a given subinterval
beginning. The uniform-word disjoint-slot bound and §4's second
property therefore bound the expected total of range $>R$, divided
by $k+1$, by a sum of polynomial-times-exponential terms tending to
zero as $R\to\infty$, plus $o(1)$ as $k\to\infty$.
For the bridge its exponentially small total-variation error can
multiply at most a fixed polynomial in $m$, by the range-weight
bound. Source lengths are $O(k)$ for all schedules, and the bounds
on the uniform pieces hold conditionally on each schedule and length.
Thus Markov's inequality supplies the required upper-bound tail
estimate with any prescribed small failure probability. The parameter
order is truncation first, fixed windows next, $k$ last.

For the output, bits below the forced window and above the fixed low
bits are exactly uniform by invertibility on $u_0\bmod2^j$. Bits
above that window through position $F+s-1$ are exactly uniform via
the independent $h_0$, conditionally on $u_0,v_1$. The high piece
above $F+s$ has a long nearly uniform part by the same interval count
as in the arctic proof §5. In detail, conditional on $u_0,v_1$,
vary $h_0$ over its $F-j-q$ bits. The high quotient is
$\tau P+\lfloor P h_0/2^{F-j-q}+\theta\rfloor$ with
$0\le\theta<P/2^{F-j-q}$. Its low
$\lfloor\log_2 P\rfloor-\Delta$ bits approach uniform within
$2^{-\Delta}+2P/2^{F-j-q}$. Here $F-j-q=3m-O(\log m)$.
Apart from the forced $O(\log m)$ word and bounded zones, these
three pieces cover the output. For bounded truncations omissions of
$O(\log m)$ positions give $o(m)$ prefix-sum error, and hence
$o(m^d)$ error in degree $d$. The lower bound uses only truncated
detours, so arbitrary weights inside the forced word need no upper
estimate. There is no independence requirement among the three pieces.

For the intersection of events, let $a>0$ be the schedule probability
bound for the common top and $b>0$ the conditional steering fraction.
Their intersection has probability at least $ab$. The event of
$k/3$ selected uses fails with probability tending to zero. The
window, tail and endpoint bad probabilities can each be made less than
$ab/10$ in total for its group, using the finite number of estimates,
the order of choices above, and large fixed $\Delta$. Hence the two
polynomial estimates and both arithmetic and group conditions hold
simultaneously at arbitrarily large $k$.

### B7. The first stage cannot delete a block

If every light joint configuration has some positive-degree coefficient,
take one of least highest degree $d\ge1$, and within that degree of
least positive leading coefficient $C$. Steer the source to it. The
output is light and has degree at least $d$. If its degree is larger,
its lower estimate eventually exceeds the source upper estimate, since
there are finitely many coefficients and $m$ tends to infinity. At
equal degree its coefficient is at least $C$. The two interior lengths
satisfy $|h_y|/|h_x|\ge1+c$ for some fixed $c>0$ for all large
$k$, by positive expansion and their linear length bounds. Choose
$\epsilon>0$ small enough that
$(C-\epsilon)(1+c)^d>C+\epsilon$. Again $Y(h_y)>Y(h_x)$,
contradicting $V(y)\le V(x)$ on these two light endpoints.

There is therefore a light joint configuration with every positive
degree zero. By (Z) its value $Y(h_x)$ is a fixed constant exactly,
even on exceptional digit strings. Steer to that configuration on
arbitrarily long segments with at least $k/3$ selected uses. At the
source $V(x)=Y(h_x)-1$. Actual weak steps and strict uses give
$V(x)\ge V(y)+k/3$, impossible for that constant. This works for
both choices of the proposed strict block, proving the theorem.

A pair of blocks whose common multiplier is below 1 contracts, so the
growth comparisons in §§1 and 7 do not give these contradictions for
it. A system with one block alone is consistent with the proof because
neither the opposite-digit pullback nor the random two-branch packet
family belongs to it. All comparisons above concern finite positive
segments. They establish the obstruction to this certificate scheme
without deciding either native exclusion.

## Part C. Both cases for the class of L9400

**Theorem C.** Keep all nine forward transports and
the two terminal rules $tfttfttR\to20111R,\ ftfftttR\to02211R$.
No first stage of a staged certificate, in any finite positive dimension
with unrestricted symbol entries, makes either block strict. This holds for
both nonnegative natural and nonnegative arctic affine maps, in reading
order and with entrywise weakness. Strictness uses the first offset in
the natural case and the first row with its offset in the arctic case,
allowing two bottom entries. Arctic symbols preserve a finite first
coordinate. Consequently no sequence using either or both semirings
can complete the certificate for this pair.

We use the digit-automaton arguments of Parts A and B. This
transfer verifies all their arithmetic inputs on $z$ itself. A change
of coordinate in the orbit need not preserve the form of its binary
digit reader.

### C1. Actual segments and uses

Write $a=243,\ Q=128,\ b_0=287,\ b_1=251$, and
$G_j(z)=(az+b_j)/Q$ at its integral residue. On an ordinary canonical
numeral the suffixes represent 91 and 39. Their new ternary suffixes
represent 175 and 76, respectively. Thus $128u+91\mapsto243u+175$
and $128u+39\mapsto243u+76$. Above 128 every admissible canonical
step exposes its suffix below the leading one. The nine transports
normalize its result, giving the canonical numeral for $G_j(z)$.
Therefore §1 of the arctic proof gives a weak canonical digit reader
with a unit drop per use of a strict block, in either semiring. These
are the guarded maps of L9400.

For a word $j_0,\ldots,j_{N-1}$, put $m=7N,\ P=a^N$ and

$$
       C=\sum_{l=0}^{N-1} b_{j_l}Q^l a^{N-1-l},\quad
       r=-P^{-1}C\bmod 2^m,\quad c=(P r+C)/2^m,\quad 0\le r<2^m .
$$

The inverse $u\mapsto(Qu-b_j)/a$ on the 2-adic integers lands in
the unique admitted residue of branch $j$. Prescribing $N$ branches
prescribes exactly the starting residue $r$ modulo $2^m$. Hence
$x=r+2^m t$ and $y=c+Pt$ are the endpoints of that actual segment
for every sufficiently large positive $t$. All intermediate values
are large since every step expands. Also

$$
  0<C\le {287\over115}(P-2^m)<\tfrac52P,\qquad 0<c<P .
$$

For the upper bound on $c$, the first guard gives
$r\equiv39$ or $91\bmod128$, hence $r\le2^m-37$.

### C2. Pullbacks and binary windows

Fix the chosen strict branch $i$. Its rational fixed point is
$p_i=-b_i/115$. Both inverse maps are convex combinations of the
argument and their own fixed point, with coefficient $128/243$ on
the argument. Their iterates starting at $p_i$ stay between
$-287/115$ and $-251/115$. Pull $p_i$ back through $J$ steps
whose last branch is $1-i$. The first inverse applied has numerator
up to sign

$$
          Qb_i+115b_{1-i}=Q(b_i-b_{1-i})+243 b_{1-i}.
$$

Its 3-valuation is exactly 2 since $b_i-b_{1-i}=\pm36$. Its
denominator before reduction is $115\cdot 3^5$. Both $b_i$ and
$Q$ are units modulo 115, so this factor persists. Each further
inverse adds exactly five powers of 3 to the reduced denominator
because its new numerator modulo 3 is the old unit numerator times $Q$.
Its primeness to 115 is preserved by the same unit multiplication.
Thus the pullback in lowest terms is

$$
                   p=-A/D,\qquad D=115\,3^{5J-2},\qquad 2D<A<3D .
$$

An arbitrary fixed initial block prefix can be retained as $J$
increases, by appending enough letters before the last opposite digit.

For the $l$ low bits $r_l$ of $p$, let
$h_l=(D r_l+A)/2^l$. For $l\ge7$ it is the unique unit in
$(0,D)$ congruent to $2^{-l}A\bmod D$, since the first guard
gives $r_l\le2^l-37$ and $A<3D$. For $l\ge H+7$ the top
$H$ bits of the padded $r_l$ satisfy

$$
       \lfloor r_l/2^{l-H}\rfloor=\lfloor 2^H h_l/D\rfloor .
$$

Indeed $\lfloor2^lh_l/D\rfloor=r_l+2$, and adding 2 to a number
whose low seven bits represent 39 or 91 preserves every higher bit.

The order of 2 modulo 115 is 44. Its orders modulo 5 and 23 are 4 and
11, with $2^{11}=2048\equiv1\bmod23$. Moreover
$v_3(2^{44}-1)=1$, by $2^{44}=4^{22}\equiv1+3\cdot22\bmod9$.
Put $\alpha=5J-2$. On each index class modulo 44 the successive
$h_l$ cover a whole residue class modulo $345=3\cdot115$ in
$[0,D)$. In fact $2^{-44}\equiv1\bmod345$, and its order modulo
$3^\alpha$ is $3^{\alpha-1}$ by cubing and the preceding valuation.
This is the number of points in the class. A binary window corresponds
to a half-open interval of length $D/2^H$. The number of points of
that evenly spaced class in the interval differs from
$3^{\alpha-1}/2^H$ by at most 1. Thus as $J$ increases the
fixed-window frequencies of a complete period approach uniform for
*every* permitted numerator. For fixed $J$ and intervals growing
in length, the incomplete-period ends contribute $o(1)$ to the
frequency.

This gives precisely the two uses of rational tails in the arctic and
ordinary arguments. First select a low marker and fix its digits in
a sufficiently long initial block prefix, and then choose a pullback
of as large a 3-denominator as the window accuracy requires. For the
ordinary proof's bounded-gap step, take a period containing the
specified marker and keep that period fixed. All compared starts are
positive representatives of finite truncations.

### C3. Common leading and trailing words

Use the parameters of §5 of the arctic proof with $m=7N,\ P=243^N$.
A prescribed low $s$-bit word shared by both endpoints is obtained
by choosing $\rho=(r_0-c)P^{-1}\bmod 2^s$ and

$$
                   t=\tau 2^{F+s}+2^s v+\rho .
$$

Here $\tau=4\tau_0$ contains the desired top and two slack zeros.
Because $c/P<1$, the scaled quantity
$(t+c/P)/2^{F+s}$ is in $[\tau,\tau+1)$. Thus the common top is
obtained on the open near-one mantissa interval

$$
             1< P\,2^{-\lfloor\log_2P\rfloor}<(\tau+4)/(\tau+1).
$$

For a fixed prefix followed by $k$ selected steps this occurs
infinitely often, by irrationality of $\log_2 243$. The source
group steering uses just the free digits of $v$ and the same finite
identity words as for L9960.

The middle $F$ bits of $y$ above its $s$ low bits are uniform.
For the high quotient the shift in the discretized uniform interval
is bounded by $P/2^F$, since $c<P$. The coupling in the
arctic proof gives total-variation error at most
$2P/2^F+2^{-\Delta}$ for its long high piece. In the conditional
experiment of the natural proof, take $j=2m,\ F=5m+O(1)$, force
the prescribed word of length $q=O(\log m)$ at output position
$s+j$, and apply the carry estimate of L1209 §2, uniform over
all integer translations. The high-piece bound on the output has $F-j-q$ in place of
$F$. For any required error $\epsilon>0$, first fix $\Delta$
with $2^{-\Delta}<\epsilon/2$, then take $N$ large enough to
make the discretization error less than $\epsilon/2$. This works
because $P<2^{8N}$, $2m=14N$ and $F-j-q=21N-O(\log N)$.
The interval error for a fixed $\Delta$ can have a positive limit.

For the arctic comparison $F=2m+O(1)$ gives
$\ell_x,\ell_y\le22N+O(1)$. The length gain in both comparisons is

$$
                 \ell_y-\ell_x=N\log_2(243/128)+O(1)>0
$$

for large $N$, and the natural comparison has $\ell_x,\ell_y=O(N)$
as well. Trimming fixed words in the polynomial reader preserves a
length ratio bounded below by $1+c_*$ for some $c_*>0$.

### C4. Fresh packets for the polynomial comparison

After a fixed prefix use independent packets $0^{2a'}d$, with
$a',d$ independent fair bits. Each packet takes 1 or 3 native
steps, with a fair distinguished branch $d$. At least $k/3$
selected uses in $k$ packets occur with probability tending to one.
The near-one mantissa event has probability bounded below uniformly
in $k$ because the lengths of a fixed number $L$ of final packets
run through $L+2r,\ 0\le r\le L$, and $2\log_2 243$ is irrational.

We verify the only changes in §4 of the natural proof's conditional
window estimate. The low residue is
$-\sum_l (287-36d_l)2^{7l}243^{-l-1}\bmod 2^{7N}$.
Flipping the distinguished branch at step $l$ translates this residue
by $36\cdot2^{7l}243^{-l-1}$. On retaining $V_0$ top bits the
translation has valuation $V_0-7(N-l)+2$, exactly. These valuations
are distinct at different selected packets. Allow up to 21 bits per
packet in the late window and choose the number of spacer packets
so that the greatest valuation is at most $V_0-H-b-3$ for prescribed
window size $H$ and slack $b$. The shared odd multiplier of the
coin increments from $l'$ early packets is

$$
          243^{-l'}(243^{-2})^{\operatorname{Binomial}(l',1/2)}.
$$

As $v_2(243^2-1)=3$, the second factor tends to uniform on
$1\bmod8$ modulo $2^{V_0}$, by the same squaring and finite
convolution argument. The fixed odd coset multiplier preserves the
overlap calculation. The offset from the nonzero baseline digit can
depend on the early choices and disappears by translation invariance
of the interval energy. Thus the top-window mixing, chunk frequency
and exponential marker-avoidance bounds of that section all hold.
These conclusions apply conditional on an arbitrary old prefix.

### C5. Excluding both first-stage choices

The support group, available-component bounds and minimum-entry lemma
in §§2–3 of the arctic proof are statements about
digit automata. Apply them with the common endpoint data just verified.
After steering a source to the minimum rate, the loss is at most
$44\eta N+O(1)$ for arbitrary fixed accuracy $\eta>0$.
With $N=J+k$, take $\eta<1/44$ and then $k$ large.
The $k$ selected tail steps require a loss of at least $k$.

For naturals, the positive length gain and the same true endpoints
give a zero exponential-rate configuration by §1 of
the natural proof. Its §2 identity word concerns
only Boolean support and integer path multiplicity. Section 2 above
gives its bounded-gap source, and §3 above verifies its conditional
free words, so the polynomial upper bound on the controlled source
and the existence of a light type follow exactly as in §3 of that
proof. For the masked polynomial reader, the finite joint group and
detour expansion use only the internal 0/1 property. The fresh-packet
bounds just proved give its source estimates, and the three conditional
output pieces give its lower estimate. The minimum-degree comparison
on light types forces a constant source configuration, while $k/3$
uses force an unbounded loss. This is the contradiction in §§5–7
of the natural proof. Both contradictions hold for either selected
branch and rule out the first stage.

The arithmetic calculation uses native positive $z$'s at both ends.
The factor 115 in their fixed-point pullbacks is included throughout.
An infinite positive run of L9400 and one of L9960 remain separate
arithmetic questions.
