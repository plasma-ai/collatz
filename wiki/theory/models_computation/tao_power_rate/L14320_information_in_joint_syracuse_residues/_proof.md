---
name: theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues/_proof
desc: |
  Count the possible affine numerators for each duration.
  Encode the unknown gaps to bound the mean error in terms
  of ternary precision. Follow the last unequal rows through
  successive ternary digits.
tags: []
sources: []
created: 2026-12-23T00:38:38Z
updated: 2026-12-23T00:38:38Z
---

# theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues/_proof

***

Use the [[theory/models_computation/tao_power_rate/L14320_information_in_joint_syracuse_residues/_index|sampling law and notation of L14320]].
We first count lifts at a specified halving total, then
remove that restriction. An entropy argument gives a smaller
mean error when few ternary digits are observed.

## 1. The input bits and the gaps

Let $T$ halve an even input and take $(3x+1)/2$ on an odd
input. Write $x_i=S^i x$, $g_i=g(x_{i-1})$ and
$d_i=g_1+\cdots+g_i$, with $d_0=0$. The ones in the shortcut
parity sequence after date zero occur at dates $d_i$.

Each list of $k$ bits after the initial odd bit specifies
one odd class modulo $2^{k+1}$. Indeed, on a fixed prefix
through date $k-1$, lifting the input by $2^k$ changes the
site at date $k$ by a power of three, so the two lifts have
opposite next bits. This proves the assertion by induction.
By the Chinese remainder theorem the bits are fair and
independent of each other and of $J=x\bmod 3^b$, which is
uniform. Thus $X$ specifies $J$ and precisely the first $A$
of these bits. Its law is uniform on $2^F$ labels.

The gaps are independent with $\Pr(g_i=j)=2^{-j}$ for
$j\ge1$. Fixing the first $t$ gaps fixes all bits through
date $D=d_t$ and leaves the following bits fair. In
particular the odd binary residue of $x_t$ is uniform given
the gaps and $J$. These are natural density assertions.
For fixed parameters each finite word is tested by a
congruence, and the masses $2^{-d_t}$ over all gap words
of length $t$ sum to one. Truncation to finitely many words
therefore leaves arbitrarily small upper density.

For a word of total $d$ the affine equation is
$$
 2^d x_t=3^t x+P,\qquad
 P=\sum_{i=1}^t3^{t-i}2^{d_{i-1}}.
$$
The congruence $3^t x+P\equiv2^d\bmod 2^{d+1}$ also
suffices to test the word. It has one odd solution class,
and the parity test above already gives a whole class at
this modulus for the word.

At fixed $t,d$, the integer $P$ determines the word.
Subtract the terms in order. After the first $i<t$ terms
the remainder has binary valuation $d_i$, since its
leading coefficient is odd. The final gap follows from $d$.
This also covers $t=1$.

## 2. A tail bound at the realized duration

Put $R=P/2^D$. At fixed $d$, an odd class modulo $2^d M$
tests a word of total $d$ and determines $Y$ there. The
mass of one lift is $2^{-F-d}$, or $2^{-d}$ given its
initial class. If $X=u$, $Y=v$ and $D=d$ then
$$
 P\equiv 2^d v-3^t u\pmod M.
$$
For each compatible $P$, writing $x=u+Mk$ forces
$$
 3^t k\equiv (2^d v-3^t u-P)/M\pmod{2^d}.
$$
There is only one possible $k$ modulo $2^d$. For $R\le L$
the interval $0<P\le L2^d$ contains at most $1+L2^d/M$
candidates in the required class. In particular
$$
 \Pr(Y=v,D=d,R\le L\mid X=u)\le 2^{-d}+L/M.                  \tag{5}
$$
The realized lift alone gives $p(Y\mid X)\ge2^{-D}$.

With $v$ alone specified, $P\equiv2^d v\bmod 3^r$. There
are at most $1+L2^d/3^r$ candidates and each allows at most
$\gcd(3^t,2^d M)=3^r$ solutions for $x$ modulo $2^d M$.
Consequently
$$
 \Pr(Y=v,D=d,R\le L)\le 2^{-F}(3^r2^{-d}+L).                 \tag{6}
$$

Take $L=4(t+1)2^s$ and let $\mathcal G$ mean that each of
$D,R,3^r2^{-D}$ is at most $L$. Their expectations are
$2t,t/3,3^{r-t}$. Indeed $\mathbb E 2^{-g_i}=1/3$ and
the $i$th term of $R$ has mean $3^{t-i}3^{-(t-i+1)}$.
Thus $\Pr(\mathcal G^c)\le2^{-s}$. Summing (6) over
$d\le L$ on $\mathcal G$ gives
$\Pr(Y=v,\mathcal G)\le 2L^2 2^{-F}$. By (5),
$$
 \Pr(Y=v,\mathcal G,D=d\mid X=u)
       \le (1+L)2^{-\min(d,F)}.
$$

For any event $E$ and observation $Z'$,
$\Pr(E,\Pr(E\mid Z')<\eta)\le\eta$ by conditioning.
On $\mathcal G$, outside two further exceptions of mass at
most $2^{-s}$ each, we therefore have
$$
 \Pr(\mathcal G\mid Y)\ge2^{-s},\qquad
 \Pr(\mathcal G,D=d\mid X,Y)\big|_{d=D}\ge 2^{-s}/L.
$$
For the second inequality apply the bound separately for
each $d\le L$ and sum over at most $L$ values. Dividing
the restricted masses by these posterior probabilities
bounds the full marginal and conditional masses at the
observation. In the opposite direction each full mass
falls below $2^{-F-s}$ with probability at most $2^{-s}$
by counting the $2^F$ possible labels, in each row for
the conditional law.

Since $L(1+L)\le 2L^2$ and $p(Y\mid X)\ge2^{-D}$,
outside the five exceptions both quantities
$$
 -\log p(Y)-F,\qquad -\log p(Y\mid X)-W
$$
lie in $[-1-2\log L-s,s]$. The length of this interval
is $5+2\log(t+1)+4s$. The absolute difference is $e$ by
Bayes' rule and uniformity of $X$. This proves the tail
in (1).

## 3. Mean error from the unseen gaps

Write $U,V$ for the binary and ternary coordinates of
$Y$. In a fixed input row let $K$ count the ones at dates
$1,\ldots,A$. If $K\ge t$, the row determines the gaps
through return $t$ and hence $V$. Of the $A$ parity bits
encoding $U$, exactly $A-D$ are known. The remaining $D$
are fair, so $-\log p(Y\mid X)=D=W$.

Otherwise put $\ell=t-K$ and $f=A-d_K$. After the last
visible one, or date zero if $K=0$, we have seen $f$ zeros.
The remaining gaps are $f+G_1,G_2,\ldots,G_\ell$ for
independent fresh gaps of the original law. Put
$h_i=G_1+\cdots+G_i$, $h_0=0$ and $d=h_\ell$. Thus
$D=A+d$. Here $U$ is uniform on $2^A$ labels and independent
of $V$ in the row. The residue of $x_K$ modulo $3^b$ is
known. With $c=(3x_K+1)2^{-f}$ modulo $3^b$ we have
$$
 N=\sum_{i=1}^{\ell}3^{\ell-i}2^{h_{i-1}},\qquad
 V\equiv2^{-d}\big(N+3^{\ell-1}(c-1)\big)\pmod {3^b}.          \tag{7}
$$
This follows by using $2^{-G_1}c$ for the first new odd
site. The extra term can matter even for $\ell=b$.

For any fixed $c$, the entropy in bits of the right side
of (7) satisfies
$$
 H(V)\ge \mathbb E\min(d,B)-O(\log(2+\ell)).                  \tag{8}
$$
To see this, give $d$ and $q=\lfloor N/2^d\rfloor$ as extra
information. Given $V,d,q$, one knows $N$ modulo $3^b$ and
in an interval of length $2^d$. This leaves at most
$1+2^d/3^b$ words by Section 1. Thus the residual entropy
is at most $1+\mathbb E(d-B)_+$. The entropy of the word
is $\mathbb E d=2\ell$. The entropy of $d$ is
$O(\log(2+\ell))$ and that of $q$ is bounded absolutely.
Indeed
$$
 \mathbb E\sqrt{N/2^d}
 \le\sum_{j=1}^{\ell}3^{(j-1)/2}(2^{3/2}-1)^{-j}\ll1
$$
by subadditivity of the square root and independence of
the gaps. The series converges since $2^{3/2}-1>\sqrt3$.
For any nonnegative integer variable $L'$, comparison
with the law proportional to $(k+1)^{-2}$ gives
$H(L')\le O(1)+2\mathbb E\log(1+L')$ by nonnegativity
of relative entropy. Apply this to $d$ using its mean and
to $q$ using the half moment. The entropy chain rule gives
(8).

Let $V_j$ denote the offset $2^{-d}N\bmod 3^j$ for $j$
fresh gaps, with $V_0$ constant. By (8) at $\ell=b=j$
and $c=1$ for positive $j$,
$$
 0\le j\log3-H(V_j)\ll\log(2+j).                             \tag{9}
$$
Indeed $\mathbb E(j\log3-h_j)_+$ is bounded. For small
fixed $\lambda>0$ the probability of $h_j\le j\log3$
is at most $(3^\lambda/(2^{1+\lambda}-1))^j$, whose base
has negative derivative at zero and equals one there.

When $\ell\le b$, (8) costs $O(h)$ since $\ell\le r$.
When $\ell>b$, only the last $b$ fresh gaps affect $V$,
so (9) applies with $j=b=r$. This includes $b=0$.
In both cases the entropy of the row is at least
$\mathbb E(W\mid X)-O(h)$, adding the $A$ bits from $U$.
For $R_X=-\log p(Y\mid X)$ we already know $R_X\le D$.
Counting labels gives
$\Pr(R_X>F+s\mid X)\le 2^{-s}$ for $s\ge0$, hence
$\mathbb E((R_X-W)_+\mid X)\le 1/\ln2$. Together with
the entropy bound this gives
$\mathbb E(|R_X-W|\mid X)\ll h$ in every row.

In the marginal law $U$ is uniform and independent of $V$.
The low $r$ trits of $V$ have law $V_r$. If $b>t$ the term
$3^t2^{-D}J$ supplies uniform independent higher trits
conditional on the word. Thus $H(Y)\ge F-O(h)$ by (9).
The same count of small masses gives
$\mathbb E|-\log p(Y)-F|\ll h$. Subtracting the two
centered surprises proves the mean bound in (1).

## 4. Lists and the normal limit

Listing every input of posterior mass at least $2^{-w}$
uses at most $\lfloor2^w\rfloor$ places. The list succeeds
when $W\le w-u$ and $e\le u$. Conversely, in any list the
entries with posterior mass below $2^{-w-u/2}$ have total
mass at most $2^{-u/2}$. For the other entries, success
and $e\le u/2$ imply $W\le w+u$. Apply Markov's inequality
to $e$ in each case to get (2). For $w\ge F$ one may list
the entire alphabet.

Each gap has mean and variance two. By the central limit
theorem $Z_t=(D-2t)/\sqrt{2t}$ tends in law to $Z$. With
$z_t=(F-2t)/\sqrt{2t}$, the mean absolute difference of
$\iota/\sqrt{2t}$ and $(z_t-Z_t)_+$ tends to zero by (1),
since $h\le\log(2+t)$. When $z_t\to z$ finite, these
positive parts have bounded second moments and hence
convergent means. Integrating the normal density gives
$\mathbb E(z-Z)_+=z\Phi(z)+\phi(z)$, proving (3).

In the list limit choose $u$ with $u/h\to\infty$ and
$u=o(\min(F-w,\sqrt t))$, possible by the stated margin.
Then $w+u<F$ and both probabilities in (2) become tests
on $D$ alone. Both tend to $\Phi(v)$.

## 5. The final unequal rows

Take $a\ge3$ and $b\ge2$. By return $A$, the input's
$A$ parity bits have all been read. Subsequent gaps are
fresh in every row. After at least $b$ more gaps the
incoming ternary value disappears modulo $3^b$ since its
multiplier contains $3^b$. The final binary part is uniform
independent of these gaps and the ternary part. Thus all
rows agree for $t\ge A+b$.

For $1\le t\le A$, the row with $A$ ones has $x_t=2\bmod3$,
whereas marginally the probability of this trit is $2/3$,
the probability of an odd gap. For $A<t<A+b$, compare this
row at return $A$ with the marginal at the same return.
Each fresh gap sends a signed measure at precision $j$
trits to one at $j+1$ by the injection $z\mapsto3z+1$
followed by the operator
$$
 Q=\sum_{g\ge1}2^{-g}P_2^g,\qquad Q^{-1}=2P_2^{-1}-I,
$$
where $P_2$ permutes the new residue space by multiplication
by $2^{-1}$. The inverse follows by summing a geometric
series. The nonzero difference at one trit survives at
$t-A+1\le b$ trits. This proves necessity.

Now take $t=A+b-1$. The ternary law is obtained by taking
$x_A\bmod3$ and applying $b-1$ fresh gaps. Unless the
first $A-1$ gaps are all one, $d_{A-1}\ge A$ and $g_A$
is fresh given the row. The exceptional prefix is equivalent
to $x=-1\bmod2^A$, since along unit gaps
$x_i+1=(3/2)^i(x+1)$. For the class $-1\bmod2^a$ the
gap $g_A$ is one. For $2^A-1\bmod2^a$ the bit at date
$A$ is zero, giving $g_A=1+G$ with $G$ a fresh gap.
The probabilities of $x_A=2\bmod3$ are therefore $1$
and $1/3$ respectively, and $2/3$ in every other row.

Start with $\mu_1=\delta_2-\delta_1$ modulo three and form
$\mu_{j+1}$ from $\mu_j$ by the fresh gap operation above.
The two extreme rows differ in their ternary parts by
$2\mu_b/3$. Every other row is their midpoint. The binary
part is independent uniform in all rows. Hence the maximum
total variation distance is $\|\mu_b\|_1/3$, where the
norm sums absolute masses.

For $n=3^j$, index cyclically modulo $n$ and put
$$
 m_u=\mu_j\big((4^u-1)/3\big),\qquad
 w_u=\frac{3}{4(1-4^{-n})}\sum_{k=0}^{n-1}4^{-k}m_{u+k}.
$$
The arguments in $m_u$ enumerate all residues modulo $3^j$
and are congruent to $u$ modulo three. Indeed
$v_3(4^d-1)=1+v_3(d)$ for $d>0$, by cubing starting
from an exponent prime to three. The outputs $2^{-d}4^u$
for $d=1,2$ enumerate the units modulo $3^{j+1}$, since the
two families differ modulo three and $4$ has order $n$.
Splitting the gap as $2k+d$ gives
$$
 \mu_{j+1}(2^{-d}4^u)=\frac{4}{3}2^{-d}w_u,\qquad
 4w_u=3m_u+w_{u+1},\qquad
 \|\mu_{j+1}\|_1=\sum_u |w_u|.                                \tag{10}
$$
Thus at $j=b-1$ take the event consisting of both outputs
$2^{-d}4^u$ for each $u$ with $w_u>0$. This takes exactly
the positive mass of the signed difference.

At $j=1$ the vector $m$ is $(0,-1,1)$, so
$w=(-1,-4,5)/7$ and $\|\mu_2\|_1=10/7$.
For $j\ge2$ write $H=\|\mu_j\|_1$. By (10) at the preceding
stage the absolute masses of $m_u$ at $u=0,1,2\bmod3$
are respectively $0,H/3,2H/3$. Hence
$w_{3i}=w_{3i+1}/4$. Put $C_d=\sum_{i=0}^{n/3-1}|w_{3i+d}|$
for $d=1,2$. The recurrence and triangle inequality give
$$
 C_1+C_2/4\ge H/4,\qquad C_2+C_1/16\ge H/2 .
$$
Multiplying by $76/63$ and $44/63$ respectively and adding
gives $\|\mu_{j+1}\|_1=5C_1/4+C_2\ge(41/63)H$.
Iteration proves (4).

## 6. Finite blocks within the two classes

Fix the initial ternary residue in each extreme class.
In the first class the free gaps are the $b-1$ gaps
after return $A$. In the second class there are $b$ free
gaps, counting $g_A-1$ as well. With $j$ free gaps of
total $L$, the full duration is $A+L$ in both cases.
Each free word therefore fixes one class modulo $2^L$
of the index along the progression of step $M$. Indeed
it specifies the binary input modulo $2^{a+L}$ and the
factor $3^b$ in the step is odd. It also fixes the final
ternary residue.

For a block of $N$ consecutive indices the probability
of each word differs from $2^{-L}$ by at most $1/N$.
There are $\binom{4b}{j}$ words with $L\le4b$, by choosing
their $j$ partial sums. Count the short words in a ternary
event and in its complement separately. The absolute
probability error for the event is at most
$$
 \Pr(L>4b)+\binom{4b}{j}/N
 \le (81/128)^b+(256/405)^b,\qquad N\ge15^b.
$$
Indeed $\mathbb E(4/3)^G=2$ gives the tail bound
$2^j(3/4)^{4b}$. Also
$\binom{4b}{j}\le\binom{4b}b\le(256/27)^b$ by the binomial
expansion with probabilities $1/4,3/4$. Both error bases
are below $41/63$. Adding the two errors and dividing by
(4) proves the uniform relative estimate for the event
in Section 5.
