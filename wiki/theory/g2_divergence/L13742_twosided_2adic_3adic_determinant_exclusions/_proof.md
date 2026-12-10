---
name: theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_proof
desc: |
  Complete self-contained proof of L13742: regular three-cut exclusion for T_*
  (quadratic gain 14 - (27/2) log_2(27/16) = 3.809018720793... with exact
  inverse term (16/3)(8/9)^e), stride determinant exclusions for periods
  p = 2, 3, 4 (kappa_2, kappa_3, kappa_4) and full-support positive linear
  forms, two-cut fast-growth and a.e./computable Sturmian phase exclusions,
  and exact closed-cone optimum with two-cut converse.
tags: []
sources: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_proof

[[theory/g2_divergence/L13742_twosided_2adic_3adic_determinant_exclusions/_index|..]]

***

## Preliminaries: stage return law, inverse expansion, and present domination

Fix an odd carry $q \in \mathbb{Z}$ (with $q > 0$ odd for positive
odd-denominator rationals $u/q$). On numerator states, an odd bit applies
$X \mapsto (3 X + q)/2$ and an even bit applies $X \mapsto X/2$. Put
$b := 27/16$, $r := 16/27 = 1/b$, $h := 8/3$, $c := 3/2$,
$\alpha := \log_2(27/16)$, and $\beta := \log_2 27 = 4 + \alpha$.

**1. Exact stage transition and one-step inverse.**
For any integer $e \ge 4$, compose the bits of $W_e = 10(110)^e 1^e 0$ directly
on a numerator state $X$:

- The head `10` sends $X \mapsto (3 X + q)/4$, so in the shifted coordinate
  $X + 5 q$ it maps $X \mapsto \frac{3}{4}(X + 7 q) - 5 q$.
- Each repeat `110` applies $z \mapsto \frac{9 z + 5 q}{8}$, equivalently
  $z + 5 q \mapsto \frac{9}{8}(z + 5 q)$. After $e$ repeats, the state is
  $\frac{3}{4}(9/8)^e (X + 7 q) - 5 q$.
- Each spike bit `1` maps $z \mapsto (3 z + q)/2$, equivalently
  $z + q \mapsto \frac{3}{2}(z + q)$. Applying $e$ spike bits sends
  $(z + 5 q) - 4 q$ to
  $\frac{3}{4}(27/16)^e (X + 7 q) - 4 (3/2)^e q - q$.
- The final even bit `0` halves this result. Adding $7 q$ to both sides yields,
  with $Y_t := X_t + 7 q$,

$$
Y_{t+1} = h^{-1} b^{e_t} Y_t + \left(\frac{13}{2} - 2 c^{e_t}\right) q.
\tag{1}
$$

Clearing the common denominator $2^{l_t}$ ($l_t := 4 e_t + 3$) in unshifted
coordinates gives $2^{l_t} X_{t+1} = a_t X_t + I_t q$, where

$$
a_t = 3^{3 e_t + 1}, \qquad
I_t = 7 a_t - 2^{3 e_t + 4} 3^{e_t} - 2^{4 e_t + 2}.
$$

Since $e_t \ge 4$, $a_t$ is odd and divisible by $3^{13}$, $2^{3 e_t + 4} 3^{e_t}$
is even and divisible by $3^4$, and $2^{4 e_t + 2} \equiv 1 \pmod 3$ is even;
hence $I_t$ is odd and $I_t \equiv -1 \pmod 3$, so $\gcd(I_t, 6) = 1$. Moreover,
$I_t/a_t = 7 - \frac{16}{3}(8/9)^{e_t} - \frac{4}{3}(16/27)^{e_t}$ increases
strictly with $e_t \ge 4$ from a value strictly exceeding $3 > 1$ up to $< 7$,
and the stage slope $S_t = a_t/2^{l_t} = \frac{3}{8}(27/16)^{e_t}$ increases
strictly from $\frac{3}{8}(27/16)^4 > 3$.

Solving (1) for $Y_t$ gives the exact one-stage inverse identity

$$
Y_t = h r^{e_t}\!\left(2 c^{e_t} - \frac{13}{2}\right) q + h r^{e_t} Y_{t+1}
= \frac{16}{3}\left(\frac{8}{9}\right)^{e_t} q + h r^{e_t}\!\left(Y_{t+1} - \frac{13}{2} q\right),
\tag{2}
$$

since $2 h (r c)^{e_t} = 2 \cdot \frac{8}{3} \cdot (16/27 \cdot 3/2)^{e_t} = \frac{16}{3}(8/9)^{e_t}$.
In particular, $v_2((16/3)(8/9)^{e_t}) = 3 e_t + 4$ and
$v_2(h r^{e_t}(Y_{t+1} - (13/2) q)) \ge 3 + 4 e_t - 1 = 4 e_t + 2$ for every
$2$-adic integer $Y_{t+1}$ and integer $q$.

**2. Present domination on $\prod_{t \ge 4} W_{e_t}$.**
At every stage start $s_t$, the tape begins with `10`, so $a_{s_t} = v_2(X_t + q) = 1$
and $3 a_{s_t} - 2 \cdot 0 = 3$. Inside any stage $W_e = 10(110)^e 1^e 0$:
after the head `10`, every shallow run `110` begins at offset $\ge 2$ from $s_t$
with depth $2$, giving $3 \cdot 2 - 2 \cdot 2 = 2 < 3$ (and depth drops inside
every odd run); the spike `1^e 0` begins at offset $2 + 3 e$ with depth $e$,
giving $3 e - 2(2 + 3 e) = -4 - 3 e < 0$. Every later stage starts at offset
$\ge 4 e_t + 3 \ge 19$, so every subsequent odd run starts at offset $j$ with
$3 a_{s_t + j} - 2 j \le 3$. Thus every designated stage start $s_t$ is
depth-one present-dominated on $\prod_{t \ge 4} W_{e_t}$.

---

## Proof of (a): Regular three-cut exclusion for $T_* = \prod_{j \ge 4} W_j$

Fix an integer $n \ge 2$, and set $D := 3 n$, $L := D + 2 n + 2 = 5 n + 2$,
$A := 4 n D + 6 n^2 + 4 n = 18 n^2 + 4 n$, $B := 3 D - 2 = 9 n - 2$, and
$s := s_L - s_D$. Assume $(u, q)$ is an integer pair whose driven numerator
states $X_4, \dots, X_{L + n}$ are integral along the prefix prescribing stages
$4, \dots, L + n - 1$ of $T_*$ (this holds for every odd-denominator rational
follower $u/q$, and for every driven integral numerator lift).

**1. Two-sided regular expansions.**
Iterating the inverse (2) along $n$ consecutive regular stages $t, t+1, \dots, t+n-1$
($e_{t+k-1} = t + k - 1$) gives

$$
Y_t = q \sum_{k=1}^{n} h^k r^{k t + k(k-1)/2}\!\left(2 c^{t+k-1} - \frac{13}{2}\right) + h^n r^{n t + n(n-1)/2} Y_{t+n}.
\tag{3}
$$

Every summand in the finite sum is a $t$-independent scalar multiple of either
$(r^k)^t$ or $(c r^k)^t$ ($1 \le k \le n$). In the forward direction, for
every $t \ge 5$, (1) with $e_{t-1} = t - 1$ has $v_3(h^{-1} b^{t-1}) = 3 t - 2$
and $Y_{t-1} \in \mathbb{Z}$, so

$$
X_t = Y_t - 7 q \equiv \left(-\frac{1}{2} - 2 c^{t-1}\right) q \pmod{3^{3 t - 2}}.
\tag{4}
$$

Here all rational congruences are in $\mathbb{Z}_{(3)}$. Equation (4) also
holds for the formal unit-carry dyadic intercept $Q_{s_t} = C_{s_t} / 2^{s_t}$
(obtained by setting $u = 0, q = 1$), since the affine slope at $s_t$ is
$3^{K_{s_t}}/2^{s_t}$ with $K_{s_t} = \sum_{j=4}^{t-1}(3 j + 1) \ge 3 t - 2$.
In particular, for $5 \le i < j$,
$Q_{s_i} - Q_{s_j} \equiv 2 c^{i-1}(c^{j-i} - 1) \pmod{3^{3 i - 2}}$, where
$c^{j-i} - 1 = (3^{j-i} - 2^{j-i})/2^{j-i}$ is a $3$-adic unit, giving
$v_3(Q_{s_i} - Q_{s_j}) = i - 1$ exactly.

**2. Long annihilator stencil and two-sided divisibility.**
Let $E$ be the stage-shift operator $(E f)(t) = f(t + 1)$, and define the
integer polynomial of degree $2 n + 2$:

$$
F_n(E) := (E - 1)(2 E - 3)\prod_{k=1}^{n} (27^k E - 16^k)(3^{3 k - 1} E - 2^{4 k - 1})
= \sum_{j=0}^{2 n + 2} f_j E^j.
$$

Put $Z := (F_n(E) X)_D = \sum_{j=0}^{2 n + 2} f_j X_{D + j}$. The last cut used
is $X_{D + 2 n + 2} = X_L$, and the $n$-stage inverse (3) at $t = L$ reads up
to the integral endpoint $Y_{L + n}$, which is certified by the prefix ending at
the start of stage $L + n$.

- *Binary divisibility $2^A \mid Z$:* Because $(E - 1) \mid F_n(E)$, we have
  $Z = (F_n(E) Y)_D$. The $2 n$ factors $(27^k E - 16^k)$ and
  $(3^{3 k - 1} E - 2^{4 k - 1})$ annihilate $(r^k)^t$ and $(c r^k)^t$ for
  $1 \le k \le n$, leaving only the remainder
  $Z = h^n r^{n D + n(n-1)/2} \sum_{j=0}^{2 n + 2} f_j r^{n j} Y_{D + n + j}$.
  Writing $\widetilde{F}_n(E) := F_n(r^n E)$, each transformed factor is
  $27^k r^n E - 16^k = 16^k (2^{4(n - k)} 3^{3(k - n)} E - 1)$ (carrying
  $v_2 \ge 4 k$ since $k \le n$) and
  $3^{3 k - 1} r^n E - 2^{4 k - 1} = 2^{4 k - 1}(2^{4(n - k) + 1} 3^{3(k - n) - 1} E - 1)$
  (carrying $v_2 \ge 4 k - 1$), while $(r^n E - 1)$ and $(2 r^n E - 3)$ have
  $2$-adic integer coefficients. Summing the common scalar valuation
  $v_2(h^n r^{n D + n(n-1)/2}) = 3 n + 4 n D + 2 n(n - 1) = 4 n D + 2 n^2 + n$
  with the factor valuations $\sum_{k=1}^{n}(8 k - 1) = 4 n^2 + 3 n$ gives
  $v_2(Z) \ge 4 n D + 6 n^2 + 4 n = A$.
- *Ternary divisibility $3^B \mid Z$:* By (4), for every $0 \le j \le 2 n + 2$
  we have $X_{D + j} \equiv (-1/2 - 2 c^{D + j - 1}) q \pmod{3^B}$ because
  $3(D + j) - 2 \ge 3 D - 2 = B$. Since $(E - 1)(2 E - 3)$ annihilates both
  constants and $c^{t - 1}$, every residue vanishes modulo $3^B$, yielding
  $3^B \mid Z$ (and likewise $3^B \mid (F_n(E) Q)_D$ on the formal intercept).

Hence $2^A 3^B \mid Z$.

**3. Real positivity of both original-source entries and height bound.**
Write $Z = p_{\mathrm{long}} u + z_{\mathrm{long}} q$ in terms of the original
stage-$4$ source $(u, q)$, and let $G_{\mathrm{long}} := |p_{\mathrm{long}}| + |z_{\mathrm{long}}|$.
For any stage $t \ge 4$, the unshifted slope $S_t > 3$ and intercept
$I_t/2^{l_t} > 0$ are strictly positive. Writing $X_t = P_t u + Q_t q$ with
$P_4 = 1, Q_4 = 0$, both sequences $(P_t)_{t \ge 4}$ and $(Q_t)_{t \ge 5}$ are
strictly positive and satisfy $P_{t+1} = S_t P_t$ and
$Q_{t+1} = S_t Q_t + I_t/2^{l_t} > S_t Q_t$, so for $t = L - 1$, both columns
grow by at least $S_{L-1} = \frac{3}{8}(27/16)^{5 n + 1} \to \infty$ from
index $L - 1$ to index $L$. Meanwhile, the leading coefficient of $F_n$ is
positive ($f_{2 n + 2} = 2 \prod_{k=1}^{n} 27^k 3^{3 k - 1} > 0$), and the
coefficient one-norm ratio satisfies

$$
\frac{\sum_{j=0}^{2 n + 2} |f_j|}{f_{2 n + 2}}
\le (1 + 1)\!\left(1 + \frac{3}{2}\right) \prod_{k=1}^{\infty} (1 + r^k)(1 + c r^k) < \infty,
$$

uniformly in $n$. Because $P_L / P_{L - 1} \to \infty$ and $Q_L / Q_{L - 1} \to \infty$
while both sequences are strictly increasing for $t \ge 5$, the positive
leading term $f_{2 n + 2} P_L$ (resp. $f_{2 n + 2} Q_L$) strictly exceeds the
sum of all earlier absolute terms for all sufficiently large $n$ (and directly
for every checked $n \ge 2$), proving $p_{\mathrm{long}} > 0$ and
$z_{\mathrm{long}} > 0$.

For the upper bound on $G_{\mathrm{long}} = p_{\mathrm{long}} + z_{\mathrm{long}}$,
evaluate at $(u, q) = (1, 1)$, where $Y_4 = 8$. For every $t \ge 4$, (1) gives
$Y_{t+1} = h^{-1} b^t Y_t + 13/2 - 2 c^t < b^t Y_t$ (as $h^{-1} = 3/8$ and
$Y_t \ge 7$), so $X_L < Y_L \le 8 b^{\sum_{t=4}^{L-1} t} = 2^{(\alpha/2) L^2 + O(L)}$.
The leading coefficient obeys
$\log_2 f_{2 n + 2} = \sum_{k=1}^{n}(6 k - 1)\log_2 3 + 1 = (3 n^2 + 2 n)\log_2 3 + 1 = \beta n^2 + O(n)$,
so the uniform ratio bound yields
$\log_2 G_{\mathrm{long}} \le \beta n^2 + \frac{\alpha}{2} L^2 + O(n)$. Since
$A = 18 n^2 + 4 n$, $B = O(n)$, $L = 5 n + 2$, and $\beta = 4 + \alpha$,

$$
\log_2 \frac{2^A 3^B}{G_{\mathrm{long}}}
\ge 18 n^2 - \beta n^2 - \frac{25\alpha}{2} n^2 - O(n)
= \left(14 - \frac{27}{2}\alpha\right) n^2 - O(n),
\tag{5}
$$

with $14 - \frac{27}{2}\log_2(27/16) = 3.809018720793... > 0$.

**4. Exact compression to three consecutive cuts $X_D, X_{D+1}, X_{D+2}$.**
Relative to stage $D$, clearing the $s = s_L - s_D$ binary shifts from stage
$D$ to stage $L$ yields integers $P, R$ such that $2^s Z = P X_D + R q$. Using
the stage transitions $2^{l_D} X_{D+1} = a_D X_D + I_D q$ and
$2^{l_{D+1}} X_{D+2} = a_{D+1} X_{D+1} + I_{D+1} q$, form the two integer
vectors on $(X_D, X_{D+1}, X_{D+2})$:

$$
v := (I_D P - a_D R,\; 2^{l_D} R,\; 0), \qquad
k := (a_D I_{D+1},\; -2^{l_D} I_{D+1} - a_{D+1} I_D,\; 2^{l_{D+1}} I_D).
$$

Direct substitution verifies $v \cdot (X_D, X_{D+1}, X_{D+2}) = 2^s I_D Z$ and
$k \cdot (X_D, X_{D+1}, X_{D+2}) = 0$ identically as affine forms in $(u, q)$.

Let $U := (C_{s_D}, C_{s_{D+1}}, C_{s_{D+2}})$ be the vector of raw affine
intercept numerators at stages $D, D+1, D+2$, so $Q_{s_{D+i}} = C_{s_{D+i}} / 2^{s_{D+i}}$.
Since $k$ represents the zero affine form,
$\sum_{i=0}^2 k_i Q_{s_{D+i}} = 0$. Modulo $3$, $3 \mid a_D$ and $3 \mid a_{D+1}$
while $\gcd(I_D I_{D+1}, 6) = 1$, so $k_0 \equiv 0 \pmod 3$ and
$k_1, k_2$ are $3$-adic units with
$k_1 Q_{s_{D+1}} \equiv -k_2 Q_{s_{D+2}} \pmod 3$. Because
$s_{D+2} - s_{D+1} = l_{D+1} = 4(D + 1) + 3$ is odd, we have
$2^{s_{D+2}} \equiv -2^{s_{D+1}} \pmod 3$, whence

$$
k \cdot U
= \sum_{i=0}^2 2^{s_{D+i}} k_i Q_{s_{D+i}}
\equiv 2^{s_{D+1}} k_1 Q_{s_{D+1}} - 2^{s_{D+1}} k_2 Q_{s_{D+2}}
\equiv 2 \cdot 2^{s_{D+1}} k_1 Q_{s_{D+1}} \not\equiv 0 \pmod 3.
$$

Thus $k \cdot U$ is a unit modulo $3^B$. Define
$\lambda \equiv -(v \cdot U)(k \cdot U)^{-1} \pmod{3^B}$ and
$w := v + \lambda k \in \mathbb{Z}^3$. Then $w \cdot (X_D, X_{D+1}, X_{D+2}) = 2^s I_D Z$,
so both the raw intercept sum $w \cdot U \equiv 0 \pmod{3^B}$ and the
normalized intercept sum
$\sum_{i=0}^2 w_i Q_{s_{D+i}} = 2^s I_D (F_n(E) Q)_D \equiv 0 \pmod{3^B}$ hold.

Because every local slope from stage $D$ to $D + j$ ($j \ge 1$) is divisible by
$a_D = 3^{3 D + 1}$, we have $P \equiv 2^s f_0 \pmod{3^{3 D + 1}}$. Here
$f_0 = (-1)(-3)\prod_{k=1}^{n}(-16^k)(-2^{4 k - 1})$ has exact $3$-adic
valuation $v_3(f_0) = 1$, while $3^{3 D + 1} \mid a_D$ and $\gcd(I_D, 3) = 1$;
hence $v_3(w_0) = v_3(I_D P - a_D R + \lambda a_D I_{D+1}) = 1$. Put
$t_i := s_{D+i}$ and $V_i := w_i Q_{t_i}$ (each $Q_{t_i}$ is a $3$-adic unit by
(4)). Subtracting $2^{t_2} \sum_{i=0}^2 V_i \equiv 0 \pmod{3^B}$ from
$\sum_{i=0}^2 2^{t_i} V_i \equiv 0 \pmod{3^B}$ gives

$$
(2^{t_1} - 2^{t_2}) V_1 \equiv -(2^{t_0} - 2^{t_2}) V_0 \pmod{3^B}.
$$

Since $t_2 - t_1 = l_{D+1}$ is odd, $2^{t_1} - 2^{t_2}$ is a $3$-adic unit;
since $t_2 - t_0 = l_D + l_{D+1} = 2(4 D + 5)$, lifting the exponent gives
$v_3(2^{t_2 - t_0} - 1) = v_3(4^{4 D + 5} - 1) = 1 + v_3(4 D + 5)$. Since
$D = 3 n$, $4 D + 5 \equiv 2 \pmod 3$, so $v_3(4 D + 5) = 0$ and in general
$v_3(w_1) = v_3(V_1) = 2 + v_3(4 D + 5) < B$ (as $B = 9 n - 2 \ge 16$). From
$V_0 + V_1 + V_2 \equiv 0 \pmod{3^B}$ with $v_3(V_0) = 1 < v_3(V_1)$, we get
$v_3(w_2) = v_3(V_2) = 1$.

Setting $c_i := w_i / 3 \in \mathbb{Z}$ gives ternary valuations
$(0, 1 + v_3(4 D + 5), 0)$ and

$$
Z_3 := \sum_{i=0}^{2} c_i X_{D+i} = \frac{2^s I_D}{3} Z, \qquad
M := 2^{A + s} 3^{B - 1} \mid Z_3.
$$

On the formal/unit-carry intercept layer, both $\sum c_i C_{t_i}$ and
$\sum c_i Q_{t_i}$ vanish modulo $3^{B - 1}$ while every individual term has
valuation $< B - 1$, precluding any vanishing proper nonempty subsum modulo
$3^{B - 1}$. Meanwhile, the price scales by $G_3 = (2^s I_D / 3) G_{\mathrm{long}}$,
so $M / G_3 = (2^A 3^B) / (I_D G_{\mathrm{long}})$. Since
$\log_2 I_D = O(D) = O(n)$, (5) gives
$\log_2(M / G_3) \ge (14 - \frac{27}{2}\alpha) n^2 - O(n)$. For every positive
odd-denominator rational follower $u/q$ of height $H = \max(u, q)$, positivity
of both row entries gives $0 < M \le Z_3 \le H G_3$, hence
$\log_2 H \ge (14 - \frac{27}{2}\alpha) n^2 - O(n) \to \infty$, excluding any
fixed positive rational follower of $T_*$.

*(Remark on perturbation sensitivity.)* For $e_t = t + (t \bmod 2)$, the
corrected one-step inverse (2) has leading term
$(16/3)(8/9)^{e_t} q = \frac{16}{3} z^t [\frac{1+z}{2} + \frac{1-z}{2}(-1)^t] q$
($z = 8/9$). The operator $F_n(E)$ annihilates $z^t$ and gives valuation
$3 D + 6 n + 4 < A$ on $(-z)^t$ (one factor of valuation $4$, $2 n - 1$ of
valuation $3$, units on the first two factors), while a single defect
$W_D \mapsto W_{D+1}$ gives exact valuation $3 D + 4 + 4 n^2 + 3 n < A$.

---

## Proof of (b): Stride determinant exclusions and full-support linear forms

Fix $p \in \{2, 3, 4\}$ and a $p$-periodic integer sequence $(\epsilon_t)$ with
$e_t = t + \epsilon_t \ge 4$ for $t \ge 4$. Let $n \ge 2$, $D = n + 4$ (more
generally $D = x n + O(1)$ with $x \ge 1/2$, specialized to $x = 1$),
$m_0 = \lceil n/2 \rceil + 1$, and form
$\mathcal{D}_n(u, q) := \det[Y_{D + p i + j}]_{0 \le i, j < n}$.

**1. Real sign and archimedean upper bound on $|\mathcal{D}_n|$.**
Write $X_t = P_t u + Q_t q$ starting from an initial stage $d$ ($d = 4$ by
default, or any $d = o(n)$ with $P_d = 1, Q_d = 0$). Since $S_t > 3$ and
$1 < I_t/a_t < 7$ for all $e_t \ge 4$, the increments
$Q_{t+1}/P_{t+1} - Q_t/P_t = I_t / (a_t P_t) > 0$ sum (using a periodic
continuation after the finite window to define the limit) to a real number
$1 < \theta < 7 \sum_{j \ge 0} 3^{-j} = 21/2 < 11$, with tail
$0 \le P_t(\theta - Q_t/P_t) \le 21/2$. Therefore

$$
Y_t = P_t \delta + E_t q, \qquad \delta := u + \theta q, \qquad |E_t| \le \frac{21}{2} + 7 < 18.
\tag{6}
$$

Because $(\epsilon_t)$ is $p$-periodic across the window, for
$0 \le i, j < n$ the exponents satisfy $e_{D + p i + z} = e_{D + z} + p i$, so
the slope product factorizes identically:

$$
P_{D + p i + j}
= P_{D + p i} \prod_{z=0}^{j-1} h^{-1} b^{e_{D + p i + z}}
= \frac{P_{D + p i}}{P_D} P_{D + j} \bigl(b^{p j}\bigr)^i.
$$

Dividing row $i$ by $P_{D + p i}/P_D > 0$ and column $j$ by $P_{D + j} > 0$
transforms $[Y_{D + p i + j}]$ into $\delta V + E$, where
$V_{i, j} = x_j^i$ with $x_j := g^j$, $g := b^p > 1$, and
$|E_{i, j}| = |E_{D + p i + j} q| \cdot P_D / (P_{D + p i} P_{D + j}) \le 18 |q| / P_D$,
so $\|E\|_\infty \le 18 n |q| / P_D$ in the maximum-row-sum norm. The rows of
$V^{-1}$ are the coefficient vectors of the Lagrange interpolation polynomials
$\prod_{k \ne j}(x - x_k)/(x_j - x_k)$, whose $\ell^1$ norms sum to

$$
\|V^{-1}\|_\infty \le K_n := \sum_{j=0}^{n-1} \prod_{k \ne j} \frac{1 + x_k}{|x_j - x_k|}
\le \sum_{j=0}^{n-1} g^{-j(j+1)/2} \prod_{k=0}^{\infty}(1 + g^{-k}) \prod_{k=1}^{\infty}(1 - g^{-k})^{-2}
= O_p(1),
$$

bounded independently of $n$. Whenever $18 n K_n |q| < P_D |\delta|$, every
matrix $\delta V + \tau E$ ($\tau \in [0, 1]$) satisfies
$\|(\delta V)^{-1} (\tau E)\|_\infty < 1$ and is nonsingular, so
$\operatorname{sgn} \mathcal{D}_n = \operatorname{sgn}(\delta^n \det V) = \operatorname{sgn}(\delta^n)$
(as $x_0 < \dots < x_{n-1} \implies \det V > 0$). For every positive source
($u, q > 0$), $\delta > q$, so $\mathcal{D}_n > 0$ for all sufficiently large
$n$ (and whenever $18 n K_n < P_D$).

Since $(\epsilon_t)$ is bounded, $\log_2 P_t \le \frac{\alpha}{2} t^2 + O(t)$,
and $|Y_t| \ll H P_t$ where $H = \max(|u|, |q|)$. By the rearrangement
inequality, $\sum_{i=0}^{n-1} (D + p i + \pi(i))^2$ is maximized over
$\pi \in S_n$ at the identity $\pi(i) = i$, with leading sum
$[x^2 + (p + 1) x + (p + 1)^2/3] n^3 + O(n^2)$ for $D = x n + O(1)$. Including
$\log_2(n!) = O(n \log n)$ gives

$$
\log_2 |\mathcal{D}_n|
\le n \log_2 H + \frac{\alpha}{2}\left(x^2 + (p + 1) x + \frac{(p + 1)^2}{3}\right) n^3 + O_\epsilon(n^2).
\tag{7}
$$

**2. Simultaneous $2$-adic and $3$-adic divisibility of $\mathcal{D}_n$.**
All required endpoints $Y_{t + m_0}$ and $Y_{t - m_0}$ are integral along the
prescribed prefix (for $n \ge 2$ and $D = n + 4$, $D - m_0 \ge 4$; on a cofinal
window starting at $d$, take $D - m_0 \ge d$, which holds eventually).

- *At the prime $2$:* Iterating the inverse (2) $m_0$ times from $t$ gives modes
  $k = 1, \dots, m_0$ with terms
  $q h^k r^{\sum_{z=0}^{k-1} e_{t+z}}(2 c^{e_{t+k-1}} - 13/2)$ and remainder
  $h^{m_0} r^{\sum_{z=0}^{m_0-1} e_{t+z}} Y_{t + m_0}$. Down column $j$
  ($t = D + j + p i$), because $\epsilon_{t+z}$ is $p$-periodic, advancing $i$
  by $1$ multiplies each mode term by $(c r^k)^p$ or $(r^k)^p$. Ordering these
  $2 m_0$ unstrided bases by increasing $2$-adic valuation gives
  $\lambda_0, \lambda_1, \dots$ equal to $c r^1, r^1, c r^2, r^2, \dots$ with
  valuations $4 k - 1, 4 k$.
- *At the prime $3$:* Iterating the forward map (1) $m_0$ times from $t - m_0$
  gives modes $k = 0, \dots, m_0 - 1$ with terms
  $q h^{-k} b^{\sum_{z=1}^{k} e_{t-z}}(13/2 - 2 c^{e_{t-k-1}})$ and remainder
  $h^{-m_0} b^{\sum_{z=1}^{m_0} e_{t-z}} Y_{t - m_0}$. Down column $j$,
  advancing $i$ by $1$ multiplies these modes by $(b^k)^p$ or $(c b^k)^p$,
  whose unstrided $3$-adic valuations in increasing order are $3 k, 3 k + 1$.

At each prime $\ell \in \{2, 3\}$ separately, replace row $i$ ($0 \le i < n$)
by applying $\prod_{a=0}^{i-1}(E_{\mathrm{row}} - \lambda_a^p)$ at row $0$,
where $E_{\mathrm{row}}$ shifts $i \mapsto i + 1$. Because every $\lambda_a^p$
is an $\ell$-adic integer, this is a unit-determinant lower-triangular row
operation over $\mathbb{Z}_{(\ell)}$ preserving the exact integer determinant
$\mathcal{D}_n$. For every surviving mode $a \ge i$, each factor
$\lambda_a^p - \lambda_u^p$ ($u < i$) has strictly smaller valuation on
$\lambda_u^p$, contributing exactly $p \sum_{u < i} v_\ell(\lambda_u)$
($= p i^2 + O(i)$ at $\ell = 2$ and $\frac{3 p}{4} i^2 + O(i)$ at $\ell = 3$).
Uniformly over $k \le m_0$ at $t = D + j$, the mode base valuations are
$4 k t + 2 k^2 + O(n)$ at $2$ and $3 k t - \frac{3}{2} k^2 + O(n)$ at $3$ (the
bounded jitter costs $O(k)$ and the terminal $c$-power costs $O(t + k)$). Since
$t \ge D > m_0$, both are minimized at the smallest surviving index
$k = i/2 + O(1)$. For the remainder shifted $z$ rows down ($0 \le z \le i$),
its shift adds $4 m_0 p z$ (at $2$) or $3 m_0 p z$ (at $3$) by periodicity,
exceeding the $z$ largest removed valuations $p v_\ell(\lambda_u)$ dropped from
the polynomial coefficient of $E_{\mathrm{row}}^z$, while $v_\ell(Y) \ge 0$.
Hence every transformed $(i, j)$ entry satisfies uniformly

$$
v_2 \ge 2 i (D + j) + \left(p + \frac{1}{2}\right) i^2 - O_\epsilon(n), \qquad
v_3 \ge \frac{3}{2} i (D + j) + \left(\frac{3 p}{4} - \frac{3}{8}\right) i^2 - O_\epsilon(n).
\tag{8}
$$

For every permutation $\pi \in S_n$, $\sum_{i=0}^{n-1} i \pi(i)$ is minimized at
$\pi(i) = n - 1 - i$ (leading sum $n^3/6$). By the nonarchimedean triangle
inequality, summing the minimum permutation in (8) over $i = 0, \dots, n - 1$
gives

$$
v_2(\mathcal{D}_n) \ge \left(x + \frac{p}{3} + \frac{1}{2}\right) n^3 - O_\epsilon(n^2),
\qquad
(\log_2 3)\, v_3(\mathcal{D}_n) \ge \beta\left(\frac{x}{4} + \frac{2 p + 1}{24}\right) n^3 - O_\epsilon(n^2).
\tag{9}
$$

Since $\mathcal{D}_n$ is a nonzero integer divisible by
$2^{v_2(\mathcal{D}_n)} 3^{v_3(\mathcal{D}_n)}$, subtracting (7) from (9) at
$x = 1$ and dividing by $n$ yields
$\log_2 H \ge \kappa_p n^2 - O_\epsilon(n)$ with

$$
\kappa_p = 1 + \frac{\beta}{4} + \frac{p}{3} + \frac{1}{2} + \frac{\beta(2 p + 1)}{24} - \frac{\alpha}{2}\left(1 + (p + 1) + \frac{(p + 1)^2}{3}\right).
$$

Certified enclosures give $\kappa_2 = 1.703883847586...$,
$\kappa_3 = 1.175311969160...$, and $\kappa_4 = 0.395110923347...$ (all
strictly positive), whereas for $p = 5$ the margin
$F_5(x) = (1 + \beta/4) x + 13/6 + 11\beta/24 - (\alpha/2)(x^2 + 6 x + 12)$ has
derivative $1 + \beta/4 - \alpha(x + 3) < 0$ for all $x \ge 0$, attaining its
maximum on $x \ge 1/2$ at $x = 1/2$ with $F_5(1/2) = -0.3156661610... < 0$.
On cofinal periodic windows with uniformly bounded earlier jitter ($e_t \ge 4$),
(6) and $\log_2 P_t \le \frac{\alpha}{2} t^2 + O(t)$ still hold with $P_4 = 1$,
so the identical proof applies verbatim.

**3. Proof of (b2): full-support positive linear forms.**
Let $d \to \infty$ with $d^2 = o(n)$ and take $4 \le m \le d - 3$ consecutive
designated cuts ending at stage $d$; put $v := X_d$. From the past stages
$4, \dots, d - 1$ we have $2^{s_d} v = 3^B u + C q$ with
$B = \sum_{4 \le j < d}(3 e_j + 1)$, yielding $v \equiv C 2^{-s_d} q \pmod{3^B}$
(a $3$-adic unit residue since $I_{d-1}$ is prime to $3$). From the future
prefix of length $L$ bits after stage $d$ (with affine row $(3^K, C', L)$),
integrality of the terminal driven state is equivalent to
$v \equiv r_L q \pmod{2^L}$ ($r_L = -C' 3^{-K} \bmod 2^L$, odd since the future
begins with an odd bit), which also implies integrality of every intermediate
state because every partial slope numerator is odd. Combine these by CRT into
$v \equiv \rho q \pmod{M}$ where $M := 2^L 3^B$ and $\gcd(\rho, M) = 1$.

*Signed height floor for unit-constrained forms.* We claim that every nonzero
integer pair $(v, q)$ satisfying $v \equiv r_L q \pmod{2^L}$ has
$\max(|v|, |q|) > 2^{n/10}$ for all sufficiently large $n$. Suppose otherwise.
Then $q \ne 0$ (as $2^L \mid v$ with $L \gg n^2$ contradicts $|v| \le 2^{n/10}$).
Put $k := \lfloor n/4 \rfloor$ (so $d < k$ eventually). By (2),
$2^{3 e_k + 4} \mid Y_k$ (even for negative or even $q$). If $Y_k = 0$, then
(1) gives $Y_{k+1} = (13/2 - 2 c^{e_k}) q \ne 0$ (since $2 \cdot 3^{e_k} \ne 13 \cdot 2^{e_k - 1}$),
and (2) gives $2^{3 e_{k+1} + 4} \mid Y_{k+1}$. Hence for $k' \in \{k, k + 1\}$,
$Y_{k'} \ne 0$ satisfies $|Y_{k'}| \ge 2^{3 e_{k'} + 4}$. By (6) based at stage
$d$, $|\delta| P_{k'} \ge |Y_{k'}| - 18 |q| \ge 2^{3 e_{k'} + 4} - 18 \cdot 2^{n/10} > 1$
eventually. Since $P_D / P_{k'} = 2^{\Omega(n^2)}$ uniformly, we obtain
$P_D |\delta| > 18 n K_n |q|$ eventually, forcing $\mathcal{D}_n \ne 0$. Then
(7) and (9) force $\log_2 \max(|v|, |q|) \ge \kappa_p n^2 - O(n)$, contradicting
$\max(|v|, |q|) \le 2^{n/10}$.

*Lattice rounding.* The annihilating lattice
$\Lambda := \{(a, b_0) \in \mathbb{Z}^2 : a \rho + b_0 \equiv 0 \pmod{M}\}$
has determinant $M$, and the quarter-turn $(a, b_0) \mapsto (-b_0, a)$ maps
$\Lambda$ onto $\{(v, q) : v \equiv \rho q \pmod{M}\}$, so its shortest
Euclidean length satisfies $\lambda_1(\Lambda) > 2^{n/10}$. Let $(u_1, u_2)$ be
a Gauss-reduced basis of $\Lambda$; then $\|u_2\|_2 \le 2 M / (\sqrt{3}\,\lambda_1)$.
For the unit-constrained coset $(1, -\rho) + 6 \Lambda$, round the coordinates
of $(R, R) - (1, -\rho)$ in the basis $(6 u_1, 6 u_2)$ with
$R := 1 + 3(\|u_1\|_1 + \|u_2\|_1)$ to the nearest integers. Each coordinate
error is at most $3(\|u_1\|_1 + \|u_2\|_1)$, yielding $(a, b_0) \in \Lambda$
with $a > 0$, $b_0 > 0$, $a \equiv 1 \pmod 6$, $b_0 \equiv -\rho \pmod 6$ (so
$\gcd(a b_0, 6) = 1$), and $a + b_0 \ll M / \lambda_1 \le M 2^{-n/10}$.

*Unrestricted local coefficients.* Take a shortest nonzero vector $w_* = (a, b_0)$
of $\Lambda$. Because $\gcd(\rho, M) = 1$, axis vectors have length $\ge M$,
whereas Minkowski gives $\|w_*\|_2 = O(\sqrt{M})$. If $a b_0 > 0$, orienting
gives $a, b_0 > 0$ with $a + b_0 \ll \sqrt{M}$, and stages $n, \dots, 2 n$
alone give $\frac{1}{2}\log_2 M \ge 3 n^2 - O(n) > \kappa_p n^2$. If
$a b_0 < 0$, its quarter-turn (oriented positively) gives a positive compatible
pair $(v, q)$ (even if $\gcd(v, q)$ is even, driven integrality and the
positive-cone determinant proof hold unchanged), forcing
$\lambda_1(\Lambda) \ge 2^{\kappa_p n^2 - O(n)}$; unshifted Gauss rounding in
$\Lambda$ then produces $a, b_0 > 0$ with $a + b_0 \ll M / \lambda_1 \le M 2^{-\kappa_p n^2 + O(n)}$.

*Full-support representation on all $m$ cuts.* Let $J$ be the $m - 1$ stages
immediately preceding $d$, and put $I := \operatorname{lcm}_{i \in J} I_i$ (coprime
to $6$). Set weights $w_i = 1$ for all $i \in J$ except the first stage $i_0$,
and increase $w_{i_0}$ by at most $5$ until $S := \sum_{i \in J} w_i$ is coprime
to $6$. Define

$$
Z := I S a X_d + b_0 \sum_{i \in J} \frac{I w_i}{I_i}\bigl(2^{l_i} X_{i+1} - a_i X_i\bigr)
= I S (a X_d + b_0 q).
\tag{10}
$$

Clearly $M \mid Z$, the original-source row $I S (a P_d u + (a Q_d + b_0) q)$
has both entries strictly positive, and every cut coefficient is nonzero: the
first cut $X_{i_0}$ has coefficient $-b_0 (I w_{i_0}/I_{i_0}) a_{i_0} < 0$; the
last cut $X_d$ has coefficient $I S a + b_0 (I w_{d-1}/I_{d-1}) 2^{l_{d-1}} > 0$;
and at every interior cut $X_r$, dividing by $b_0$ leaves an even incoming
coefficient $(I w_{r-1}/I_{r-1}) 2^{l_{r-1}}$ minus an odd outgoing coefficient
$(I w_r / I_r) a_r$ (since $w_r = 1$ and $\gcd(I a_r, 2) = 1$), which is odd and
hence nonzero. Finally, $\log_2(I S) = O(d^2)$ and $\log_2(P_d + Q_d) = O(d^2)$,
yielding $\log_2(M/G) \ge n/10 - O(d^2 + 1)$ in the unit-constrained case and
$\log_2(M/G) \ge \kappa_p n^2 - O(n)$ in the unrestricted case.

---

## Proof of (c): Two-cut growth, Sturmian phases, and exact lattice cone

### Part (c1): Two-cut fast-growth exclusion

For any depth sequence $e_i \ge 4$ ($i \ge 4$), the one-stage inverse (2) gives
$v_2(Y_i) \ge \min(3 e_i + 4, 4 e_i + 2) = 3 e_i + 4$ for every $i$, while the
forward law (1) gives $Y_i \equiv (13/2) q \pmod{3^{e_{i-1}}}$ for $i \ge 5$
(since $3^{3 e_{i-1} + 1}$ divides $a_{i-1}$ and $3^{e_{i-1}}$ divides
$2 c^{e_{i-1}}$ in $\mathbb{Z}_{(3)}$). Therefore the two-cut difference
$Z_i := X_{i+1} - X_i = Y_{i+1} - Y_i$ satisfies

$$
M_i := 2^{3 \min(e_i, e_{i+1}) + 4} 3^{\min(e_{i-1}, e_i)} \mid Z_i.
$$

Because $P_{i+1} = S_i P_i > 3 P_i$ and
$Q_{i+1} = S_i Q_i + I_i / 2^{l_i} > 3 Q_i$ (even if $Q_4 = 0$, $Q_5 > 0$), both
original-source entries of $Z_i = (P_{i+1} - P_i) u + (Q_{i+1} - Q_i) q$ are
strictly positive. Using $Q_t / P_t < 11$ uniformly for all $e_j \ge 4$ and
$P_{i+1} = h^{-(i - 3)} b^{\sum_{j=4}^i e_j} \le b^{\sum_{j=4}^i e_j}$, we get
$\log_2 G_i \le \alpha \sum_{j=4}^i e_j + O(1)$. Thus

$$
\log_2 \frac{M_i}{G_i}
\ge 3 \min(e_i, e_{i+1}) + (\log_2 3)\min(e_{i-1}, e_i) - \alpha \sum_{j=4}^{i} e_j - O(1).
$$

Whenever the supremum over $i \ge 5$ is $+\infty$, no fixed positive
odd-denominator rational follower exists (as $M_i \le Z_i \le H G_i$). For
doubling $e_i = 2^i$ (with any fixed finite reindexing),
$\sum_{j=4}^i e_j < 2 e_i$ and $\min(e_{i-1}, e_i) = e_i / 2$, giving slope
$\ge 3 + (\log_2 3)/2 - 2\alpha = 2.282706246033... > 0$ times $e_i$. For iterated
squaring $e_i = 2^{2^i}$, $\sum_{j=4}^i e_j = (1 + o(1)) e_i$, giving
$(3 - \alpha - o(1)) e_i \to +\infty$.

### Part (c2): Golden-rotation Sturmian phases

Fix $\eta := (\sqrt{5} - 1)/2$ and
$e_j(\phi) := j + \lfloor (j + 1)\eta + \phi \rfloor - \lfloor j \eta + \phi \rfloor$
for $\phi \in [0, 1)$.

**1. Almost-every phase.**
For dyadic $J \ge 8$, put $d := 4 + \lfloor (\log_2 J)^{1/3} \rfloor$, take all
stages $4, \dots, d - 1$ for $B$, and take the $J$ complete future stages
$d, \dots, d + J - 1$ for $L$. Shifting phase by $d \eta \bmod 1$ preserves
Lebesgue measure. The consecutive partial sums of
$\epsilon_{d + r} = \lfloor (r + 1)\eta + \psi \rfloor - \lfloor r \eta + \psi \rfloor$
for $0 \le r < J - 1$ determine the relative floors
$\lfloor r \eta + \psi \rfloor - \lfloor \psi \rfloor$ for $1 \le r \le J - 1$,
which locate $\psi$ inside a single subinterval of the circle partition by
$\{0, -\eta, \dots, -(J - 1)\eta\} \bmod 1$. Let $a/b$ be the Fibonacci
convergent to $\eta$ with largest denominator $b \le J - 1$; since consecutive
Fibonacci numbers obey $F_{m+1} \le 2 F_m$, we have $b \ge (J - 1)/2$ and
$|\eta - a/b| < 1/b^2$. Thus the $b$ points $\{-r \eta \bmod 1 : 0 \le r < b\}$
each lie within circle distance $1/b$ of a distinct grid point $j/b$, forcing
every partition gap to have length at most $3/b = O(1/J)$.

Fix $0 < \gamma < 1/2$ and $H := \lfloor J^\gamma \rfloor$. Suppose a nonzero
integer pair $(v, q)$ with $\max(|v|, |q|) \le H$ satisfies the local future
binary congruence $v \equiv r_L q \pmod{2^L}$ at stage $d$. Then $q \ne 0$
(since $L > J^2/2$). Writing $(v, q) = 2^\ell (v', q')$ with $2^\ell \le H$,
removing $2^\ell$ loses at most $\ell \le \log_2 H = O(\log J)$ bits of the
$L$-bit congruence, strictly fewer than the length $4(d + J - 1) + 3 \ge 4 J$
of the last stage $d + J - 1$. Because the future starts with an odd bit, $r_L$
is odd, so both $v'$ and $q'$ are odd. Two distinct depth choices
$e_t \in \{t, t + 1\}$ disagree before the shorter stage ends (`110` has a zero
where the spike `1` of the shorter stage sits), so the reduced odd pair
$(v', q')$ can follow at most one of the length-$(J - 1)$ depth words on stages
$d, \dots, d + J - 2$. By the partition-gap bound, each pair $(v, q)$ removes a
phase set of measure $O(1/J)$. Summing over all $O(H^2)$ pairs gives total
exceptional measure $O(H^2 / J) = O(J^{2\gamma - 1})$, which is summable over
dyadic $J$. By Borel–Cantelli, outside a Lebesgue-null set, every nonzero
signed binary-compatible pair at stage $d$ has height $> J^\gamma$ eventually.
Applying the coset rounding and full-support representation (10) of Clause (b2)
at cost $2^{O(d^2)} = J^{o(1)}$ gives gain $\ge J^{\gamma - o(1)}$ eventually;
intersecting over a countable sequence $\gamma_r \uparrow 1/2$ yields gain
$\ge J^{1/2 - \varepsilon}$ for every $\varepsilon > 0$ simultaneously,
excluding any fixed positive rational follower.

**2. Explicit computable phase $\phi_*$.**
Initialize $I_0 := [1/4, 3/4]$ and $J_0 := 4$. Given a closed interval
$I_{r - 1}$ of positive rational length and dyadic $J_{r - 1}$, search over
dyadic $J = 2 J_{r - 1}, 4 J_{r - 1}, \dots$ for the least $J$ admitting a
closed $J^{-3}$-grid cell $[i / J^3, (i + 1)/J^3]$ strictly contained in the
interior of $I_{r - 1}$ on which: (a) $\lfloor t \eta + \phi \rfloor$ is
constant on the closed cell for all $4 \le t \le d + J$ (tested exactly via
integer square roots $\lfloor (t m \sqrt{5} - t m + 2 a)/(2 m) \rfloor$ at both
endpoints $a/m$), and (b) no nonzero integer pair $(v, q)$ with
$\max(|v|, |q|) \le \lfloor J^{1/4} \rfloor$ satisfies
$v \equiv r_L q \pmod{2^L}$ at stage $d$. Set $I_r$ to the leftmost such cell
and $J_r := J$. At every step $r$, the bad-height phase set has measure
$O((J^{1/4})^2 / J) = O(J^{-1/2})$ by Step 1, while cells touching any of the
$d + J - 3$ floor discontinuities or the two endpoints of $I_{r-1}$ have total
measure $O((J + d)/J^3)$. For sufficiently large dyadic $J$, the sum falls
strictly below $|I_{r - 1}| > 0$, guaranteeing termination at every $r$. Since
$|I_r| = J_r^{-3} \to 0$, $\bigcap_{r \ge 0} I_r = \{\phi_*\}$ defines a single
computable phase $\phi_* \in (1/4, 3/4)$ whose selected scales $J_r$ satisfy
$\lambda_1 > J_r^{1/4}$, giving positive full-support gain $J_r^{1/4 - o(1)}$
by (10) and excluding every fixed positive rational follower.

**3. Countability for arbitrary irrational slope.**
For any irrational slope $\eta' \in (0, 1)$, if $\phi_1 \not\equiv \phi_2 \pmod 1$,
density of $\{j \eta' \bmod 1 : j \ge 4\}$ produces an index $j$ where the
relative floor jumps differ, yielding different prefix-incompatible depth
words. Since each positive odd-denominator rational determines a unique parity
itinerary and there are only countably many rationals, at most countably many
phases mod $1$ can have a positive rational follower.

### Part (c3): Exact closed-cone lattice optimum and two-cut converse

Let $t_1 < \dots < t_m = T$ be fixed physical cuts with affine rows
$2^{t_i} X_{t_i} = 3^{K_i} u + C_i q$, and let
$L_0 := \sum_{i=1}^m \mathbb{Z}\, 2^{T - t_i}(3^{K_i}, C_i) \subseteq \mathbb{Z}^2$.
A cut combination produces a row $(a, z) \in L_0$ representing
$2^{-T}(a u + z q)$ of affine price $(|a| + |z|)/2^T$.

**1. Exact admissible lattice $L$.**
Let $r_N \bmod 2^N$ be the binary residue of a prescribed $N$-bit cylinder
($N \ge T$), and $M = 2^A 3^B$ ($A, B \ge 0$). Every follower $(u, q)$ in the
cylinder has $u = r_N q + 2^N k$ ($k \in \mathbb{Z}$), giving
$a u + z q = (a r_N + z) q + 2^N a k$. Sufficiency of the four lattice
conditions
$(a, z) \in L_0$, $3^B \mid a, z$, $2^{T+A} \mid a r_N + z$, and
$2^{T+A} \mid 2^N a$ for $M \mid 2^{-T}(a u + z q)$ is immediate (and
$2^{T+A} \mid 2^N a$ is automatic when $N \ge T + A$). Conversely, for
necessity on the $q = 1$ layer: testing $u_0 = r_N + 2^N m_0 > 0$ and
$u_1 = u_0 + 2^N$ forces $2^{T+A} 3^B \mid (a u_1 + z) - (a u_0 + z) = 2^N a$,
so $3^B \mid a$ (as $\gcd(2^N, 3) = 1$) and $2^{T+A} \mid 2^N a$; substituting
back at $u_0$ then forces $3^B \mid z$ and $2^{T+A} \mid a r_N + z$.

**2. Exact positive-cone minimum.**
Assume $\operatorname{rank} L = 2$ (which holds whenever $L_0$ has rank $2$,
i.e., the relative intercept $C_i / 3^{K_i}$ changes between two cuts). Change
to unimodular coordinates $(s, x) := (a + z, a)$ (determinant $-1$) and put $L$
in Hermite normal form $\mathbb{Z}(g, v) + \mathbb{Z}(0, h)$ with $g, h > 0$
and $0 \le v < h$. A row $(a, z)$ is strictly positive on every strictly
positive source $(u, q) \in \mathbb{Z}_{>0}^2$ if and only if $a \ge 0$,
$z \ge 0$, and $s = a + z > 0$, i.e., $s = g k$ for some integer $k \ge 1$ and
$x \in (k v + h \mathbb{Z}) \cap [0, g k]$. Since $0 \le (k v \bmod h) < h$,
the coset $k v + h \mathbb{Z}$ meets $[0, g k]$ if and only if
$(k v \bmod h) \le g k$. Hence the least positive $s$ is $g k_*$ where
$k_* := \min\{k \ge 1 : (k v \bmod h) \le g k\}$ (equivalently, the least
denominator of a rational in $[(v - g)/h, v/h]$), giving exact least affine
price $G_+ = g k_* / 2^T$ and exact best gain $\mathcal{R}_+ = 2^T M / (g k_*)$.

**3. Exact two-cut converse.**
Fix two rank-two cuts $t_1 < t_2 = T$ in an infinite tape, allowing arbitrary
signed integer cut coefficients and unbounded binary precision $N$ (with
$B = 0$ and $A = N - T$). If a fixed positive odd-denominator rational $u/q$ of
height $H = \max(u, q)$ follows the tape, every uniformly positive certificate
satisfies $M \le a u + z q \le H G$, so $\mathcal{R}_+ \le H$ is uniformly
bounded. Conversely, suppose no fixed positive odd-denominator rational follows
the tape. Set $D_N := \{(a, z) \in \mathbb{Z}^2 : a r_N + z \equiv 0 \pmod{2^N}\}$,
a lattice of determinant $2^N$ for every residue $r_N$. Let $w_N = (a_N, z_N)$ be
a shortest nonzero Euclidean vector of $D_N$, so $\|w_N\|_2 = O(2^{N/2})$.

- If $a_N z_N \ge 0$ (same sign, including axes), orienting $\pm w_N$ into the
  nonnegative quadrant yields a positive row of one-norm $O(2^{N/2})$, hence
  gain $\gg 2^{N/2}$ in $D_N$.
- If $a_N z_N < 0$ (opposite signs), the quarter-turn $(-z_N, a_N)$ (oriented
  positively) gives a strictly positive integer pair $(u_N, q_N)$ satisfying
  $u_N \equiv r_N q_N \pmod{2^N}$. We claim $\lambda_1(D_N) \to \infty$: if a
  subsequence had bounded height, some fixed positive pair $(u_*, q_*)$ would
  recur for arbitrarily large $N$, satisfying $u_* \equiv r_N q_* \pmod{2^N}$
  for all $N$. Dividing by $2^\ell = \gcd(2^\infty, u_*, q_*)$ loses only
  $\ell$ bits and leaves $u' \equiv r_N q' \pmod{2^{N - \ell}}$ for all
  $N > \ell$; since $q'$ must be odd (otherwise $u'$ would also be even),
  $u'/q'$ would be a fixed positive odd-denominator rational follower,
  contradiction. Thus $\lambda_1(D_N) \to \infty$ along all opposite-sign
  indices, and Gauss rounding in $D_N$ (as in Clause (b2), without a coset
  shift) yields a positive row in $D_N$ of gain $\gg \lambda_1(D_N) \to \infty$.

Because the two fixed cuts have rank $2$, $L_0$ has finite index $I_0$ in
$\mathbb{Z}^2$, so $I_0 \mathbb{Z}^2 \subseteq L_0$. Multiplying each positive
row in $D_N$ by the fixed integer $I_0$ lands in $L_0$ and alters the gain
$2^{N - T} / ((|a| + |z|)/2^T)$ by at most the fixed factor $I_0$, proving
$\mathcal{R}_+ \to \infty$. $\blacksquare$
