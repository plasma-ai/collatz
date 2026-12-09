---
name: theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_proof
desc: |
  Proof of L13622: explicit 81-entry integer Lyapunov vector mod 81,
  exact piece-word and exit-value-weighted geometric sums at u >= 64,
  three-case balance yielding thin-set 9764/10000 and density error
  9769/10000, inductive finite-segment occupation A(U) <= 12 U^(H_2(p_0)),
  explicit single-orbit drift bound, and finite audit.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_proof

[[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|..]]

***

## Proof of (a): certified mod-81 inverse-tree Lyapunov bound

The inverse preimages of $z \ge 1$ under $T$ are $2z$ (even forward
step, weight $1$) and, when $z \equiv 2 \pmod 3$, $(2z - 1)/3 \ge 1$
(odd forward step, weight $3$). Hence $W_0(z) = 1$ and

$$W_{t+1}(z) = W_t(2z) + 3 \cdot \mathbf{1}_{z \equiv 2 \pmod 3} W_t\!\left(\frac{2z - 1}{3}\right).$$

Define $f_{81} : \mathbb{Z}/81\mathbb{Z} \to \mathbb{Z}_{\ge 1}$ by the
explicit $81$-entry integer vector (for $z = 0, 1, \dots, 80$ in order):

```text
[1, 56, 168, 1, 51, 150, 1, 18, 153, 1, 445, 69, 1, 446, 52, 1, 8, 157,
 1, 52, 1333, 1, 153, 9, 1, 7, 1336, 1, 151, 55, 1, 23, 24, 1, 3, 25,
 1, 155, 156, 1, 1000, 20, 1, 50, 459, 1, 23, 200, 1, 53, 19, 1, 3, 156,
 1, 19, 453, 1, 9, 53, 1, 7, 69, 1, 67, 68, 1, 52, 8, 1, 18, 1335,
 1, 23, 463, 1, 445, 9, 1, 3, 3000]
```

Then $\min f_{81} = 1$ and $\max f_{81} = 3000$. Direct exact integer
verification across all $81$ residues $z \in \{0, \dots, 80\}$ in
[the evidence script](evidence/main.py) confirms

$$1000 \left(f_{81}(2z \bmod 81) + 3 \cdot \mathbf{1}_{z \equiv 2 \pmod 3} \max_{j \in \{0, 1, 2\}} f_{81}\!\left(\frac{2z - 1}{3} + 27 j \bmod 81\right)\right) \le 3001\, f_{81}(z).$$

Because $(2z - 1)/3 \bmod 81$ lies in the three-element lift above when
$z \equiv 2 \pmod 3$, induction on $t \ge 0$ gives
$W_t(z) \le (3001/1000)^t f_{81}(z \bmod 81) \le 3000 (3001/1000)^t$
for every $z \ge 1$ and $t \ge 0$.

Now fix $X \ge 1$, real $u \ge 0$, and integer $t \ge 0$. Put
$y_j := T^j(n) + 1 \ge 2$ and $d := \lceil (2t + u)/3 \rceil$. On the
event $3 v_2(T^t(n) + 1) - 2t \ge u$, $2^d \mid y_t$, so
$y_t \ge 2^d \ge 2^{2t/3}$. Since $y_{j+1} = \frac{3}{2} y_j$ on odd
steps and $y_{j+1} = \frac{1}{2}(y_j + 1) \le \frac{3}{4} y_j < \frac{3}{2} y_j$
on even steps, backwards induction gives
$y_j \ge (2/3)^{t - j} y_t \ge (2/3)^{t - j} 2^{2t/3}$ for $0 \le j < t$.
Summing yields
$\sum_{j=0}^{t-1} 1/y_j \le 2^{-2t/3} \sum_{m=1}^t (3/2)^m < 3 (3/2^{5/3})^t \le 3$
(since $3^3 = 27 < 32 = 2^5$), so

$$y_t = y_0 3^o 2^{-t} \prod_{\substack{0 \le j < t \\ T^j(n) \text{ even}}} \left(1 + \frac{1}{y_j}\right) \le e^3 (X + 1) 3^o 2^{-t},$$

where $o$ is the number of odd steps among $0 \le j < t$. Thus at most
$e^3 (X + 1) 3^o 2^{-t - d}$ positive multiples of $2^d$ can occur as
$y_t$ with $o$ odd steps. Each endpoint $z = y_t - 1$ has at most
$3^{-o} W_t(z) \le 3000 (3001/1000)^t 3^{-o}$ inverse paths of length
$t$ with $o$ odd steps. Multiplying cancels $3^o$, and summing over
$0 \le o \le t$ yields

$$\#\big\{1 \le n \le X : 3 v_2(T^t(n) + 1) - 2t \ge u\big\} \le 3000 e^3 (X + 1)(t + 1) 2^{-u/3 - \eta_{81} t}, \tag{1}$$

where $\eta_{81} := \frac{5}{3} - \log_2(3001/1000) = 0.08122334\dots > 812/10000$
(using $d \ge (2t + u)/3$, so $2^{-t - d} (3001/1000)^t \le 2^{-u/3 - \eta_{81} t}$).

---

## Proof of (b): sharpened thin-set and uniform chain-density bounds

A *complete prefix word* of length $r \ge 1$ ending at an exit consists
of an initial run $1^{d_0}$ ($d_0 \ge 1$) followed by $m \ge 0$ pieces
$(G, d)$ whose first letter is `0` (every exit is even), whose
remaining $G - 1$ stretch letters lie in $\{0, 1\}$, and whose final
run is $1^d$ with $3d - 2G \ge 64$. Let $a(r)$ denote the number of
complete prefix words of length $r$, and set
$E(r) := \sum_{|w| = r \text{ complete}} 3^{o(w)} 2^{-r}$.

1. **Word count $a(r) \le K_0 2^{\lambda r}$ at $\lambda = 6002/10000$:**
   Each piece $(G, d)$ has $2^{G - 1}$ choices. Splitting $G \bmod 3$
   gives the exact closed-form geometric sum
   $$W(\lambda) := \sum_{\substack{G \ge 1,\, d \ge 1 \\ 3d - 2G \ge 64}} 2^{G - 1} 2^{-\lambda(G + d)} = \frac{1}{1 - 2^{-\lambda}} \sum_{G_0 = 1}^3 \frac{\frac{1}{2} 2^{(1 - \lambda) G_0 - \lambda d_0(G_0)}}{1 - 2^{3 - 5\lambda}},$$
   where $d_0(G_0) = \lceil (2 G_0 + 64)/3 \rceil$. Certified 133-bit
   `flint.arb` evaluation gives $W(6002/10000) = 0.77875379\dots < 1$,
   so $\sum_{r \ge 1} a(r) 2^{-\lambda r} \le \frac{2^{-\lambda}}{(1 - 2^{-\lambda})(1 - W(\lambda))} < \infty$,
   whence $a(r) \le K_0 2^{\lambda r}$.
2. **Exit-value-weighted sum $E(r) \le K_1 2^{\gamma r}$ at $\gamma = 8556/10000$:**
   Over the $2^{G - 1}$ stretch words starting with `0`,
   $\sum (3/2)^{o(w') + d} (1/2)^{G - o(w')} = \frac{1}{2} (3/2 + 1/2)^{G - 1} (3/2)^d = \frac{1}{4} 2^G (3/2)^d$.
   At $\gamma = 8556/10000 > \alpha - 1$, splitting $G \bmod 3$ yields
   $$W_{\mathrm{exit}}(\gamma) := \sum_{\substack{G \ge 1,\, d \ge 1 \\ 3d - 2G \ge 64}} \frac{1}{4} 2^{(1 - \gamma) G + (\alpha - 1 - \gamma) d} = 0.99493775\dots < 1,$$
   and $\sum_{d_0 \ge 1} 2^{(\alpha - 1 - \gamma) d_0} < \infty$. Hence
   $\sum_{r \ge 1} E(r) 2^{-\gamma r} \le \frac{2^{\alpha - 1 - \gamma}}{(1 - 2^{\alpha - 1 - \gamma})(1 - W_{\mathrm{exit}}(\gamma))} < \infty$,
   giving $E(r) \le K_1 2^{\gamma r}$.
3. **Exact exit-value bound:** Along any parity word $w \in \{0, 1\}^b$
   with $o$ ones and $2^b \le X$,
   $y_b = \frac{3^o y_0 + \sum_{j : w_j = 0} 2^j 3^{o([j + 1, b))}}{2^b} < \frac{3^o(y_0 + 2^b)}{2^b} \le 2(X + 1) 3^o 2^{-b}$,
   and $x \mapsto T^b(x)$ is injective on fixed $w$.

Set $c_1 := 593/10000$, $c_2 := 9169/10000$, and
$\eta := 812/10000 < \eta_{81}$. Exact rational arithmetic verifies that
all three case savings strictly exceed $237/10000$:

$$s_1 = (1 - \lambda) c_1 = 0.02370814, \qquad s_2 = 1 - c_1 - c_2 = 0.0238, \qquad s_3 = \eta c_2 - \gamma c_1 = 0.02371520.$$

- **Thin-set bound:** On each dyadic shell $2^{B - 1} < x + 1 \le 2^B$
  ($B \ge 2$), $q \ge 64$ gives $\log_2(1 + q) \le q/6$, so
  $e_k \ge \sum_{i=1}^k d_i > k q / 3 \ge 2 k \log_2(1 + q) > 2.02(B - 1) \ge B$:
  at least one exit lies at or past $B$. Each $B$-bit parity word fixes
  $x \bmod 2^B$ uniquely (at most one start in the shell). Three
  exhaustive cases cover all such starts:
  1. some complete exit $r \in [c_1 B, B]$: at most
     $\sum_{r \ge c_1 B} a(r) 2^{B - r} = O(2^{(1 - s_1) B})$;
  2. no complete exit in $[c_1 B, B]$ and gap $G_i < c_2 B$ (or
     $e_0 > B$): the final $(1 - c_1 - c_2) B$ bits are all `1`, giving
     $O(2^{(1 - s_2) B})$;
  3. last complete exit $b < c_1 B$ with gap $G_i \ge c_2 B$: at
     $z = T^b(x) < 2^{B + 1} 3^{o(w)} 2^{-b}$ we have
     $3 v_2(T^t(z) + 1) - 2t \ge 64 > 0$ at $t = G_i \ge c_2 B$;
     applying (1) and summing over complete words of length $b < c_1 B$
     via $E(b) \le K_1 2^{\gamma b}$ yields $O(B \cdot 2^{(1 - s_3) B})$.

  Summing over shells $2^B \le 2(X + 1)$ gives
  $O(X^{1 - 0.02370814} \log X) \le K X^{9764/10000} \le K X^{42/43}$.

- **Uniform chain-density bound:** Take $B := \lfloor \theta \log_2 X \rfloor$
  with $\theta := 9769/10000 < 43/44$. Define the $B$-bit decision rule
  on $x \bmod 2^B$ that tracks successive exits $< c_1 B$ by taking the
  first maximizer of $3 a_{e + t} - 2t$ over $1 \le t < c_2 B$, checks
  $u \le Q_i \le 5 d_i$ across $r$ hops together with
  $\max_{1 \le t < c_2 B}(3 a_{e_r + t} - 2t) \le 5 d_r$, and outputs
  `no` if any selected exit reaches $c_1 B$ or any scanned run reaches
  $B$. The rule can disagree with true membership in $C_r(u)$ (for
  integers or i.i.d. fair bits) only on the same three error events:
  complete exit in $[c_1 B, B]$, run of ones crossing $B$ from
  $< (c_1 + c_2) B$, or score $\ge 0$ at relative time $t \ge c_2 B$
  after an exit $b < c_1 B$. Summing the $2^B$-periodic indicator over
  $x \le X$ matches $X \cdot \mathbb{P}(\text{rule} = \text{yes})$
  within $O(2^B) = O(X^\theta)$; the fair-letter disagreement is
  $O(2^{-\min(s_1, s_2) B} + 2^{(\lambda c_1 - \frac{2}{3} c_2) B}) = O(X^{-s_1 \theta})$;
  and the integer disagreement is
  $O(2^B + X B \cdot 2^{-\min(s_1, s_2, s_3) B})$. Because
  $1 - s_1 \theta = 1 - 0.02370814 \times 0.9769 = 0.976839518034 < 0.9769 = \theta$,
  the $\log X$ factor is strictly absorbed, proving the uniform bound
  $K X^{9769/10000} \le K X^{43/44}$.

  More generally, let $W(x) \in [0, 1]$ be any weight determined by the
  parity prefix through exit $e_r$. Outside the same three error events,
  the finite rule recovers every first maximizing time $c_0, \dots, c_r$,
  including the last anchor $c_r$, its depth $d_r$, and its exit
  $e_r < c_1 B < B$, so $W(x)$ is determined exactly by $x \bmod 2^B$ on
  acceptance. Returning $W(x)$ when the rule accepts and $0$ otherwise
  defines a $2^B$-periodic observable in $[0, 1]$, whose trailing-block
  counting error is at most $2^B$ and whose fair-letter and integer
  disagreements with $\mathbf{1}_{C_r(u)}(x) W(x)$ are bounded by the exact
  same three error events, giving
  $\bigl|\sum_{x \le X,\, x \in C_r(u)} W(x) - X\,\mathbb{E}[\mathbf{1}_{C_r(u)} W]\bigr| \le K X^{9769/10000}$.
  For $W(x) = \pi_{d_r(x)}(u) = (p_u - p_{5 d_r(x) + 1})/(1 - p_{5 d_r(x) + 1})$
  (noting $3 d_r \ge Q_{r-1} + 2 G_{r-1} \ge u + 2$ forces $5 d_r + 1 > u$,
  so $\pi_{d_r}(u) \in [0, 1]$), conditioning a genuine fair-letter chain
  on its prefix through the even exit $e_r$ and the pd event
  $\{\max_{t \ge 1}(3 a_{e_r + t} - 2t) \le 5 d_r\}$ yields
  $\mathbb{P}(x \in C_{r+1}(u) \mid \text{prefix through } e_r,\, x \in C_r(u)) = \pi_{d_r}(u)$,
  hence $\mathbb{E}[\mathbf{1}_{C_r(u)} \pi_{d_r}(u)] = f_{r+1}(u)$.
  Applying the weighted bound gives
  $\bigl|\sum_{x \le X,\, x \in C_r(u)} \pi_{d_r(x)}(u) - X f_{r+1}(u)\bigr| \le K X^{9769/10000}$
  uniformly in $u \ge 64$, $r \ge 1$, and $X \ge 2$.

---

## Proof of (c): finite-segment occupation and single-orbit drift bound

We establish $A(U) \le 12\, U^{H_2(p_0)}$ on any repeat-free $T$-orbit
segment $x_{t_0}, \dots, x_{t_1 - 1}$ by strong induction on
$\lfloor U \rfloor$.

- For $1 \le U < 8$, $A(U) \le U \le 8^{1 - H_2(p_0)} U^{H_2(p_0)} < 1.12\, U^{H_2(p_0)} < 12\, U^{H_2(p_0)}$.
- For $U \ge 8$, put $L := \lfloor \log_2 U \rfloor \ge 3$, so
  $2^L \le U < 2^{L + 1}$. Among indices $t \in [t_0, t_1)$ with
  $x_t \le U$: at most $L \le \log_2 U$ have $t + L \ge t_1$, and at
  most $A(U/3)$ have $x_{t + L} \le U/3$ (by injectivity of
  $t \mapsto t + L$ and distinctness of states). Every remaining $t$
  with $x_t \le U$ has $x_{t + L} > U/3 \ge 2^L / 3$. If its length-$L$
  parity word $w \in \{0, 1\}^L$ has $o$ ones, then with $y_s = x_s + 1$,
  $y_{t + L} = (3^o y_t + A(w))/2^L < 3^o(2^{L + 1} + 2^L)/2^L = 3^{o + 1}$,
  forcing $3^{o + 2} > 2^L$, i.e. $o > p_0 L - 2$. Each
  $w \in \{0, 1\}^L$ fixes $x_t \bmod 2^L$, allowing at most $2$ values
  in $[1, U] \subset [1, 2^{L + 1})$. Setting $z := p_0 / (1 - p_0) > 1$
  (so $(1 + z) z^{-p_0} = 2^{H_2(p_0)}$), Chernoff's bound gives

  $$2 \sum_{o > p_0 L - 2} \binom{L}{o} \le 2 z^2 \cdot 2^{H_2(p_0) L} \le 2 z^2 U^{H_2(p_0)}.$$

  Hence $A(U) \le A(U/3) + \log_2 U + 2 z^2 U^{H_2(p_0)}$. Because
  $U \mapsto \log_2 U / U^{H_2(p_0)}$ is strictly decreasing on $U \ge 8$
  (as $H_2(p_0) \ln 8 > 1.97 > 1$), the inductive hypothesis yields

  $$\frac{A(U)}{U^{H_2(p_0)}} \le 12 \cdot 3^{-H_2(p_0)} + 2 z^2 + \frac{3}{8^{H_2(p_0)}} = 10.487060\dots < 12,$$

  completing the induction and proving
  $A(U) \le 12\, U^{H_2(p_0)} \le 12\, U^{19/20}$ (since
  $H_2(p_0) = 0.9499555271\dots < 19/20$).

Finally, let $[c_0, c_k)$ ($k \ge 1$) be a repeat-free chain with least
clearance $q \ge 1$. Every even time $s \in [c_0, c_k)$ has $x_s \ge 2$
and lies in some stretch $[e_i, c_{i + 1})$ at distance
$t = c_{i + 1} - s \ge 1$ from $c_{i + 1}$, where
$3 a_{s + t} - 2t = Q_i + 2(s - e_i) \ge q$. Summing (1) over $t \ge 1$
bounds the number of such distinct even values $\le U$ by
$C_1 (U + 1) 2^{-q/3}$, where
$C_1 := 3000 e^3 \sum_{t = 1}^\infty (t + 1) 2^{-\eta_{81} t}$ is an
explicit absolute constant. On each dyadic shell
$2^b \le x_s + 1 < 2^{b + 1}$ ($b \ge 1$), each term contributes
$\log_2(1 + 1/(x_s + 1)) \le \frac{1}{\ln 2} 2^{-b}$, so shell $b$
contributes at most
$\frac{2}{\ln 2} \min(C_1 2^{-q/3},\; 12 \cdot 2^{-(1 - H_2(p_0)) b})$.
Summing $1 \le b \le b^* := \lceil \frac{q}{3(1 - H_2(p_0))} \rceil$
with the first bound and $b > b^*$ with the second geometric series
gives $0 < J \le K_0 (1 + q) 2^{-q/3}$ with an explicit absolute
constant $K_0$.

---

## Proof of (d): independent finite audit

Every finite computation in clause (d) is executed and certified
directly in [the evidence script](evidence/main.py):

1. Exact upper/lower recursion brackets $p_v$ for $1 \le v \le 420$ in
   133-bit `flint.arb` (width $< 10^{-35}$ on $1 \le v \le 80$),
   certifying $397364298 < 10^{15} p_{64} < 397364299$.
2. Exact integer replay of $(p = 3, r = 2, a = 535)$ confirms
   $N = 2672$, odd $2663$-bit least bank $m_0$, exact traversal to deep
   anchor $2^{1069} - 1$ and exit $3^{1069} - 1$, depth $6$ at $+3$
   steps (`(9^535 - 1)/8`), and full simulation from the deep exit all
   the way to $1$ ($8{,}044$ steps) certifying that the exact maximum
   clearance after the deep exit is $12$, attained at $+3$ steps.
3. Exact enumeration over all odd $1 \le x \le 131071$ confirms
   `[601, 33, 1]` starts beginning chains of $1, 2, 3$ hops at $u = 13$,
   and evaluates the literal signed sums $B_{k, u}$ at $Y = 2^{17}, u = 7$
   in 133-bit `flint.arb`, certifying
   $10^9 B_{2, 7} \in (20287158.93, 20287158.94)$ ($> 0$) and
   $10^9 B_{3, 7} \in (-6917603.26, -6917603.25)$ ($< 0$). $\blacksquare$
