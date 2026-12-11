---
name: theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_proof
desc: |
  Proof of L13773: the dictionary with L9960, the nonvanishing of J on the
  difference box and the pigeonhole collision, the block identity that pins
  an integer combination of shifted orbit values, the comparison with
  truncated digit sums that gives |J| < 9 H, the interval argument for
  orbits, the finite computation, and the run-length bound that F_k implies.
tags: []
sources: []
created: 2026-12-11T00:09:00Z
updated: 2026-12-11T00:09:00Z
---

# theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_proof

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|..]]

***

This page proves
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]].
The proof uses no other claim and no theorem from outside. Clauses (a), (b),
(c) and (e) are proved for every $k$ by the arguments below; clause (d) is a
finite computation, and Section 5 says why the evidence program decides it.

## 0. Notation and three facts

Throughout, $\lambda = 9/8$, $D_k = 9^k - 8^k$,
$S(M) = M + \lfloor M/8 \rfloor$, and for an integer $X$ the orbit is
$X_0 = X$, $X_{i+1} = S(X_i)$, with digits $w_i = X_i \bmod 8$. Since
$\lfloor M/8 \rfloor = (M - (M \bmod 8))/8$,

$$
8 X_{i+1} = 9 X_i - w_i . \tag{0.1}
$$

**Fact 1 (the block relation).** For a word $u$ of length $k$ put
$A(u) = \sum_{h < k} 9^{k-1-h} 8^h u_h$. Then for every $i$ and every
$k \ge 1$,

$$
8^k X_{i+k} = 9^k X_i - A(w_i \cdots w_{i+k-1}) . \tag{0.2}
$$

For $k = 1$ this is (0.1), since $A(u_0) = u_0$. If it holds for $k$, then by
(0.1) at time $i + k$,
$8^{k+1} X_{i+k+1} = 9 \cdot 8^k X_{i+k} - 8^k w_{i+k}
= 9^{k+1} X_i - \bigl(9 A(w_i \cdots w_{i+k-1}) + 8^k w_{i+k}\bigr)$, and
$9 A(u) + 8^k v = A(u v)$ for a word $u$ of length $k$ and a letter $v$.

**Fact 2 (the range of a binary block).** If $u$ is binary of length $k$,
then $0 \le A(u) \le \sum_{h < k} 9^{k-1-h} 8^h = (9^k - 8^k)/(9 - 8) = D_k$.
So $p(u) = A(u)/D_k$ lies in $[0, 1]$. By its definition
$8^k p(u) = 9^k p(u) - A(u)$, and subtracting this from (0.2) gives

$$
8^k \bigl(X_{i+k} - p\bigr) = 9^k \bigl(X_i - p\bigr),
\qquad p = p(w_i \cdots w_{i+k-1}) . \tag{0.3}
$$

**Fact 3 (growth).** For an integer $Y \ge 0$,
$Y \le S(Y) \le \lambda Y$, and $S(Y) \ge Y + 1$ when $Y \ge 8$. If
$Y \bmod 8 \le 1$, then by (0.1)
$8 (S(Y) - 1) = 9 (Y - 1) + (1 - (Y \bmod 8)) \ge 9 (Y - 1)$, so
$S(Y) - 1 \ge \lambda (Y - 1)$. The integers $2, \dots, 7$ are their own last
octal digits, so an integer $M \ge 2$ with $M \bmod 8 \in \{0, 1\}$ is at
least $8$.

## 1. The two-block statement and L9960

Let $T(x) = x/2$ for even $x$ and $T(x) = (3x + 1)/2$ for odd $x$, and write
the parity word of $x$ with $1$ for an odd value. The statement of
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open)]]
is that no positive integer has its parity word in $\{110, 101\}^\infty$. We
show that it is equivalent to TB.

*Two computations.* Let $x = 16s + 11$. Then $x$ is odd, $T(x) = 24s + 17$ is
odd, $T^2(x) = 36s + 26$ is even and $T^3(x) = 18s + 13 = (9x + 5)/8$: the
first three parities are $110$. Let $x = 16s + 9$. Then $x$ is odd,
$T(x) = 24s + 14$ is even, $T^2(x) = 12s + 7$ is odd and
$T^3(x) = 18s + 11 = (9x + 7)/8$: the first three parities are $101$. With
$M = (x + 7)/2$, the first case is $M = 8s + 9 \equiv 1 \pmod 8$ and
$(T^3(x) + 7)/2 = (9x + 61)/16 = (9M - 1)/8 = S(M)$; the second is
$M = 8s + 8 \equiv 0 \pmod 8$ and
$(T^3(x) + 7)/2 = (9x + 63)/16 = 9M/8 = S(M)$. Conversely an integer
$M \equiv 1 \pmod 8$ has $2M - 7 \equiv 11 \pmod{16}$, and an integer
$M \equiv 0 \pmod 8$ has $2M - 7 \equiv 9 \pmod{16}$.

*From TB false to L9960 false.* Let $M \ge 2$ have $S^n(M) \bmod 8 \in \{0, 1\}$
for every $n$, and put $x = 2M - 7$. By Fact 3, $M \ge 8$, so $x \ge 9$. By
the two computations and induction on $n$, $T^{3n}(x) = 2 S^n(M) - 7$ and the
$n$-th block of three parities of $x$ is $110$ when $S^n(M) \equiv 1$ and
$101$ when $S^n(M) \equiv 0 \pmod 8$. So $x$ is a positive integer with parity
word in $\{110, 101\}^\infty$.

*From L9960 false to TB false.* Let $x \ge 1$ have parity word in
$\{110, 101\}^\infty$ and put $x_n = T^{3n}(x)$. Every block begins with $1$,
so every $x_n$ is odd and $M_n = (x_n + 7)/2$ is an integer, with
$M_n \ge 4$. If the $n$-th block is $110$, the three steps are
$y \mapsto (3y + 1)/2$, $y \mapsto (3y + 1)/2$, $y \mapsto y/2$, so
$x_{n+1} = (9 x_n + 5)/8$ and $M_{n+1} = (9 M_n - 1)/8$. As $M_{n+1}$ is an
integer, $M_n \equiv 1 \pmod 8$, and then $M_{n+1} = S(M_n)$. If the block is
$101$, then $x_{n+1} = (9 x_n + 7)/8$ and $M_{n+1} = 9 M_n/8$, so
$M_n \equiv 0 \pmod 8$ and $M_{n+1} = S(M_n)$. Hence $M_0 \ge 4$ has
$S^n(M_0) \bmod 8 \in \{0, 1\}$ for every $n$. $\qquad\blacksquare$

## 2. Clause (a)

Let $b \in \{-8, \dots, 8\}^k$ be nonzero and let $j$ be the first index with
$b_j \ne 0$. Then

$$
J(b) = \sum_{i \ge j} b_i\, 8^{k-1-i}\, 9^i
= 9^j \Bigl(b_j\, 8^{k-1-j} + 9 \sum_{i > j} b_i\, 8^{k-1-i}\, 9^{i-j-1}\Bigr),
$$

and $b_j\, 8^{k-1-j}$ is not divisible by $9$, because $8$ is prime to $9$ and
$0 < |b_j| \le 8$. So $J(b) \ne 0$. In particular the condition $J(b) \ne 0$
in the definition of a collision holds by itself.

For distinct $c, c' \in \{0, \dots, 8\}^k$ the difference $c - c'$ is a
nonzero element of $\{-8, \dots, 8\}^k$ and $J(c) - J(c') = J(c - c') \ne 0$:
$J$ is injective on the box.

Let $w$ be any word of integers of length $2k - 1$, with block values $A_j$.
The map $c \mapsto \sum_j c_j A_j \bmod D_k$ sends the $9^k$ points of
$\{0, \dots, 8\}^k$ to at most $D_k < 9^k$ residues. Two distinct points $c$,
$c'$ have the same residue, and $b = c - c'$ is a collision of $w$.
$\qquad\blacksquare$

## 3. Clause (b)

Let $X$ be an integer with $L_k < X < U_k$ that follows the binary word $w$ of
length $2k - 1$ for $2k - 1$ steps. So $X_0, \dots, X_{2k-1}$ are integers
with digits $w_0, \dots, w_{2k-2}$, and $X \ge 2$ because $L_k > 1$. Let $b$
be a collision of $w$. Put $p_j = A_j / D_k$ and

$$
m = \sum_{j < k} b_j p_j = \frac{1}{D_k} \sum_{j < k} b_j A_j, \qquad
F_0 = \sum_{j < k} b_j X_j, \qquad F_k = \sum_{j < k} b_j X_{j+k} .
$$

All three are integers: $m$ by the collision congruence, the other two
because the orbit values $X_0, \dots, X_{2k-1}$ are integers.

**Step 1 (the block identity).** The block of $k$ digits read from time $j$
is $w_j \cdots w_{j+k-1}$, which lies inside the word for $j < k$. By (0.3),
$8^k (X_{j+k} - p_j) = 9^k (X_j - p_j)$ for each $j < k$. Multiplying by $b_j$
and adding,

$$
8^k (F_k - m) = 9^k (F_0 - m) . \tag{3.1}
$$

Since $8^k$ is prime to $9^k$ and both differences are integers, $8^k$
divides $F_0 - m$.

**Step 2 (the combination is pinned).** By Fact 3, $X \le X_j \le \lambda^j X$,
and by Fact 2, $0 \le p_j \le 1 < 2 \le X_j$. So
$0 < X_j - p_j \le \lambda^j X$, and with $|b_j| \le 8$,

$$
|F_0 - m| = \Bigl|\sum_{j < k} b_j (X_j - p_j)\Bigr|
\le 8 X \sum_{j < k} \lambda^j = 64 X (\lambda^k - 1) < 8^k ,
$$

the last step being the hypothesis $X < U_k$. A multiple of $8^k$ of absolute
value below $8^k$ is zero, so $F_0 = m$, and then $F_k = m$ by (3.1).

**Step 3 (the real expansion).** For $0 \le i \le 2k - 1$ put

$$
\sigma_i = \frac{1}{9} \sum_{t = 0}^{2k-2-i} \lambda^{-t}\, w_{i+t} ,
$$

the sum over the digits of the word from position $i$ on, empty for
$i = 2k - 1$. Since the digits are $0$ or $1$ and
$\frac19 \sum_{t \ge 0} (8/9)^t = 1$, each $\sigma_i$ lies in $[0, 1)$.
Splitting off the term $t = 0$ gives $9 \sigma_i = w_i + 8 \sigma_{i+1}$ for
$i \le 2k - 2$, that is, $8 \sigma_{i+1} = 9 \sigma_i - w_i$: the $\sigma_i$
satisfy (0.1). Subtracting, $X_{i+1} - \sigma_{i+1} = \lambda (X_i - \sigma_i)$,
so

$$
X_i = \lambda^i (X - \sigma_0) + \sigma_i \qquad (0 \le i \le 2k - 1) .
$$

With $B(\lambda) = \sum_{j < k} b_j \lambda^j$ this gives

$$
F_k = \lambda^k (X - \sigma_0)\, B(\lambda) + \sum_{j < k} b_j\, \sigma_{j+k} .
\tag{3.2}
$$

**Step 4 (two numbers in one interval).** Let $P$ be the sum of the positive
$b_j$ and $N$ the sum of the $|b_j|$ over the negative $b_j$, so
$P + N = H(b)$. Since every $p_j$ and every $\sigma_{j+k}$ lies in $[0, 1]$,
both $m = \sum_j b_j p_j$ and $\sum_j b_j \sigma_{j+k}$ lie in $[-N, P]$, an
interval of length $H(b)$. By Step 2 and (3.2),

$$
\lambda^k (X - \sigma_0)\, |B(\lambda)|
= \Bigl|m - \sum_{j < k} b_j\, \sigma_{j+k}\Bigr| \le H(b) .
$$

**Step 5 (the constant).** $J(b) = 8^{k-1} B(\lambda)$, because
$8^{k-1-j} 9^j = 8^{k-1} \lambda^j$. By the hypothesis $X > L_k$ and
$\sigma_0 < 1$, $X - \sigma_0 > X - 1 > (64/9)^k/72$, so
$\lambda^k (X - \sigma_0) > (9/8)^k (64/9)^k / 72 = 8^k/72 = 8^{k-1}/9$.
Hence, $H(b)$ being positive,

$$
|J(b)| = 8^{k-1} |B(\lambda)| \le \frac{8^{k-1} H(b)}{\lambda^k (X - \sigma_0)}
< 9 H(b) . \qquad\blacksquare
$$

The upper bound $X < U_k$ is used only in Step 2 and the lower bound
$X > L_k$ only in Step 5. Only the $2k - 1$ digits of the word are used, not
the later orbit.

## 4. Clause (c)

**$F_k$ implies $Q_k$.** Suppose $F_k$ holds and an integer $X$ with
$L_k < X < U_k$ follows a binary word $w$ for $2k - 1$ steps. By $F_k$ the
word has a collision with $|J| \ge 9H$, and by clause (b) every collision of
$w$ has $|J| < 9H$: a contradiction.

**The intervals are wide enough.** From $D_k = 9^k (1 - (8/9)^k)$,

$$
U_k = \frac{(64/9)^k}{64 \bigl(1 - (8/9)^k\bigr)}, \qquad
\lambda L_k = \frac{(64/9)^k}{64} + \frac98 ,
$$

so

$$
U_k - \lambda L_k = \frac{(512/81)^k}{64 \bigl(1 - (8/9)^k\bigr)} - \frac98 ,
$$

which is positive exactly when $(512/81)^k > 72 (1 - (8/9)^k)$. For $k = 2$
this reads $262144/6561 > 136/9$, which holds since the left side exceeds
$39$ and the right side is below $16$. For $k \ge 3$,
$(512/81)^k \ge (512/81)^3 > 6^3 > 72$. So $\lambda L_k < U_k$ for every
$k \ge 2$. (For $k = 1$ it fails: $512/81 < 8$.)

**One $F_k$ excludes every start below $U_k$.** Let $k \ge 2$, suppose $F_k$,
and let $M$ with $2 \le M < U_k$ have $M_n \bmod 8 \in \{0, 1\}$ for every
$n$, where $M_n = S^n(M)$. By Fact 3, $M_0 \ge 8$, the orbit increases by at
least $1$ a step, and $M_{n+1} \le \lambda M_n$. Let $n$ be the least index
with $M_n > L_k$. If $n = 0$, then $L_k < M_0 < U_k$. If $n \ge 1$, then
$M_{n-1} \le L_k$ and $M_n \le \lambda M_{n-1} \le \lambda L_k < U_k$. In both
cases $M_n$ is an integer of $(L_k, U_k)$ that follows the binary word
$w_n \cdots w_{n+2k-2}$ of its own digits for $2k - 1$ steps, against $Q_k$.

**An unbounded set of $k$.** $U_k > (64/9)^k/64$ tends to infinity. If $F_k$
holds for an unbounded set of $k$, then for every $M \ge 2$ some such
$k \ge 2$ has $U_k > M$, and the last paragraph shows that $M$ does not keep
its digits in $\{0, 1\}$. That is TB. $\qquad\blacksquare$

## 5. Clause (d)

Clause (d) is a list of finite facts. For a word $w$ of length $2k - 1$ the
set of nonzero $b \in \{-8, \dots, 8\}^k$ with
$\sum_j b_j A_j \equiv 0 \pmod{D_k}$ is finite, and by clause (a) it is the
set of collisions of $w$. The evidence program lists this set completely: it
tabulates the residues of the last coordinates and matches every choice of the
leading coordinates against the table. For $k \le 3$ it compares the list
with the differences of all pairs of points of $\{0, \dots, 8\}^k$ that have
the same residue, and the two agree.

- A word has a collision with $|J| \ge 9H$ exactly when the list contains
  one, and has none exactly when the complete list has none. The program
  decides this for every binary word of length $2k - 1$, $1 \le k \le 6$, and
  for every word of length $5$ over $\{0, \dots, 7\}$. It finds $2$ failing
  binary words at $k = 1$, the $4$ failing words $001, 010, 101, 110$ at
  $k = 2$, none for $3 \le k \le 6$, and $348$ failing words over eight digits
  at $k = 3$.
- The maximum of $|J(b)|/H(b)$ over the complete list is an exact rational
  number. Its minimum over the binary words of length $2k - 1$ is
  $1, 8, 64, 359/3, 10715/13$ for $k = 1, \dots, 5$, attained at $k = 4$ by
  $0110100$ and its complement and at $k = 5$ by $011101100$ and its
  complement.
- The word $20630$ is the word of the first five digits of $32754$, whose
  orbit begins $32754, 36848, 41454, 46635, 52464, 59022$. The largest
  $|J|/H$ over its collisions is $5/9$.

The case $k = 1$ needs no program: $D_1 = 1$, so every nonzero
$b \in \{-8, \dots, 8\}$ is a collision, with $J(b) = b$ and $H(b) = |b|$, and
the ratio is $1$ for both words. The arithmetic of the program is exact: it
uses integers and rational numbers only.

## 6. Clause (e)

Say that $X$ *has $n$ binary steps* when $X$ follows a binary word for $n$
steps, that is, when $X_i \bmod 8 \in \{0, 1\}$ for $0 \le i < n$.

**The bound for one $k$.** Let $k \ge 2$, suppose $F_k$, and let
$2 \le X < U_k$. Let $T \ge 0$ be the least integer with
$\lambda^T (X - 1) > (64/9)^k/72 = L_k - 1$. We claim that $X$ has at most
$2k - 2 + T$ binary steps. Suppose it has $n \ge 2k - 1 + T$. By Fact 3,
$X_{i+1} - 1 \ge \lambda (X_i - 1)$ for $i < n$, so
$X_T - 1 \ge \lambda^T (X - 1) > L_k - 1$. Let $t \le T$ be the least index
with $X_t > L_k$. As in Section 4, $X_t < U_k$: for $t = 0$ by hypothesis, and
for $t \ge 1$ because $X_t \le \lambda X_{t-1} \le \lambda L_k < U_k$. And
$X_t$ has $n - t \ge 2k - 1$ binary steps. This contradicts $Q_k$, which
$F_k$ implies.

Since $X - 1 \ge 1$ and $\lambda^{17} > 64/9$ (that is, $9^{18} > 8^{19}$),
$\lambda^{17k} (X - 1) > (64/9)^k > (64/9)^k/72$, so $T \le 17k$ and $X$ has
at most $19k - 2$ binary steps. Consequently an integer $M \ge 2$ with
$19k - 1$ binary steps is at least $U_k$, and $U_k > (64/9)^k/64$.

**The bound when $F_k$ holds from $k_0$ on.** Let $k_0 \ge 2$, suppose $F_k$
for every $k \ge k_0$, and let $X \ge U_{k_0}$ be an integer. Then $X \ge 2$,
since $U_2 = 64/17$ and $U_k > (64/9)^3/64 > 5$ for $k \ge 3$. Let $k$ be the
least integer $k \ge k_0$ with $U_k > X$; it exists because $U_k \to \infty$,
and $k > k_0$. So $X \ge U_{k-1} > (64/9)^{k-1}/64$, which gives

$$
2k - 2 < \frac{2 \log(64 X)}{\log(64/9)} .
$$

For the same reason
$(64/9)^k/72 < (64/9) \cdot 64 X/72 = (512/81) X$, while $X - 1 \ge X/2$. As
$\lambda^{22} > 1024/81$ (that is, $9^{24} > 2^{76}$),
$\lambda^{22} (X - 1) > (512/81) X > (64/9)^k/72$, so the integer $T$ of the
first part is at most $22$. By the first part, applied with this $k$, $X$ has
at most $2k - 2 + T$ binary steps, hence fewer than
$2 \log(64 X)/\log(64/9) + 22$.

If an integer $M \ge U_{k_0}$ has $n$ binary steps, then
$n - 22 < 2 \log(64 M)/\log(64/9)$, that is,
$(64/9)^{(n-22)/2} < 64 M$, or $M > (8/3)^{n-22}/64$.

**Reading.** $F_k$ on an unbounded set of $k$ gives, for each such $k$, the
lower bound $U_k > (64/9)^k/64$ for every integer $M \ge 2$ with $19k - 1$
binary steps. So any proof of $F_k$ on an unbounded set of $k$ proves that the
least integer $M \ge 2$ with $n$ binary steps is at least
$(64/9)^{(n+1)/19}/64$ along the lengths $n = 19k - 1$. If the set contains
every $k \ge k_0$, that least integer is at least $U_{k_0}$ for
$n \ge 19 k_0 - 1$, by the first bound at $k = k_0$, and so exceeds
$(8/3)^{n-22}/64$ for those $n$. TB asserts only that each $M \ge 2$ has
finitely many binary steps.
$\qquad\blacksquare$

## 7. The same steps with other digits

Clause (b) has no instance on which to test it: by clauses (c) and (d) no
integer satisfies its hypothesis for $3 \le k \le 6$, and for $k = 1, 2$ none
does by inspection of the intervals. Its proof can be tested, because Steps 1
to 4 do not need the digits to be binary. Let $1 \le d \le 7$ and let an
integer $X$ with $8 \le X < U_k$ have its first $2k - 1$ digits in
$\{0, \dots, d\}$. Then $0 \le A(u) \le d D_k$ for each block, so
$p_j \in [0, d]$ and $X_j \ge 8 > p_j$; the sums $\sigma_i$ lie in $[0, d)$;
Steps 1 to 3 hold word for word; and in Step 4 the two numbers lie in
$[-dN, dP]$. So for every collision $b$ of the word of the first $2k - 1$
digits of $X$,

$$
F_0 = F_k = m \qquad\text{and}\qquad
|J(b)|\, \lambda^k (X - \sigma_0) \le d\, 8^{k-1} H(b) .
$$

The evidence program checks each of these steps, with $d$ the largest digit of
the word, for every integer $8 \le X < U_k$ and every collision, at
$k = 3, 4, 5$. It also finds, just above $U_k$, collisions with $F_0 \ne m$,
so the equalities of Step 2 do depend on the bound $X < U_k$.
