---
name: theory/spine_potential/L14422_radicals_of_split_affine_corrections/_proof
desc: |
  Normalize the four entries and test sharpness on the cycle
  of one. For partitions with short overlap, insert a middle
  integer and bound the common divisor of two differences
  before adding the individual radical bounds.
tags: []
sources: []
created: 2026-12-23T03:03:51Z
updated: 2026-12-23T03:06:06Z
---

# theory/spine_potential/L14422_radicals_of_split_affine_corrections/_proof

***

We prove [[theory/spine_potential/L14422_radicals_of_split_affine_corrections/_index|L14422]].
Section 1 assumes four-entry abc. Section 2 is elementary.
For actual partitions, Section 3 uses ordinary abc for the two
individual bounds and Section 4 uses L6000 to control common primes.

Write $\log=\log_2$ and $r(a)=\log\operatorname{rad}(|a|)$ for
nonzero integers $a$. Set $x_i=T^i n$ and let $J_i$ count odd
departures before $i$. At time $i$ the quantity $2^i x_i$ stays
unchanged in an even step. An odd step triples it and adds $2^i$.
Hence with $R=J_t$,
$$
 X=3^R n,\qquad Y=2^t x_t,\qquad
 Y-X=\sum_{\substack{0\le i<t\\x_i\ {\rm odd}}}2^i3^{R-J_{i+1}}.
 \tag{1}
$$

## 1. Positive integer splits

Let $Y-X=A+B$ with $A,B$ positive integers. Then $t\ge1$.
Since $n$ is odd, $3\nmid x_1$. An even step preserves
nondivisibility by three, and every odd step gives an output
prime to three. It follows that
$$
 g=\gcd(X,A,B,Y)\mid\gcd(X,Y)=\gcd(n,x_t).
$$
The tuple $(X,A,B,-Y)$ has sum zero. A nonempty subsum omitting
$-Y$ is positive. A proper subsum containing $-Y$ is negative
by taking its complement.

Divide all four entries by $g$. The primitive representative has
largest absolute entry $Y/g$. At each prime at least one entry is
a unit, so the valuations differ precisely at the primes dividing
the primitive product. Each such prime divides $6n x_t AB$ and
is counted just once. Thus the four-entry hypothesis, with binary
logarithms and fixed $k\ge0$, gives
$$
 \log(Y/g)\le
 \left(3+\frac1{k+1}\right)
 \big(r(6n)+r(x_t)+r(AB)\big)+C_k.
 \tag{2}
$$
Here the parameter counting entries minus one is three, giving
$\binom{3}{2}=3$. Over the rationals the degree and absolute
discriminant are both one. Using natural logarithms for height
and radical would only rescale $C_k$ by conversion to bits.

We have $\log g\le\log n$ and $\log x_t\le t+\log n$ since
$T(y)\le 2y$ for every positive integer $y$. For any $\epsilon>0$,
choose $k$ large enough that replacing $1/(3+1/(k+1))$ by
$1/3$ costs at most $\epsilon t/2$ when multiplied by $\log Y$,
for all sufficiently large $t$. At this fixed $k$ the remaining
$O_{k,n}(1)$ loss is at most $\epsilon t/2$ eventually. This proves
$$
 r(AB)\ge\frac{t+\log x_t}{3}-r(x_t)-o(t)
$$
uniformly in the split. No growth bound on $C_k$ was used.

## 2. Sharpness and the subset condition

Take $n=1$, $t=6s$ for an integer $s\ge1$. The two-step cycle
gives $x_t=1$, $R=3s$. With $U=4^s$, $V=3^s$,
$$
 Y-X=U^3-V^3=(U-V)^3+3UV(U-V).
$$
These two positive parts have product radical
$6\operatorname{rad}(U-V)\le6U$, since $U-V$ is prime to six.
Consequently $r(AB)\le t/3+\log 6$ without any abc hypothesis.

The terms of (1) are $4^j3^{3s-1-j}$ for $0\le j<3s$.
For any nonempty subset the least index $j_0$ gives the unique
least binary valuation $2j_0$. The greatest index $j_1$ gives
the unique least ternary valuation $3s-1-j_1$. These are the
valuations of the subset sum. For $B=3UV(U-V)$ they would force
$j_0=s$ and $j_1=2s-2$. Even allowing all indices from $s$
through $2s-1$ gives only
$$
 \sum_{j=s}^{2s-1}4^j3^{3s-1-j}
 =UV\sum_{h=0}^{s-1}4^h3^{s-1-h}=UV(U-V)=B/3.
$$
This rules out a partition realizing the split.

## 3. An integer between the two sums

Now use the partition and the sequence of horizons in part (b)
of the card. In particular $1\le u\le v\le t$ and $u<t$.
Write $w=R-J_v$ and $N=X+A=Y-B$. The first date of $B$ gives
$\nu_2(B)=u$, so $\nu_2(N)=u$. The last date of $A$ is the last
odd departure before $v$, including when $v=u$. Its term alone
has ternary valuation $w$ among the terms of $A$, with all other
valuations larger. Also $\nu_3(X)\ge R>w$ since date zero lies in
$A$. Thus
$$
 N=2^u3^w Z,\qquad \gcd(Z,6)=1,\qquad 1\le Z\le 2^{v-u}x_v .
 \tag{3}
$$
Indeed including every correction before $v$ would give
$2^v3^w x_v$. In particular $\log Z=o(t)$. The reduced parts are
$$
 A'=A/3^w=2^u Z-3^{J_v}n,\qquad
 B'=B/2^u=2^{t-u}x_t-3^w Z.
 \tag{4}
$$

For the two positive summands $A'$ and $3^{J_v}n$ of $2^u Z$,
their common divisor divides $Z$ because $3^{J_v}n$ is odd.
For $B'$ and $3^w Z$ the common divisor divides $x_t$ for the
same reason. After dividing out these common divisors the two
sums have logs at least $u$ and $t-u$, respectively.
For fixed $k\ge0$, ordinary abc in the form supplied conditionally
by [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]]
therefore gives, with $\alpha_k=1+1/(k+1)$,
$$
 \begin{aligned}
 u   &\le \alpha_k\big(r(A')+r(6nZ)\big)+C'_k,\\
 t-u &\le \alpha_k\big(r(B')+r(6x_t Z)\big)+C'_k .
 \end{aligned}
$$
The extra log radicals are $o(t)$. From (4) we also have
$\log A'<u+\log Z$ and $\log B'<t-u+\log x_t$. Taking the
large-time limit at fixed $k$ before letting $k$ grow gives
$$
 r(A')=u+o(t),\qquad r(B')=t-u+o(t).
 \tag{5}
$$
These estimates include short first or last pieces.

## 4. The two radicals share only a sublinear number of bits

We show $\log\gcd(A',B')=o(t)$ without either abc hypothesis.
Suppose instead that on a subsequence the log gcd is at least
$\delta t$ for some fixed $\delta>0$. The size bounds after (4)
force both $u$ and $t-u$ to be at least $\delta t/2$ eventually.
Since $v-u=o(t)$, the length $t-v$ is also bounded below by a
positive fraction of $t$. If $w=0$ then every step after the cut
at $v$ is even, giving $x_v=2^{t-v}x_t\ge2^{t-v}$. This contradicts
$\max_{i\le t}\log x_i=o(t)$. Thus $w>0$ on this subsequence
eventually, and both differences in (4) are prime to six.

The order of these steps matters. For $n=7$ and $t=3$ the odd
inputs are $7,11,17$, with terms $9,6,4$. Taking $A=9+4$ and
$B=6$ gives $u=1$, $v=3$, $w=0$ and $B'=3$.

Set $e=\nu_3(n)$, $f=\nu_2(x_t)$. Write the differences in (4)
as $2^{l_j}b_j-3^{m_j}a_j$ using
$$
 \begin{aligned}
 (l_1,m_1,a_1,b_1)&=(u,J_v+e,n/3^e,Z),\\
 (l_2,m_2,a_2,b_2)&=(t-u+f,w,Z,x_t/2^f).
 \end{aligned}
$$
All four coefficients are prime to six. Both $l_j$ are comparable
to $t$. Put $G_j=\log(2^{l_j}b_j/(3^{m_j}a_j))$. These are
$\log(N/X)$ and $\log(Y/N)$, respectively. Their sum equals
$$
 \log(Y/X)=\sum_{\substack{0\le i<t\\x_i\ {\rm odd}}}
                  \log(1+1/(3x_i)).
$$
The orbit escapes, so its states are distinct. By
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
this sum is bounded by a constant after converting natural logs to bits.
Date zero contributes $3^{R-1}$ to $A$, giving
$G_1\ge\log(1+1/(3n))>0$. Since $N$ includes all corrections
before $u$, it is at least $2^u3^{R-J_u}x_u$. Therefore
$$
 0<G_2\le\sum_{\substack{u\le i<t\\x_i\ {\rm odd}}}
                  \log(1+1/(3x_i))=o(1).
$$
Here L6000 applies on the segment from $u$ to $t$, whose
minimum tends to infinity as $u\to\infty$.

Put $D=1+\max_j\log(a_jb_j)=o(t)$ and
$Q=\lceil\sqrt{t/D}\rceil$. Partition the unit interval into
$Q$ equal parts and compare the fractional parts of $h l_1/l_2$
for $0\le h\le Q$. This gives integers $1\le p\le Q$ and
$0\le q=O(Q)$ with
$$
 d=p l_1-q l_2,\qquad |d|\le l_2/Q .
$$
Set $z=p m_1-q m_2$. Since $m_j\log 3=l_j+\log(b_j/a_j)-G_j$,
we have $|z|=O(t/Q+QD)$. Put $h_+=\max(h,0)$ for any integer $h$.

Modulo $\gcd(A',B')$, each $2^{l_j}b_j$ equals $3^{m_j}a_j$.
Raise the first equality to $p$ and the second to $q$, then
cross multiply. Since the modulus is prime to six, we can cancel
common powers of two and three. The modulus divides
$$
 2^{d_+}3^{(-z)_+}b_1^p a_2^q
 -
 2^{(-d)_+}3^{z_+}a_1^p b_2^q.
 \tag{6}
$$
If (6) vanishes, the two valuations give $d=z=0$ because the
coefficients are units at both primes. The original powered
ratios then agree, so $pG_1=qG_2$. But $q/p=l_1/l_2$ is bounded,
$G_2\to0$ and $G_1$ stays bounded away from zero. Hence (6) is
nonzero eventually. Its absolute value has log at most
$O(t/Q+QD)=O(\sqrt{tD})=o(t)$, contrary to the assumed gcd.

Finally $r(A'B')=r(A')+r(B')-r(\gcd(A',B'))$. By (5) and the
gcd estimate this equals $t+o(t)$. Restoring the powers of two
and three changes the result by at most $\log 6$, as required.
