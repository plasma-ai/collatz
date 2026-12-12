---
name: theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_proof
desc: |
  Binary cuts separate frequencies according to where a
  last-bit sign gives cancellation. The Subspace Theorem
  bounds how closely the remaining frequencies can approach
  one another. Counting inputs transfers the result to integers.
tags: []
sources: []
created: 2026-12-12T10:35:03Z
updated: 2026-12-12T10:35:03Z
---

# theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_proof

[[theory/models_computation/tao_power_rate/L13793_extra_ternary_digits/_index|..]]

***

Use the notation of the statement. Represent the gaps as
waiting times for ones in independent fair bits. For a word
of length $l$ with $j$ ones at positions $1\le t_1<\dots<t_j\le l$
write
$$
     y=\sum_{k=1}^j3^{k-1}2^{-t_k},\quad N=2^l y,\quad
     \lambda=3^j2^{-l}.
$$
Appending a word of offset $y'$ gives $y+\lambda y'$.
Use $\mathrm e(x)=\exp(2\pi i x)$. When the argument is a
character on a finite group we invert powers of two there.

## 1. The lower bounds

Both $Y_d$ and the offset of any fixed length of fair bits
satisfy
$$
                           \Pr(y\ge x)\le 4/(x+2)\qquad(x\ge0).    \tag{4}
$$
For the second assertion induct on the length. For $x>2$
conditioning on the first bit bounds the tail by
$1/(x+1)+6/(2x+5)\le4/(x+2)$, and the rest is trivial.
The two possible offsets are $y'/2$ and $(1+3y')/2$.
The infinite stream dominates every stopped offset, and
the bound passes to the increasing limit by approaching
the threshold from below.

Put $w_0=b^{1/4}$. At total $h\le\theta b-2w_0$ and
$Y_d\le2^{w_0}$ the numerator $2^hY_d$ is a nonnegative
integer at most $3^b2^{-w_0}$. Given $h$ and the low $d$
digits, multiplication by $2^h$ takes the lift to a uniform
class modulo $3^d$ inside the residues modulo $3^b$. Thus
the lifted probability of meeting both the total cutoff and
the numerator residue restriction is at most
$2^{-w_0}+3^{d-b}$. Comparing event probabilities and using
(4) gives
$$
 D(b,d)\ge 2\Pr(H_d\le\theta b-2w_0)
                   -O(2^{-w_0}+3^{d-b}).
$$
The total has mean $2d$ and variance $2d$. Chebyshev gives
the second part of (1) and the central limit theorem gives (2).
The same argument gives convergence to two whenever
$(\theta b-2d)/\sqrt b\to+\infty$.

## 2. A common selection of words

Assume $d\ge(\alpha+\eta)b$ for fixed $0<\eta<\nu$.
It suffices first to compare the law at $b$ with its lift
from $b'=\lfloor .9 b\rfloor$, using the same $d$ gaps at
both levels. If $d\le b'$ repeat from $b'$ until passing $d$.
There are boundedly many comparisons because $d\ge\alpha b$.
If $b'<d$, applying the lift from $d$ to both laws fixes the
law lifted from $b'$ and contracts the distance. Thus at most
twice the bound for this last comparison suffices.

The comparison deletes exactly the frequencies $a\bmod3^b$
of conductor greater than $3^{b'}$, that is, with
$v_3(a)< b-b'$. Use
$$
 w=\lfloor\eta b/20\rfloor,\qquad r_0=\lfloor w/100\rfloor,
 \qquad u=\lfloor r_0/100\rfloor,\qquad
 l_i=\lfloor\theta b\rfloor-ir_0\quad(0\le i\le I),
$$
ending at $w\le l_I<w+r_0$. There are $O_\eta(1)$ cuts.
At each cut $l_i$ require its count $j_i$ to satisfy
$$
             |j_i-l_i/2|\le(I-i+1)b^{.51}.                        \tag{5}
$$
At the shortest cut require also $y\le b$. Call these tests
the selection. We use a single event on the infinite stream
for every frequency. The discarded probability is $O_\eta(b^{-1})$
by (4) and the usual binomial tail bound. Every selected
count is below $d$ for large $b$.

Partition the selected words by the shortest offset, using
$[0,1]$ and $(K/2,K]$ for powers $K$ of two greater than one,
with $K=1$ for the initial interval. There are $O(\log b)$
layers. In a layer the probability mass is $O(1/K)$ even
before (5). A head satisfying all tests up to its own length
in this layer has $y\le2K$. Indeed the increment over each
additional piece of length $r_0$ is at most
$$
               2^{-\nu l+O_\eta(b^{.51})}(3/2)^{r_0}
$$
at a cut of length $l\ge w$, using the maximum offset of
the added piece. This is exponentially small in $b$.

Given such a head at $l_i$, testing all longer cuts changes
the unrestricted suffix law in absolute mass by
$O_\eta(\exp(-c_\eta b^{.02}))$. The tolerance increases
by at least $b^{.51}$ beyond the head deviation. The extra
bits are fair before these tests. This bound holds for the
mass removed before any restriction on the final total,
so also bounds the absolute change of a coefficient on a
single total. At a given head length the remaining tests
use the head only through its count.

## 3. A cut with cancellation

For each frequency under consideration call a cut $i$
exceptional if for some integer $J$ with
$|J-l_i/2|\le(I+1)b^{.51}+u$ there is an integer $B$ satisfying
$$
 B\equiv2^{-l_i}a\bmod 3^{b-J},\qquad
 2^w\mid B,\qquad 0<|B|\le2^u3^{b-J}.                            \tag{6}
$$
All such $J$ are below $b'$ for large $b$.
For a nonexceptional cut, head count $j$ from (5) and any
integer $v$, we claim
$$
 \left|\mathbb E\left[
  \mathrm e\left(\frac{2^{-l_i}a Y'_{d-j}}{3^{b-j}}\right)
      {\bf1}_{H'_{d-j}=v}\right]\right|\ll_\eta b^{-.99},         \tag{7}
$$
where primes denote a fresh stream. This suffices for the
selected suffix by Section 2.

After $t\le u$ further bits with $s$ ones let $A$ be the
centered residue of $2^{-l_i-t}a$ modulo $q=3^{b-j-s}$.
It is nonzero by the conductor. Also $n=1+v_2(A)\le w$,
since otherwise $J=j+s,\ B=2^t A$ would give (6).
We always have $d-j-u-w-2\gg_\eta b$ ones still available
after any of the following tests. Therefore the mass of
any prescribed remaining total is $O_\eta(b^{-1/2})$ by
the binomial maximum atom bound applied at the time just
before the last one.

We use the last-bit argument of Rahil Banthia's
[Binary cancellation in the Collatz inverse tree](https://github.com/anotb/collatz-density/blob/a0496a7108e65be857dc2e69d7c692f1d4758ba1/additive-routing/collatz-routing.tex#L143-L211).
For $n\ge2$ read $n$ bits. On this piece the character
is exactly
$$
                    (-1)^{\epsilon_n}\mathrm e((A/q)y),
$$
where $\epsilon_n$ is the last bit and the rotation on the
right is real. Indeed $A=2^{n-1}a_0$ with $a_0$ odd.
Inverting the remaining two by $(q+1)/2$ introduces the sign
of $a_0N$, and $N\bmod2=\epsilon_n$. The continuation with
a fixed residual total is a function only of the piece count.

Normalize this function to have modulus at most one. For
the last two bits the equal-bit cases cost at most $1/2$ in
total. The two mixed cases have opposite signs, equal counts
and offsets differing by $\lambda_{\rm pre}/4$ with
$\lambda_{\rm pre}$ the slope before these two bits.
Since $\mathbb E\lambda_{\rm pre}=1$ and $|A/q|\le1/2$,
their cost is at most $\pi/16$, giving a bound below $.7$.
For $n=1$ instead read two bits. The phase difference of
the mixed cases in turns is $(A/q+k)/4$ with $k$ odd by
modular inversion. Its distance to an integer is at least
$1/8$, giving a total bound $(1+\cos(\pi/8))/2<.97$.

For $n\ge b^{.98}$ use the last $m=\lfloor n/2\rfloor$ bits.
Freeze the real rotation just before them. This costs
$O(\rho^{n-m})$ with $\rho=(1+\sqrt3)/(2\sqrt2)<1$, by
$|\mathrm e(x)-1|\ll\sqrt{|x|}$, (4) and
$\mathbb E\sqrt{\lambda_{\rm pre}}=\rho^{n-m}$ for this split.
Given the last block count $k$ the mean sign is $1-2k/m$,
of mean absolute value at most $1/\sqrt m$. Thus this test
gives $O(b^{-.49})$ times the maximum continuation magnitude.

Iterate the constant savings until a large test occurs or
$\lceil100\ln b\rceil$ tests have been made. Before a large
test or the final test the bits used are $O(b^{.98}\ln b)<u$,
so the same argument remains available. Taking the maximum
over continuation counts at every step bounds the coefficient
by the largest product of the successive factors on any
branch times the remaining total bound. This proves (7).

## 4. Locating the first nonexceptional cut

Choose witnesses for any initial segment of exceptional
cuts. Consecutive ones satisfy
$0<J_{i-1}-J_i<.6r_0$ for large $b$. The difference
$B_i-2^{r_0}B_{i-1}$ is divisible by $3^{b-J_{i-1}}$
and by $2^w$. After division by the first power the quotient
has magnitude at most $2^u(3^{.6r_0}+2^{r_0})<2^w$.
Thus $B_i=2^{r_0}B_{i-1}$ and $2^{w+ir_0}\mid B_i$.
No frequency is exceptional at every cut. Indeed at $l_I$
the upper bound on $\log_2|B_I|$ minus $w+Ir_0$ is at most
$$
         \nu l_I-w+(1+\theta)u+O_\eta(b^{.51})<0 .
$$

Group frequencies in $\mathcal A_i$ by their first
nonexceptional cut $i$. The points
$$
                \frac{2^{-l_i}a\bmod3^b}{3^b}
                   \quad(a\in\mathcal A_i)
$$
have circular spacing $\gg 2^{-l_i}$ for large $b$. For
$i=0$ the full grid suffices. For $i>0$ put $R=ir_0$,
let $J_*$ be the largest allowed $J$ at $i-1$, and put
$M=b-J_*$. Let $\Delta$ be the width of the allowed range
there, so $\Delta\le3u$ eventually. Each numerator has the form
$$
          2^{w+R}D+3^M E,\qquad
          |2^{w+R}D|\le2^{u+r_0}3^{M+\Delta}
$$
for integers $D,E$, by using $2^{r_0}B_{i-1}$.
Also $\theta M-R\ge\nu l_i-\alpha r_0-\theta u-O_\eta(b^{.51})
\gg w$.

If a pair had circular distance at most $2^R$ in numerator
units, subtraction and absorption of whole periods into $E$
would give integers $X,Y$ with
$$
 0<|X-Y|\le2^R,\quad 2^{w+R}\mid X,\quad 3^M\mid Y,\quad
 |X|\le 2^{1+u+r_0}3^{M+\Delta}.
$$
Both are nonzero by the divisibilities. Use the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
with forms $X,X-Y$ at infinity and the coordinates at 2 and 3.
The product of their local absolute values is at most
$$
     |X|\,2^R 2^{-w-R}3^{-M}
                    \le2^{1+u+r_0+\theta\Delta-w}\le2^{-w/2}.
$$
Since $w\gg_\eta b$ and the height is at most $2^{O(b)}$,
the theorem places these pairs in finitely many rational lines.
On any unbounded sequence $Y/X\to1$ since $|X|\ge2^{w+R}$.
The diagonal is excluded. This proves the spacing, using
$2^R/3^b\ge 2^{-l_i-1}$. This step is ineffective.

## 5. Squared sums and the exact total

At $l=l_i$ and in one layer put
$$
            F_j(\xi)=2^{-l}\sum_{\rm heads}\mathrm e(N\xi)
$$
over heads of count $j$ passing the tests through this length.
At fixed count the $N$ are distinct. The parity recovers
the last bit, and if odd we subtract $3^{j-1}$ before halving
and decrement the count. Repetition recovers the word.
Thus $\sum_j\|F_j\|_2^2\ll 2^{-l}/K$ on the unit circle,
and each degree is at most $2^{l+1}K$. It follows that
$$
          \sum_j\sum_{a\in\mathcal A_i}
                 |F_j(2^{-l}a/3^b)|^2\ll 1 ,                    \tag{8}
$$
with the modular numerator convention. Indeed average
$|F_j|^2$ on disjoint arcs of length $c2^{-l}$ centered at
the sample points. The total errors are bounded by the integral
of the absolute derivative of $|F_j|^2$, which is at most
$2\|F_j\|_2\|F'_j\|_2$. Use the degree bound and Parseval.

At total $H_d=h$ the selected Fourier coefficient in this
layer is a sum over $O_\eta(b^{.51})$ counts $j$ of the head
value times the selected suffix coefficient at $v=h-l$.
By (7), Cauchy-Schwarz over counts and (8), the sum of its
squares in modulus over $\mathcal A_i$ is
$$
                        O_\eta(b^{.51-1.98}).
$$
There are boundedly many groups. Parseval followed by
Cauchy-Schwarz bounds the absolute mass error on deleting
the high frequencies by the square root of this bound, using
unnormalized Fourier transforms of masses. Sum over the
$O(b^{.51})$ totals with $|h-2d|\le b^{.51}$ and the
$O(\log b)$ layers. The cost is $O_\eta(b^{-.225}\log b)$.
The omitted total tail is exponentially small in $b^{.02}$
by binomial deviation, and the selection cost and its lift
are $O_\eta(b^{-1})$. This proves (1).

## 6. Odd inputs in an interval

Take $n,m,d,v,X$ from the progression statement and a class
$a\bmod3^e$. Reverse the order of the first $d$ forward
gaps to form a list with total $h$ and offset $Y_d$.
Set $\lambda=3^d2^{-h}$. The endpoint $z=S^d x$ satisfies
$$
 z=\lambda x+Y_d,\quad z\equiv Y_d+3^d2^{-h}a\bmod3^{d+e},
 \qquad z\in\lambda(v,v+X]+Y_d.                                 \tag{9}
$$
At a fixed list the inputs are one odd class modulo
$2^{h+1}3^e$. Indeed the first $h$ shortcut parities are
specified by the gaps and the last state must be odd.
Each next low bit of the input toggles the corresponding
parity with the previous ones unchanged, since the numerator
slope is odd. Intersect with the ternary condition by coprimality.
The affine image has step $2\cdot3^{d+e}$, giving precisely
the odd points of (9).

At $|h-2d|\le n^{.51}$ the count per list is
$X/(2^{h+1}3^e)+O(1)$ with main term $\gg 2^{n^{.6}}$.
Dropping the shift $Y_d$ in the interval changes at most
a bounded number of points since $0\le Y_d<(3/2)^d$.
Thus up to relative errors exponentially small in $n^{.6}$
the list probabilities are $2^{-h}$. Their sum on this central
range is $1-O_\eta(\exp(-c n^{.02}))$ by binomial deviation,
which bounds the missing physical mass as well.

We may therefore draw the independent gaps and then, given
$h$ and the translated residue in (9), take a uniform odd
representative in the unshifted interval. On the omitted
totals choose any odd representative of that residue. This
common probability rule preserves the distance of the joint
laws of total and residue exactly, since both can be recovered
from the observed pair. Without the class restriction the
mixture weights of $a$ are uniform up to absolute mass
$O(3^e/X)$. Uniform mixing fills the $e$ extra digits
uniformly because $2^{-h}$ is a unit. For a fixed $a$,
translation by $3^d2^{-h}a$ preserves that lifted law.
This proves (3).

Finally
$$
        2(d-\alpha(d+e))=\nu n-(1+\nu)m-2\nu n^{.6}+O(1).
$$
For $m\le(r-\eta)n$ the positive margin is linear, and
for $m\ge rn$ the negative margin dominates $\sqrt n$.
Apply Sections 1 and 5. For an invariant set use its indicator
at the observed endpoint.
