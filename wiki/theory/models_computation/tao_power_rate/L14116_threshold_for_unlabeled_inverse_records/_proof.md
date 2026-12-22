---
name: theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_proof
desc: |
  Count residue classes by the first crossing of a curved
  boundary for inverse words. Recover the inverse letters
  even at a swap of isomorphic subtrees.
tags: []
sources: []
created: 2026-12-19T12:12:47Z
updated: 2026-12-19T12:12:47Z
---

# theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_proof

[[theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_index|..]]

***

Use the notation of the statement. An inverse word uses
$E(y)=2y$ or $O(y)=(2y-1)/3$, the latter available just at
$y\equiv2\bmod3$. Every permitted move preserves positivity.
A word with $d$ letters $O$ is feasible on a single residue
class modulo $3^d$. Indeed each next $O$ tests one fresh
trit, since the numerator after $s$ moves with $d$ odd
ones has slope $2^s$ over denominator $3^d$.
Let $A_v(y)$ be the maximum odd count through depth $v$.
Shorter words can be padded by $E$.

## 1. A survival estimate

Put $c=3/(2\lambda)$. Let $S_j$ start at zero and have
independent increments of law $\operatorname{Bernoulli}(p)-p$
or its negative, with the sign fixed. For $B\ge0$ and
$g(j)=c\ln(1+j)$ or $g=0$, write $q_n$ for the probability
that $S_j\le B+g(j)$ through $n$. Then
$$
                   q_n\ll (1+B)/\sqrt{n+1}.
$$
For the first strict crossing $\tau$, stop the centered walk
at $\min(\tau,n)$. Its overshoot on crossing is at most one,
so the expected gap on survival satisfies
$$
 \mathbb E[(B+g(n)-S_n)1_{\tau>n}]
 \le M_n=1+B+\sum_{i=1}^n (g(i)-g(i-1))q_{i-1}.
$$
Put $m=\lfloor n/2\rfloor$. Survival to $m$ with gap above
$\epsilon\sqrt n$ has probability at most
$M_m/(\epsilon\sqrt n)$. With smaller gap, survival to $n$
requires the remaining sum to be at most
$\epsilon\sqrt n+c\ln 2$. By the central limit theorem choose
a fixed $\epsilon>0$ small enough that the latter probability
is at most $0.65$ for all large $n$, for either sign. Thus
$$
              q_n\le0.65q_m+M_m/(\epsilon\sqrt n).
$$
Since $0.65\sqrt2<1$ and $M_n$ is nondecreasing, induction
gives $q_n\ll M_n/\sqrt{n+1}$. Hence
$M_n\le M_{n-1}(1+O(n^{-3/2}))$. The product is bounded.

## 2. Maximum inverse count for uniform trits

For uniform $y\bmod3^v$ set $h=pv-c\ln(v+1)$. We claim
$$
       \Pr(A_v(y)\ge h+B)\ll(1+B)e^{-\lambda B}
                    \qquad(B\ge0).                         \tag{1}
$$
Take $B\ge1$, the rest following by a constant. Stop each
successful word at the first $s$ with odd count $j$ satisfying
$$
      j-ps\ge f(s)=B+c\ln((v-s+1)/(v+1)).
$$
Under the independent Bernoulli $p$ law on letters, the
probability of first crossing at $s$ is
$O((1+B)(s+1)^{-3/2})$. In fact the first $\lfloor s/3\rfloor$
letters stay below the flat centered boundary $B$. Reading
the last $\lfloor s/3\rfloor$ letters backwards with negated
centered increments gives partial sums bounded above by
$f(s-i)-f(s)\le c\ln(1+i)$ at every length $i$ of this part.
Apply section 1 independently to the two ends. Given both
ends the middle sum must put $j-ps$ in an interval starting
at $f(s)$ of length at most $1+c\ln2$, by first crossing.
The largest binomial point mass is $O((s+1)^{-1/2})$ by
Stirling's formula. Bounded $s$ are covered directly.

A given crossing prefix costs exactly $3^{-j}$ in trits.
By the entropy equation this is its Bernoulli probability
times $\exp(-\lambda(j-ps))$. A union bound therefore costs
at most a constant times
$$
 (1+B)e^{-\lambda B}
 \sum_{s=1}^v (s+1)^{-3/2}
            \left(\frac{v+1}{v-s+1}\right)^{3/2}.
$$
Splitting at $v/2$ bounds the sum by a constant, proving (1).

## 3. All forward dates at once

Use uniform residues modulo $2^u3^{v+1}$. The first $u$
parities are independent fair bits independent of the
initial trits. Indeed each next bit tests a fresh binary
digit, by the odd numerator slope of the forward map.
Write $J_i$ for the odd count before date $i$ and put
$$
             D=\max_{0\le i\le u}(A_v(T^i x)-J_i).
$$
In particular $0\le D\le v$. Given the forward bits, the
density of the trits of $T^i x$ relative to uniform through
precision $v$ is bounded by $3^{J_i}$, by its affine slope
$3^{J_i}/2^i$. Apply (1) with $B+J_i$, then average over
the bits and sum over dates. This gives
$$
 \Pr(D\ge h+B)
 \ll e^{-\lambda B}\sum_{i\ge0}(1+B+i)
       \left(\frac{1+3e^{-\lambda}}2\right)^i
 \ll (1+B)e^{-\lambda B},
$$
since the base is $1/(2p)<1$. As $\lambda>\ln3$,
integrating the tail gives $\mathbb E3^D\ll3^h$.

The forward bits and the first $D+1$ trits of $x$ fix
the full list and $D$ itself. At date $i$ a change of lift
preserves $D+1+J_i$ trits. This preserves all inverse words
up to that many odd letters. There was no feasible word with
that many, and any longer odd count requires such a prefix.
Thus these variable precision classes partition the residues.
Each is one progression of modulus $2^u3^{D+1}$ and has
mass $2^{-u}3^{-D-1}$. Counting classes gives
$$
                2^u\mathbb E3^{D+1}\ll 2^u3^{pv}(v+1)^{-\beta}.
$$
Each class gives one value of $R^+$, possibly shared.
In a uniform sample each observed value allows at most
one correct guess for a deterministic rule. Randomizing
cannot improve this bound. This proves the count and
guessing assertions.

## 4. The component below threshold

If $a+p\theta b<1$ the number of classes is $o(X)$, so
rounding from uniform residues to the sample costs $o(1)$
in total variation, by one integer per class. For sufficiently
small fixed $\epsilon>0$, the classes with
$D>pv+\epsilon N$ have negligible mass by section 3.
The rest have modulus at most $X^{1-\delta}$ for some
fixed $\delta>0$. The last assertion of
[[theory/models_computation/tao_power_rate/L13794_progression_forgetting_time/_index|L13794]]
applies to the binary mark on each such progression with
uniform $o(1)$ error. This gives the product assertion for
the class and the mark, hence for $R^+$ and the mark.

For each fixed component apply this to its indicator.
The limiting densities sum to one since they are the
pushforward under $C$ of the probability on tilted minima
from [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
(a),(b). Exhaust by finitely many components before sending
the omitted mass to zero. This gives total variation for
the full component.

## 5. Recovering labels from the shapes

Equal unordered trees through depth $v$ imply equal sets
of feasible inverse words through that same depth, with
letters retained. Induct from depth zero. Truncating both
trees at $v-1$ gives a common word set by induction. If
$d$ is its maximum odd count, the roots agree modulo $3^d$.
Matched children have equal word sets through $v-1$ too.

Only a match swapping the two children needs attention.
Each $E$ child then has maximum through $v-1$ at most $d$.
Indeed it matches an $O$ child, and prepending $O$ to a word
there and truncating to $v-1$ preserves at least that word's
odd count. The two $E$ children agree modulo $3^d$, so their
word sets are equal. Cancel them from the multiset of child
word sets to match the $O$ children as well. This argument
does not require choosing between isomorphic siblings.

For $y=T^i x$ and $z=Ty$, the two trees test, for $1\le k<v$,
$$
       3^k\mid 2y+1,\qquad 3^k\mid 4z+1
$$
by the words $EO^k$ and $OEO^{k-1}$ respectively, in
order of inverse moves. Use $O(w)+1=2(w+1)/3$ and
$2O(z)+1=(4z+1)/3$ where available. As
$4z+1=3^{y\bmod 2}(2y+1)$, the tests determine the departure
bit unless $3^{v-1}\mid 2y+1$.

For clarity we bound this ambiguity even on a translated
interval of $X$ integers. Choose an integer $\ell$ proportional
to $N$ with $\ell\le v-1$ and $2^u3^\ell\le X$, possible
since $a<1$. For $i\le u$ the sample on residues modulo
$2^i3^\ell$ costs at most twice uniform. Under uniform
residues read the $i$ departure bits backwards and extend
by fresh fair bits. Write $H_j$ for the position of the
$j$th one, starting at position one, and
$$
            Y_j=\sum_{r=1}^j3^{r-1}2^{-H_r}.
$$
The largest atom of $Y_j\bmod3^j$ is at most $(2/3)^j$.
The first gap must have a prescribed parity, of probability
at most $2/3$ under the geometric law $2^{-g}$ for $g\ge1$.
Conditioning on this gap reduces the other trits to a
prescribed target for $j-1$ independent gaps.

If $J_i\ge\ell$, the endpoint is $Y_\ell\bmod3^\ell$.
For $J_i=j<\ell$ its low $j$ trits must match $Y_j$, and
the independent initial trits cost an additional $3^{j-\ell}$
by the affine formula. Dropping the count constraint after
this charge bounds the probability of any specified class by
$$
 \ll (2/3)^\ell+\sum_{0\le j<\ell}3^{j-\ell}(2/3)^j
 \ll (2/3)^\ell .
$$
Summing over dates costs $o(1)$. Thus with probability
$1-o(1)$ the list fixes every forward bit.

## 6. Recovery and entropy

At every positive $y$ prime to three,
$A_v(y)\ge(p-o(1))v$ uniformly. In fact the minimum duration
result of [[theory/models_computation/tao_power_rate/L13848_strict_arrivals_at_a_prescribed_duration/_index|L13848]]
has $s_*=1/p$. For each fixed $0<\epsilon<p$ use
$\lfloor(p-\epsilon)v\rfloor$ odd moves at an odd lift of
$y$ modulo $3^v$. The duration is at most $v$ for all large
$v$. Feasibility transfers to $y$ by the inverse word test.

Except on mass $O(2^{-u}+1/X)$ there is an odd departure.
At its immediate successor the state is prime to three.
By section 5 the tree fixes the state modulo $3^d$ for
$d\ge(p-o(1))v$, by any feasible word with that many odd
moves. Solving the forward equation back to $x$ loses only
one trit because there was precisely one odd step. Together
with the recovered bits this confines all compatible starts
to one class of modulus at least $2^{u+\theta pv-o(N)}$.
Above threshold this exceeds the length of the interval.

The good event is recognizable from $R$ by the tests of
section 5 and the occurrence of an odd departure. On it
the conditional support size is at most
$1+X2^{-u-\theta pv+o(N)}$. Elsewhere use $X$. Thus the
conditional entropy of the sample given $R$ is at most
$\max(0,N-u-\theta pv)+o(N)$. The class count and sample
size give the matching upper bound on the entropy of $R$.

At equality there is no fixed power margin for section 4.
One sufficient estimate at the square threshold would be
that two independent uniform lifts of the same sampled
class from section 3 have vanishing covariance for each
fixed component indicator. This covariance is the variance
of the conditional mean over classes. Cauchy-Schwarz and
the same finite exhaustion would then apply. The count
alone does not bound that variance.
