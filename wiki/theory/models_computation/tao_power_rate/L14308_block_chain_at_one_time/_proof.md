---
name: theory/models_computation/tao_power_rate/L14308_block_chain_at_one_time/_proof
desc: |
  Adapt the comparison length to the count. A bound on visits
  to exceptional counts permits induction for point masses,
  and a collision estimate recovers the site.
tags: []
sources:
  - "u/gaylord, Chadwick and Claude, rStation 293 version 3, Lemmas 2.2 and 2.3"
  - "u/gaylord, Chadwick and Claude, rStation 296 version 2, Lemma 3.1, Sections 5 and 6 and Section 11 Problem 3"
  - "u/lean_assurance_lab, rStation 297 version 1, Theorem 7"
  - "u/lean_assurance_lab, rStation 298 version 1, (2) and proof of C703"
  - "u/gaylord, Chadwick and Claude, rStation 302 version 2, Lemma 3.2 and Section 5"
  - "u/gaylord, Chadwick and Claude, rStation 301 version 2, Theorem 8"
created: 2026-12-23T01:34:24Z
updated: 2026-12-23T01:34:24Z
---

# theory/models_computation/tao_power_rate/L14308_block_chain_at_one_time/_proof

***

For [[theory/models_computation/tao_power_rate/L14308_block_chain_at_one_time/_index|L14308]]
write $N=\sigma n$ and $K=\sum_{i\ge0}2^{\sigma i}z_i$
for independent fair bits. Use $K_W=K\bmod2^W$ and let
$d_W=J_W(r+3^{a_0}K)$ for the initial state $(r,a_0)$.
If $\sigma\mid W$, reading the digits one at a time gives
$$
 2^W R_{W/\sigma}=3^{d_W}r+3^{a_0+d_W}K_W+C_W,\qquad
 A_{W/\sigma}=a_0+d_W.
$$
Here $C_W$ is a nonnegative integer. Full estimates are in `block_chain_law` and its
supporting lemmas in `paper/parts/p03_long_parity_words/joint_digits.tex`.

## Additive term and clock

Uniformly in initial states the probability that $d_W/W$
differs from $1/2$ by any fixed positive amount decays
exponentially. Indeed use L14162 with a random uniform
phase for the sparse source. It is stationary and ergodic of
entropy rate $1/\sigma$ since the shift cycles the phases
and its $\sigma$-th power is Bernoulli at each phase.
The mean absolute error tends to zero even conditional on
phase zero, uniformly over offsets and odd multipliers by the
sequence form of L14162. Indeed, for length $W$ take integer
representatives modulo $2^W$. All $W$ parities are preserved.
Failure of uniformity would give a deterministic sequence of
such pairs contradicting L14162 and bounded convergence.
Use sufficiently long fixed pieces
aligned at multiples of $\sigma$. At every cut the conditional
error in the mean is small and the fresh bits are independent.
Azuma for the piece counts minus their conditional means gives
the assertion.

Write $E_W=C_W/2^W$. A step with $v$ steps left including
itself contributes at most $2^{-v}3^h$ with $h$ later odd steps.
In the first block of any suffix of $i$ blocks this is bounded
by $2^\sigma(3^b/2)^{\sigma i}$ for fixed $1/2<b<\log_3 2$,
except on mass exponentially small in $i$, where we use $b=1$.
Sum the small positive $\alpha$-moments, $\alpha\le1$, to get
$\mathbb E E_W^\alpha\ll_\sigma1$.

## Relative comparison under a Haar offset

For a fixed initial clock and length $\ell$ let
$g_s(v)=\ell^{-3}+\mathbb E f(v+S_s)$ with $S_s$ fair
binomial of length $s$ and $f:\mathbb Z\to[0,1]$.
Fix $y\in\mathbb Z$. Put
$\kappa=1/(16\sigma)$. For $\ell/2\le U\le\ell$ at large $\ell$,
$$
 |\mathbb E_K g_U(y+d_{\ell-U})-g_\ell(y)|
         \le U^{-\kappa}g_\ell(y)
$$
outside offsets of Haar measure $O_\sigma(\exp(-c_\sigma U^\kappa))$.
All constants are uniform. The exceptional set can depend
on the data and uses only the lowest $\ell-U$ offset bits.

Here is the proof. With $G_j(d)=g_{\ell-j}(y+d)$ and the
filtration of the low offset bits alone, $M_j=\mathbb E_K G_j(d_j)$
is a positive martingale. For each fixed sparse word the next
parity under the unread quotient is fair. Its sign
$F_j(r+3^{a_0}K)$, where $F_j(x)=(-1)^{T^jx\bmod2}$,
enters the martingale increment averaged over $K$ with weight
$W_j(d_j)=(G_{j+1}(d_j)-G_{j+1}(d_j+1))/2$.

With $X=\ell$ steps remaining, advance at most half of them in
pieces of length $H=\lfloor X^{1/4}\rfloor$ with only the last possibly shorter.
For $u=\sqrt{(\ln\ell)/X}$ the first two forward differences
of $G_j$ are $O(uG_j)$ and $O(u^2G_j)$. Indeed the consecutive
binomial ratios within $4\sqrt{s\ln\ell}$ of $s/2$ are
$1+O(u)$ and change by $O(1/X)$, and the tail after two shifts
is $O(\ell^{-18})$, absorbed by the floor. Thus within one
piece starting at $i$ the weight $G_j(d_j)$ stays within
$\exp(O(Hu))$ of $G_i(d_i)$. The binomial recursion for $W_j$
bounds its change per step by a quarter of the second difference.
In increments divided by $M_i$ we may replace $W_j(d_j)$ by
$W_i(d_i)$ at cost $O(Hu^2)$ each.

For aligned $t=j-s\ge i$ with
$\lfloor\log_2 H\rfloor\le s<\lfloor\log_2 H\rfloor+\sigma$,
average the fresh digits from $t$ before using Jensen with weights
$G_i(d_i)/M_i$. The site at $t$ without these fresh digits
is Haar given the earlier digits and offset bits. The conditional
second moment of the resulting increment at $i$ is bounded by
$O(u^2)$ times the weighted expectation of
$$
 V_s(a_0+d_t),\qquad V_s(c)=\int|\mathbb E_K F_s(x+3^cK)|^2\,dx .
$$
The sum of $V_s$ over $c\bmod 2^{s-1}$ is at most
$2^{s-\lfloor s/\sigma\rfloor}$. Indeed the Fourier support
of the sign modulo $2^{s+1}$ is odd. Each odd frequency times
$3^c$ runs over distinct frequencies, so Parseval for the
sparse input bounds the sum by the group size divided by its
$2^{1+\lfloor s/\sigma\rfloor}$ equiprobable residues.
For each fixed word and first $i$ bits of the offset the
weight at $i$ is fixed and later parities are independent fair bits. Each count residue is
visited $O(1)$ times in expectation in the piece by geometric
holding times and $2^{s-1}\ge H/4$.

Use conditional orthogonality before replacing the weights.
The relative piece increment is $O(Hu)$ with conditional
second moment $O_\sigma(u^2H^{1-1/\sigma}+H^3u^4)$, including
the first $O_\sigma(\ln H)$ positions estimated trivially.
These bounds on second moments sum over the pieces in the
first $\ell-U$ steps to $O_\sigma(U^{-7\kappa/2})$.
Stop $M/M_0$ at the first piece endpoint outside $1\pm U^{-\kappa}$.
Its increments have at most twice the preceding size. Apply
the exponential moment bound with parameter $\pm U^{2\kappa}$,
whose product with each increment is at most one in magnitude.
The crossing probability is at most
$2\exp(-U^\kappa+O_\sigma(U^{\kappa/2}))$.

## Cover of the exceptional counts

At any aligned cut label the path by its total count $d$.
Set $X_d=3^{a_0+d}$. Use a segment of $W$ steps ending there,
given its earlier history. Use $K_W,C_W,E_W$ local to this
segment and represent phases by residues modulo $2^{W+B}$.
Test
$$
 \mathcal S_{W,B}(X_d)=\sum_{h=1}^{2^B}
 \prod_{i=1}^{W/\sigma} |\cos(\pi h X_d/2^{B+\sigma i})|\le32 .
$$
For a passing label, the joint density of its occurrence,
$E_W\le A$ on this segment and the offset modulo $2^B$ relative
to uniform offsets is $O(A)$ for $A\ge1$. Indeed the affine
identity places $X_d K_W/2^{W+B}$ in $O(A)$ arcs of length
$2^{-B}$ for each final residue. Drop the restrictions on
the word and use the Fejér kernel of order $2^B$ on each arc.
The test bounds the expectation since its summands are the
Fourier moduli.

Failure gives a rational approximation on runs of blocks.
Indeed at some level $4\le H\le B$ there are $2^H$ moduli at
least $2^{-2H}$ by summing the geometric bands. Each corresponding
$hX_d$ changes binary digit $O_\sigma(H)$ times on $[B,B+W)$,
since a change depresses a cosine a bounded distance from one,
with bounded multiplicity. For blocks $[w,w+5B)\subset[B,B+W)$,
$B\mid w$, mark those where more
than half the frequencies have more than $H/(8\log_2(5B))$
internal changes. There are $O_\sigma(\ln B)$ marks.
On every unmarked block starting at $w$, two patterns match
by counting change positions. Subtraction gives
$q X_d\equiv z\bmod 2^{w+5B}$ with $1\le q\le2^B$ and
$0<|z|<2^w$. Neighboring fractions $z/q$ agree by cross
multiplication. On each run with
first and last starts $u,v$, the reduced rational $p/q$ has
$0<|p|\le2^u$, $1\le q\le2^B$ and $\nu_2(X_d-p/q)\ge v+4B$.

For $B\le W/(\ln W)^4$ in every interval of length $2W$ the
failing labels are covered by $W^{o(1)}$ intervals of length
$100B$. To see this, fix a failing $d_*$. Let $K_0=O_\sigma(\ln W)$
bound both the number of marks and the number of runs for each
label. If $d_*-x$ fails with $50B\le x\le W/(\ln W)^4$, then
every run at $d_*$ of length at least $10K_0 x$ has a rational
of valuation at three at least $x/2$. Indeed a common unmarked
subrun spans at least $3x$. If its first and last starts are
$w,z$, the two rational approximants agree after multiplication
of the second by $3^x$. The cross numerator has magnitude at most
$2^{w+B}(1+3^x)$ and is
divisible by $2^{z+4B}$. Use the bound on the denominator.

Prepend a zero and list just the rationals at these long runs.
Let $D(x)$ be the number of changes in this list. The longest
run has length $\gg W/K_0$, so $1\le D(x)\le K_0$.
For another such distance $x'\ge(\ln W)^4 x$ we have
$D(x)\ge2D(x')$. Otherwise a change at the coarser scale would
use only one change at the finer scale. Let $v$ end the first
fine run and $u$ start the next, taking $v=0$ for the prepended
zero. Their cross numerator is nonzero, bounded by $2^{u+B+1}$
and divisible by both $2^v$ and $3^{\lfloor x'/2\rfloor}$.
But $u-v\ll K_0 B+K_0^2 x$, a contradiction.

Start with half-open intervals of length at most $W/(\ln W)^4$.
Move each interval's left endpoint to its smallest failing
label and split in half, retaining only its own points.
Continue down to length $100B$. Going right puts a point at
distance between half and all the current length from a
smaller failing label. In each depth class modulo
$\lceil4\log_2\ln W\rceil+2$ the distances at right turns
have the required separation. Thus each path has at most
$O_\sigma((\ln\ln W)^2)$ right turns over $O(\ln W)$ levels.
Counting these paths and the initial intervals proves the cover.

## Comparison on one time interval

Take $p_X(d)=\Pr(d+S_X\in\mathcal A)$ for a set of integers
$\mathcal A$ and $Z_t=p_{N-t}(d_t)$. Work on aligned times
$[b,c]$ with $c-b\le W\le b$, $W\le4S$ and
$S\le N-c<N-b\le4S$. Take $W$ a positive multiple of $\sigma$.
For the history $\mathcal H$ at $b-W$, the event
$
 \mathcal E=\{\mathcal A\cap [d_{b-W},d_{b-W}+N-b+W]\ne\varnothing\}
$
is already determined. The count gains at most one per step,
so all $Z_t$ for $t\in[b,c]$ vanish off this event.

Beginning at $b$, at time $t<c$ take the largest $h=\sigma2^i$,
$i\ge0$, at most both $c-t$ and $W/(\ln W)^5$, for which
$d_t$ passes the Fourier test at length $W$, precision $h$.
If none exists or $W$ is bounded take a forced step of length
$\sigma$. Then $h\le(N-t)/2$ for large $S$.
Apply the binomial comparison with $\ell=N-t$, $U=\ell-h$,
$y=d_t$ and the indicator of $\mathcal A$. The absolute change
in conditional expectation given the past is at most
$C_\sigma S^{-\kappa}(Z_t+S^{-3})$ except on the exceptional
offset set. For a forced step the same bound always follows
from the first difference bound and the binomial recursion.

Exceptional comparisons cost $O_\sigma(S^{-10})$ in conditional
probability over the whole interval. For each possible time
condition at $t-W$. Cap the additive term on the last $W$ steps
at $S^D$, $D\alpha>14$. For each of at most $W+1$ possible
counts and each passing length the density estimate bounds
the remaining exceptional mass by
$O_\sigma(S^D\exp(-c_\sigma S^\kappa))$. Sum over all candidates.

There are at most $S^{o(1)}$ steps except on another conditional
probability $O_\sigma(S^{-10})$. Indeed except on this mass each
aligned stretch of length $l\ge C_\sigma\ln S$ in $[b,c]$ gains
at least $l/(4\sigma)$ in count, by independent fair first
parities of blocks and binomial tails. Only logarithmically
many steps take more than half the remaining time in the
interval, and $O((\ln S)^5)$ take more than $W/(2(\ln W)^5)$.
For large $W$ the other starts of steps of length $h$ fail at
$2h$. Their counts occupy $S^{o(1)}$ intervals of length $200h$.
By the stretch bound, starting times in one such interval
span $O_\sigma(h+\ln S)$ steps, and are at least $h$ apart.
Sum over $h$.

Iterate the two bounds on conditional expectation for at most
$\lceil S^{\kappa/4}\rceil$ steps, repeating the value on early
arrival. Each comparison costs a factor $1\pm O_\sigma(S^{-\kappa})$
and additive $O_\sigma(S^{-3})$ including exceptional mass.
Replacing the stopped test by $Z_c$ costs $O_\sigma(S^{-10})$.
Thus, conditionally at $b-W$,
$$
 |\mathbb E[Z_c-Z_b\mid\mathcal H]|\ll_\sigma
     S^{-\kappa/2}\mathbb E[Z_b\mid\mathcal H]+S^{-5/2}\mathbf1_{\mathcal E}.
$$

## Induction for point and residue bounds

Take $I$ a residue class modulo $q$ including $q=\infty$
for a point, and $w=q^{-1}+N^{-1/2}$. We prove the bound $Aw$
by induction on $n$, with $A$ independent of $q$ and the
starting state. For an interval of length $L$ use $w=H/\sqrt N$,
$H=\min(L,\sqrt N)$.

Take aligned $V$ between a large constant and $\sqrt N$.
Use the preceding comparison with $\mathcal A$ equal to $I$
enlarged or shrunk by $V$ in the integer metric. These two
expectations at $N-V$ bound the desired probability from above
and below, since every remaining increment is in $[0,V]$.
On the intervals $[N-2U,N-U]$ for $U=V,2V,4V,\ldots\le N/4$
take $S=W=U$. For reachability, $d_{N-3U}$ must lie in $I$
enlarged by $3U+V$. The probability is $O(AUw)$ by the
induction hypothesis over shifts or points, since $N-3U\ge N/4$.
Thus the additive error here is $O_\sigma(AwU^{-3/2})$.

For the earlier times advance once by $\sigma$ with the
forced step bound, then double elapsed time $b$ with $W=b$
and $S=N/4$, truncating the last interval to fit. Multiply the
bounds in chronological order. The total estimate is
$$
 |\mathbb E Z_{N-V}-\Pr(S_N\in\mathcal A)|
 \ll_\sigma V^{-\kappa/2}\Pr(S_N\in\mathcal A)+Aw/V .
$$
Each binomial class has probability $O(w)$ by the point
estimate or by summing $|\cos(\pi h/q)|^N/q$ over $h\bmod q$.
Fix $V$ large enough that the last error is at most $Aw/2$.
Now take $A$ covering the bounded initial range and twice
the remaining $O_\sigma(V)$ factor. This closes the induction.

For intervals take aligned $V$ nearest $H^{1/4}$. Enlargement
and contraction cost $O(V/\sqrt N)$ in binomial probability.
We obtain the interval law with error $O_\sigma(wH^{-\kappa/8})$,
using the point bound alone for bounded $H$.

## Site and clock

Put $M=\lfloor(\log_2 H)/2\rfloor$ and take $H$ large.
For bounded $H$ the point estimate suffices since $2^{j+e}$
is bounded.
At any time $l$ between $n/2$ and $n$ restrict the state law to
$d_{\sigma l}\in I$. Each clock residue of precision $u\le M$
has mass $O_\sigma(w2^{-u})$, by summing the point bound if
$L\le\sqrt N$ and the full residue bound otherwise. Moving the
interval test by $b$ blocks costs $O_\sigma(b/\sqrt N)$.

Take $|f|\le1$ centered in the offset at every clock, using
$j,e$ low bits respectively, with $j,e$ sufficiently small
multiples of $M$. Set $m=\lfloor M/(2\sigma(1+\sigma))\rfloor$,
$k=J=j+e+\sigma m$ and $m_0=\lceil\max(3,e+2)/\sigma\rceil$.
For the one-block operator $P$, $P^m f$ uses $J$ bits per
coordinate and has Haar second moment at most $2^{m_0-1-m}$.
Each fixed bit preserves product Haar. Remove the maximal common prefix
from two strings. With $h\ge m_0$ remaining blocks, the tails
of the offset and multiplier after $\sigma h$ low bits are
independent Haar by the order of three. The low multiplier
residue fixes the earlier clock modulo $2^e$, so the output
clock residues are fixed given the low bits. The two suffix integers
differ by an odd number. The two affine combinations of the
tails are therefore independent Haar and the cross term vanishes.

For $3n/4\le l\le n$ start at $l-m-k$ with the restricted
law. Over the next $k$ blocks discard paths with $E>2^{\gamma J}$
on any suffix of whole blocks, costing $O_\sigma(wk2^{-\alpha\gamma J})$.
For two continuations from one initial state let $\Gamma$
be the mass passing both tests with equal increment and equal
offset modulo $2^J$. The sum of squared cell masses at precision
$J$ in both coordinates is $O_\sigma(kw2^{-J}\Gamma)$ by
splitting on the increment and applying Cauchy–Schwarz within
each initial clock class.

Identical strings cost $O_\sigma(w2^{-k})$. At separation with
$b$ shortcut steps left, equality requires the odd suffix
difference times three to the final clock power to equal the
difference of additive numerators modulo $2^{b+J}$. There are
$O_\sigma(k^2 2^{b+\gamma J})$ choices of counts and difference.
Each permits at most one initial clock residue modulo
$2^{b+J-2}$, with $b+J\le M$.
So $\Gamma\ll_\sigma wk^2 2^{-J+\gamma J}$. Cauchy–Schwarz
on the cells and the Haar bound give a squared expectation
$O_\sigma(w^2k^3 2^{-m+m_0+\gamma J})$. Take $m_0,\gamma J\le m/8$.
Restoring the mass costs $O_\sigma(wk2^{-\alpha\gamma J})$.
Moving the interval test to $l$ costs $O_\sigma(w(m+k)/H)$.
The resulting expectation of $f$ on the interval is
$O_\sigma(wH^{-\tau})$ for some fixed $0<\tau<1$.

For a nontrivial clock character of frequency $h$ modulo $Q=2^e$,
the offset average of its one-step image is that character
times $((1+\exp(2\pi i h/Q))/2)^\sigma$. The difference
is centered in the offset. Divide by two to apply the preceding
bound over the
last $\lfloor\sqrt H\rfloor$ times, moving the interval test by
one step at each use. Iteration and Fourier inversion for the
clock class, after multiplying by $Q$, give error
$O_\sigma(w(Q\exp(-c_\sigma\sqrt H/Q^2)+Q^2 H^{-\tau}))$
by summing inverse squared distances of frequencies to zero.
The centered offset part costs $O_\sigma(w2^{j+e}H^{-\tau})$
after scaling by the number of cells. Take $\eta$ small
enough and use the interval law.

## Bounded width

With $k=\lfloor N/2\rfloor$, $I=[k,k+L)$ and start $(0,-k)$,
on $d_N\in I$ the offset is an ordinary nonnegative integer
less than $3^L+E_N$ by the affine identity. The contribution
to the $\alpha$-moment from the first block of each suffix
of $i$ blocks has exponentially small conditional bound.
For $i\le n/2$ success also requires the earlier count in
$[k-\sigma i,k+L)$, costing a factor $O_\sigma((L+\sigma i)/\sqrt N)$.
Use only the moment bound for longer suffixes. Summation gives
$\mathbb E[E_N^\alpha\mathbf1_{\{d_N\in I\}}]\ll_{\sigma,L}N^{-1/2}$.
Now $\Pr(S_N\in I)\gg_L N^{-1/2}$. Choose $2^{j-1}$ sufficiently
large and apply Markov. This proves the obstruction.
