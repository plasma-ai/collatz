---
name: theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof
desc: |
  Use fair bits to reduce the number of different affine
  functions, then bias the next bit only when the extreme
  exponents can move. Lift the common image to the target.
tags: []
sources: []
created: 2026-12-12T17:38:12Z
updated: 2026-12-12T17:38:12Z
---

# theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof

[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_index|..]]

***

Use the notation of the statement. All logarithms are
binary. Constants in estimates are absolute.

## 1. The common input

Reveal the bits of $x$ from the bottom. After $t$ steps
each start has an affine expression
$$
 T^t(3^a x+b)=3^k2^{-t}x+w,\qquad k=a+J_t(3^a x+b).
$$
On parity $\xi$ the new pair is
$(k+\xi,(3^\xi w+\xi)/2)$. In terms of the remaining
quotient of $x$ each expression has odd integral slope
$3^k$ and integral intercept. Its next parity is therefore
a fresh fair bit or its complement. Agreement of any two
parities is known before that bit. These statements use
large positive lifts throughout. Keep one representative
of each pair $(k,w)$. Equal pairs stay equal. The merger
condition (1) is precisely that one representative remains.

For the upper bound of (2), the starts $x+b$ with
$0\le b<2^u$ realize every word of length $u$ exactly
once. Indeed adding $2^i$ preserves the first $i$ parities
and toggles the next. At time $u$, choose the two tracks
from the constant words. Their exponent gap starts at $u$.
Its signed change has conditional mean zero and absolute
value at most one. The one-sided bounded differences
inequality bounds the chance of equality at time $l$ by
$\exp(-u^2/(2l))$ (at $l=u$ equality is impossible).

## 2. Reducing the number of representatives

Write $N$ for their number, $D$ for the range of their
exponents and $S=\sum\sqrt{|w|}$ over representatives.
For $B$ new fair bits and resulting values denoted by primes,
conditional on the past,
$$
 \begin{aligned}
   \mathbb E S'&\le\alpha^B S+C_0N,\qquad
       \alpha=(1+\sqrt3)/(2\sqrt2)<1,\\
   \mathbb E N'&\le 1+C_1(N+S+D)/\sqrt B.                     \tag{4}
 \end{aligned}
$$
The first estimate follows from the one-step update by
subadditivity. To see the second sort by increasing exponent.
For two consecutive expressions of exponents $k,k+d$ and
offsets $w,v$, the second minus $3^d$ times the first is
the integer $I=v-3^d w$. By
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof|L13744(b1)]]
the conditional probability of failure to merge the two is
$$
   \ll (1+d+\sqrt{|I|/(1+3^d)})/\sqrt B.
$$
Indeed the first expression has uniform low bits and its
pair starts with exponent gap $d$ and offset $I$. The match
includes the adjusted counts. For $d=0$ we will also use
the bound $O(\sqrt{(1+\log(1+|I|))/B})$ there.
Sum the first bound over the consecutive pairs. Their gaps
sum to $D$ and the number left is at most one plus the
number of failed matches. This proves (4).

Initially $N\le(u+1)(2^{u+1}+1)$ and $|w|\le2^u$.
Choose $\lambda>0$ small, then $B$ a large fixed integer,
so that (4) gives
$$
      \mathbb E(N'+\lambda S')\le
                     (N+\lambda S)/2+O(1+D).
$$
For example take $\lambda C_0<1/4$ and then make
$C_1/\sqrt B$ and $\alpha^B$ sufficiently small.
After $O(u)$ such blocks, at a deterministic time $t_0$,
$$
             \mathbb E(N+S+D)\ll u .
$$
Indeed the initial potential is at most $2^{O(u)}$,
and $D\le u+t$ at all times. Restrict $u\le c_0 l$ for a
sufficiently small absolute $c_0$ so that $t_0\le l/4$.
We can require $l$ arbitrarily large by reducing $c_0$.

At time $t_0+s$ for $s\ge1$, (4) gives
$\mathbb E N\le1+O(u/\sqrt s)$ and $\mathbb E S\ll u$.
Take the largest power of two $s_*\le l/4$. Then
$$
           \mathbb E D_{t_0+s_*}\ll u+\sqrt l .
$$
To check this, bound the increase on the first step by one.
On the $s$ steps from $t_0+s$ to $t_0+2s$, the increase is
at most twice the maximum absolute deviation of the $N$
representatives' new counts from $s/2$. Keep counting even
if two merge. Conditional on the past this maximum has mean
$O(\sqrt{s\log(2N)})$ by the individual binomial tails and
a union bound. By Jensen and the estimate on $\mathbb E N$
the sum of the bounds for $s=1,2,4,\ldots,s_*/2$ is
$O(\sqrt l+u)$, using $\sqrt{\log(2+Cz)}\ll1+\sqrt z$.

Put $K=1+u^2/l$. At $t_0+s_*$ we have, with probability
at least $1/2$ for a fixed sufficiently large $C_2$,
$$
 N\le C_2\sqrt K,\qquad D\le C_2\sqrt{Kl},\qquad
                         \max |w|\le l^4 .                     \tag{5}
$$
This follows by Markov, using $S$ for the last bound.

## 3. Biasing only the extreme pair

Condition on a list satisfying (5). Use at most
$T_0=\lfloor l/2\rfloor$ further steps. Put
$$
          \delta=A\sqrt{K/l},\qquad
          p=1/2+\delta,\qquad q=1-p .
$$
Choose $A$ large and then $c_0$ sufficiently small that
$\delta$ is small, in particular
$\alpha+\delta(\sqrt3-1)/\sqrt2<1$ with fixed slack.
At every step the conditional parity probability on any
track will be in $[q,p]$. Thus the same one-step estimate
for the square root of each offset, with this enlarged
contraction factor, bounds its expectation by $l^2+O(1)$
at every time. The probability any offset exceeds $l^{12}$
in absolute value is $o(1)$ by a union bound over the
initial representatives in (5) and all $T_0$ steps.

Stop at one representative, at an excessive offset or at
the budget. Use two operations, truncating at the budget.
For the offset check it suffices to test between operations.

- If any two distinct representatives have equal exponents,
  select such a pair. Take $b_0=\lceil C_3\log l\rceil$ fair
  bits. By the equal-exponent bound following (4), a complete
  trial merges that pair with conditional probability at
  least $1/2$ for $C_3$ sufficiently large. Each success
  decreases $N$, so the expected number of trials is at most
  $2C_2\sqrt K+1$, allowing a final incomplete trial.
- Otherwise follow the representatives of largest and
  smallest exponent until their first parity disagreement,
  the first tie of any exponents or the budget. Here a tie
  includes two expressions that become identical at that
  step, before removing duplicates. Use fair
  bits on agreements. At the first disagreement choose
  the sign reducing the range with probability $p$. Call
  this a move, including when a tie occurs on that step.
  No interior exponent can pass an extreme without a tie.
  Thus before a move the range does not change, and at a
  move it changes by exactly the chosen sign.

For the second operation starting at range $d>0$, the mean
duration is at most $w_d=4+v_2(d)$. In fact $s$ consecutive
agreements before interruption require the initial pair to
agree modulo $2^s$, by the parity bijection. Their slopes
differ by a number of valuation $v_2(3^d-1)\le 2+v_2(d)$,
by successive squaring. The probability of these agreements
is at most $\min(1,2^{2+v_2(d)-s})$, since those bits are
fair. Sum over $s\ge0$. The decision that a move occurs
precedes the bit determining its sign.

## 4. Charging the waiting times

Define
$$
   b_d=p^{-1}\sum_{i\ge0}(q/p)^i w_{d+i},\qquad
   F(d)=\sum_{j=1}^d b_j,\quad F(0)=0 .
$$
The conditional expected decrease of $F$ on a move is
$p b_d-q b_{d+1}=w_d$. For $1\le d\le 2l$,
$$
           F(d)\ll(d+\log l)/\delta,\qquad
           b_d\ll(\log l)/\delta .                             \tag{6}
$$
Indeed $\sum_{j=1}^d w_{j+i}\ll d+\log(2+d+i)$ by counting
multiples of powers of two. Average with the geometric weights
of total mass $1/(p-q)$ and normalized mean index $O(1/\delta)$.
Use concavity of the logarithm and $1/\delta\le\sqrt l$.
The single term follows in the same way.

The expected duration of the second operation is therefore
at most its expected decrease of $F$ plus $O(\log l)$ times
the probability of no move, conditionally at its start.
Every such operation without a move either reduces $N$, is
followed by a fair trial or ends the procedure. Reductions
of $N$ occur at most $C_2\sqrt K$ times by (5).
Each fair trial increases $F$ by at
most $O(b_0\log l/\delta)$ by (6), since the range changes
by at most one per step. Summing over the bounded number of
operations, using $F\ge0$ and adding the fair trials themselves,
bounds the expected total steps used by
$$
   O\left(\frac{C_2\sqrt{Kl}+\log l}{\delta}
      +\frac{(1+C_2\sqrt K)\log^2 l}{\delta}\right)
                         \le O(C_2 l/A)+o(l).
$$
Choose $A$ large enough that exhaustion costs at most $1/4$
by Markov. Together with the offset estimate this gives
conditional probability bounded below of reaching one
representative.

The likelihood ratio of this law to the fair bits, continuing
with fair bits after stopping, has fair second moment at most
$(1+4\delta^2)^{T_0}\le\exp(O(K))$ by conditioning at each
step. Cauchy-Schwarz and (5) give the lower bound of (2).

## 5. Reaching the target

Use $l=\lfloor m/8192\rfloor$ and take the constant in
$u\le cm$ sufficiently small to use (2). Write $n=2l$.
Among the merging prefixes of length $l$ we can keep a
fraction of at least one half on which
$$
                |J_l(x)-l/2|\le C_4(u+\sqrt l).
$$
Indeed use the unconditional binomial tail and (2) with
a sufficiently large absolute $C_4$. Append $l$ fair bits
requiring $j=J_n(x)\le l-1$. The conditional probability
is at least $\exp(-O(1+u^2/l))$ uniformly on these prefixes.
The extra count is binomial. Sum the masses in an interval
of length $\sqrt l$ just below $l/2-C_4(u+\sqrt l)-1$.
This lies in $[l/4,3l/4]$ for sufficiently small $c$,
and Stirling gives the claim by the quadratic bound for
the binomial rate on this interval. We now have at least
$$
              2^n\exp(-O(1+u^2/l))
$$
good binary residues for $x$. The merger persists and
$J_n(y)=j-a$.

Fix one such residue and also the prescribed class modulo
$3^e$. The common image is
$$
            Y=T^n x=3^j2^{-n}x+w,\qquad 0\le w<3^j .
$$
The offset bound follows by summing $2^{i-n}3^{j-r}$
over odd departures at times $i$, numbered $r=1,\ldots,j$.
As $x$ varies over its class modulo $2^n3^e$, the image
runs over one whole class modulo $3^{j+e}$, subject only
to the corresponding size restriction. Put
$$
              X'=3^j2^{-n}X,\qquad
              m'=\log(X'/z)=m-n+j\log 3 .
$$
For $m$ sufficiently large, $m'\ge3750000000+2^{27}$ and
$j+e\le(m'-3750000000)/2048$. By
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
at least $2^{m-n-3750000000}/3^e$ odd images in
$(X'/4,X')$ in this class first visit $z$ within its
two time bounds. Requiring $X/4+2^u<x<X-2^u$ discards
only $O(1)$ of them. Indeed the displacement at either
end in image coordinates is at most $3^j2^{u-n}+w<2\cdot3^j$.
The count per prefix tends uniformly to infinity.
Summing proves the number in (3), absorbing the fixed
factor into $C$.

For each retained $x$ all the starts $y$ exceed $X/4$.
They cannot have visited $z$ by time $n$, since each step
retains at least half the current value and $m-n>2$.
They therefore first hit $z$ together on the common path.
Since $2^n/X=o(1)$ uniformly and $y\ge x-2^u$,
$$
        \log(Y/z)\le\log(y/z)+j\log 3-n+o(1).
$$
The odd count to first arrival is at most
$j-a+\log(Y/z)/\nu$, exceeding $\log(y/z)/\nu$ by at
most $(2j-n+o(1))/\nu-a$. The ordinary count is at most
$n+j-a+3\log(Y/z)/\nu$, exceeding $3\log(y/z)/\nu$
by at most $(1+\log 3)(2j-n)/\nu-a+o(1)$.
Both differences are negative since $2j-n\le-2$.
