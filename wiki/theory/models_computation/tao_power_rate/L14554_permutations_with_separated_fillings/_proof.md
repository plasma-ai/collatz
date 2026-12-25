---
name: theory/models_computation/tao_power_rate/L14554_permutations_with_separated_fillings/_proof
desc: |
  Switch adjacent pairs after the first disagreement.
  Use the common prefix for a joint progression comparison.
  The transposition average locates the mass on count slices.
tags: []
sources: []
created: 2026-12-24T06:23:18Z
updated: 2026-12-24T07:24:58Z
---

# theory/models_computation/tao_power_rate/L14554_permutations_with_separated_fillings/_proof

***

Use the [notation of L14554](_index.md). All logs are binary.
Use the finite-place rational Subspace Theorem as in L14137.

## 1. The difference of the decoded inputs

Each prefix of length $j$ determines one residue class modulo
$2^j$. Indeed adding $2^j$ to an input preserves those departures
and increases the cut site by the odd number $3^{J_j}$, so exactly
one lift gives each next bit. The affine formula gives
$$
 X(w)\equiv-\sum_{t<n} w_t 2^t3^{-J_{t+1}(w)}\pmod{2^n}.
$$
Let $i$ be the first hole and $d$ the first disagreement. They
need not coincide. Put $r=J_i$. Except on probability $o(1)$,
$r\ge\epsilon n/4$ by the binomial tail bound, since count
conditioning costs at most $n^B$. The suffix is prescribed
throughout and plays no role in this cost.

We show that $(X(w')-X(w))/2^n$ tends to uniform modulo one.
Use the adjacent switches of
[[theory/models_computation/tao_power_rate/L14066_input_residues_of_biased_parity_words/_proof|L14066]]
in the free gap just after $d$ up to the next hole or $s$.
Here $J_t(w')-J_t(w)=\Delta$ with $\Delta=\pm1$. Switching
a shared mixed pair at $t,t+1$ in both words changes one input
by $\pm 2^t3^{-J_t-1}$ modulo $2^n$ and the other by the same
formula with its own count and the same sign. All later counts
are unchanged. At any fixed nonzero integral frequency $k$,
the change in the character argument in turns is therefore,
up to sign,
$$
 \xi_t=2^{-j}[a3^{-E_t}]_{2^j},\qquad
 j=n-t,\quad E_t=1+\max(J_t(w),J_t(w')),\quad a=2k ,
$$
using centered residues. This potential change is known before
reading the pair.

On the stated lower bound for $r$, every fixed proportional
subinterval strictly inside that gap has a date with
$|\xi_t|\ge1/6$ for all large $n$. Otherwise
$3^{w_t}\xi_{t+1}=2\xi_t\bmod 1$ holds over the reals throughout
the subinterval since the absolute difference is below $5/6$.
Then $D=3^{E_t}2^j\xi_t$ is a constant integer, nonzero because
$2^j>|a|$. At the first and last dates respectively,
$$
 2^{j_{\max}}\mid D-a,\qquad
 3^{E_{\rm last}}\mid D,\qquad
 |D|\le 3^{E_{\rm last}}2^{j_{\min}}.
$$
On $(a,D)$ use coordinate forms at infinity and three, and
the first coordinate and the difference at two. The product
of local absolute values is at most
$|a|2^{j_{\min}-j_{\max}}$, exponentially small in $n$ at
height at most $2^{O(n)}$. Passing to primitive coordinates
does not increase this product by the product formula. The
Subspace Theorem confines the pairs to finitely many rational
lines, impossible along any such sequence since $|D/a|$
diverges.

Choose $K$ disjoint such intervals for fixed $K$, leaving a
linear number of free positions after the last. In each stop
just before the first qualifying pair wholly inside, using
the last available pair if the search fails. This fallback
is unnecessary on the high count event. For fair bits each
test has mixed probability $1/2$. For prescribed count the
remaining free letters are sampled without replacement.
Except with probability $o(1)$ every remaining pool up to the
last test has between one third and two thirds ones. Apply
the binomial tail bound to each deterministic remaining pool
before count conditioning, sum and multiply by at most $n^B$.
At a test with balanced pool the conditional mixed probability
given the past is at least $1/3$. Replacing trials at bad pools
by fresh Bernoulli trials of parameter $1/3$ gives stochastic
domination of the sum of $K$ independent such trials, by
sequential coupling. Thus the probability of fewer than $K/6$
mixed pairs is $O(\exp(-cK))+o(1)$ for an absolute $c>0$.

Reveal the stops, pair counts and remaining letters. Reversing
any selected mixed pair changes none of these data. All tests
up to its selection use only earlier letters, and later intervals
see the same running count. The orientations are independently
fair on this fiber under either sampling law. On the high count
event with at least $K/6$ mixed pairs the modulus of the averaged
character is at most $\cos(\pi/6)^{K/6}$ by multiplying the
two-point averages. Both events are determined by the fiber.
Send $n$ and then $K$ to infinity. The Fourier criterion gives
the claimed uniform limit, also along every sequence of allowed
parameters.

## 2. Replacing the common prefix

For a prefix $P$ of length $i$ write $T^i x=3^r2^{-i}x+V(P)$.
For an extension $u$ with $j$ ones,
$$
 V(Pu)=3^j2^{-|u|}V(P)+V(u).
$$
The terminal $t=T^n X(w)$ for a full word with $m$ ones is
the representative of $V(w)$ modulo $3^m$ in $[1,3^m]$.
Indeed subtracting $2^n$ from the input preserves the word
and lowers the terminal by $3^m$. Nonpositive inputs stay
nonpositive under the same formulas. Congruences of dyadic
rationals use inversion of two.

Retain $r$, the extensions and the low $b=\lfloor\sqrt n\rfloor$
trits of $V(P)$, replacing its residue modulo $3^r$ by a uniform
lift of those trits. Discard low $r$ first. To bound the cost,
at each $r$ take independent gaps of mass $2^{-g}$ for $g\ge1$,
with partial sums $L_j$. Reading ones from the right, counting
the last position as one, gives
$$
 V(P)=\sum_{j=1}^r 3^{j-1}2^{-L_j}.
$$
Weight by $\mathbf1_{L_r\le i}2^{L_r-i}$ to give each prefix
of count $r$ its fair mass $2^{-i}$. Apply L13756 (a1), E2,
at precision $r$ and low precision $b$. It retains $L_r$ so
the bounded weight is permitted. For fixed $r$ the outside
free letters enter the count condition only through their
own total, independently of the prefix order. Summing errors
then conditioning costs $O_A(n^{1+B}b^{-A})=o(1)$ for
$A>2B+4$. No count of exponentially small probability has
been used as a divisor.

Move the marks to date $n$. Through date $i$ the representative
of $P$ in $[1,2^i]$ exceeds $2^{i-\epsilon n/8}$ except on
exponentially small mass, by uniformity before conditioning.
All lifts along this prefix at any $j\le i$ therefore exceed
$$
 2^{i-j+J_j-\epsilon n/8}\ge 2^{r-\epsilon n/8}.
$$
After $i$ each intermediate site's residue modulo three to
the current count has $3^{r-b}$ equally likely possibilities
in the replacement law, by the extension formula. The event
of matching any fixed exceptional site modulo that power
at any such date costs $O(n3^{b-r})$ for the two words.
This residue test transfers back at $o(1)$ cost. Hence reading
the marks at the terminals and using the replacement changes
the joint law by $o(1)$.

## 3. Two terminal marks

Order the words by counts $m\le m'$, put $D=3^m$ and
$c=3^{m'-m}$, bounded by the hole bound. Given the retained
data, $t$ is uniform in one class modulo $3^{m-r+b}$ through
$D$. The other terminal satisfies
$$
 t'\equiv ct+H\pmod{cD},\qquad 0\le H<cD .
$$
The prefix contribution cancels modulo $cD$, so $H$ depends
only on $r$ and the extensions. Before replacement the circle
coordinate $H/(cD)$ differs from the corresponding normalized
input difference by $O(3^{-r})$. Indeed the normalized prefix
offset cancels exactly and $0\le V(u)/3^j\le 1/4$ by the
reverse gap formula with $L_l\ge l$. Interchanging the words
preserves distance to zero. By §1 the mass within fixed
$0<\rho<1/4$ of zero is at most $2\rho+o(1)$ and replacement
does not alter this test.

Off this event split at the wrap. Each interval has length
$R\ge\rho D-O(1)$ and $t'=ct+I$ there with $|I|\ge\rho cD$.
For some fixed $\beta<1$ depending on $\epsilon$ the class
modulus is at most $R^\beta$ since $r-b$ is linear in $n$.
Remove the class jointly for the two positive arguments
$t,ct+I$ by L14125. Use date
$\lceil\log(3^{m-r+b})/\gamma+\log R\rceil$ and retain first
entries through $R^\xi$ with $0<\xi<1-\beta$. At an entry
read the mark there since the cutoff contains the exception
set. In its absence read the mark at the comparison date.
The error is uniformly $o(1)$.

Now on the unrestricted interval replace the second mark by
that at $t+\lfloor I/c\rfloor$. Discard at most one zero.
L14382 proof (4) gives $F(3x+a)=F(x)$ for $a=0,1,2$ apart
from $o(D)$ integers up to any constant times $D$. Iterate
through the bounded power of three, with injective intermediate
arguments. The resulting shift has size comparable to $D$.
L14137 via the large shift comparison in L14382 proof §1 gives
the product law uniformly. Average the intervals with their
original weights and send $\rho$ to zero. This proves (1).
The single-word marginal follows by choosing another filling,
or directly by L13794 on the terminal progression.

## 4. The transposition moment

First take the unrestricted slices of (2). Write $F(w)$ for
$f(X(w))$ minus its natural mean. For a uniform transposition
$\tau$ of two distinct positions in $I$, independent of $w$,
$$
 \mathbb E F(w)^2=V+o(1),\qquad
 \mathbb E F(w)F(\tau w)=V/2+o(1).
$$
Indeed the prescribed count is $s/2+O_B(\sqrt{n\log n})$ by
the fair tail bound. Each of the four patterns at two positions
has probability $1/4+o(1)$ by sampling without replacement.
After specifying either pair of letters the remaining count
still has inverse polynomial fair mass, by the same ratio of
binomial coefficients. Except for $O(\rho/\epsilon)$ of the
position pairs, the spacing and both margins in $[0,s)$ are
at least $\rho n$. Use the marginal of (1) for the first
moment formula and for equal letters in the second. Different
letters give the product law in the second. Send $\rho$ to
zero. This works uniformly under mixtures. On conditioning
on $E$ discard all counts of fair mass below $n^{-B-3}$ at
conditional cost $O(n^{-2})$, then mix at exponent $B+3$.

## 5. The rank bound on invariant samples

On every orbit the column measure conditional on that orbit
is uniform. Complement the $L$ block bits if necessary and
identify the orbit with the $b$-subsets of $I$, $b\le L/2$.
By L14377 proof §1 the nested spans of inclusion indicators
of $j$-sets, $0\le j\le b$, have successive orthogonal
differences of dimensions
$$
 d_j=\binom Lj-\binom L{j-1}
$$
with the second term zero at $j=0$. Every invariant subspace
on this orbit is a sum of whole differences. Indeed the
projector onto it commutes with permutations, and the $b+1$
intersection sizes give a commutant of dimension $b+1$,
spanned by the projectors onto the differences.

Let $P$ average the transpositions. On the indicator $e_A$
of containing a given $j$-set $A$,
$$
 \binom L2(P-1)e_A
 =(b-j+1)\sum_{u\in A} e_{A\setminus\{u\}}
      -j(L-j+1)e_A .
$$
At a superset one loses membership by $j(L-b)$ exchanges.
With one element missing there are $b-j+1$ exchanges gaining
it, and with more missing there are none. Thus by self-adjointness
the eigenvalue on difference $j$ is
$$
 \lambda_j=1-j(L-j+1)/\binom L2 .
$$
All are at least $1/2-O(1/L)$. For $j\le(1/2-\kappa)L$ they
are at least $1/2+2\kappa^2-O(1/L)$. Section 4 now forces
$o(1)$ total squared projection of $F$ on these low degrees,
for every fixed $0<\kappa<1/2$. This holds for each permuted
row since $P$ commutes with all block permutations.

In the column $L^2$ space average the outer products of the
centered rows over all permutations. This positive operator
commutes with the group and with $P$. Its trace on the low
degrees is $o(1)$ and its total trace tends to $V$. Each
nonzero eigenspace of the restriction to high degrees has
dimension at least
$$
 \min_{(1/2-\kappa)L<j\le L/2}d_j
 \ge 2^{(H_2(1/2-\kappa)-o(1))L},
$$
where $H_2$ is binary entropy in bits. Indeed restrict to a
positive-mass orbit where the image is nonzero. The image is
invariant and still confined to high degrees, so the slice
bound applies. The last estimate follows from Stirling and
$d_j\ge\binom Lj/(L+1)$.

Choose $\kappa$ with $H_2(1/2-\kappa)>1-\eta$. Each high
eigenvalue is at most the bounded trace divided by the
displayed dimension bound. Hence the largest
$\lfloor 2^{(1-\eta)L}\rfloor+1$ eigenvalues together capture
$o(1)$ trace, including low degrees. Projection onto any row
space of that dimension captures at most this sum in mean
squared norm, by expanding the projector in an eigenbasis.
Centering a proposed fit increases its rank by at most one.
This proves the lower bound, and the natural mean attains
the limit.

## 6. The visit deadline

The eventual visitor indicator is a mark, with possible
exception only at $z$. On each permitted unrestricted slice,
apply the one-word replacement of §2 using an untouched prefix
of length $\lfloor s/2\rfloor$. The same count argument applies
with no holes. The terminal law is within $o(1)$ of a mixture
of uniform classes through $D=3^m$ with modulus $3^{m-r+b}$
below a fixed power less than one of $D$. Here $m$ is the
total count, $r$ the untouched prefix count and
$b=\lfloor\sqrt n\rfloor$. L13794 (1) after another $10n$
shortcut steps compares the state to that from a uniform
start through $D$ run for $10n$ steps. Indeed
$(\log 3)(1+1/\gamma)<10$ and $\log D\le n\log 3$.

That uniform start reaches its first minimum of $2^{j/128}T^j x$
by $128\log D<205n$, by positivity. The minimizing site belongs
to a fixed finite set except for arbitrarily small mass by
L13778. A finite wait to $z$ from the state at date $10n$ is
then at most $205n$ plus a fixed constant. A visit before the
minimum costs at most $205n$. On the future of each fixed site
all finite remaining waits are bounded, since a second visit
to $z$ makes it periodic. Thus a finite wait exceeding $245n$
from the comparison state has probability $o(1)$. An eventual
visit missed through $256n$ from the original start would
require such a wait at date $11n$. The same conclusion holds
under mixtures and $E$ by §4. Invariance of these column laws
under row permutations gives $o(1)$ mean square distance
between the two matrices. The triangle inequality transfers
the optimal errors.

## 7. One prescribed odd class

Take $a\ge\epsilon n$. Put $Z_a=(J_a,T^a X(w))$. This gives
the remaining departure word, hence also the event $E$.
For each permuted continuation $v$ the edited cut site is the
unique integer in
$$
                  [1,3^{J_a}2^{n-a}]
$$
congruent to the old cut site modulo $3^{J_a}$ and to $X(v)$
modulo $2^{n-a}$. The first congruence follows from the common
prefix and the second from the new continuation. Subtracting
$2^n$ from the edited input gives the range as in §2. Thus the
whole column obtained by reading the mark at this cut, or
testing the remaining $256n-a$ steps from it, depends only on
$Z_a$.

Apply L13897 (1) on $2^n$ consecutive starts with step one,
time fraction $\epsilon$ and error exponent $B+3$. This gives
$\delta>0$ such that restricting to any stated odd class changes
the law of $Z_a$ by $O(n^{-B-3})$. In particular the probability
of $E$ stays positive for large $n$, and conditioning both
laws on $E$ costs at most a constant times $n^B$ in this bound.
For fixed odd prime support with $E$ the entire space use
L13794 (1) directly, since $a-(\log q)/\gamma$ has a positive
linear margin. This application includes the fixed set of
allowed prime divisors of $q$ among the places.

Shrink $\delta$ to ensure $\log q\le a/4$, also true in the
fixed-prime range. Under both laws $J_a\ge .4a$ with probability
tending to one by the fair tail bound and the preceding
comparison. The first $a$ bits have representative exceeding
$2^{.65a}$ except on mass at most $O(q2^{-.35a})$ before
conditioning on $E$, by counting all starts with small
representative even before imposing the class. This remains
negligible after conditioning. As in §2, all lifts through
this prefix stay above $2^{.05a}$ through date $a$ on the good
event. The cut column thus agrees with the actual one in
every row except on $o(1)$ probability, for either test.

Finally, for rank at most $h$ the optimal mean square error
is the infimum over subspaces of dimension at most $h$ in
normalized row coordinates of the expected squared distance
of the column to that subspace. Projecting each column gives
the optimum for a fixed subspace. All these squared distances
are bounded by the same constant since the entries are bounded.
Consequently the total variation comparison transfers the
infimum with $o(1)$ loss, regardless of the number of rows.
Together with §§4 to 6 this proves (2).
