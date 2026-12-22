---
name: theory/g2_divergence/L14020_middle_minimum/_proof
desc: |
  Cut the path at its first tilted minimum. At large
  sites compare the two halves by their parity words.
tags: []
sources: []
created: 2026-12-16T17:10:09Z
updated: 2026-12-16T17:24:22Z
---

# theory/g2_divergence/L14020_middle_minimum/_proof

***

Use the notation of the [statement](_index.md). Write
$\delta_y$ for a point mass at $y$. All sums of absolute
values below use counting measure.

## 1. The ordinary minimum and the cut

Let $P(x)$ be the first site minimizing $2^{i/128}T^i x$
over $i\ge0$. Write $D=\{z:P(z)=z\}$. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
the laws of $P$ on uniform initial intervals tend in total
variation to a probability $\pi$ supported exactly on the
members of $D$ prime to three. Every site before the first
tilted minimum is strictly larger than the site there. Thus
$f(x)=f(P(x))$ and the asserted limit law $\nu$ of $f$ is
the image of $\pi$ under $f$.

At $z\ge1$ let $G_z(n)$ sum $z/x$ over $T^n x=z$ with
$T^i x>2^{(n-i)/128}z$ for every $0\le i<n$. Include $n=0$.
By [[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, (4), (6) and the head count following (8)]]
with both departure costs one,
$$
 \sup_{z,n}G_z(n)<\infty,\quad
 \sum_{z\in D}1/z<\infty,\quad
 G_z(n)/z\longrightarrow c\pi(z)\quad(z\in D).                  \tag{4}
$$

Put $W=\lfloor2^{N/128}\rfloor$. For $z\in D$ let $j=j_N(z)$
be the first date of the minimum through date $N$ from $z$,
and $y_N=T^j z$. Keep $z$ if $y_N\le W$ and all states from
dates $N+1$ through $N+j$ from $z$ are at least $y_N$.
Then
$$
 {\bf1}_{y\le W}A_N(y)=
 \sum_{z\in D\ {\rm kept}}\frac{G_z(N-j_N(z))}{z}\delta_{y_N}(y).
                                                                    \tag{5}
$$
Indeed on a counted path take the first tilted minimum
through date $2N$. It occurs by $N$ since later sites are
at least $y$. Write $N-j$ for its date and $z$ for its site.
The prefix is strict as in (4). The tilt starting at $z$
never falls below $z$ through $N+j$ steps. Also
$$
                 z\le2^{j/128}y\le 2^{(j+N)/128}.
$$
Positivity suffices thereafter, so $z\in D$. The suffix
first attains its minimum at $j$ through date $N+j$, hence
also through date $N$. Conversely a strict prefix to a
retained $z$ has all earlier states greater than $z\ge y_N$.
The two tests on the suffix give exactly the required
ordinary comparisons. The first tilted minimum is at the
join, uniquely determining the cut. A later visit to the
same ordinary minimum does not change its first date.

For each fixed $z\in D$ the first date attaining $f(z)$ is
finite by well ordering. Eventually $j_N(z)$ is that date,
the term is kept and $N-j_N(z)\to\infty$. Thus (4) and
dominated convergence in the sum of absolute values give
$$
               \|{\bf1}_{y\le W} A_N-c\nu\|_1\to0.               \tag{6}
$$

## 2. Sites above the small cutoff

For any word $w$ of $l$ departures with $k$ odd at positions
$i_1<\cdots<i_k$ starting at zero, iterating gives
$$
         2^l T^l v=3^k v+C_w,\qquad
         C_w=\sum_{a=1}^k3^{k-a}2^{i_a}<6^l                    \tag{7}
$$
when $v$ has that word. Each word gives just one input
class modulo $2^l$. This follows by induction since adding
$2^l$ preserves the word and changes the terminal by the
odd number $3^k$.

Put $U=2^{6N}$. For $W<y<U$ one has $x<2^{7N}$. Take
the same finite cut as in (5), without insisting that
$z\in D$. Again $y\le z\le x$ and $2^{i/128}T^i z\ge z$
through at least $N$ steps. In $[2^h,2^{h+1})$ put
$q=\min(h,N)$. With $k$ odd among the first $q$ departures,
(7) gives
$$
     2^{-q/128}z\le T^q z\le 2\cdot3^k 2^{-q}z,\qquad
     k\ge\frac{127q}{128\theta}-O(1).
$$
Indeed $C_w/3^k<2^q\le z$. Now $q\ge N/128-O(1)$ and
$127/(128\theta)>1/2$. The first $q$ parities are fair
on the whole octave, so the binomial tail gives reciprocal
mass $O(2^{-\epsilon N})$ for some $\epsilon>0$ there.
For each possible $z$ and prefix length, (4) bounds the
reciprocal mass of corresponding starts by $O(1/z)$.
Summing over at most $N+1$ lengths and $O(N)$ octaves gives
$$
                         \sum_{W<y<U} A_N(y)=o(1).             \tag{8}
$$

## 3. The periodic coefficient at the middle site

At any $y$ consider the words $w$ of length $N$ with
$k$ ones such that

- every nonempty suffix of length $l$ with $i$ ones
  has $3^i<2^l$,
- $3^k$ divides $2^N y-C_w$.

Sum $3^k/2^N$ over these words to obtain $a_N(y)$, except
that the sum is set to zero unless every nonempty prefix
of the next $N$ departures from $y$ satisfies $3^i>2^l$.
There are at most $2^N$ words and each summand is below one.

The first test uses only the word. For each word the second
selects a fraction $3^{-k}$ of the classes modulo $3^N$.
The forward test uses only $y$ modulo $2^N$. Over a period
of $6^N$ sites the latter two tests are independent by the
Chinese remainder theorem. The fraction from the forward
test is the positive probability in $p_N$. Averaging the
weight of each word over ternary classes gives $2^{-N}$.
Reversing the words identifies the other factor of $p_N$,
so the mean is exactly $p_N$.

For $y\ge U$ the tests describe the actual paths. In fact
the divisibility gives a positive integer
$x=(2^Ny-C_w)/3^k$ since $C_w<6^N$. This integer has
word $w$ because (7) determines its input class modulo
$2^N$. For a suffix with constant $C$ the condition that
its start exceeds $y$ is $(2^l-3^i)y>C$. For a prefix
from $y$ the condition that its end is at least $y$ is
$(3^i-2^l)y+C\ge0$. In either case $C<6^N<y$ and the
integer coefficient is nonzero. This proves both directions
of the description.

The exact contribution of each included path is
$(3^k/2^N)/(y-C_w/2^N)$. Since $C_w/2^N<3^N$, it follows
that
$$
       \sum_{y\ge U}|A_N(y)-a_N(y)/y|
                      \ll 2^N3^N/U=o(1).                       \tag{9}
$$
Together (6), (8) and (9) prove (1). The positive periodic
mean also implies divergence of the uncorrected total at
every fixed $N$.

## 4. The size of the mean

Write $\alpha=1/\theta$. Mark the counts of zeros and ones
by variables $u,v$ with weight $2^{-n}$ per word of length $n$.
Let $F_-,F_+$ count all
words with every nonempty prefix having respectively strictly
negative or strictly positive sum. Include the empty word in each.
Every word splits uniquely at its minimum partial sum, since
$\theta$ is irrational and no nonempty subword has sum zero.
Reverse the prefix before the split. It belongs to the negative
class and the suffix to the positive class. Conversely each
such pair gives a word with that split. Hence
$$
                 F_- F_+=\frac1{1-(u+v)/2}.
$$
The nonconstant monomials of $\log F_+$ all have positive sum
because sums add under multiplication. Those of $\log F_-$ all
have negative sum. Retain the monomials of positive displacement
in the logarithm of the right side and then set $u=v=t$. This yields
$$
              F_+(t,t)=
       \exp\left(\sum_{n\ge1}\Pr(S_n>0)t^n/n\right).
$$

Put $\lambda=2^{-I}<1$. The binomial upper tail above $\alpha n$
is comparable to its first term by a geometric ratio. Stirling's
bounds give $\Pr(S_n>0)\asymp\lambda^n n^{-1/2}$, uniformly
in the rounding of the threshold. Thus the logarithm has positive
coefficients comparable to $b_n=\lambda^n n^{-3/2}$ for $n\ge1$.
The convolution of this sequence with itself is $O(b_n)$ by
splitting at $n/2$. Iterating and summing with the factorial
denominators in the exponential gives an $O(b_n)$ upper bound
on the coefficients of $F_+(t,t)$. Its linear term in the
exponential expansion supplies the matching lower bound.

Finally $F_-(t,t)=(1-t)^{-1}/F_+(t,t)$. The reciprocal of $F_+$
is the exponential of the negative of the same absolutely
convergent series in a disk of radius greater than one.
The coefficients of $F_-(t,t)$ tend to $1/F_+(1,1)>0$.
Multiplying the two probabilities at length $N$ gives
$$
                     p_N\asymp N^{-3/2} 2^{-IN}.               \tag{10}
$$

## 5. The uniform estimate and the maximum

The partial sums of $a_N-p_N$ are bounded by $2\cdot6^Np_N$
by positivity and periodicity. Partial summation gives
$$
 \sum_{U\le y\le V} a_N(y)/y
     =p_N\max(0,\ln(V/U))+O(6^Np_N/U)
     =p_N\ln V+o(1)
$$
uniformly, including empty sums. Here $Np_N\to0$ by (10).
Equation (1) gives (2). It also shows that the norm in (3)
differs from the displayed sum by at most
$c\nu((V_N,\infty))+o(1)$, proving (3) by (10).

Since $2^N/U\to0$, (1) gives uniform convergence of the
individual entries to $c\nu(y)$. The maxima exist since the
entries tend to zero as $y\to\infty$ at any fixed date by
(9). Their limits follow. Also $\nu((1,\infty))$ is the
density missing one by the first paragraph of the proof.
If any start misses one, take the state after an odd
departure on its path. This state and its descendants are
prime to three. Their ordinary minimum $y$ is above one,
satisfies $P(y)=f(y)=y$ and has $\pi(y)>0$. In particular
$\nu(y)>0$. Conversely if all starts reach one then $\nu$
is concentrated at one. This proves both criteria since
$p_N\ln N\to0$.

## 6. The minimum of the multipliers

The multipliers $\lambda_i(x)$ are distinct by unique
factorization. Along every path,
$$
 T^i x=x\lambda_i(x)
 \prod_{\substack{0\le t<i\\ T^t x\ {\rm odd}}}
             (1+1/(3T^t x)).
$$
For distinct departures this product lies in $[1,C]$ with
$C$ absolute, by the reciprocal bound in
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, Section 3]].
On escape the multipliers therefore tend to infinity. For
each escaping $z$ define $g(z)=T^jz$ at the unique date
minimizing $\lambda_i(z)$ over all $i\ge0$. Let $\gamma$
be the image under $g$ of $\pi$ restricted to escaping heads.
We prove
$$
 \sum_{y\ge1}\left|L_N(y)-
 {\bf1}_{y\ge U}\frac{a_N(y)}{y}-c\gamma(y)\right|
 \longrightarrow0.                                             \tag{11}
$$

For an admitted path all actual sites after the center
through $2N$ exceed $y$, by the product formula. Hence its
first tilted minimum through $2N$ occurs by $N$. If $y\le W$,
the same bound $z\le2^{j/128}y$ at the cut $N-j$ as in
Section 1 puts $z$ in $D$. All earlier sites strictly exceed
$z$, so every nonempty suffix of the prefix ending at $z$
has multiplier below one. The least multiplier on the whole
path must therefore occur at or after this cut.

For each $z\in D$ take $j$ minimizing $\lambda_i(z)$ through
$N$, set $y_N=T^jz$ and keep $z$ when $y_N\le W$ and
$\lambda_i(z)>\lambda_j(z)$ for $N<i\le N+j$. Exactly as
in (5), every strict prefix to such a head of length $N-j$
works, since the earlier multipliers exceed the one at the
cut. Conversely the first tilted minimum determines that
prefix and the test on the suffix. Thus
$$
 {\bf1}_{y\le W} L_N(y)=
 \sum_{z\in D\ {\rm kept}}\frac{G_z(N-j)}z\delta_{y_N}(y).
$$
For a fixed escaping head the minimizing date stabilizes
and the head is eventually kept. On any cycle the multiplier
of a lap is strictly below one since a lap contains an odd
departure. From every site of an eventually periodic path,
enough laps therefore give a prefix with multiplier below
one. There are only finitely many sites on that path, so
eventually no center on it passes the forward test. Now
(4) gives the small-site part of (11) by dominated convergence.

At every admitted height the sites through date $N$ are
distinct. A repetition would put $y$ on a cycle of period at
most $N$, whose lap violates the forward test. The multiplier
from the cut to the center is at most one, so $y\le Cz$ by
the product bound. Also $z\le x\le2^Ny$.

For $W<y<U$ Section 2 therefore applies
with the lower bound $W/C$ on $z$ in place of $W$. There
are still $O(N)$ octaves, each with $q\ge N/128-O(1)$.
This part has mass $o(1)$. For $y\ge U$ the two tests agree
on every path by Section 3, so (9) proves the rest of (11).

Every path repeats or escapes. Both events of interest are
unchanged by taking a forward step. Their densities exist
by the law of $P$, and equal their $\pi$ masses. In particular
$\gamma$ has mass $\delta_e$, entirely above one, while
$\nu((1,\infty))=\delta_c+\delta_e$. Subtracting (11) from
(1) gives convergence of $A_N-L_N$ to $c(\nu-\gamma)$ in
sum of absolute differences. This proves the first signed
limit for any growing cutoff or none. Section 5 applied to
(11) gives the second limit.

## 7. A single period

At all $y\ge1$, the words in Section 3 give exactly the
paths admitted by the multiplier test. To check positivity
even at small sites, remove the last letter of the incoming
word. If the shorter word has constant $B$ in (7), the full
constant is $B$ for an even last step and $3B+2^{N-1}$ for
an odd one. The even inverse doubles $y$. In the odd case
divisibility forces $3\mid 2y-1$, so $(2y-1)/3$ is a positive
odd integer. Cancelling three leaves the required divisibility
for the shorter word. Induction proves the assertion.

On each such path the distinctness through the center proved
in Section 6 gives $1/(Cx)\le\lambda_N(x)/y\le1/x$. Summing,
$$
                    C^{-1}L_N(y)\le a_N(y)/y\le L_N(y).
$$
Since $6^N<U$, (11) gives $\sum_{y\le6^N}L_N(y)\to c\delta_e$.
If any path escapes, the tilted head from the site following
an odd departure escapes and is prime to three. It has
positive $\pi$ mass. This proves the one-period criterion.
