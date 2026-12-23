---
name: theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents/_proof
desc: |
  Mark residues of rational periodic points using past ternary
  and future binary digits. Most starting mass reaches a mark
  or exits before absorption. Weight the rotations to compare
  the two progressions in each step of a dual test.
tags: []
sources: []
created: 2026-12-23T00:39:25Z
updated: 2026-12-23T00:39:25Z
---

# theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14322_squared_cost_of_progression_currents/_index|L14322]].
We construct a nonnegative test $U$ with $U(2)=0$. Its pairing
with the initial masses is $(1+o(1))N$, as is its squared norm
with weights $1/y$. For every table $h$ we will have
$\sum_x h(x)(U(x)-U(Tx))\le0$. The construction is elementary.
Only the example in (3) uses a strict arrival estimate.

## 1. Word counts

We use $C<20$. For a short check let
$S_l(v)=2\sum_{j=0}^{l-1}v^{2j+1}/(2j+1)$. For $0<v<1$,
$$
 0<\ln\frac{1+v}{1-v}-S_l(v)
      \le\frac{2v^{2l+1}}{(2l+1)(1-v^2)}
$$
by the geometric series. Substitution of $(v,l)=(1/3,5)$ and
$(1/2,6)$ gives $69314<10^5\ln2<69315$ and $10^5\ln3<109862$.
Thus $z=2\alpha-1>1309/5000$. With $H_2$ the binary entropy
in bits, $(1-H_2((1+z)/2))\ln2$ and its first derivative vanish
at zero, and its second derivative is $1/(1-z^2)\ge1+z^2$.
Consequently
$$
 (1-H)\ln2\ge z^2/2+z^4/12>69315/(20\cdot10^5)>(\ln2)/20 .
$$

The common caps give $k>b$ and
$q\ge t/\alpha+2\epsilon n/3-n^{9/10}-2$.
Hence for large $B$, $k,q\gg_\epsilon d$, $e>t$ and
$2^d/3<D\le2^d$. The choice of $d$ gives both estimates
$$
 d^2 2^{(1-H)d}=o(N),\qquad
 N2^{-(1-H)d}=2^{(1-H)n^{9/10}+O(1)}=N^{o(1)} .                 \tag{4}
$$

Write $w=vu$ with $|v|=k$, $|u|=q$. Let $\mathcal W_e$ be the
subset of $\mathcal W$ with exactly $e$ ones in $u$.
Then
$$
     |\mathcal W|\ll 2^{Hd},\qquad
     |\mathcal W_e|\gg_\epsilon 2^{Hd}/d .                     \tag{5}
$$
Indeed under independent bits of mean $\alpha$ each word
with $J$ ones has probability
$\alpha^J(1-\alpha)^{d-J}=2^{-Hd+O(1)}$.
The counts $e,J-e$ are within a bounded distance of the
means on the two blocks. In $l$ trials the
probability of such a count is $\gg l^{-1/2}$. To see this,
the variance is at most $l/4$, so at least three quarters
of the mass lies within $\sqrt l$ of the mean. The ratio
of probabilities at $j+1$ and $j$ is
$(l-j)\alpha/((j+1)(1-\alpha))$. The mode is therefore within
one of the mean, and bounded shifts there cost bounded factors.
The two prescribed counts together have probability $\gg 1/d$.

For a bit $X$ of mean $\alpha$, the logarithm of
$\mathbb E\exp(s(X-\alpha))$ is at most $s^2/8$. Its value
and first derivative vanish at zero and its second derivative
is a Bernoulli variance, at most $1/4$. Apply the
exponential bound at $s=\pm4d^{-1/3}$ on each circular interval.
Failure of any count bound costs at most
$2d^2\exp(-2d^{1/3})=o(1/d)$. This proves (5).

## 2. Residues at the join

For a binary word $u$ of length $q$ with $r$ ones let $T_u$
compose the indicated affine branches. Iteration gives
$$
 2^q T_u z=3^r z+A_u,\qquad
 A_u=\sum_{i:\,u_i=1}2^i3^{\#\{j>i:u_j=1\}},
$$
with positions starting at zero. Use the same formula at
any word length. The parity itinerary of length $q$ is
equivalent to the residue of the start modulo $2^q$.
In fact adding $2^i$ preserves the first $i$ bits and changes
the endpoint by $3^l$ for $l$ ones among them, separating the next
bit on the two lifts. Induction gives the bijection, and
congruence modulo $2^q$ also preserves the bits for rational
starts of odd denominator, using reduction modulo two at each
step.

For $w\in\mathcal W$, $\xi_w=A_w/(2^d-3^J)$ has denominator
coprime to six. Its first parity is $w_0$ by reduction modulo
two. The image under this first branch is fixed by the left
rotation $\sigma w$, hence equals $\xi_{\sigma w}$. Repetition
gives all the indicated bits. Mark each integer congruent
to $\xi_w$ modulo $D$ for any such $w$. The first $k$ bits
at $2$ alternate, so their count differs from $\alpha k$ by
more than $d^{2/3}$ for large $B$. Thus $2$ is unmarked.

If $vu\in\mathcal W_e$ and a path reads $uv$, the site
between $u$ and $v$ is marked. Its next $k$ bits fix its
class modulo $2^k$. The preceding $u$ fixes it modulo $3^e$,
since $2^q T_u z=3^e z+A_u$. Both classes contain $\xi_{vu}$
because $T_u\xi_{uv}=\xi_{vu}$.

Put $U_0=1$ on $B<y\le(3B+1)/2$. For $3\le y\le B$ put
$U_0(y)=1$ if a mark or an exit above $B$ occurs before the
first visit to $2$, including a mark at time zero. Set it to
zero elsewhere, also when none of these events occurs. Then
$$
           \sum_{3\le x\le B}\frac{1-U_0(x)}x=o(N).             \tag{6}
$$
In $[2^j,2^{j+1})$ the first $j$ parities are independent fair
bits under uniform counting. For large $j$, the first
$\lfloor j/2\rfloor$ steps precede any visit to $2$, since
$T^i x\ge2^{j-i}$. Use disjoint blocks of length $d$ in these
steps. By (5) and injectivity of $vu\mapsto uv$, each has
probability at least $p=c_\epsilon 2^{-(1-H)d}/d$ of marking
its join, for some $c_\epsilon>0$. Any earlier exit also
suffices. Thus the reciprocal mass of failures in the octave
is at most $(1-p)^{\lfloor j/(2d)\rfloor}$, using $1/x\le2^{-j}$.
A partial octave costs at most the same full count. Summing
over $j$ gives $O(1+d/p)=o(N)$ by (4).

## 3. Multiplicities and weights

At a fixed residue modulo $D$ there are at most
$2^{O(d^{2/3})}$ words marking that residue. It determines
$v$ by the first $k$ bits, hence $r=J-\#\{i:v_i=1\}$.
The identity
$$
             2^q\xi_{vu}=3^r\xi_{uv}+A_u
$$
fixes $A_u$ modulo $3^{\min(e,r)}$. The count bound on $u$
gives $3^{\min(e,r)}\ge2^q3^{-d^{2/3}-1}$.
At each position $i$ with $u_i=1$ the remaining suffix has
at most $\alpha(q-i-1)+d^{2/3}$ ones. Thus
$0\le A_u\le q2^q3^{d^{2/3}}$, leaving at most $2^{O(d^{2/3})}$
values. Each value fixes $\xi_{uv}$ modulo $2^q$ by the same
identity, hence fixes $u$.

Write
$$
 s_w=3^{w_0}/2,\qquad
 \lambda=(3^J/2^d)^{1/d}>1+\frac{\ln3}d .
$$
Here $J-\alpha d>1$. For each rotation orbit choose positive
weights with minimum $4d$ satisfying
$$
                    a_{\sigma w}=\lambda a_w/s_w .
$$
Indeed the log ratio after $i$ shifts is
$(iJ/d-J_i)\ln3$, where $J_i$ counts the ones in the first
$i$ bits of $w$. At the first return of the rotation, the
word consists of $d/i$ copies of its initial block, so
$J_i=iJ/d$. For $0\le i\le d$ the log ratio is
$O(d^{2/3})$ by the count bounds, so
$\max_w a_w\le2^{O(d^{2/3})}$.

Define the test on $2\le y\le(3B+1)/2$ by
$$
          U(y)=U_0(y)+\sum_{w\in\mathcal W}
                    a_w[y\equiv\xi_w\bmod D]
$$
and set it to zero elsewhere. Thus $U(2)=0$. Through this
cutoff the reciprocal mass of the marked classes modulo $D$, with
multiplicity, is at most
$$
  2^{O(d^{2/3})}(1+\ln D)+O(N2^{-(1-H)d})=N^{o(1)} .           \tag{7}
$$
Below $D$ use the multiplicity bound. From $D$ onward each
class contributes $O(N/D)$ by summing one term per period.
Apply (4) and (5). Both the multiplicity and the largest
weight are $N^{o(1)}$. Thus the squared norm of the added
term with weights $1/y$ is at most $N^{o(1)}$. By (6), the
norm of $U_0$ and the triangle inequality give
$$
   \sum_{y>2} U(y)^2/y=(1+o(1))N,\qquad
   \sum_{3\le x\le B} U(x)/x\ge(1-o(1))N .                     \tag{8}
$$

## 4. A comparison on each progression

Put $P_w=D/s_w$. This is $2D$ on a zero and $2D/3$ on a one.
Both are even integers. If $x\equiv\xi_w\bmod P_w$ then
$x$ uses the correct branch and
$$
       Tx-\xi_{\sigma w}=s_w(x-\xi_w)\equiv0\bmod D .
$$
This also bounds the reciprocal mass of the $P_w$ classes
in $[3,B]$ by four times (7). Indeed rotation permutes
$\mathcal W$, every $Tx$ has at most two preimages, and
$1/x\le2/(Tx)$.

For $3\le x\le B$ the difference $U_0(x)-U_0(Tx)$ is positive
only at a marked $x$. Otherwise any later mark or exit still
counts after the step. Bound this difference by the number of
words marking $x$. In the sum for $U(Tx)$ keep the contribution
from $\sigma w$ whenever $x\equiv\xi_w\bmod P_w$.
Rotation is injective even when residues coincide. For every
nonnegative current supported on $[3,B]$ we get
$$
 \begin{aligned}
 L(h)&=\sum_{x=3}^B h(x)\big(U(x)-U(Tx)\big)\\
     &\le\sum_{w\in\mathcal W}
       \big((1+a_w)F_w(D)-\lambda a_w F_w(P_w)\big).
 \end{aligned}                                                  \tag{9}
$$
The second coefficient is $a_{\sigma w}D/P_w=\lambda a_w$.

Apply (9) to one table entry. For $P=D,P_w$ we have
$\gcd(m,P)=m/m'$ because $k>b$ and $e>t$.
Even when $w_0=1$, we have $v_3(P_w)=e-1\ge t\ge v_3(m)$.
The class $x\equiv a\bmod m$ therefore has the same
compatibility test with both classes $x\equiv\xi_w\bmod P$.
If incompatible, both terms vanish. Otherwise each intersection
is one class of step $m'P$. On every initial subinterval of $I$
the count in this class differs from the length divided by
$m'P$ by at most one. Partial summation bounds the error in the
weighted sum by $\sup_I g+\operatorname{TV}_I g$. It follows
that
$$
 F_w(P)=\frac{\sum_{x\in I}g(x)}{m'D}
             \left(1+O\left(\frac{A m'D}{|I|}\right)\right).
$$
Here $P\le2D$ and the relative error is
$O_A(N^{C-20})=o(1/d)$. The zero entry contributes nothing.
Since $a_w\ge4d$,
$$
 \frac{\lambda a_w}{1+a_w}>
   \frac{1+(\ln3)/d}{1+1/(4d)}>1+\frac1{2d}.                  \tag{10}
$$
Thus each summand in (9) is nonpositive for all sufficiently
large $B$, uniformly in the entry. Linearity gives $L(h)\le0$
for every finite sum. The same $U$ works for all its entries.

## 5. The cost and the necessary imbalance

For any nonnegative current, pairing with $U$ gives
$$
 \begin{aligned}
 \sqrt{E_B(h)}\left(\sum_{y>2}U(y)^2/y\right)^{1/2}
 &\ge\sum_{y>2}U(y)\left(\frac{[y\le B]}y+Kh(y)-h(y)\right)\\
 &=\sum_{x=3}^B U(x)/x-L(h).
 \end{aligned}                                                  \tag{11}
$$
The inequality uses Cauchy-Schwarz and $U\ge0$ to pass from
the positive parts to the signed residuals. The equality
uses $U(2)=0$ and includes all possible exits. Equations
(8) and (11) give $E_B(h)\ge(1-o(1))N$ for tables, while the
zero table costs $N+O(1)$. This proves (1).

If $\limsup_{B\to\infty} E_B(h)/N<1$, fix $0<\delta<1$
such that $E_B(h)\le(1-\delta)N$ for all sufficiently large $B$.
By (8) and (11),
$$
 L(h)\ge (1-\sqrt{1-\delta}-o(1))N .
$$
By (9) and (10),
$$
 L(h)\le \big(1+\max_w a_w\big)
 \sum_{w\in\mathcal W}
 \left(F_w(D)-\left(1+\frac1{2d}\right)F_w(P_w)\right)_+ .
$$
Since $1+\max_w a_w=N^{o(1)}$, this proves (2).

## 6. Routing strict arrivals

For an odd strict arrival $x>1$ at one as in (3),
$x>2^{r/128}$, so $r<128\log_2 x$. There is no earlier
visit to one. The site just before one is $2$, its only
positive predecessor. Since $Ty\le2y$, the whole path
stays below $x^{129}\le B$ for $x\le B^{1/130}$.
Send $1/x$ along this path until its first visit to $2$.
For $y>2$ the resulting $Kh-h$ is $-1/x$ at $x$ and zero
elsewhere by cancellation of successive edges.

Add the currents over these starts to obtain $h_*$.
Their initial residuals vanish, and all others are unchanged.
Thus $E_B(0)-E_B(h_*)$ is exactly the sum of $1/x$ over the
routed starts. By
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
at target one, omitting $x=1$, the cost saved is their
reciprocal mass $b_1N/130+O(1)$ with $b_1>0$. This proves
(3). Along each routed path the test differences telescope
to $U(x)$ since $U(2)=0$. By (6), $L(h_*)$ is at least
$(b_1/130-o(1))N$. The same upper estimate for $L$ therefore
gives (2) for $h_*$ as well.
