---
name: theory/models_computation/relational_induction/L13792_binary_suffix_closure/_proof
desc: |
  The suffix comparison controls an extra odd step.
  A fixed pair of paths transfers that order to adjacent
  integers after removing factors of three.
tags: []
sources: []
created: 2026-12-12T10:18:48Z
updated: 2026-12-12T10:18:48Z
---

# theory/models_computation/relational_induction/L13792_binary_suffix_closure/_proof

[[theory/models_computation/relational_induction/L13792_binary_suffix_closure/_index|..]]

***

Use $M,\theta,I_M,b$ as in the statement. Assume
$$
                b(8u+3)\le b(u)\qquad(u\in I_M\text{ odd}).     \tag{1}
$$
Halving leaves the value unchanged. We also have
$$
 b(4x+1)=b(3x+1),\qquad b(8x+3)=b(9x+4)
$$
by two and three steps respectively. For odd $x$ we have
$b(3x+1)=b(x)$.

## 1. Appending a single bit

For every odd $n$ with $8M\le n+1\le 2^{66}M$,
$$
                         b(2n+1)\le b(n).                       \tag{2}
$$
Write $n+1=2^a q$ with $q$ odd, $a\ge1$, and set
$p_i=3^i q-1$. Repeating odd steps gives
$b(n)=b(p_a)$ and $b(2n+1)=b(p_{a+1})$. If $p_a=2v$ with
$v$ odd, then $p_{a+1}=2(3v+1)$ and these values agree.
Otherwise $p_a$ is divisible by 4, so $p_{a-1}=2u$ for
a positive odd $u$. Then
$$
       p_a=2(3u+1),\qquad p_{a+1}=2(9u+4).
$$
The two values are $b(u)$ and $b(8u+3)$ respectively.
Since $3^{a-1}\ge 2^{a-1}$ and $q\le q^\theta$,
$$
      \frac{n+1}4-\frac12\le u<\frac{(n+1)^\theta}6 .
$$
This places $u$ in $I_M$ since $66\theta<110$.
Equation (1) proves (2).

## 2. A comparison at a prescribed residue

If $z=81q+44$ for an integer $q\ge0$ and $16M\le z\le2^{64}M$, then
$$
                             b(z)\le b(4z-1).                    \tag{3}
$$
Put $u=256q+137$. It is odd and $z<u<4z$, so (1) applies.
With $O,E$ denoting the odd and even steps, the paths are
$$
\begin{aligned}
 9u+4=2304q+1237 &\xrightarrow{O}3456q+1856
     \xrightarrow{E^6}54q+29\xrightarrow{O}z,\\
 u=256q+137 &\xrightarrow{OE}192q+103
     \xrightarrow{O^3}648q+350\xrightarrow{E}4z-1 .
\end{aligned}
$$
Thus $b(z)=b(8u+3)\le b(u)=b(4z-1)$.

## 3. Adjacent values away from multiples of three

Write
$$
                 B(s)=b(s/3^{v_3(s)}).
$$
Then $B(2s)=B(3s)=B(s)$, and $B(s)=b(s)$ if $3\nmid s$.
First we show that
$$
 B(m)\ge B(m+1)\qquad
 (m\text{ odd},\ 3\nmid m,\ 16M\le m\le 2^9 M).                \tag{4}
$$
Write $m+1=3^h w$ with $3\nmid w$. By (2),
$B(m)\ge b(2m+1)$. One odd step at $2^{j+1}x-1$ gives
$2^j3x-1$. In particular, for $k\ge1$ all the numbers
$$
        2^{k+s}3^{h-s}w-1\qquad(0\le s\le h)
$$
have the same value $C_k=b(2^k(m+1)-1)$.

Choose the least $L\ge h+1$ with $2^L w\ge16M$. We have
$2^L w\le 2^{11}M$ since $2^{h+1}w\le2(m+1)$.
Some $t\in[L,L+53]$ gives $z=2^t w\equiv44\bmod81$.
Indeed 2 generates the 54 units modulo 81 since
$2^{18}\equiv28$ and $2^{27}\equiv-1\bmod81$.
In particular $16M\le z\le2^{64}M$.

For $1\le k\le t+1-h$ we claim $C_k\ge C_{k+1}$.
The numbers $2^{k+s}3^{h-s}w$ decrease by a factor of
$2/3$ at each step in $s$. The first is at least $16M$
and the last is at most $2z$. Take the last one at least
$16M$. It is at most $\max(24M,2z)\le 2^{66}M$.
Subtracting 1 gives an odd $n$ in the range of (2)
with $b(n)=C_k$ and $b(2n+1)=C_{k+1}$. This proves the claim.
It follows by (3) that
$$
 B(m)\ge C_1\ge C_{t+2-h}=b(4z-1)\ge b(z)=B(m+1).
$$

For even $m\equiv1\bmod3$ in $[32M,128M]$, set
$n=(m-1)/3$, which is odd and in the range of (2). Then
$$
 B(m)=b(3n+1)=b(n)\ge b(2n+1)=b(3n+2)=B(m+1).
$$
Thus the comparison holds throughout $[32M,128M]$
at integers congruent to 1 modulo 3.

## 4. The remaining neighbors

We prove $B(m)\ge B(m+1)$ for every $32M\le m\le64M$.
For $m\equiv2\bmod3$, $2m\equiv1\bmod3$ and $2m+1$ is
an odd integer prime to three. Thus the preceding comparisons
give
$$
        B(m)=B(2m)\ge B(2m+1)\ge B(2m+2)=B(m+1).
$$

For $3\mid m$, write $m=2^a3^h v$ with $(v,6)=1$ and
$h\ge1$. Choose $k=1$ or $2$ such that
$$
             L=a+k+2(h-1),\qquad 2^L v\equiv1\bmod3.
$$
The two exponents have opposite parity. Set $u=(2^L v-1)/3$.
This is odd. To see that (1) applies, use
$$
  2^L v=\frac{2^k m}3(4/3)^{h-1}
     \ \in\ [2m/3,4m^{\log_3 4}].
$$
Indeed $3^h\le m$ and $\log_3 4<\theta$. Thus $u\in I_M$.
Now $b(u)=b(v)$ by one odd step and halving. Starting at
$9u+4=3\cdot2^L v+1$, apply $b(4x+1)=b(3x+1)$ exactly
$h-1$ times. We obtain
$$
      B(2^k m+1)=b(9u+4)=b(8u+3)\le b(v)=B(m).
$$
For $1\le j\le k$, (4) applies at $2^j m+1$, so
$$
      B(2^j m+1)\ge B(2^j m+2)=B(2^{j-1} m+1).
$$
Together these inequalities give the desired comparison.

## 5. Constancy

The nonincreasing sequence on $[32M,64M]$ has equal
endpoints by doubling. Every positive integer through $32M$
can be doubled into this interval. Thus $B$ is constant
through $32M$. For $x\le M$ divide out all powers of two.
The resulting odd integer $y$ has the same value of $b$ as
$x$. One odd step gives an integer $(3y+1)/2\le2M$ prime
to 3, where $b$ equals $B$. This proves constancy of $b$
through $M$.

Reversing the order proves the other orientation. Once $M$
contains two witnesses to nonconstancy, neither orientation
can hold throughout $I_M$. Apply this to the indicator of
reaching 1, which is invariant since 1 returns to itself.
Its constancy means every positive integer reaches 1, and
in that case both implications hold everywhere.
