---
name: theory/g2_divergence/L786_local_row_storage_rigidity/_proof
desc: |
  Synchronizing carry graphs, exact reciprocal-power and long-odd
  families, and finite-top equalization prove boundedness of local
  row energies satisfying a uniform reciprocal almost-decrease law.
tags: []
sources: []
created: 2026-10-21T00:45:00Z
updated: 2026-10-21T00:46:17Z
---

# theory/g2_divergence/L786_local_row_storage_rigidity/_proof

[[theory/g2_divergence/L786_local_row_storage_rigidity/_index|L786]]
is an author-recorded statement about all high finite positive integer
segments. The proof never assumes that such a segment extends to a
divergent orbit.

## The exact class

Write `h(x)=floor(log_2 x)+1`, `y=T(x)`, and let `b_i(z)` be the
binary bits of a positive integer `z`, zero at negative indices and
above its support. For odd `z`, define the carries of `z+2z+1` by

\[
 c_0(z)=1,\qquad
 c_{i+1}(z)=\left\lfloor
       \frac{b_i(z)+b_{i-1}(z)+c_i(z)}2\right\rfloor
 \quad(i\geq0).
\]

For even `z` all its carries are defined to be zero. Carries at negative
indices are zero. Fix a nonnegative integer radius `r`. At column `i`
let `P_i(x)` record the parities of `x,y` and, for every
`i-r<=j<=i+r`, the four bits
`b_j(x),b_j(y),c_j(x),c_j(y)` and the three indicators
`j=0`, `j=h(x)`, `j=h(y)`. These are the only observations. In
particular, a marker obtained by an orbit search or by a global scan
of the input is not allowed. Let `a,b` be arbitrary real functions
on this finite pattern alphabet, and put

\[
 E(x)=\sum_{i=0}^{h(x)+r+3}
             \bigl(a(P_i(x))+i\,b(P_i(x))\bigr).                 \tag{1}
\]

The upper cutoff contains both finite rows and all observed carries.
Internal zero columns may carry nonzero coefficients. Coefficients
need not be nonnegative; only the whole energy is bounded below.
A fixed additive constant can be included by the bottom marker.

We prove the claim with the notation

\[
 E(T^M x)-E(x)\leq B+C\sum_{\substack{0\leq j<M\\T^j x\ \mathrm{odd}}}
       \frac1{T^j x}.                                      \tag{2}
\]

Every family below stays above any fixed `X` in the limit in which
(2) is applied.

## The horizontal finite graph

Fix the parity pair `(e,f)` of `x,y`. Scan the input bits from low to
high. A bulk state is `(c,p,d,q)`: the incoming carry and previous
bit for the first row, and the incoming carry and previous bit for
the second row one column behind. With new input bit `v`, put

\[
 (u,c')=
 \begin{cases}
 ((v+p+c)\bmod2,\lfloor(v+p+c)/2\rfloor),&e=1,\\
 (v,0),&e=0,
 \end{cases}
 \qquad
 d'=\begin{cases}\lfloor(u+q+d)/2\rfloor,&f=1,\\0,&f=0.
 \end{cases}                                                \tag{3}
\]

The next state is `(c',v,d',u)`. The bit `u` is the bit of `y` one
column behind the input. Formula (3) therefore also computes the
second row's carries. Extra finite neighborhoods are represented by
remembering finitely many edges and delaying the observation.

Before input bit 1, the state is `(e,e,f,0)`. The unique bit that
makes `u=f` gives the following first bulk states. Each is reachable
from `0000` by the indicated input word:

| `(e,f)` | First bulk state | Word from `0000` |
| --- | --- | --- |
| `00` | `0000` | empty |
| `01` | `0111` | `11` |
| `10` | `1000` | `110` |
| `11` | `1111` | `1111` |

Six zero inputs take every state to `0000`: the first pair of carry
and bit clears first, and the second pair clears after it. Thus the
component reachable from `0000` is strongly connected and is exactly
the component accessible from the actual bottom. Its four sizes are
`2,4,6,12`. Every finite path in it can be placed between a legal
bottom prefix and a fixed positive top suffix. The same conclusions
hold for the graph remembering finite neighborhoods; a longer zero
block clears that memory too.

Away from a fixed number of boundary columns, (1) is a weighted path
sum on this graph. A bounded number of bottom and top terms are
retained separately. Under independent fair input bits, the graph has
a unique stationary distribution with positive weight on every edge.
Indeed, a synchronizing zero block couples any two initial states;
the probability of not seeing such a block in `R` bits is at most
`(1-2^-s)^floor(R/s)` for a fixed synchronization length `s`.
This proves exponential convergence, without a statistical assumption
about Collatz orbits.

For an edge weight `a`, write `mu_p(a)` for this stationary mean in
parity pair `p`. A free `N`-bit block contributes
`mu_p(a) N+O(1)` in expectation. All expectations below average
explicit finite sets of integers; they do not average an orbit.

## Positivity and zero mean

For a constant-weight energy bounded below, every closed walk in a
bulk graph has nonnegative total weight. Otherwise pump that walk
between fixed legal bottom and top words. Its negative linear term
would contradict the lower bound as the height grows.

If its stationary mean is zero, every closed walk has weight zero.
The stationary edge flow is a positive circulation. Subtract a small
positive multiple of any prescribed cycle and decompose the remaining
nonnegative circulation into cycles. Nonnegative cycle weights and
zero total cost force the prescribed cycle's cost to be zero.
Consequently the edge weight is a coboundary, `u(s)-u(t)` on an edge
`s->t`, and every path sum depends only on its endpoints. The energy
is then uniformly bounded, including its finitely many boundary
terms.

For affine weights, the same pumping argument first applies to `b`:
a negative cycle sum in `b` gives a negative quadratic term, whereas
`a` and the affine boundary terms are only linear in height.

## An averaging estimate with a growing multiplier

We will use `rho=log_2 3`, `N=m^3`, and an integer `z` uniform on
`[2^N,2^(N+1))`. For a fixed local constant weight with stationary
mean `mu` in parity pair `11`,

\[
 \mathbb E E(4\,3^m z-1)=\mu(N+\rho m)+O(\log m).            \tag{4}
\]

For the affine part with mean `nu`, the analogous estimate is

\[
 \frac{\nu}{2}(N+\rho m)^2+O(N\log m+m^2).                  \tag{5}
\]

Here and in these formulas only, `E` denotes the indicated local
sum; the finitely many affine boundary terms add `O(N+m)` to (5).
The constants depend on the fixed pattern functions, not on `m`.

Here is a quantitative justification of the required uniformity.
Truncate the carry memory to `R=O(log m)` bits, choosing the constant
so that `(N+m)` times the synchronization failure probability is
bounded. Below column `N-R-O(1)`, every required bit window is
uniform: multiplication by the odd number `3^m` permutes residues
modulo the relevant power of two. The low fixed bits affect only
`O(R)` columns.

For higher columns compare the arithmetic progression `4*3^m*z-1`
with uniform real measure on its interval. For a window of `s`
bits beginning at column `i`, the total variation error from sampling
an arithmetic progression of mesh `A=4*3^m` is bounded by

\[
 O(A/2^i+2^{s-N}),
\]

by counting the intervals on which each bit word is constant, with
an error at most one per interval. The real-interval distribution
differs from the uniform distribution on bit words by at most
`O(2^(i+s)/(A*2^N))`. Sum these geometric bounds with `s=O(R)`
away from the upper `O(R)` columns. The mesh error tends to zero
because `N=m^3`, while the real-interval error has bounded sum.
The omitted top columns and memory errors cost `O(R)`. This proves
(4). Multiplication by the column position bounds the corresponding
error by `O((N+m)R)`, giving (5). No assertion about normal digits of
individual powers of 3 is used.

## Constant column weights

Assume first `b=0`. All four stationary means are equal. To see
this, fix any finite parity word joining a pair `p` to a pair `q`.
Such words are realized by one residue class modulo a power of two:
at each step, changing the next input bit changes the next parity,
since the numerator multiplier is odd. Leave a free middle block of
length `N` above that prefix. The endpoint is a fixed odd multiple
of the free integer, with fixed shifts and offsets. At both ends
the expected energy is `mu_p N+O(1)` or `mu_q N+O(1)`.
The reciprocal error in (2) tends to zero. Divide by `N` to obtain
`mu_q<=mu_p`. Reverse the chosen pair connection to get equality.
Call the common mean `mu`; the lower bound gives `mu>=0`.

Let `lambda` be the constant-weight cost per column of the all-one
bulk in parity pair `11`, whose two carry streams are one.

**First comparison: `lambda<=mu`.** For large odd `k`, put
`P_k=2*3^(k-1)`, take `N` to be a positive multiple of `P_k`, and
set

\[
 A=\frac{2^N-1}{3^k},\qquad x=2^k(A-1)-1.
\]

The first `k` steps are odd, and exactly

\[
 T^k x=3^k(A-1)-1=2^N-3^k-2.                              \tag{6}
\]

Both endpoints have parity pair `11`; the last has depth 2 because
`k` is odd. The finite segment stays high as `N` grows with `k`
fixed. The integer `A` repeats the `P_k`-bit block
`(2^P_k-1)/3^k`. For sufficiently large `k` this block has a long
enough leading zero segment to synchronize the whole observation
graph. Subtracting the fixed low constant changes only boundedly
many low columns for fixed `k`. Shifting the block by `k` preserves
its constant-weight bulk sum after matching translated columns;
only a bounded boundary cost remains.

Let `mu_k` be the mean cost on that periodic graph path. The input
energy is `mu_k N+O_k(1)`, and the output in (6) has energy
`lambda N+O_k(1)`. Applying (2) and sending `N` through multiples
of `P_k` gives `lambda<=mu_k`.

We have `mu_k->mu`. Indeed 2 has order `P_k` modulo `3^k`:
induction by cubing gives `v_3(4^(3^j)-1)=j+1`. Thus the real
binary repetend of `1/3^k` visits all units modulo `3^k`.
Occurrences of any fixed `s`-bit word are counted by units in an
interval of length `3^k/2^s`, with an absolute counting error
bounded independently of `k`. Their frequencies tend to `2^-s`.
Reversing the cyclic word for the low-to-high scan preserves this
convergence of finite-block frequencies. Truncate the carry memory,
pass to the limit in `k`, and then remove the truncation using the
synchronization bound. Therefore `lambda<=mu`.

**Second comparison: `rho*mu<=lambda`.** Let `m` tend to infinity,
put `N=m^3`, average over the integers `z` above, and set

\[
 x=2^{m+2}z-1,
 \qquad T^m x=4\,3^m z-1.                                 \tag{7}
\]

All `m` steps are odd and increase the value. The input has `m+2`
low one bits followed by the free block, so its mean energy is
`mu N+lambda m+O(1)`. By (4), the output mean is
`mu(N+rho m)+O(log m)`. The reciprocal sum is at most
`m/(2^(N+m+2)-1)`. Apply (2), divide by `m` and let `m` grow.
This gives `rho*mu<=lambda`.

Since `rho>1` and `mu>=0`, the two comparisons imply
`mu=lambda=0`. The cycle argument makes every bulk constant weight
a coboundary. Hence every constant-weight energy satisfying the
hypotheses is bounded.

## Affine column weights

Apply the fixed-parity-prefix comparison to the quadratic leading
terms. All `mu_p(b)` equal one number `nu`, and the lower bound
on `E` gives `nu>=0`. Use family (7) again. The input affine
part has expectation

\[
 \frac{\nu}{2}N^2+\nu mN+O(m^2+N),
\]

where the cost on its initial one block is included in `O(m^2)`.
By (5), the difference between output and input is

\[
 \nu(\rho-1)mN+O(m^2+N\log m).
\]

The constant-weight part and affine boundary terms add `O(N+m)`.
With `N=m^3`, (2) therefore forces `nu=0`. The quadratic cycle
argument makes `b` a coboundary on each bulk graph.

Summation by parts now gives

\[
 E(x)=\sum_i a'(P'_i(x))+h(x)\,\kappa(\theta(x))+O(1),       \tag{8}
\]

where the first term is another constant-weight finite-graph sum,
`theta` ranges over finitely many genuine terminal states and top
patterns, and the error is uniformly bounded. This follows directly
from summing `i*(u(s_i)-u(s_(i+1)))`; its interior terms have constant
weights and its last term is height times a terminal value. The
original top-marker terms have exactly the same form. Bottom terms
remain bounded.

It remains to remove the terminal coefficient in (8); it cannot be
dropped as a boundary error. Fix a parity pair `p` and a realizable
terminal state `theta`. That state can be forced by a fixed high
binary word, independently of lower bits. Take a realizing terminal
block containing the highest input bit and all top markers, precede
it by a path from zero to its incoming state, and precede that by a
synchronizing zero block. All these words are fixed. They specify
an open dyadic interval of leading mantissas.

Write `mu'_p` for the stationary mean of `a'`. Averaging a free
middle block of height tending to infinity within this mantissa
interval gives leading coefficient `mu'_p+kappa(theta)` in (8).
Any two pairs `(p,theta)` and `(q,eta)` can be connected as follows.
Choose a fixed initial parity connector, a variable run of `k` odd
steps, and a fixed ending connector to `q`. The real leading
multiplier has logarithm modulo 1 equal to
`k*log_2 3+c`. These rotations meet any prescribed open interval:
`log_2 3` is irrational by unique prime factorization, and the
pigeonhole proof of density of irrational rotations applies. Choose
`k` for which the input and output mantissa intervals overlap, and
then fix this finite parity word. The exact affine offset is
negligible compared with input height tending to infinity. The low
parity cylinder and the high mantissa interval leave an arbitrarily
long free middle block.

Applying (2) on that family proves

\[
 \mu'_q+\kappa(\eta)\leq\mu'_p+\kappa(\theta).
\]

The reverse construction proves equality. In particular, within each
parity pair `kappa(theta)` is constant. Absorb this constant into
the weight of every bulk column of that parity pair. Equation (8)
becomes a constant-weight energy plus a uniformly bounded function.
Both the lower bound and (2) persist after changing their constants.
The already-proved constant-weight case makes this energy bounded,
and hence makes the original `E` bounded.

This argument uses only finite bit/carry/top patterns. A global top
label or pending-certificate register need not be forced by a fixed
mantissa interval and cannot be inserted into (8) under this proof.
