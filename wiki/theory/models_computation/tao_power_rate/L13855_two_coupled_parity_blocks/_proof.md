---
name: theory/models_computation/tao_power_rate/L13855_two_coupled_parity_blocks/_proof
desc: |
  Match two words on a common index. Extend the
  second word by coupling low bits while preserving
  both marginal laws. A final independent pairing
  given the index recovers the count.
tags: []
sources: []
created: 2026-12-14T00:03:30Z
updated: 2026-12-14T00:05:06Z
---

# theory/models_computation/tao_power_rate/L13855_two_coupled_parity_blocks/_proof

[[theory/models_computation/tao_power_rate/L13855_two_coupled_parity_blocks/_index|..]]

***

Use the notation of the statement. We use the
[[theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_index|delayed reading]]
on the first word and
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|two binary windows]]
on the second. The number of applications is fixed
before $N$ increases.

## 1. Words and counts

Write $[z]_q$ for the least nonnegative residue, using
modular inverses for denominators prime to $q$. Allow
$T0=0$ for representatives. Write $W_d(x)$ for the
parities of $x$ through $T^{d-1}x$, in order with one
for odd. For a word $W$ of length $d$ let $J_u(W)$
count the ones before position $u$, numbering from
zero. Put $m=J_d(W)$. For $W=W_d(x)$, iteration gives
$$
 2^d T^d x=3^m x+P(W),\qquad
 P(W)=\sum_{v:W_v=1}2^v3^{m-J_{v+1}(W)}.                    \tag{4}
$$
In particular $0\le P(W)<2^d3^m$. Adding $2^d$ to
$x$ preserves the word and adds $3^m$ to $T^d x$
by the branch formulas. This toggles the next parity.
Induction gives a bijection between residues modulo
$2^d$ and words of length $d$.

Let $\mu_d$ be the product law of $d$ bits of bias
$p$. We use the consequence
$$
 \begin{aligned}
 D(\mathcal L(W)\Vert\mu_d)=o(N)
 \quad\Longrightarrow\quad
 &\mathbb E\max_{u\le d}|J_u(W)-pu|=o(N),\\
 &H(W)=hd+o(N)
 \end{aligned}                                                \tag{5}
$$
for $d=O(N)$, where $D$ is relative entropy. Indeed
for any fixed $\epsilon>0$ the event that the maximum
exceeds $\epsilon N$ has product probability at most
$2^{-cN}$ for some $c>0$, by binomial tails and a
union bound. Passing to its indicator bounds its
probability under the word law by $(D+1)/(cN)$.
The maximum is at most $d$, proving the first bound.
The second follows on expanding
$$
 D=hd+(\mathbb E m-pd)\log((1-p)/p)-H(W).
$$

## 2. The two initial words

Put $n=\lceil L/h\rceil$ and $\ell=N-n$. Both lengths
are comparable to $N$ since $\lambda<h/(2-h)<h<1$.
Start with uniform words $A,B$ of lengths $n,\ell$
with $i=\lfloor pn\rfloor$, $j=\lfloor p\ell\rfloor$
ones respectively. Retain only $A$ for which
$$
                \theta J_u(A)-u\ge0\qquad(0\le u\le n).
$$
The final sum is $(a-1)n+O(1)>0$. Rotating a word
to start at a minimum of its partial sums makes
every partial sum nonnegative, including beyond
the wrap. Thus at least a fraction $1/n$ survives
by invariance under rotation.

Let $x_A\in[0,2^n)$ have word $A$. Put
$$
 y_A=T^n x_A,\qquad u_A=[-y_A/3^i]_{2^\ell},\qquad
 U_A=(y_A+3^i u_A)/2^\ell.
$$
For any word $D'$ let $v_{D'}\in[0,2^{|D'|})$ be
the unique integer for which $3^i v_{D'}$ has word
$D'$. This uses the bijection and oddness of $3^i$.
Restrict the two lists so that
$$
                \kappa=\left\lfloor
                 (u_A+v_B)/2^\ell\right\rfloor
$$
is constant on their entire product. If the medians
of $u_A,v_B$ sum to less than $2^\ell$, retain
values at or below each median. Otherwise retain
values at or above each median. Each restriction
keeps at least half the list. Both resulting uniform
laws have relative entropy $O(\log N)$ from the
respective product laws. Indeed the fixed counts
have product probability at least an inverse power
of $N$ by Stirling's formula, and conditioning at a
fixed count gives the uniform law.

For every retained pair put
$$
 \begin{aligned}
 x&=2^N+x_A+2^n[u_A+v_B]_{2^\ell},\\
 F_A&=U_A+(1-\kappa)3^i,\qquad R_s=[F_A/3^i]_{2^s}.
 \end{aligned}
$$
Then $2^N\le x<2^{N+1}$ and
$$
                   T^n x=3^i v_B+2^\ell F_A.                 \tag{6}
$$
In particular $W_N(x)=AB$.

By (4), $y_A<2\cdot3^i$, so $0\le U_A<3\cdot3^i$
and $U_A\equiv2^{-n-\ell}P(A)\pmod{3^i}$.
Apply [[theory/models_computation/tao_power_rate/L13854_delayed_binary_reading/_index|L13854 (1)]]
to the retained first word, with delay $\ell=O(n)$,
all multipliers one and shift zero. We have $L\le hn$.
Put $Z=[U_A]_{3^i}$. Given $\lfloor U_A/3^i\rfloor$,
the low $L$ bits of $U_A$ determine those of $Z$.
Translation and division by the odd unit $3^i$
permute residues modulo $2^L$. Therefore
$$
 L-o(N)=H([Z]_{2^L})\le H([U_A]_{2^L})+\log 3
       =H(R_L)+\log 3 .
$$
Since $H(R_L)\le L$, this gives
$$
                   H(R_L)=L-o(N).                            \tag{7}
$$

## 3. Every pair with the same index works

At length $s$ of the extension, $0\le s\le L$, let
$D_s$ have length $\ell+s$ with retained prefix $B$.
For any $A,D_s$ from these lists, (6) gives
$$
 W_{\ell+s}(T^n x)=D_s
 \quad\Longleftrightarrow\quad
          \left\lfloor v_{D_s}/2^\ell\right\rfloor=R_s.        \tag{8}
$$
Indeed $[v_{D_s}]_{2^\ell}=v_B$, and the required
congruence is $v_{D_s}\equiv v_B+2^\ell R_s$ modulo
$2^{\ell+s}$. Thus we can pair the two lists anew
within each common index without losing any letter
of the second word.

Maintain the first marginal of Section 2 and a law
on $D_s$ with the same distribution of the index and
$$
               D(\mathcal L(D_s)\Vert\mu_{\ell+s})=o(N).      \tag{9}
$$
At $s=0$ take $D_0=B$ from Section 2. For any
compatible pair let $m=J_{\ell+s}(D_s)$ and
$Y_s=T^{\ell+s}(3^i v_{D_s})$. Applying (4) to the
two representatives gives
$$
       T^{N+s}x=Y_s+3^m(F_A-3^i R_s)/2^s.                    \tag{10}
$$

## 4. Bits for the next step of the construction

Take a deterministic increment $r$ comparable to $N$
with
$$
             s+r\le L,\qquad s+r\le h(\ell+s).
$$
On the two sides respectively read
$$
           I=(R_{s+r}-R_s)/2^s,\qquad J=[Y_s]_{2^r}.
$$
For compatible pairs, (10) yields
$$
              T^{N+s}x\equiv J+3^{i+m} I\pmod{2^r}.          \tag{11}
$$
We claim that under the respective marginal laws
$$
      H(I\mid R_s)=r-o(N),\qquad
      H(J\mid R_s,m)=r-o(N).                                 \tag{12}
$$
The first follows by the chain rule from (7).

For the second, put
$$
 d=a(\ell+s)+\theta i,\qquad b=\lfloor d\rfloor-s,\qquad
 K=\left[\left\lfloor Y_s/2^b\right\rfloor\right]_{2^s}.
$$
Use [[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_index|L13840 (1)]]
with length $\ell+s$, starting value $3^i v_{D_s}$,
progression step $3^i$, translation zero and both
window multipliers one. The input index lies in
$[0,2^{\ell+s})$, the word is $D_s$ with (9), and
$\log 3^i=O(\ell+s)$. The windows $[0,r)$ and
$[b,b+s)$ are disjoint since $a>1>h$ and
$r+s\le h(\ell+s)$. Their joint entropy is
$$
 H(J,K)=\min\{h(\ell+s),d,r+s,r+d-b\}+o(N)
       =r+s-o(N).
$$

Write $d'=\theta(i+m)$. By (4) and (8),
$$
 \frac{Y_s}{2^{d'-s}}
      =R_s+\frac{v_B}{2^\ell}
           +\frac{P(D_s)}{2^\ell3^{i+m}}.                    \tag{13}
$$
The last term is at most $2^s/3^i<1$ for large $N$,
since $s\le L\le hn$ and $\theta i=an+O(1)$.
Given $R_s,m$, the number $Y_s/2^b$ therefore lies
in an interval of length $2^{1+d'-\lfloor d\rfloor}$.
Its integer part has at most two plus this length
possible values, even before reduction modulo $2^s$.
By (5) and (9),
$$
        H(K\mid R_s,m)\le O(1)+\mathbb E|d'-d|=o(N).
$$
Since $H(R_s,m)\le s+O(\log N)$, the chain rule
gives the second bound in (12). Both estimates
average over the actual index distribution.

## 5. Coupling the readings

Sample $R_s$ with its common law, then $m$ given
$R_s$ from the second marginal. Request a word
$W$ independently with law $\mu_r$. Given all
three, couple the law of $I$ given $R_s$ with that
of $J$ given $R_s,m$, from low to high bits.

At position $v$, the two lower strings in (11)
determine the next parity when both new bits are
zero. Changing either bit adds $2^v$ modulo
$2^{v+1}$ since $3^{i+m}$ is odd. This toggles
the parity by Section 1. Thus prescribing $W_v$
prescribes just the exclusive-or of the two new
bits. Use the actual lower strings at every step,
including after a failed request.

Conditional on both pasts, use for each new bit
its probability of one given its own past under
the assigned law. If these probabilities are
$u,w$, use a maximal coupling for agreement or
disagreement as requested. Its failure probability
is $|u-w|$ or $|u+w-1|$, respectively, by matching
the common masses after complementing one bit in
the second case. Either is bounded by
$|u-1/2|+|w-1/2|$. Summing out the other past at
each step shows that each reading has its assigned
law even given $R_s,m,W$.

Complete $A$ given $R_s,I$ and $D_s$ given $R_s,m,J$
independently using their own conditional laws.
This preserves both original marginals even given
$W$. In particular $W$ is independent of $D_s$.
By (8) the old extension is exact. Let $W'$ be
the actual next $r$ parities given by (11) and
let $E$ be the bitwise exclusive-or of $W,W'$.
Writing $|E|$ for the number of errors, we have
$$
 \mathbb E|E|\le
 \sqrt{r(\ln 2)\big(2r-H(I\mid R_s)-H(J\mid R_s,m)\big)}
 =o(N).                                                       \tag{14}
$$
Indeed $1-H_2(u)\ge2(u-1/2)^2/\ln 2$ by the second
derivative. Sum the bounds on the two squared biases,
use the entropy chain rule under the preserved
marginals and apply Cauchy–Schwarz over the $2r$
terms. Now use (12).

By subadditivity and concavity,
$H(E)\le rH_2(\mathbb E|E|/r)=o(N)$. Hence
$$
 H(W'\mid D_s)\ge rh-H(E),\qquad
 |\mathbb E J_r(W')-pr|\le\mathbb E|E|.
$$
On appending $W'$ to $D_s$, the increase in relative
entropy in (9) is at most
$$
           H(E)+|\log((1-p)/p)|\,\mathbb E|E|=o(N)
$$
by the expansion in Section 1. Thus $D_{s+r}=D_sW'$
satisfies (9). Its index agrees with $R_{s+r}$
by (8) since these are the actual letters. This
proves the induction without conditioning on any
event of exact agreement with the request.

## 6. The final pairing

Since $\lambda(1-h)<h-\lambda$, choose a fixed
positive integer $k$ with
$$
          \frac{\lambda(1-h)}{1-h^k}<h-\lambda.
$$
Use the successive lengths
$$
          s_j=\left\lfloor L\frac{1-h^j}{1-h^k}
                    \right\rfloor,\qquad 0\le j\le k.
$$
They go from zero to $L$ with each increment comparable
to $N$. Since
$$
 s_{j+1}-h s_j=\frac{\lambda(1-h)}{1-h^k}N+O(1),
 \qquad h\ell=(h-\lambda)N+O(1),
$$
we have $s_{j+1}\le h(\ell+s_j)$ for large $N$.
Sections 4 and 5 therefore give (9) at $L$.

Now sample $A,D_L$ **independently given $R_L$**
from the two conditional laws. Equation (8) gives
compatibility throughout each class. The pair
determines $x$ by Section 2, and $x$ recovers
the pair as its actual word of length $t$. As
the index is determined by either side, (5), (7)
and (9) give
$$
 \begin{aligned}
 H(x)&=H(A,D_L)=H(A)+H(D_L)-H(R_L)\\
     &=ht-L+o(N).
 \end{aligned}                                                \tag{15}
$$

With probability tending to one, all prefix counts
of $D_L$ differ from $p$ times their length by
$o(N)$, using (5) with a slowly decreasing tolerance.
On this event let $J_u=J_u(W_t(x))$. Through $n$
we imposed $\theta J_u-u\ge0$. For $n<u\le t$,
$$
       \theta J_u-u=(a-1)u+o(N)\ge(a-1)n-o(N)>0.
$$
For $u>0$ equality $3^{J_u}=2^u$ is impossible.
Thus the slopes in (4) exceed one at every positive
date through $t$, proving (2) on the event.

Let $G$ be the set of starts in this event. Giving
the indicator costs at most one bit, and the
complement contributes at most $o(1)N$ bits since
the octave has $2^N$ sites. Thus (15) gives
$\log|G|\ge ht-L-o(N)$. For each such start,
$$
  0\le \frac{P(W_t(x))}{3^{J_t}}
       \le\sum_{u<t}2^{u-\theta J_u}\le t.
$$
At fixed terminal and count, (4) puts the possible
starts in an interval of length $t$. Allowing all
counts gives at most $(t+1)^2$ starts per terminal.
Retain one per terminal to obtain (1). Since
$\log x<N+1$, the strict inequalities for $\xi,\zeta$
absorb the errors in (1) and (2).

## 7. The numerical choice

For $0\le w\le1/3$ put
$$
 S(w)=2\sum_{j=0}^{11}\frac{w^{2j+1}}{2j+1},
 \qquad U=S(1/3)+3(1/3)^{25}.
$$
The tail of the logarithm series gives
$$
 0\le\ln\frac{1+w}{1-w}-S(w)
     \le\frac{2w^{25}}{25(1-w^2)}\le3w^{25}.
$$
Use $U$ to bound $\ln 2$ above. For $p=40/41$,
$41h=\log 41+40\log(41/40)$. Thus by rational
comparison,
$$
 \begin{aligned}
 \theta&>1+\frac{S(1/5)}{U}>1.5849625007,\\
 h&>\frac1{41}\left(5+
       \frac{S(9/73)+40S(1/81)}{U}\right)>0.1654270339.
 \end{aligned}
$$
Substitution at $\lambda=0.09017195$ gives
$$
 \begin{aligned}
 h(1+\lambda)-\lambda&>0.09017196>\lambda,\\
 1+(p\theta-1)(1+\lambda)&>1.59556625.
 \end{aligned}
$$
The first line gives $\lambda<h/(2-h)$ as well.
This proves (3). Finally $3^{17}<2^{27}$ gives
$\theta<27/17<1.59556625$.
