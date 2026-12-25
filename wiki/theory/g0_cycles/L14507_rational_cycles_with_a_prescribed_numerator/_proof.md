---
name: theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof
desc: |
  Coalescence and a sieve give word numerators with a prime cofactor
  whose residue and index satisfy prescribed conditions. Appending
  zeros controls the class of the reduced denominator.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem (1990), pp. 44–45, Theorem 3.4 and Conjecture P, DOI 10.4064/aa-56-1-33-53 (question and extension by zeros)"
  - "C. M. Hong, Collatz cycles cancel at random, Hexagon 2612.04976v1, proof of Lemma 5 (pair argument)"
  - "OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, preprint of 11 December 2026, Corollary 1.2 (zero theorem used as an assumption)"
  - "H. L. Montgomery and R. C. Vaughan, The large sieve (1973), DOI 10.1112/S0025579300004708 (additive large sieve and Brun–Titchmarsh inequality)"
  - "C. Hooley, On Artin's conjecture (1967), DOI 10.1515/crll.1967.225.209 (subdivision of indices)"
  - "L. Grenié and G. Molteni, An explicit Chebotarev density theorem under GRH (2019), DOI 10.1016/j.jnt.2018.12.005, (2.5)–(2.8), (3.1) (completed function and logarithmic derivative)"
created: 2026-12-23T20:15:19Z
updated: 2026-12-23T20:43:18Z
---

# theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof

***

For [[theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_index|L14507]]
write $\log$ for the natural logarithm unless the base is displayed.
Assume that all strip zeros of the finite-order Hecke functions of
the statement lie on the critical line.

For a word $w$ with ones at positions $0\le i_1<\cdots<i_k<n$, put
$$
                   N(w)=\sum_{j=1}^k 2^{i_j}3^{k-j}.
$$
Write $|w|$ for its length and $|w|_1$ for its weight. Then
$$
  N(uv)=3^{|v|_1}N(u)+2^{|u|}N(v).
$$
At fixed length and weight $N(w)$ determines the word. Reducing
modulo two gives its first bit. Subtract its contribution and
divide by two to recover the numerator of the suffix.

## Reducing the question to a prime factor

We may also prescribe the first $m$ parities of $a$ under $T_d$.
Let $v$ be a word of length $m\ge1$ beginning with a one,
and put $j=|v|_1$. Since $N(v)$ is odd, the two conditions
$$
    3^ja+dN(v)\equiv0\pmod{2^m},\qquad
    d\equiv-3^ja/N(v)\pmod{2^m}
$$
are equivalent. The first is necessary since its left side
equals $2^m T_d^m(a)$ when the word is $v$. Conversely,
write $v=ew$ with first bit $e$. Reduction modulo two gives
$a\equiv e\bmod2$. Substituting
$N(v)=3^{|w|_1}e+2N(w)$ and dividing by two gives
$$
    3^{|w|_1}T_d(a)+dN(w)\equiv0\pmod{2^{m-1}} .
$$
Repeating this argument gives every bit of $v$.

If the class modulo $2^m$ agrees with $b\bmod q$ modulo
$\gcd(q,2^m)$, the two conditions on $d$ give one class
modulo $\operatorname{lcm}(q,2^m)$. Since the new class
is odd, the theorem gives the same
lower bound with an implied constant depending on $a,q,m$.
For example, at $a=5$ the word $1100$ has $j=2$ and
$N(1100)=5$. Thus $d\equiv-9\equiv7\bmod16$.
Requiring also $7\mid d$ gives $d\equiv7\bmod112$.

Suppose a word with $k$ ones has numerator $aup$, where
$u$ is a positive integer and $p$ is prime. Appending zeros
to reach length $L$ leaves the numerator unchanged. To obtain
the prescribed return we seek
$$
      \frac{aup}{2^L-3^k}=\frac ad,\qquad
      2^L-3^k=upd,\qquad d\equiv b\pmod q .
$$
We choose $u$ to control $\gcd(d,q)$. The next lemma
supplies primes $p$ in a suitable class. Its condition
on the order of two modulo $p$ lets us vary $L$ so that
$p\mid 2^L-3^k$ while preserving the class of $d$.

**Lemma 1 (A prime factor of the word numerator).**
Assume the Hecke zero hypothesis. Fix a positive integer $A$ prime
to six, a positive multiple $J$ of six and a unit class $c_0\bmod J$.
For sufficiently large $n$ divisible by four, put
$$
              X=2^n,\qquad |k-n/2|\le\sqrt n . \tag{1}
$$
For each such integer $k$ there are $\gg_{A,J} X/n^{3/2}$
distinct primes $p\asymp_{A,J} X$ satisfying
$$
  p\equiv c_0\pmod J,\qquad
  \ell\mid \frac{p-1}{\operatorname{ord}_p(2)}
                \ \Longrightarrow\ \ell\mid J
                  \quad\text{for every prime }\ell,
$$
for which some word of length $n$ with $k$ ones has numerator $Ap$.

**Deduction of the cycle count.**
If a prime divides $b,q$ and $6a$, it divides every candidate
$d$. Otherwise, lift $b\bmod q$ to a class modulo
$\operatorname{lcm}(q,6a)$. At each prime dividing $q$
take any lift of the given class. At each prime dividing
$6a$ but not $q$ take the class one modulo the full prime
power. A lower bound in this class suffices. Keeping the
notation $b,q$ for the new class and modulus, we now have
$6a\mid q$ and $\gcd(b,6a)=1$.

**The common factors.**
Write
$$
 q=2^r3^s q_0,\qquad \gcd(q_0,6)=1,\qquad
 L_0=q\varphi(q),\qquad J=qL_0 .
$$
Since $q_0\mid 2^{L_0}-1$, we may divide out just enough of
each prime factor of $q_0$ to leave the desired common divisor.
Writing $v_\ell$ for the exponent of $\ell$, put
$$
 u=\prod_{\ell\mid q_0,\ \ell\ \mathrm{prime}}
       \ell^{v_\ell(2^{L_0}-1)-v_\ell(\gcd(b,q_0))},
                 \qquad H=uL_0 .
$$
Then $\varphi(uq)=u\varphi(q)$ divides $H$. For $H\mid k$
and $L\equiv L_0\bmod H$, both large, the quotient
$(2^L-3^k)/u$ is integral and lies in the fixed class $z\bmod q$
given by
$$
 z\equiv
 \begin{cases}
    (2^{L_0}-1)/u &\pmod{q_0},\\
    -1/u          &\pmod{2^r},\\
    2^{L_0}/u     &\pmod{3^s}.
 \end{cases} \tag{2}
$$
For the first line reduce the numerator modulo $uq_0$ before
dividing. In the last two lines $u$ is a unit. Thus
$\gcd(z,q)=\gcd(b,q)$.

**The prime and the length.**
There is a unit $c_0\bmod q$ with $bc_0\equiv z\bmod q$.
This follows at each prime power by canceling the common divisor.
Lift $c_0$ to a unit modulo $J$ satisfying
$$
             v_\ell(c_0-1)\le v_\ell(q)\qquad
                  (\ell\text{ prime},\ \ell\mid J).
$$
At a prime dividing $q$, avoid one modulo the next power.
At a new prime take minus one, since all new primes exceed three.

Use Lemma 1 with $A=au$ and restrict $k$ to
multiples of $H$. For each
prime $p$ supplied by the lemma, write $p-1=\rho f$ where
$\rho$ contains exactly the prime powers of $p-1$ supported on
the primes dividing $J$. By the choice of $c_0$, $\rho\mid q$.
The primes of $H$ are the primes of $J$, so $\gcd(f,H)=1$.
The order of two modulo $p$ is divisible by $f$. As $\rho\mid H$,
it follows that
$$
                   \operatorname{ord}_p(2^H)=f .
$$
The powers of $2^H$ are all the $f$th roots of unity modulo $p$.
Both $k$ and $L_0$ are multiples of $\rho$, so $3^k2^{-L_0}$
is one of these roots. Hence a single class of $L$ modulo $Hf$
satisfies
$$
           L\equiv L_0\pmod H,\qquad 2^L\equiv3^k\pmod p . \tag{3}
$$

For $L\ge n$ in this class and $n$ large, put
$$
                      d=\frac{2^L-3^k}{up} .
$$
This is a positive integer since $p>u$ and $3^k=o(X)$.
By (2),
$dc_0\equiv dp\equiv z\equiv bc_0\bmod q$, so $d\equiv b\bmod q$
and $\gcd(d,6a)=1$. Append $L-n$ zeros to the word of numerator
$aup$. By [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6(ii)–(iii)]]
with sign $+1$, the word gives a return of $aup/(2^L-3^k)=a/d$
under $T$ after $L$ steps with the indicated parities. Scaling
by the odd integer $d$ preserves all parities and gives a
return of $a$ under $T_d$ since $dT(x)=T_d(dx)$.

**Counting the denominators.**
Put $R=\lfloor\log_2Y\rfloor$ and restrict to $X\le\sqrt R$.
For each $n,k,p$ the modulus $Hf$ in
(3) is $O_{a,q}(X)$. Hence there are
$\gg_{a,q} R/X$ choices with $R/2\le L\le R$, all giving $d\le Y$.
The word starts with a one since $aup$ is odd. As each step
decreases its input by at most a factor of two, for $1\le i\le n$,
$$
              T_d^i(a)\ge d/2^i\gg_{a,q} 2^{R/2-2n}>a
$$
when $Y$ is large enough. The last $L-n$ steps are successive
halvings ending at $a$. Hence $a$ is the least site of the cycle
and $L$ is its least period.

Write $c_{a,q}2^n\le p\le C_{a,q}2^n$ for the range in
Lemma 1. Choose a multiple $n_0$ of four
large enough that these intervals are disjoint as $n$
runs through positive multiples of $n_0$. Since $a$ is
fixed, $d$ determines the orbit of $a$ under $T_d$, its
least period $L$ and the number $k$ of odd steps in one
period. It therefore determines
$$
                p=\frac{2^L-3^k}{ud}
$$
and hence $n$. For each such $n$ there are $\gg_{a,q}\sqrt n$
multiples of $H$ in the range for $k$. Counting $k$, $p$ and $L$ in turn gives
at least a constant times
$$
    \sqrt n\cdot\frac{X}{n^{3/2}}\cdot\frac RX=\frac Rn
$$
distinct denominators $d$. Summing over the multiples of $n_0$ up to $(\log_2 R)/2$
gives a lower bound proportional to
$$
       R\log\log R\asymp\log Y\,\log\log\log Y .
$$

## Prime candidates from words with a fixed prefix

To prove Lemma 1, let $w$ have length $n$,
weight $k$ and numerator $Am$. In this proof
$b$ denotes an integer shift. For small $|b|$ we seek
a word $w'$ of the same length and weight with
$$
     p=m+3^kb\ \text{prime},\qquad
     N(w')=N(w)+A3^kb=Ap .
$$
For each $b$ the pair law bounds the proportion of prefixes
for which the construction fails. This bound alone could
still allow every pair $(m,b)$ giving a prime to fail.
We sieve the words with these prefixes to bound the number
of such failures. A mean square estimate then supplies
enough primes in the required progressions.

Write $J=M3^{h_0}$ with $3\nmid M$, so $h_0\ge1$. From now on
the implied constants may depend on $A$ and $J$. We use the
natural logarithm, write $e(u)=\exp(2\pi i u)$ and put
$$
                 r=n/4,\qquad B=\exp(\sqrt n).
$$
We shall perturb $N(w)$ by $A3^kb$ for integers $b$ with
$|b|\ll B$. By (1) this perturbation
is $o(X)$, since $\sqrt3<2$.

**Lemma 2 (Two estimates at fixed weight).**
Choose $w$ uniformly among words of length $m$ with $j$ ones.
For $j/m$ in a compact subinterval of $(0,1)$ there is $c>0$
depending only on that interval such that
$$
  \left|\mathbb{E} e(hN(w)/q)\right|
       \ll (m+1)\exp\left(-\frac{cm}{\log(2q)}\right)
       \qquad(\gcd(q,6)=1,\ q>1,\ q\nmid h).
$$
If $j/m\to1/2$, then $\mathbb{E}\sqrt{N(w)/2^m}\ll1$.

**Proof.**
For the first assertion we use the pair argument in the proof
of Hong's Lemma 5 (2026). Reduce $h/q$ to lowest
terms and keep the same notation. First take independent bits
of mean $j/m$. Group them in adjacent pairs starting at zero.
If there is a last unpaired bit, expose it first. Given
the pair sums, each mixed pair is equally likely to be
$01$ or $10$, independently across pairs. Interchanging
the bits at positions $2i,2i+1$ of a mixed pair changes
the numerator by $4^i3^{S_i}$ in absolute value, where
$S_i$ counts ones strictly to the right of the pair.
Averaging over the order of this pair multiplies the
modulus of the conditional expectation by
$|\cos(\pi y_i/q)|$, where $y_i$ is the least absolute
representative of $h4^i3^{S_i}$ modulo $q$.

Expose pair sums $u_i$ from right to left. We know $y_i$ before
exposing $u_i$, and
$$
                      4y_{i-1}\equiv3^{u_i}y_i\pmod q .
$$
If both representatives have absolute value below $q/20$ this
is an equality in $\mathbb{Z}$. A run of $v$ such small representatives
therefore requires $4^{v-1}$ to divide the first one exposed in
the run. They are all nonzero, so every group of
$\lceil\log_4 q\rceil+2$ consecutive pairs contains one with
$|y_i|\ge q/20$. Stop at the first such pair in each disjoint
group. Conditional on the past, it is mixed with probability
$2(j/m)(1-j/m)$ and then contributes a factor at most
$\cos(\pi/20)$. The product of the selected factors thus has
expectation exponentially small in the number of complete groups.
All other factors are at most one. Conditioning on total count
$j$ costs at most $m+1$, since $j$ is a mode and is determined
by the exposed sums and any last bit. This proves the bound,
also with the original denominator.

For the second assertion use subadditivity of the square root.
The contribution to the square root
from the bit just before the last $i$ bits is at most
$2^{-(i+1)/2}3^{J_i/2}$, with $J_i$ the number of ones among
those $i$ bits. Any specified $v$ bits are all one with probability
at most $(j/m)^v$. Expanding the product of $i$ factors
$1+(\sqrt3-1)w_u$ gives
$$
                 \mathbb{E} 3^{J_i/2}\le (1+(\sqrt3-1)j/m)^i .
$$
The resulting geometric series has ratio tending to
$(1+\sqrt3)/(2\sqrt2)<1$.

Choose fixed $0<c<C$ and let $\mathcal M$ consist of the integers
$$
 m=N(w)/A\in[cX,CX],\qquad m\equiv c_0\pmod{3^{h_0}},\qquad
                 |w|=n,\quad |w|_1=k .
$$
Each $m$ specifies one word by the fixed-weight uniqueness above. We may
choose $c,C$ so that
$$
                     |\mathcal M|\asymp X/\sqrt n . \tag{4}
$$
To see this, put $P=2\cdot3^{h_0-1}$. This is the order of two
modulo $3^{h_0}$, since $v_3(4^{3^i}-1)=i+1$ by successive cubing.
Prescribe a single one in the last $P$ bits and put ones in all
$h_0-1$ positions immediately before them. Modulo $3^{h_0}$ the
earlier bits contribute zero to $N(w)$. The fixed ones contribute
a multiple of three independent of the position of the last one.
Its own contribution runs through all units as the position varies.
Thus we can fix the suffix to give
$$
           N(w)\equiv Ac_0\pmod{3^{h_0}},\qquad N(w)\ge X/2^P .
$$
This retains a positive fraction of the words, since the suffix
has fixed length and $k/n\to1/2$.

For $A>1$ the prefix numerator enters with coefficient $3^{h_0}$,
a unit modulo $A$. By Lemma 2 at modulus $A$ and
character orthogonality, a proportion $1/A+o(1)$ of the retained
words have $A\mid N(w)$. For $A=1$ this is automatic. The second
estimate of the same lemma bounds the fraction of all words with
$N(w)>CAX$ by $O((CA)^{-1/2})$. Now take $c=1/(A2^P)$, choose
$C$ large enough and use $\binom nk\asymp X/\sqrt n$ by
Stirling's formula.

**Lemma 3 (Sieve after prescribing a prefix).**
Let $\mathcal E$ be a set of words of length $r$,
and put $\delta=|\mathcal E|/2^r$. Fix an integer $b$ with
$|b|\le C_1 B$ for a fixed constant $C_1>0$. The number of
$m\in\mathcal M$ whose word begins in $\mathcal E$ and for which
$m+3^kb$ is prime is
$$
       \ll\frac{X}{\sqrt n}
             \left(\frac{\delta(\log n)^2}n+n^{-4}\right).
$$
The estimate is uniform in the choice of $\mathcal E$ and $b$.

**Proof.**
Divide a uniform word of length $n$ and weight $k$ into four
blocks of length $r$. The chance of a first block in $\mathcal E$
is $O(\delta)$, since on fair bits the largest count probability
for the remaining $3r$ letters and the probability of total count
$k$ are both of order $n^{-1/2}$. With probability $1-O(n^{-5})$
all four counts are within $10\sqrt{n\log n}$ of $r/2$. Apply
the exponential binomial tail bound before
conditioning, losing a factor $O(\sqrt n)$.

Fix the first block and all four counts in this range. The last
three blocks are independent uniform words with their respective
counts. Denote their numerators by $N_1,N_2,N_3$. By
the concatenation identity,
$$
                 N(w)=A_0+A_1N_1+A_2N_2+A_3N_3 ,
$$
with fixed coefficients and with $A_1,A_2,A_3$ products of powers
of two and three. For the first two of these three blocks, condition
also on $N_i\le n^{14}2^r$. The loss in probability is $O(n^{-7})$
by Lemma 2. The resulting laws are independent, and
the third is unchanged. Each of the first two assigns mass at
most $n^{C_2}2^{-r}$ to any integer, with some absolute $C_2$.
Indeed, distinct words give distinct numerators at fixed count,
and Stirling's formula gives this bound on the reciprocal of the
number of words at the indicated counts.

Let $F_i(u)=\mathbb{E} e(uN_i)$ for these laws and put
$Q_0=\exp(c_1 n/\log n)$, with $c_1>0$ sufficiently small.
For $i=1,2$ the additive large sieve of Montgomery and Vaughan (1973) gives
$$
  \sum_{\substack{q\le Q_0\\ \gcd(q,6)=1}}
       \ \sum_{h\bmod q}^{*}|F_i(A_i h/q)|^2
   \ll (n^{14}2^r+Q_0^2)n^{C_2}2^{-r}\ll n^{C_2+15}.
$$
The star restricts to reduced residue classes, permuted here
by $A_i$. The distinct fractions have circular spacing at least
$Q_0^{-2}$. For $q>1$ the corresponding values of $|F_3|$ are
at most $n^{-C_2-40}$ by Lemma 2 and the choice of
$c_1$. Character orthogonality and Cauchy–Schwarz now give
$$
 \sum_{\substack{d\le Q_0\\ \gcd(d,6)=1}}
 \left|\Pr\{N(w)+A3^kb\equiv0\bmod d\}-\frac1d\right|\ll n^{-10}. \tag{5}
$$
Indeed each reduced fraction with denominator $q>1$ has total
weight at most $\sum_{q\mid d,\ d\le Q_0}1/d\ll n$. The shift
and the fixed prefix contribute only factors of modulus one.

Take $V=2\lceil50\log n\rceil$ and $Z=Q_0^{1/V}$. For a word
counted in the lemma, $N(w)+A3^kb$ is $A$ times a prime of size
$\asymp X$. No prime $\ell\le Z$ outside the divisors of $6A$
can divide it. Bound the probability of avoiding these primes
by truncating inclusion and exclusion at the even order $V$.
Each modulus occurs once and is at most $Z^V=Q_0$. Hence
(5) permits replacing its divisibility
probability by $1/d$ at total cost $O(n^{-10})$.

Write $S$ for the sum of reciprocals of the primes used.
For $\gamma=1/(10\log Z)$ we have
$$
        S\le e^{1/10}\log\zeta(1+\gamma)
                \le e^{1/10}\log(1+1/\gamma)\le 2\log n
$$
for large $n$. Completing the product costs at most
$\sum_{i>V}S^i/i!\ll n^{-5}$. The product itself satisfies
$$
             \prod_{\substack{\ell\le Z\ \mathrm{prime}\\ \ell\nmid 6A}}
                            (1-1/\ell)\ll\frac1{\log Z},
$$
since the full reciprocal product includes the harmonic sum
through $Z$. As $1/\log Z\ll(\log n)^2/n$, averaging over the
first block and restoring the discarded events proves the lemma.

**Corollary to Lemma 3 (Changing the numerator).**
Among pairs $(m,b)$ with $m\in\mathcal M$, $|b|\le C_1B$
and $p=m+3^kb$ prime, all but $o(XB/n^{3/2})$ give a
word of length $n$ and weight $k$ with numerator $Ap$.

**Proof.**
Let $w$ be the word giving $m$. The starting point
$$
                        x=-N(w)/3^k\in\mathbb{Z}_{(2)}
$$
has word $w$ and reaches zero at step $n$. In fact the congruence
$3^kx+N(w)\equiv0\bmod 2^n$ forces the first parity and, on
taking that step, gives the analogous congruence for the suffix.
The affine formula then gives zero.
If $x$ and $x-Ab$ coalesce with equal odd counts by time $r$,
then $x-Ab$ also reaches zero at step $n$ with exactly $k$
odd steps. Its word has numerator
$$
                  -3^k(x-Ab)=N(w)+A3^kb=Ap .
$$

For fixed $b$ this failure event depends only on the prefix of
length $r$. Each parity word of that length fixes a unique starting
residue modulo $2^r$ by the same congruence, and the classes are
distinct since the first $r$ parities are fixed by the low $r$
bits. Translating both starts by $2^r u$ for $u$ integral at two
preserves both prefixes. If the counts at time $r$ agree, both
values then change by the same multiple of $u$. Agreement at an
earlier time with equal counts persists. Thus under fair initial
bits we have a uniform starting residue. We may
choose representatives in a full block on which both starts
are positive. For $b\ne0$, put the smaller start first and apply
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]] with $h=|Ab|$ on that block. The
failure probability satisfies
$$
           \delta\ll\sqrt{\frac{\log(2+|Ab|)}r}\ll n^{-1/4}.
$$
For $b=0$ there is no failure. Apply Lemma 3 to the
set of failing prefixes for each $b$ and sum over $b$.
The number of exceptional pairs is
$$
   \ll_{C_1}\frac{XB}{n^{3/2}}\,
              \frac{(\log n)^2}{n^{1/4}}
   =o(XB/n^{3/2}).
$$

## Primes in progressions near the word values

We seek primes $p$ within $O(3^kB)$ of $m$ in a prescribed
class modulo $M3^k$. The pointwise error bound from the
Mellin integral below is too large for an individual
interval. We integrate the squared error over the centers
and sum over the classes. For an odd prime $p$, the subgroup generated by two
modulo $p$ has index
$$
                  i_p=\frac{p-1}{\operatorname{ord}_p(2)} .
$$
To exclude prime divisors of $i_p$ outside the divisors
of $J$, as required in Lemma 1, we also
count primes that split completely in certain number fields.

Put
$$
      Q=M3^k,\qquad \eta=QB/X,\qquad
      K_\ell=\mathbb{Q}(\zeta_\ell,2^{1/\ell})
$$
for an odd prime $\ell\nmid Q$, where $\zeta_\ell$ is a primitive
$\ell$th root of unity. Thus $\eta\to0$ exponentially. We allow
$K=\mathbb{Q}$ or $K=K_\ell$ with $\ell\le X$, and write
$d_K=[K:\mathbb{Q}]$. Let $W$ be a fixed nonnegative smooth function
supported on $[-1,1]$, bounded by one and not identically zero.
For $u$ a unit modulo $Q$ define
$$
\begin{aligned}
   H_\eta(z)&=\eta\int_{\mathbb{R}} W(v)e^{\eta z v}\,dv,\\
   F_{K,u}(x)&=\frac1{d_K}
        \sum_{\substack{\mathfrak p,\ j\ge1\\
                  (\mathrm N\mathfrak p)^j\equiv u\bmod Q}}
         \log(\mathrm N\mathfrak p)\,
         W\left(\frac{\log((\mathrm N\mathfrak p)^j/x)}{\eta}\right).
\end{aligned}
$$
Here $\mathfrak p$ runs through prime ideals of $K$ and
$\mathrm N$ denotes the absolute norm. The normalization gives
each completely split rational prime the same weight as in
the rational field.

**Lemma 4 (Mean square in short intervals).**
Under the Hecke zero hypothesis in the statement, for any
fixed $0<c'<C'$,
$$
 \sum_{u\bmod Q}^{*}\int_{c'X}^{C'X}
   \left|F_{K,u}(x)-\frac{xH_\eta(1)}{d_K\varphi(Q)}\right|^2dx
                       \ll X^2\eta n^4 ,
$$
uniformly in $K$.

**Proof.**
**The logarithmic derivative.**
For $K=K_\ell$ we have
$$
              d_K=\ell(\ell-1),\qquad
              \log|\Delta_K|\ll d_K\log(2\ell),
$$
where $\Delta_K$ denotes the discriminant. Indeed $x^\ell-2$
is Eisenstein at a prime over two in $\mathbb{Q}(\zeta_\ell)$, since
two is unramified there. Apply the tower formula to the
cyclotomic discriminant and the relative discriminant, which
divides the discriminant of $x^\ell-2$.

The intersection $K\cap\mathbb{Q}(\zeta_Q)$ is $\mathbb{Q}$. The degree gives
the full affine group on $\mathbb{Z}/\ell\mathbb{Z}$ as the Galois group of
$K_\ell$. Its commutator subgroup consists of the translations,
so every abelian subfield lies in $\mathbb{Q}(\zeta_\ell)$. This
cyclotomic field is disjoint from $\mathbb{Q}(\zeta_Q)$.
Consequently a Dirichlet character $\chi$ modulo $Q$ induces
by the ideal norm a Hecke character
$\xi=\chi\circ\mathrm N$ which is principal only for principal
$\chi$. Indeed each unit class modulo $Q$ contains a prime that
splits completely in $K$, by Chebotarev's theorem in the
compositum. Such a prime is an ideal norm. The finite conductor
of $\xi$ divides $Q\mathcal O_K$, by considering totally positive
generators congruent to one modulo $Q\mathcal O_K$. All these
statements include $K=\mathbb{Q}$.

Write $\sigma=1/2+1/\log X$ and omit the local factors above
primes dividing $Q$. The estimate we need is
$$
    \frac1{d_K}\left|\frac{L'}{L}(\sigma+iv,\xi)\right|
          \ll(\log X)\big(\log X+\log(3+|v|)\big). \tag{6}
$$
For the same fields the estimate also holds with the character
modulus set to one. We keep track of the degree in the proof.
Use the primitive completed function with any poles removed, as
in Grenié and Molteni (2019, (2.5)–(2.8) and (3.1)).
This entire function has order one. Its zeros in the open strip
have real part $1/2$ by the Hecke zero hypothesis.

For completeness, nonvanishing on the two boundary lines here
requires no further hypothesis. Put $F=K(\zeta_Q)$. Away from
the primes dividing $Q$, the product of the $L$-functions over
all $\chi$ modulo $Q$ equals $\zeta_F$. Indeed, if
$\mathrm N\mathfrak p$ has order $f$ modulo $Q$, the values
$\chi(\mathrm N\mathfrak p)$ run through the $f$th roots of
unity equally often. This gives exactly the Euler factor in
the extension of degree $\varphi(Q)$. At one the principal
character already accounts for the simple pole. For $v\ne0$
and $\alpha>1$, the inequality $3+4\cos t+\cos 2t\ge0$ in the
logarithm of the Euler product gives
$$
      \zeta_F(\alpha)^3\,|\zeta_F(\alpha+iv)|^4\,
                         |\zeta_F(\alpha+2iv)|\ge1 .
$$
A zero at $1+iv$ would contradict this as $\alpha\downarrow1$.
The omitted factors are regular and nonzero on $\Re z=1$.
The functional equation for the completed function with poles
removed gives nonvanishing on $\Re z=0$.

Write the zeros as $1/2+i\gamma$. In the Hadamard product of
the completed function with its poles removed, subtract the
logarithmic derivatives at $2+iv$ and $-1+iv$. The zero sum is
$$
                     \sum_\gamma\frac3{9/4+(v-\gamma)^2}.
$$
By the functional equation at the left point, the Euler product
at the right point and the gamma factors, this is
$$
         \ll\log|\Delta_K|+d_K\log Q+d_K\log(3+|v|).
$$

Subtract instead at $2+iv$ and $\sigma+iv$. For each zero the
absolute value of the difference is bounded by the corresponding
summand above times $O(\log X)$, since $\sigma-1/2=1/\log X$.
Removing the completion respects the resulting bound. The local
factors omitted above a rational prime $p\mid Q$ contribute
$O(d_K\log p)$ in total, since the sum of residue degrees is at
most $d_K$. This proves (6) and gives the same
bound throughout $\sigma\le\Re z\le2$ for $|\Im z|\ge2$.

**Averaging over the center.**
Mellin inversion gives
$$
   \sum_{u\bmod Q}^{*}\chi(u)F_{K,u}(x)
     =-\frac{1}{2\pi i d_K}
       \int_{\Re z=2}\frac{L'}L(z,\xi)H_\eta(z)x^z\,dz .
$$
On moving to $\Re z=\sigma$ only the principal character
contributes a residue, namely $xH_\eta(1)/d_K$ at one. The
horizontal integrals vanish by (6) and
$$
                    |H_\eta(z)|\ll_D
                    \eta(1+\eta|\Im z|)^{-D}
$$
in this strip, by integration by parts.

After division by $x^\sigma$, Plancherel in $\log x$ bounds
the integral of the squared modulus of the remainder with
measure $dx/x$ by a constant times
$$
   \int_{\mathbb{R}} \eta^2(1+\eta|v|)^{-6}
                   n^2\big(n+\log(3+|v|)\big)^2\,dv
                  \ll\eta n^4 .
$$
Here $\log(1/\eta)=O(n)$. Restoring $x^\sigma$ and using $dx$
on the indicated interval costs $O(X^{1+2\sigma})=O(X^2)$.
Averaging over the characters gives the lemma by orthogonality.

## The prime divisors of the index of two

For $m\in\mathcal M$ let $u_m$ be the class modulo $Q$ satisfying
$$
                u_m\equiv m\pmod{3^k},\qquad
                u_m\equiv c_0\pmod M .
$$
As $k\ge h_0$ for large $n$, this is a unit class satisfying
$u_m\equiv c_0\bmod J$. In particular $Q$ and $J$ have exactly
the same prime divisors. We average the center $x$ of the smooth
weight over
$$
          I_m=[m-3^k/4,m+3^k/4].
$$
For fixed $u_m$ the centers $m$ differ by multiples of $3^k$,
so these intervals are disjoint. In the next proof the range
defining $\mathcal M$ and the support of $W$ fix the implied
constants in $p\asymp X$ and $|b|\ll B$.

**Proof of Lemma 1.**
**Small prime divisors of the index.**
By Lemma 4 and Cauchy–Schwarz,
$$
\begin{aligned}
   \sum_{m\in\mathcal M}\frac1{|I_m|}
                  \int_{I_m}F_{K,u_m}(x)\,dx
          &=\frac{\mathcal A}{d_K}+O(X\sqrt B\,n^2),\\
   \mathcal A&=\sum_{m\in\mathcal M}\frac{mH_\eta(1)}{\varphi(Q)}
                \asymp|\mathcal M|B\asymp XB/\sqrt n .
\end{aligned}
$$
Indeed the squared error is $O(|\mathcal M|3^{-k} X^2\eta n^4)$.
For the second line use $H_\eta(1)\asymp\eta$, $\varphi(Q)\asymp Q$
and (4).

We now exclude prime factors of $i_p$ that do not divide $J$.
For any prime $\ell\nmid Q$ with $\ell\ne p$,
$$
       \ell\mid i_p
        \quad\Longleftrightarrow\quad
       p\text{ splits completely in }K_\ell .
$$
Indeed both conditions say that $\ell\mid p-1$ and two is an
$\ell$th power modulo $p$.

From the sum for $K=\mathbb{Q}$ subtract those for $K=K_\ell$ over
primes $5\le\ell\le n^4$, $\ell\nmid Q$. Each rational prime
with such a divisor of its index loses at least its full weight,
since the $d_K$ degree-one prime ideals supply that weight.
Since the weights are nonnegative, the difference bounds from
below the combined weight of the remaining primes and the proper
prime powers. The main terms leave
at least
$$
          \mathcal A\left(1-\sum_{j\ge5}\frac1{j(j-1)}\right)
                           =\frac34\mathcal A .
$$
The total error is $o(\mathcal A)$ since $B=\exp(\sqrt n)$.

Every integer $y$ contributing in the rational field has
$y\asymp X$ and $y=m+3^kb$, where $|b|\ll B$. Indeed
$|\log(y/x)|\le\eta$ and $|x-m|\le3^k/4$. In particular any one
$y$ occurs for $O(B)$ values of $m$. Proper prime powers
therefore cost $O(B\sqrt X\,n^2)=o(\mathcal A)$, by counting
their possible bases at each exponent. Each remaining pair
$(m,p)$ has weight $O(n)$. Thus at least a constant times
$XB/n^{3/2}$ pairs survive all small prime exclusions.

**Large prime divisors of the index.**
Following Hooley (1967), we show that only
$O(X\log n/n^2)$ primes $p\asymp X$ have a prime divisor
$\ell>n^4$ of $i_p$. Here we can ignore the residue class of $p$.

For $n^4<\ell\le\sqrt X/n^6$, choose a fixed nonnegative
smooth function of compact support that is at least one
throughout the range of $\log(p/X)$. Use this weight in
the Mellin integral in the proof of Lemma 4,
with $Q=1$ and $\eta=1$. The pole contributes $O(X/d_K)$.
By (6), the integral on the shifted
line is $O(\sqrt X\,n^2)$ in absolute value.
Each completely
split prime contributes $\gg n$ to the normalized sum, so their
number for this $\ell$ is
$$
        \ll\frac{X}{n\ell(\ell-1)}+\sqrt X\,n .
$$
Summing costs $O(X/n^5)$.

For $\sqrt X/n^6<\ell\le\sqrt X\,n^2$ count primes
$p\equiv1\bmod\ell$. By the Brun–Titchmarsh inequality
of Montgomery and Vaughan (1973) there are $O(X/(\ell n))$ per $\ell$.
The sum of $1/\ell$ over these primes $\ell$ is $O(\log n/n)$.
Indeed each of $O(\log n)$ dyadic intervals contributes $O(1/n)$
by the Chebyshev bound.

For $\ell>\sqrt X\,n^2$, the order of two modulo $p$ is
$O(\sqrt X/n^2)$. All these $p$ divide the product of
$2^j-1$ for positive $j$ up to this bound. Its logarithm is
$O(X/n^4)$. This proves the claimed estimate.

Each excluded prime removes $O(B)$ pairs. The large
divisors therefore remove $O(XB\log n/n^2)$ pairs,
and the corollary to Lemma 3 excludes another $o(XB/n^{3/2})$.
Both losses are $o(XB/n^{3/2})$. For every remaining
prime $p$, each prime factor of $i_p$ divides $J$. Each $p$
occurs in $O(B)$ pairs, so the number of distinct primes is
$$
                 \gg\frac{XB/n^{3/2}}{B}
                     =\frac{X}{n^{3/2}}.
$$
