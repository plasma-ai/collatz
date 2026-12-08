---
name: theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_proof
desc: |
  Proof of L13685: effective L13511/L13512/L13521 chain and game-rate
  bounds, first all-window gap floor at entrance C = 2 via (2*rho+1)-term
  L13677(b) Effective Evertse Theorem 2, disjoint-starts octave cascade
  for super-logarithmic all-orbit gap counts, and sharp L13534/(MG_2)/(G2)
  scaling obstructions.
tags: []
sources: []
created: 2026-12-08T05:15:00Z
updated: 2026-12-08T05:15:00Z
---

# theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_proof

[[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_index|..]]

***

This page proves
[[theory/spine_potential/L13685_effective_evertse_floors_and_superlog_gap_count/_index|L13685]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]].
Effective Evertse Theorem 2 and Corollary 1 (`L_eff(n, S_0, eps)`) are
imported from
[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]]
Clause (b), where for $S = \{\infty\} \cup S_0$ and
$t' = \max(0, \lceil 1/\varepsilon \rceil - 1)$,
$L_{\mathrm{eff}}(0, S_0, \varepsilon) = 0$ and
$L_{\mathrm{eff}}(n, S_0, \varepsilon) = 2 n |S| B(n + 1, n + 2, 1, t')(1 + \sum_{p \in S_0} \log p)$
for $n \ge 1$.

Throughout, let $\alpha = \log_2 3$, $\delta = \alpha - 1 = \log_2(3/2)$,
$\alpha_+ = 485/306 > \alpha$, $\delta_+ = 179/306 > \delta$, and
$b(n) = \lfloor \log_2 n \rfloor + 1$. Note the elementary orbit
bit-length bound: since $T(x) \le (3x + 1)/2$ for all $x \ge 1$,
$T(x) + 1 \le \frac{3}{2}(x + 1)$, so by induction
$T^s(n) + 1 \le (3/2)^s (n + 1)$ and hence
$b(T^s(n)) \le b(n) + \delta s + 1 \le b(n) + \delta_+ s + 1$ for every
$n \ge 1$ and $s \ge 0$.

## 1. Proof of Clause (a) (effective and quantitative-rate `L13511`, `L13512`, and `L13521`)

### 1.1 Clause (a1): Effective `L13511(a)` chain lemma

In `L13511/_proof.md` §2, Lemma 2.1 consumes Evertse Corollary 1 only
for $2 \le m \le R + 2$, prime set $S_0$, and exponent $1 - \theta$.
Substituting `L13677` Clause (b) yields
$\ln(\kappa_{m, S_0, 1 - \theta}^{-1}) \le L_{\mathrm{eff}}(R, S_0, \theta)$
uniformly over $2 \le m \le R + 2$, making display (2.5) of `L13511`
explicit for large starts $x_0 > h$ with the strictly increasing
constant

$$
C_{\mathrm{large}}(R) := \frac{L_{\mathrm{eff}}(R, S_0, \theta) + R \ln D + \theta \ln 2}{\ln q - \theta \ln b}.
$$

For small starts $x_0 \le h$ (vacuous when $h < 1$; put
$h_+ := \max(h, 1)$), any initial run of $s$ free ($d_i = 0$) steps
satisfies $q^s \mid x_0$, so $s \le \log_q h_+$, during which the
state grows to at most
$x_s \le x_0 (b/q)^s \le h_+ (b/q)^{\log_q h_+} = h_+^{\log_q b}$.
Therefore either the chain crosses $> h$ at step $s$ (entering the
large-start regime with $x_s + 2 \le (b + D + 2) h_+^{\log_q b}$), or
its first nonzero defect occurs at step $s$ with
$x_{s+1} + 2 \le b h_+^{\log_q b} + D + 2 \le (b + D + 2) h_+^{\log_q b}$
and at most $R - 1$ defects remaining. Setting

$$
A_0 := \log_q h_+ + 1 + (1 + \eta)\bigl((\log_q b)\log_q h_+ + \log_q(b + D + 2)\bigr),
$$

induction on $R \ge 0$ gives
$C_{\mathrm{chain}}(R) \le \max(C_{\mathrm{large}}(R), C_{\mathrm{chain}}(R - 1)) + A_0 \le C_{\mathrm{large}}(R) + (R + 1) A_0$,
establishing Clause (a1).

### 1.2 Clause (a2): Effective `L13521` low-depth stretch defect bound

Specializing Clause (a1) to $q = 8$, $\mathcal{P} = \{9\}$,
$D = 54 k 4^k + 1$, $S_0 = \{2, 3\}$, and $R = k$ and substituting
verbatim into `L13521` ($z_0 = 3^{k_1}(x_0 + 5)$) gives the explicit
constant
$C_{\mathrm{L13521}}(k, \eta) = (1 + \eta)(k + 1)\log_2 3 + 3 C_{\mathrm{chain}}(8, \{9\}, 54 k 4^k + 1, k, \eta) + 2 k$.

### 1.3 Clause (a3): Quantitative super-logarithmic upgrade of `L13512` and `L13511`

By `L13511` Proposition 3.1 (`q = 8`, $\mathcal{P} = \{9, 27, 81\}$,
$D = 44$, $\eta = 1$, $\rho = 1 + 2\frac{\ln(81/8)}{\ln 8} = 3.22656...$,
$\theta = \frac{3\ln 2}{3\ln 2 + 8\ln 3} = 0.19133...$, $t' = 5$), for
every integer $R \ge 1$ and $k \ge 0$,

$$
\ln\ln(M_k + 2) \le \frac{\ln \rho}{R} k + \ln \rho + \ln\!\left(\ln 3 + \frac{C_{\mathrm{chain}}(8, \{9, 27, 81\}, 44, R, 1)\ln(81/8)}{\rho - 1}\right).
$$

From `L13677` Clause (b),
$\log_2 C_{\mathrm{chain}}(R) = E(R + 1, R + 2, 1, 5) + O(\log R)$,
where
$\log_2 E(R + 1, R + 2, 1, 5) = (3 R + 73)\log_2(32 R + 64) + 36.5098...$.
Thus the additive logarithmic term is at most
$(\ln 2) E(R + 1, R + 2, 1, 5) + O(\log R) = 2^{(3 R + 73)\log_2(32 R + 64) + O(1)}$.
Choosing $R := \lfloor \frac{\ln k}{4 \ln\ln k} \rfloor$ for
$k \ge k_0$ ensures
$(3 R + 73)\log_2(32 R + 64) + 40 < \frac{7}{8}\log_2 k$
(verified in `evidence/main.py` at $\ln k = 10^5, 10^6, 10^9, 10^{12}$),
so the additive term is at most $k^{7/8} < 0.1 \frac{\ln \rho}{R} k$.
Because $1.1 \cdot 4 = 4.4 < 5$, this yields

$$
\ln\ln(M_k + 2) \le \frac{1.1 \ln \rho}{R} k + \ln \rho \le (5 \ln \rho) \frac{k \ln\ln k}{\ln k} \qquad (\forall k \ge k_0).
$$

Substituting into `L13512/_proof.md` §4 (with $s = 3\lfloor t/3 \rfloor$
and $k = E_s(n) + \lceil \log_{10}(n + 1) \rceil$) gives
$t \le 2 + (\ln M_k + k \ln 3)/\ln(3/2)$, hence
$\ln t \le \ln\ln(M_k + 2) + O(1) \le (5.5 \ln \rho)\frac{k \ln\ln k}{\ln k}$
for $k \ge k_1$. Inverting yields
$k \ge \frac{1}{6 \ln \rho}\frac{(\ln t)(\ln\ln t)}{\ln\ln\ln t}$ for
$t \ge t_0$, proving the quantitative `L13512(b)` floor. The same
choice $R = \lfloor \frac{\ln(\mathrm{DC})}{4 \ln\ln(\mathrm{DC})} \rfloor$
in `L13511` Theorems 4.1 and 5.1 yields the corresponding quantitative
digit-change and Fourier-decay rates for rational-ratio Bernoulli
convolutions.

## 2. Proof of Clause (b) (first all-window gap floor at $C = 2$ and super-logarithmic all-orbit gap count)

### 2.1 Step 1: Exact $(2\rho + 1)$-term gap identity and integer gap-multiplier bound

Put $x_t = T^t(a)$, $o(t)$ the count of odd terms among
$x_0, \dots, x_{t-1}$, and $B_t := 2^t 3^{-o(t)}(x_t + 1)$. An odd
step preserves $B_t$; an even step adds $2^t 3^{-o(t)}$. Hence a
maximal gap $[s, s + g)$ adds $(2^{s+g} - 2^s) 3^{-o(s)}$, giving for
every $0 \le n \le N$ the exact identity

$$
2^n (x_n + 1) = 3^{o(n)}(a + 1) + \sum_{\text{gaps } [s, s+g) \subset [0, n)} \bigl(2^{s+g} - 2^s\bigr) 3^{o(n) - o(s)}. \tag{1}
$$

At the start $s$ of any gap $[s, s + g)$ of a positive integer orbit,
$2^g \mid x_s$ and $x_s \ge 1$ force $x_s \ge 2^g$, so

$$
\frac{B_{s+g}}{B_s} = 1 + \frac{2^g - 1}{x_s + 1} < 2.
$$

Inducting over at most $\rho := \rho_N(a)$ gaps yields
$B_t \le 2^\rho (a + 1)$ for all $0 \le t \le N$.

(Positive integrality $a \in \mathbb{Z}_{\ge 1}$ is consumed at two
distinct sites: here in Step 1, where small-denominator rationals such
as $4/7 \to 2/7 \to 1/7$ break $B_{s+g}/B_s < 2$ with multiplier
$32/11 > 2$; and in Step 3 below, where larger rational cycles such as
$1^{41} 0^{24}$ with $x_{\mathrm{rat}} = (3^{41}-2^{41})/(2^{65}-3^{41}) = 86.74... > 1$
have gap multiplier $1.0115... < 2$ but are cleared by denominator
integrality $Q = 1$, which keeps every gap summand a pure
$\{2, 3\}$-unit $[X_i]_{\{2,3\}} = 1$.)

### 2.2 Step 2: Cutting at the first small gap start

Suppose for contradiction that
$\rho < \frac{1}{7}\frac{\log_2\log_2 N}{\log_2\log_2\log_2 N}$ (so in
particular $\rho \le (\log_2 N)/100$). Let $n \le N$ be the smallest
position at which a gap starts with $x_n \le (\rho + 1) 2^\rho$, or
$n := N$ if no such gap exists. If $n < N$, put
$l_0 := \log_2(x_n + 1) \le \rho + \log_2(\rho + 2) \le 2\rho + 1$.
From $n$ onward there are at most $\rho + 1$ gaps and $\rho + 1$ runs.
Each gap reduces $\log_2(x + 1)$ and has length $< \log_2(x + 1)$;
each odd run of length $j \le \log_2(x + 1)$ multiplies $x + 1$ by
$(3/2)^j$, raising $\log_2(x + 1)$ by at most a factor $\alpha < 2$.
Inductively, the $r$-th block pair after $n$ begins with
$\log_2(x + 1) \le \alpha^r l_0$, so

$$
0 \le N - n \le 2 l_0 \sum_{r=0}^{\rho} \alpha^r = 2 l_0 \frac{\alpha^{\rho + 1} - 1}{\alpha - 1} \le 4(2\rho + 1) 2^{\rho + 1}. \tag{2}
$$

If $n = 0$, then (2) gives $N \le 4(2\rho + 1) 2^{\rho + 1}$,
impossible for $\rho < (\log_2 N)/100$ and $N \ge 2^{100}$. Hence
$n \ge 1$.

### 2.3 Step 3: Direct $(2\rho + 1)$-term application of `L13677(b)`

Consider the at most $2\rho + 1$ summands on the right-hand side of
(1): $X_0 := 3^{o(n)}(a + 1)$ and, for each gap $[s, s + g)$ before
$n$, the two pure $\{2, 3\}$-unit terms $+2^{s+g} 3^{o(n) - o(s)}$ and
$-2^s 3^{o(n) - o(s)}$. For every negative summand,

$$
\frac{2^s 3^{o(n) - o(s)}}{3^{o(n)}(a + 1)} = \frac{B_s}{(a + 1)(x_s + 1)} \le \frac{2^\rho}{x_s + 1} < \frac{1}{\rho + 1}
$$

by definition of $n$. Since there are at most $\rho$ negative
summands, every subsum containing $X_0$ is strictly positive. Deleting
a maximal vanishing subsum among the gap terms leaves $m \le 2\rho + 1$
nonzero integers $X_0, \dots, X_{m-1}$ with no nonempty vanishing
subsum and sum $2^n (x_n + 1)$.

Apply `L13677` Clause (b) (Effective Evertse Theorem 2) with
$S_0 = \{2, 3\}$, $T = \{2\}$, and $\varepsilon = 1/16$ ($t' = 15$):

- $[X_0]_{\{2,3\}} \le (a + 1) 2^{-v_2(a + 1)} = (a + 1)|X_0|_2 \le (a + 1)\|X\|_2$;
- $[X_i]_{\{2,3\}} = 1$ for every $i \ge 1$;
- $|X_0 + \dots + X_{m-1}|_2 = |2^n(x_n + 1)|_2 \le 2^{-n}$;
- $|X_i| \le 3^{o(n)} B_s \le 3^N 2^\rho (a + 1) \le 2^{3 N}$ (using $b(a) \le N/2$ and $N \ge 4$).

Cancelling $\|X\|_2 > 0$ gives
$2^{-n}(a + 1) \ge \exp(-L_{\mathrm{eff}}(2\rho, \{2, 3\}, 1/16)) \cdot 2^{-(3/16)N}$.
Taking $\log_2$, using $\log_2(a + 1) \le b(a) \le N/2$, and adding
(2) yields

$$
N = n + (N - n) \le \frac{1}{2} N + \frac{3}{16} N + 4(2\rho + 1) 2^{\rho + 1} + \frac{12 \rho (1 + \log 6)}{\ln 2} B(2\rho + 1, 2\rho + 2, 1, 15). \tag{3}
$$

Since $\log_2\log_2 B(2\rho + 1, 2\rho + 2, 1, 15) = (6\rho + 73)\log_2(64\rho + 64) + 31 + 7\log_2 6$
(`evidence/main.py`), for $\rho < \frac{1}{7}\frac{\log_2\log_2 N}{\log_2\log_2\log_2 N}$
and $N \ge N_0 = 2^{2^{10^4}}$,
$(6\rho + 73)\log_2(64\rho + 64) + 50 < \frac{6.5}{7}\log_2\log_2 N$,
making the last two terms of (3) strictly less than $\frac{5}{16} N$.
Thus $N < (\frac{1}{2} + \frac{3}{16} + \frac{5}{16}) N = N$,
contradiction. This proves Clause (b1) (and asymptotically
$\frac{1}{6} - o(1)$ from the leading factor $6\rho$). Clause (b2)
follows identically by applying `L13677` Clause (b) to the $k$-block
removal equation with precision $\varepsilon$.

### 2.4 Step 4: Disjoint-starts octave cascade (Clause (b3))

Partition $[U(n), t)$ into pairwise disjoint geometric octaves
$W_j = [s_j, 4 s_j)$ of length $N_j = 3 s_j$ ($s_j = 4^j U(n)$,
$0 \le j < J := \lfloor \log_4(t/U(n)) \rfloor \ge 2$). By the
elementary bit-length bound $b(T^{s_j}(n)) \le b(n) + \delta_+ s_j + 1$
and $s_j \ge 4(2 + b(n))$,

$$
2\bigl(1 + b(T^{s_j}(n))\bigr) \le 2(2 + b(n)) + 2\delta_+ s_j \le \left(\frac{1}{2} + 2\delta_+\right) s_j = \frac{511}{306} s_j < 3 s_j = N_j.
$$

Thus Clause (b1) applies to every octave $W_j$, giving
$\rho(W_j) \ge \frac{1}{7}\frac{\log_2\log_2 N_j}{\log_2\log_2\log_2 N_j}$.
Because $N_j \ge 3 N_0$ has $\log_2\log_2 N_j > 10^4$,
$\rho(W_j) \ge \lceil 10^4 / (7\log_2(10^4)) \rceil = 108$, so
$\rho(W_j) - 1 \ge \frac{106}{107}\rho(W_j)$. Every maximal gap of
$W_j$ after its first starts strictly inside $(s_j, 4 s_j)$ and
therefore lies in a distinct maximal gap of $[0, t)$, giving

$$
\rho_t(n) \ge \sum_{j=0}^{J-1} \bigl(\rho(W_j) - 1\bigr) \ge \sum_{j = \lfloor J/4 \rfloor}^{J-1} \bigl(\rho(W_j) - 1\bigr).
$$

There are
$J - \lfloor J/4 \rfloor \ge \frac{3}{4} J \ge \frac{3}{8}(\log_2 t - \log_2 U(n) - 2)$
terms. Using $t < 4^{J+1} U(n)$ and $j \ge (J - 3)/4$,

$$
\log_2 N_j = 2 j + \log_2 3 + \log_2 U(n) \ge \frac{1}{4}\bigl(2(J + 1) + \log_2 U(n)\bigr) + \frac{3}{4}\log_2 U(n) + \log_2 3 - 2 > \frac{1}{4}\log_2 t
$$

for every $J \ge 2$ (since $\log_2 U(n) \ge 2^{10^4} > 4$). Hence
$\log_2\log_2 N_j > \log_2\log_2 t - 2 \ge \frac{9998}{10000}\log_2\log_2 t$
and $\log_2\log_2\log_2 N_j < \log_2\log_2\log_2 t$, yielding

$$
\rho_t(n) \ge \left(\frac{3}{8} \cdot \frac{106}{749} \cdot \frac{9998}{10000}\right)\bigl(\log_2 t - \log_2 U(n) - 2\bigr)\frac{\log_2\log_2 t}{\log_2\log_2\log_2 t}.
$$

Since $\frac{1}{19} < \frac{3}{8}\cdot\frac{106}{749}\cdot\frac{9998}{10000} = 0.053060... < \frac{1}{18}$
(`evidence/main.py`), Clause (b3) follows with explicit constants.

## 3. Proof of Clause (c) (sharp scaling obstructions)

1. **Clause (c1) (`L13512` vs. `L13534`):** In `L13511` Proposition 3.1,
   any chain bound with $\ln\ln C_{\mathrm{chain}}(R) \ge c R \ln R$
   (forced by `L13653` at $c = 3$) optimizes at
   $R(k) = \Theta((\ln k)/(\ln\ln k))$, capping
   $E_t(n) = \Theta((\ln t)(\ln\ln t)/(\ln\ln\ln t)) \ll (\log_2 t)^2 / 400$
   (`L13534`). Even $\ln\ln C_{\mathrm{chain}}(R) = \sqrt{R}$ caps
   $E_t(n)$ at $\Theta((\ln t)(\ln\ln t)^2) \ll (\ln t)^2$; surpassing
   `L13534` via `L13512` requires $\ln C_{\mathrm{chain}}(R) = o(R)$
   (even farther beyond `L13674`'s `tower 5` and `L13637`'s `tower 3`).
2. **Clause (c2) (trivariate Padé `(MG_2)`):** On the kept band
   ($r \le 15$) of `L13601(c)`, lower-bounding $|p(\theta_1, \theta_2)|$
   above the unkept tail $2^{-N/(\Lambda m)}$ requires precision
   $\varepsilon \le 1/(10 \Lambda m)$, i.e., $t' \ge 10 \Lambda m$.
   Because `L13653`'s `singleBound(15, 16, 1, t')` grows as
   $\exp(C_{15} (t')^6 (\log t')^7)$, maintaining $B_0 < N$ forces
   $m = O((\log_2 N)^{1/6}/(\log_2\log_2 N)^{7/6})$, capping
   Dirichlet-grid alignment ($m = m_0 Q^\rho$) at
   $\rho = O(\log_2\log_2 N)$ (strictly below `(MG_2)`'s
   $\Omega(\log_2 N / \log_2\log_2 N)$ target; `L13637` and `L13674`
   are weaker at `tower 3` in $1/\varepsilon$). Moreover, `L13601(c)(3)`'s
   15-dimensional algebraic Kronecker defect ($A_{(0,0,0)} \equiv 0$)
   is unaffected by Diophantine lower bounds.
3. **Clause (c3) (`(G2)` at entrance 10):** Direct exact `Fraction`
   verification (`evidence/main.py`) shows that
   $x_{\mathrm{rat}} = (3^{41} - 2^{41})/(2^{65} - 3^{41})$ is periodic
   of period $65$ with parity word $1^{41} 0^{24}$ and height
   $\lceil \log_2 H \rceil = 65$, so 11 periods give
   $N = 715 \ge 10(1 + 65) = 660$ with only $\rho = 11$ gaps. Every
   rational-blind proof of `(G2)` at entrance 10 fails on this witness;
   Clause (b) clears it via denominator integrality $Q = 1$, while
   `L13653`'s $(16 r)^{3 r}$ scaling caps the resulting rate at
   $(\log_2\log_2 N)/(\log_2\log_2\log_2 N)$. $\square$
