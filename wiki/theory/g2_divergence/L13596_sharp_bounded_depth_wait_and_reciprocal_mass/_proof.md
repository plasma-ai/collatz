---
name: theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_proof
desc: |
  Self-contained proof of L13596: sharp bounded-depth pd wait
  floor((3B - 1)/2) with attainment, Terras parity-prefix injectivity
  and factor-of-2 sharpened reciprocal mass 2^(B+1) - 1 / 2^(B+1) - 2,
  and zero-import confinement FaceDIV = E_10.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_proof

[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|..]]

***

Fix an integer $B \ge 1$. Write $T(x) = (3x + 1)/2$ for odd $x \ge 1$
and $T(x) = x/2$ for even $x \ge 2$, depth $a_j := v_2(T^j(n) + 1)$,
and score $B_j := 3 a_j - 2 j$.

## Proof of clause (a) (sharp bounded-depth pd wait)

1. **Upper bound.** Suppose $a_j \in \{0, \dots, B\}$ for all $j \ge k$.
   Then $B_{k+t} = 3 a_{k+t} - 2(k + t) \le 3B - 2k - 2t \to -\infty$
   as $t \to \infty$, so $M := \max_{t \ge 0} B_{k+t}$ is attained. Let
   $s^* := \min\{t \ge 0 : B_{k+t} = M\}$. Then
   $B_{k+s^*} = M \ge B_j$ for all $j \ge k + s^*$, so $k + s^*$ is pd,
   and the first pd index $u \ge k$ satisfies $u - k \le s^*$.

   - If $s^* = 0$, then $u - k = 0 < 1 \le \lfloor (3B - 1)/2 \rfloor$
     since $B \ge 1$.

   - If $s^* \ge 1$, minimality of $s^*$ gives $B_{k+s^*} > B_k$.
     Because every $B_j$ is an integer, this forces
     $B_{k+s^*} \ge B_k + 1$. Combining
     $B_{k+s^*} \le 3B - 2k - 2 s^*$ with $B_k = 3 a_k - 2k \ge -2k$
     yields
     $$3B - 2k - 2 s^* \ge -2k + 1 \iff 2 s^* \le 3B - 1 \iff s^* \le \left\lfloor \frac{3B - 1}{2} \right\rfloor.$$

2. **Attainment for every $B \ge 1$.** Put
   $s_B := \lfloor (3B - 1)/2 \rfloor$ and define the infinite binary
   word
   $$w^{(B)} := 0^{s_B}\, 1^B\, (01)^\infty \in \{0, 1\}^{\mathbb{N}},$$
   with $a_t$ equal to the leading $1$-run length at index $t$. Every
   maximal $1$-run of $w^{(B)}$ has length $B$ or $1 \le B$, so
   $a_t \le B$ for every $t \ge 0$.

   - For $0 \le t < s_B$: $w^{(B)}_t = 0$, so $a_t = 0$ and
     $B_t = -2t \le 0$.

   - At $t = s_B$: $a_{s_B} = B$, so
     $B_{s_B} = 3B - 2 s_B \in \{1, 2\}$ ($1$ when $B$ is odd and $2$
     when $B$ is even). Thus $B_t \le 0 < B_{s_B}$ for every
     $0 \le t < s_B$, so no index $t < s_B$ is pd.

   - For $s_B < t < s_B + B$: $a_t = B - (t - s_B)$, giving
     $B_t = B_{s_B} - 5(t - s_B) < B_{s_B}$.

   - For $t \ge s_B + B$: $w^{(B)}_t$ lies in $(01)^\infty$ starting
     with $0$ at $t = s_B + B$, so $a_{s_B + B} = 0$ and $a_t \le 1$
     for all $t \ge s_B + B + 1$. Thus
     $B_{s_B + B} = -2(s_B + B) < 0 < B_{s_B}$ and, for
     $t \ge s_B + B + 1$,
     $B_t \le 3 - 2(s_B + B + 1) = 1 - 2 s_B - 2B \le -3 < B_{s_B}$.

   Hence $u = s_B$ is the exact first pd index of $w^{(B)}$.

## Proof of clause (b) (sharpened bounded-depth reciprocal mass)

1. **Unconditional Terras shift identity and parity-prefix injectivity.**
   For $j \ge 0$ and $m \ge 1$, put
   $\pi_j(m) := (T^0(m) \bmod 2, \dots, T^{j-1}(m) \bmod 2) \in \{0, 1\}^j$
   and $O_m(t) := \#\{0 \le s < t : T^s(m)\text{ odd}\}$. Let $m \ge 1$,
   $r \ge 0$, $c \ge 1$, and $m' := m + c \cdot 2^r$. We establish by
   induction on $t \in \{0, \dots, r\}$ that
   $$T^t(m + c \cdot 2^r) = T^t(m) + c \cdot 3^{O_m(t)} 2^{r - t} \qquad \text{and} \qquad \pi_t(m + c \cdot 2^r) = \pi_t(m).$$

   For $t = 0$ both hold immediately. Assume both hold at $t < r$.
   Since $r - t \ge 1$, $2^{r - t}$ is even, so
   $T^t(m') \equiv T^t(m) \pmod 2$, giving
   $\pi_{t+1}(m') = \pi_{t+1}(m)$. Applying $T$ in either parity case
   yields
   $$T^{t+1}(m') = T^{t+1}(m) + c \cdot 3^{O_m(t+1)} 2^{r - (t + 1)}$$
   (an even step divides $2^{r-t}$ by $2$; an odd step maps
   $x + \Delta$ to $(3x + 1)/2 + 3\Delta/2$).

   Now suppose $m < m'$ lie in $[2^j, 2^{j+1})$ ($j \ge 1$). Write
   $m' - m = c \cdot 2^r$ with $c \ge 1$ odd; since $0 < m' - m < 2^j$,
   we have $0 \le r < j$. The identity at $t = r$ yields
   $T^r(m') = T^r(m) + c \cdot 3^{O_m(r)} \not\equiv T^r(m) \pmod 2$,
   so $\pi_j(m') \ne \pi_j(m)$. Thus $\pi_j$ is injective on
   $[2^j, 2^{j+1})$.

2. **Dyadic counting bound.** If $m \in S_B$ had $B + 1$ consecutive
   odd iterates starting at time $t$, applying $v_2(T(x) + 1) = v_2(x + 1) - 1$
   $B$ times would give $a_t(m) = a_{t+B}(m) + B \ge B + 1$,
   contradicting $m \in S_B$. Because every $m \in S_B$ is odd, for
   every $j \ge 1$ the length-$j$ parity prefix $\pi_j(m)$ begins with
   $1$ and contains no block $1^{B+1}$. Injectivity of $\pi_j$ on
   $[2^j, 2^{j+1})$ therefore gives
   $$|S_B \cap [2^j, 2^{j+1})| \le F_B^{(1)}(j) < F_B(j) \qquad (j \ge 1),$$
   while $S_B \cap [1, 2) = \{1\}$ (the orbit $1 \to 2 \to 1$ has depths
   $1, 0 \le B$).

3. **Exact generating-function evaluation at $z = 1/2$.** Every binary
   word avoiding $1^{B+1}$ factors uniquely as a sequence of zero or
   more blocks $1^r 0$ ($0 \le r \le B$) followed by a final block
   $1^s$ ($0 \le s \le B$). Putting
   $r_B := \frac{1}{2}\sum_{i=0}^B 2^{-i} = 1 - 2^{-(B+1)} \in (0, 1)$,
   Tonelli's theorem gives absolute convergence at $z = 1/2$:
   $$G_B(1/2) := \sum_{j=0}^\infty \frac{F_B(j)}{2^j} = \frac{\sum_{s=0}^B 2^{-s}}{1 - r_B} = \frac{2(1 - 2^{-(B+1)})}{2^{-(B+1)}} = 2^{B+2} - 2.$$

   Deleting the leading $0$ bijects words of length $j \ge 1$ starting
   with $0$ and avoiding $1^{B+1}$ onto all words of length $j - 1$
   avoiding $1^{B+1}$, so $F_B^{(1)}(j) = F_B(j) - F_B(j - 1)$. Hence
   $$\sum_{j=1}^\infty \frac{F_B^{(1)}(j)}{2^j} = \bigl(G_B(1/2) - 1\bigr) - \frac{1}{2} G_B(1/2) = \frac{1}{2} G_B(1/2) - 1 = 2^{B+1} - 2.$$

   Since $m \ge 2^j$ on $[2^j, 2^{j+1})$,
   $$\sum_{m \in S_B} \frac{1}{m} \le 1 + \sum_{j=1}^\infty \frac{|S_B \cap [2^j, 2^{j+1})|}{2^j} \le 1 + \sum_{j=1}^\infty \frac{F_B^{(1)}(j)}{2^j} = 2^{B+1} - 1.$$

   On any divergent positive $T$-orbit with $a_k \le B$ for all
   $k \ge 0$, the orbit values are pairwise distinct (any repeat yields
   eventual periodicity, hence boundedness), every odd point
   $x_p^{\mathrm{odd}}$ belongs to $S_B$, and $x_p^{\mathrm{odd}} \ne 1$
   (since $T^2(1) = 1$ is periodic). Therefore
   $$\sum_{p=0}^\infty \frac{1}{x_p^{\mathrm{odd}}} \le \sum_{m \in S_B \setminus \{1\}} \frac{1}{m} \le 2^{B+1} - 2 < 2^{B+2} - 2.$$

## Proof of clause (c) (zero-import confinement of `FaceDIV`)

Suppose $n \ge 1$ satisfies $\mathrm{Div}(n) \land \mathrm{Bdd}(n)$,
say $a_k \le B$ for all $k \ge 0$ with $B \ge 1$. Clause (b) yields
$\sum_{p=0}^\infty 1 / x_p^{\mathrm{odd}} \le 2^{B+1} - 2 < \infty$,
which is $\mathrm{(F)}(n)$. Multiplying $x_{t+1}/x_t = 1/2$ (even $x_t$)
and $x_{t+1}/x_t = \frac{3}{2}(1 + \frac{1}{3 x_t})$ (odd $x_t$) over
$r \le t < r + N$ gives
$$x_{r+N} = x_r \cdot \frac{3^{O_r(N)}}{2^N} \prod_{\substack{r \le t < r+N \\ x_t\text{ odd}}} \left(1 + \frac{1}{3 x_t}\right) \le x_r \cdot \frac{3^{O_r(N)}}{2^N} \exp\!\left(\frac{1}{3}\sum_{p=0}^\infty \frac{1}{x_p^{\mathrm{odd}}}\right).$$

For every fixed $r \ge 0$ and $W \in \mathbb{R}$, every
$N \in T_{r,W}(n)$ satisfies
$x_{r+N} \le x_r \cdot 2^W \exp((2^{B+1} - 2)/3)$. Because
$\mathrm{Div}(n)$ implies $x_k \to \infty$, only finitely many $N \ge 1$
satisfy this bound, establishing $\mathrm{NT}(n)$.

Contraposing shows that $\mathrm{Div}(n) \land \mathrm{CT}(n)$ forces
$\neg\mathrm{Bdd}(n)$. Therefore
$\mathrm{FaceDIV} = \{n \ge 1 : \mathrm{Div}(n) \land \mathrm{H2}(n) \land \mathrm{CT}(n) \land \neg\mathrm{Bdd}(n)\} = E_{10}$,
and for any checkpoint reading $C$, every $n \ge 1$ satisfying
$\mathrm{Div}(n) \land \mathrm{H2}(n) \land \mathrm{CT}(n) \land \neg\mathrm{ACT}_C(n)$
belongs to $\mathrm{FaceDIV} = E_{10}$. $\square$
