---
name: theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_proof
desc: |
  The power of the numerator gives independent
  bits of bias one quarter. Count possible suffixes
  near each integer to control the singular weight.
  Remove the prescribed returns and use their
  duration to locate the remaining mass.
tags: []
sources: []
created: 2026-12-14T12:48:44Z
updated: 2026-12-14T12:48:44Z
---

# theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_proof

[[theory/models_computation/tao_power_rate/L13868_weighted_jumps_at_one_denominator/_index|..]]

***

Use the notation of the statement. We use
[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_proof|L13867, §§2 and 4]]
for the word formula and for removing the last
$q$ odd returns. All sums over $x,y,N,M$ use
positive odd integers.

## 1. A probability on words

Put $P(w)=2^d U_d$ for a word of length $d$.
Appending bit $e$ sends $P$ to $3^e P+2^d e$.
Thus $P(w)$ is an integer of parity $w_0$ for
$d\ge1$, and $P(w)\le3^d-2^d$ by taking all ones.
This proves finiteness of the jump sums.

Fix $x$. A word contributes to (1) precisely when
$w_0=1$ and $U_d>x$. Then $N=2^d(U_d-x)$ and
$$
 2^{-\alpha d}3^{-k(w)}
    =(1/4)^{k(w)}(3/4)^{d-k(w)}=\Pr(w).
$$
Keep the displacement $u=N/2^d$ in the finite measure
$$
 \begin{aligned}
 \mu_{d,x}(I)
  &:=\sum_{N:\,N/2^d\in I} N^{-\alpha}J_x(N/2^d)\\
  &=\mathbb E\big([w_0=1][U_d-x\in I]\phi(U_d-x)\big)
 \end{aligned}                                                 \tag{9}
$$
for Borel $I\subseteq(0,\infty)$. Its total mass
is (1), since $\Pr(w_0=1)=1/4$.
For $d\le0$ take the zero measure.

Write $c_i=3^{w_i}/2$, $b_i=w_i/2$. The mean
and the second moment of $c_i$ both equal $3/4$.
The series
$$
                   W=\sum_{i\ge0}b_i\prod_{0\le j<i} c_j
$$
is finite almost surely since its mean is $1/2$.
By reversal of independent bits, its first $d$
terms have the law of $U_d$. Thus $U_d$ converges
in law to $\nu$, the law of $W$. Splitting off
the first term shows that $\nu$ is stationary
under the random update. It gives positive mass
to $(x,\infty)$ for every $x$, since an initial
run of $m$ ones gives $W\ge(3/2)^m-1$.

Conditioning on $w_0=1$ gives $U_1=1/2$. Couple
the remaining $d-1$ updates to the same updates
from an independent initial value of law $\nu$.
The final values have mean absolute difference
at most $(3/4)^{d-1}$, since the initial mean
absolute difference is at most one. This proves
the same weak limit for the conditioned law.
To handle $\phi$ we need control near the integers.

## 2. The singularity at an integer

Sample all bits independently, including $w_0$.
We have $\mathbb E U_d\le1/2$ and
$$
 \mathbb E U_{d+1}^2=\tfrac34\mathbb E U_d^2+
                     \tfrac38\mathbb E U_d+\tfrac1{16},
 \qquad \mathbb E U_d^2\le1 .
$$
For integers $0\le j\le d$, write the word as
a prefix $v$ followed by a suffix $w'$ of length
$j$ with $s$ ones. Put $B=U_{d-j}$ and
$F=2^{-j}P(w')$. Then
$$
 P(vw')=3^sP(v)+2^{d-j}P(w'),\qquad
 U_d=F+3^s2^{-j}B .
$$
On $0<U_d-x\le2^{-j}$ the integer $P(vw')-2^d x$
lies in $(0,2^{d-j}]$. Its residue modulo $2^{d-j}$
is fixed by $v,s$, so the integer itself is fixed.
For given $v,s,x$ this determines $P(w')$ and hence
$w'$. Indeed when $s>0$ the first bit is the parity
of $P(w')$. Subtract that bit times $3^{s-1}$ and
halve to recover the numerator of the remaining word.
Repeat with the updated count, using all zeros
when the count is zero.

Given the prefix, each specific suffix of count
$s$ has probability $2^{-\alpha j}3^{-s}$. A one
multiplies one plus the offset by $3/2$ and a
zero cannot increase it. Hence
$1+U_d\le(3/2)^s(1+B)$, giving
$$
 \begin{aligned}
 R_j&:=2^{\alpha j}\Pr(0<U_d-x\le2^{-j})\\
    &\le\sum_{s=0}^j3^{-s}\Pr((3/2)^s(1+B)>x)
      \ll x^{-2}.
 \end{aligned}                                                 \tag{10}
$$
Here the second moment gives a geometric sum
with ratio $(3/2)^2/3=3/4$.

We also have $R_j\ll e^{-c\sqrt j}$ for an absolute
$c>0$. In reverse order the ones of $w'$ give
$$
 F=\sum_{i=1}^s 3^{i-1}2^{-h_i},
 \qquad 1\le h_1<\cdots<h_s\le j .
$$
For every positive integer $x$,
$$
                     |x-F|\ge2^{-4(s+1)^2}.                  \tag{11}
$$
For $s=0$ this is immediate. Put $h_0=0$.
Each nonempty partial sum through $i$ has odd
numerator over $2^{h_i}$, so its distance from
$x$ is at least $2^{-h_i}$. The empty sum has
distance at least one. If all gaps are at most
$4(s+1)$ use $h_s\le4s(s+1)$. Otherwise at the
first larger gap, before $h_i$, the remaining
terms sum to at most
$3^s2^{-h_i}<2^{-h_{i-1}}/2$. Since
$h_{i-1}\le4s(s+1)$, this proves (11).

On the event of (10) we have
$|x-F|\le2^{-j}(1+3^sB)$. For $s\le\sqrt j/10$
and $j$ sufficiently large, $4(s+1)^2\le j/4$
and $3^s\le2^{j/8}$. Hence (11) forces
$B\ge2^{j/2}$. For each such $s$ the contribution
to $R_j$ is at most $3^{-s}2^{-j}$ by uniqueness
of the suffix and the second moment of $B$.
Sum $3^{-s}$ for the remaining $s$ to obtain
the asserted exponential bound in $\sqrt j$.

Combining the two bounds to powers $3/4$ and
$1/4$ gives $R_j\ll x^{-3/2}e^{-c\sqrt j}$,
decreasing $c$ as needed. For $j>d$ the event
is empty by integrality. On each interval
$(2^{-j-1},2^{-j}]$ the weight $\phi$ is at most
$2^{\alpha(j+1)}$. Summing these bounds from
$j=m$ onwards gives, for every integer $m\ge0$,
$$
 \mu_{d,x}((0,2^{-m}])\ll x^{-3/2}e^{-c\sqrt m},\qquad
 \mu_{d,x}((2^m,\infty))\le2^{-\alpha m}.                    \tag{12}
$$
For the first estimate use
$\sum_{j\ge m}e^{-c\sqrt j}\ll e^{-c\sqrt m/2}$
by taking out half the exponent. For the second
use (9) directly.
The mass above one is also at most $x^{-2}$ by
the second moment. Thus $D_d(x)\ll x^{-3/2}$
uniformly in $d$.

## 3. Passing to the stationary law

Multiply $\phi$ by a function zero up to $2^{-m-1}$,
linear from there to one at $2^{-m}$ and one
thereafter. Call the product $\phi_m$. It increases
to $\phi$ and has Lipschitz constant
$O(2^{(1+\alpha)m})$. The first bound in (12)
controls the error in (1) on replacing $\phi$
by $\phi_m$. It holds for the limiting integral
as well. Indeed apply weak convergence to
$\phi_k-\phi_m$ for fixed $k>m$ with argument
shifted by $x$, then let $k\to\infty$ by monotone
convergence.

By the coupling in Section 1,
$$
 |D_d(x)-D(x)|\ll x^{-3/2}e^{-c\sqrt m}
                       +2^{(1+\alpha)m}(3/4)^{d-1}.
$$
Take $m=\lfloor d/10\rfloor$. Since $\alpha>2/5$
by $(4/3)^5>4$, the result is
$$
 |D_d(x)-D(x)|\ll x^{-3/2}e^{-c\sqrt d}+2^{-d/4}
                      \qquad(d\ge1).                         \tag{13}
$$
This proves (2), including finiteness by the
uniform majorant and positivity by the support
property of $\nu$. In particular $0<L_1\le L<\infty$.

## 4. Removing the last returns

For every $N$ the duration identity of
[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_index|L13867, (4)]]
gives
$$
 3^q\sum_{y\in E}J_y(3^qN/2^d)
   =\sum_{\substack{x:S^qx\in E\\G_q(x)<d}}
                       J_x(N/2^{d-G_q(x)}).
$$
Multiplying by $N^{-\alpha}$ and summing proves
(3). In particular the identity keeps any cutoff
on $N$. At $b=d-G_q(x)>0$ the condition $N\le H$
restricts the measure in (9) to $u\le H2^{-b}$.

Write $x_i=S^ix$ and $\theta=\log_2 3$. Multiplying
the return equations gives
$$
 \begin{aligned}
 2^{G_q(x)}x_q&=x\prod_{i<q}(3+1/x_i)\le x4^q,\\
 G_q(x)-\theta q
   &=\log_2(x/x_q)+\sum_{i<q}\log_2(1+1/(3x_i)).
 \end{aligned}                                                 \tag{14}
$$
At $d=g+2q$ this gives $b\ge g-\log_2 x$.
For $x\le2^{g/10}$ we have $b\ge9g/10$.
Summing (13) at these $b$ gives a total error
$O(e^{-c\sqrt g}+2^{g/10-9g/40})$. For larger
$x$ the majorant $O(x^{-3/2})$ for both terms
sums to $O(2^{-g/20})$. This proves (4) for every
choice of $q,E$.

For fixed $x\in V$, eventually $S^qx=1$ and
$2q-G_q(x)$ is constant, since $S1=1$ and $h(1)=2$.
Thus $b=g+O_x(1)$ and the cutoff in (5) keeps
$$
                         u\le2^{g+\sqrt q-b}.
$$
This upper bound tends to infinity as $q\to\infty$,
while $b\to\infty$ as $g\to\infty$. By (2) and
(12) the retained mass tends to $D(x)$. For
$x\notin V$ there is no term with $S^qx=1$.
The summable majorant in (2) therefore gives
limit $L_1$ in the numerator of (5) along every
joint sequence. The denominator is
$B_{g,0}(\mathcal O)\to L$ by (4). This proves
(5), and substituting the cutoff into $3^qN/2^{g+2q}$
gives the stated bound on the displacement.

## 5. The two divisibility tests

At $d=3n$, write $M=3^jN$ with no further
restriction on the power of three in $N$.
Then
$$
 3^{(1+\alpha)j} A_j(a)=B_{3n,j}(\mathcal O),\qquad
 3^{(1+\alpha)j} A_j(a_1)=B_{3n,j}(\{1\}).
$$
Indeed $3^{(1+\alpha)j}M^{-\alpha}=3^j N^{-\alpha}$.
With $g=q=n$ in (4) this proves the first two
lines of (6), since $[S^nx=1]$ increases to
$[x\in V]$.

For $x\notin V$ every $x_i$ is at least seven,
since $S3=5$ and $S5=1$. Thus (14) gives
$$
 G_j(x)\le\lambda j+\log_2 x,\qquad
 \lambda=\log_2(22/7)<5/3 ,
$$
where $(22/7)^3<32$. At $j=r=\lfloor9n/5\rfloor$,
the index $3n-G_r(x)$ therefore tends to infinity
on each such $x$. For fixed $x\in V$ the index
is $3n-2r+O_x(1)\to-\infty$. Apply (3) and (2)
to get the third line of (6).

The first ratio in (7) follows from (6). For the
second, $3^{(1+\alpha)n}A_n^*(a_1)$ is exactly the
numerator of (5) for $g=q=n$, so tends to $L_1$.
For the third ratio, apply (3) with all endpoints
and $b=3n-G_n(x)$. For each fixed $x\in V$ the
retained mass again tends to $D(x)$. For fixed
$x\notin V$,
$$
 b-n\ge(2-\lambda)n-\log_2 x,\qquad
                        u\le2^{n+\sqrt n-b}.
$$
The right endpoint tends to zero. By (12) the
retained mass tends to zero as well. Summing by
(2) gives $3^{(1+\alpha)n}A_n^*(a)\to L_1$.
This proves (7) and the assertion about restricting
both sums, since $L_1>0$.

## 6. Locations

Take $d=3n$, $q=n$ and $E=\mathcal O$ in (3).
The masses sum to $3^{(1+\alpha)n}A_n(a)$.
Before dividing by this sum, each $x$ contributes
the measure $\mu_{b,x}$ with $b=3n-G_n(x)$.
For $b>0$ the displacement recorded in (8) comes from
$$
 \frac{M}{2^{3n}}=3^n2^{-G_n(x)}u,\qquad
                         u=N/2^b .
$$
This holds term by term, including when several
words give the same $M$.

Fix $x$. Since $b\ge n-\log_2 x$, the mass
$D_b(x)$ tends to $D(x)>0$. Under $\mu_{b,x}$
divided by its mass, $(\log_2 u)/n$ tends to
zero in probability by both tails in (12).
Taking the positive part is Lipschitz with
constant one. Thus the difference between the
variable in (8) and the following quantity tends
to zero in probability.
$$
                   \left(\frac{G_n(x)-\theta n}{n}\right)_+ .
$$
If a state repeats, the path enters a cycle.
Then $\log_2(x/x_n)$ stays bounded and (14) gives
the positive mean in (8). Otherwise the states
are distinct, so $x_i\to\infty$. The summands in
(14) tend to zero and $\log_2(x/x_n)\le\log_2 x$.
The positive part therefore tends to zero without
any assumption on the speed of escape.

Integrate any bounded continuous test function
against these measures. For each $x$ its contribution
converges to $D(x)$ times its value at $\chi(x)$.
The supremum norm times the majorant in (2)
allows summation over $x$. Dividing by the total
mass, which tends to $L$, proves (8).
The cycle of one gives $\log_2(4/3)=\alpha$.
On every other cycle $y\ge7$, giving the stated
bound $\log_2(22/21)$ and strict positivity.

Finally $L=L_1$ exactly when $V=\mathcal O$ by
positivity of every $D(x)$. Every positive even
integer reaches its odd part by halving. This
proves all the convergence tests.
