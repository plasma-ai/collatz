---
name: theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_proof
desc: |
  Zero-import proof of L13769: finite-stopping martingale, 3-block tilting,
  Raney rotation, universal constants (0.37895, 5448.31, 18627.87),
  non-convergence jump > 2^(eta*), exact AP dichotomy and dyadic shells; plus
  base-3 digit basis, 3-adic lookahead lift, O_(a,b)(ord_m(2) log(2 m)) clock
  and dilation (via 2*3^(s-1) <= 2 L), proportional-band padding, mod-5 mirror
  obstruction, and all-moduli quinary transport.
tags: []
sources: []
created: 2026-12-10T07:16:00Z
updated: 2026-12-10T07:16:00Z
---

# theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_proof

[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|..]]

***

This proof is completely self-contained (zero external literature imports). It
shares the critical entropy exponent $\alpha = H_2(\log_3 2) = 1 - \eta^*$ with
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]].

## Proof of (a): Full-horizon ballot counting, non-convergence, and AP dichotomy

Write $p := \log_3 2$, $q_{\mathrm{prob}} := 1 - p$, $\sigma^2 := p(1 - p) = 0.2328573996...$,
$r := (1 - p)/p = 0.5849625007... < 1$, $\alpha := H_2(p) = 0.9499555271883306348...$,
and $\eta^* := 1 - \alpha = 0.0500444728116693651...$.

### Part (a1): Carry-free upper bound, finite-stopping martingale, 3-block tilting, and Raney lower bound

**Step 1 (Terras bijection and uniform carry relaxation).** For any $m \ge 1$
and any odd carry $d \in \{1, -1, 5\}$, the map sending $r \bmod 2^m$ to its
first $m$ shortcut parities $(r \bmod 2, T_d(r) \bmod 2, \dots, T_d^{m-1}(r) \bmod 2)$
is a bijection onto $\{0, 1\}^m$: by induction on $i$, changing $r$ by $2^i$
changes $T_d^i(r)$ by $3^{k_i} \equiv 1 \pmod 2$ without changing the first $i$
parities. On the dyadic shell $n \in [2^m, 2^{m+1})$ ($L(n) = m + 1$), if $n$
is live under $T = T_1$, then every pre-step iterate satisfies $x \ge n$, so
each odd step multiplies by $(3 + 1/x)/2 \le (3 + 1/n)/2$. After $i \le m$
steps with $k_i$ odd steps, $n \le T^i(n) \le 2^{-i}(3 + 1/n)^{k_i} n$, giving
$2^i \le (3 + 1/n)^{k_i}$ and hence for $S_i := k_i - p i$,

$$
S_i \;\ge\; -\frac{k_i \ln(1 + 1/(3 n))}{\ln 3}
\;\ge\; -\frac{m}{3 \cdot 2^m \ln 3}
\;\ge\; -\frac{1}{6 \ln 3} = -0.1517065377... \;>\; -1
$$

for all $m \ge 0$ (since $m / 2^m$ is maximized at $m \in \{1, 2\}$). Thus
every live $n \in [2^m, 2^{m+1})$ injects via its first $m$ parities into the
relaxed ballot set
$\widetilde{V}_m := \{w \in \{0, 1\}^m : S_i(w) \ge -1 \ \forall\, 1 \le i \le m\}$,
giving $V_m \le |\widetilde{V}_m|$.

**Step 2 (One-sided finite-stopping martingale ballot bound).** Let
$X_1, \dots, X_l$ be i.i.d. centered variables taking value $1 - p$ with
probability $p$ and $-p$ with probability $1 - p$ (variance $\sigma^2$,
$|X_j| \le p < 1$). Let $\xi_j \in \{X_j, -X_j\}$ (all same sign), $l \ge 1$,
$a := \sqrt{l}$, and $Y_i := x + \sum_{j=1}^i \xi_j$ for real $x \ge 0$. If
$x \ge a$, then $(x + 1)/\sqrt{l} > 1$ makes the bound below trivial. Assume
$0 \le x < a$, and define the bounded stopping time
$\tau := \inf\{i \ge 0 : Y_i < 0 \text{ or } Y_i \ge a\} \wedge l$. Since
$|\xi_j| < 1$, we have $-1 < Y_\tau < a + 1$ everywhere, so $Y_\tau + 1 > 0$
and $f(Y_\tau) := (Y_\tau + 1)(a + 1 - Y_\tau) > 0$ everywhere. Optional
stopping gives $\mathbb{E}[Y_\tau + 1] = x + 1$, whence Markov's inequality
yields $\mathbb{P}(Y_\tau \ge a) \le (x + 1)/(a + 1)$. Moreover, on
$\{\tau > i\}$,
$\mathbb{E}[f(Y_{i+1}) - f(Y_i) \mid \mathcal{F}_i] = -\mathbb{E}[\xi_{i+1}^2] = -\sigma^2$,
so summing over $0 \le i < l$ yields
$\mathbb{E}[f(Y_\tau)] - f(x) = -\sigma^2 \mathbb{E}[\tau]$. Dropping
$\mathbb{E}[f(Y_\tau)] \ge 0$ gives
$\mathbb{E}[\tau] \le (x + 1)(a + 1 - x)/\sigma^2$ and
$\mathbb{P}(\tau = l) \le \mathbb{E}[\tau]/l$. Because
$a + 1 - x \le a + 1 \le 2\sqrt{l}$, the union bound over
$\{Y_\tau \ge a\} \cup \{\tau = l\}$ proves

$$
\mathbb{P}_x\bigl(Y_i \ge 0 \ \forall\, 0 \le i \le l\bigr)
\;\le\; \frac{x + 1}{a + 1} + \frac{(x + 1)(a + 1 - x)}{l \sigma^2}
\;\le\; C_1 \frac{x + 1}{\sqrt{l}},
\qquad C_1 := 1 + \frac{2}{\sigma^2} = 9.5889475841...
$$

**Step 3 (3-block bridge bound and explicit universal constants).** Fix
$m \ge 3$ and put $l := \lfloor m/3 \rfloor \ge 1$. Then $l \ge m/5$ and
$n_2 := m - 2 l \ge m/3$ (so $l^{-1} n_2^{-1/2} \le 5\sqrt{3}\, m^{-3/2}$), and
the three index blocks $\{1, \dots, l\}$, $\{l + 1, \dots, m - l\}$, and
$\{m - l + 1, \dots, m\}$ are nonempty and pairwise disjoint. Equip
$\{0, 1\}^m$ with the $\operatorname{Bernoulli}(p)^{\otimes m}$ product law
$\mathbb{P}_p$; any word of weight $k$ has probability
$p^k(1 - p)^{m - k} = 2^{-\alpha m} r^{-s}$ where $s := k - p m$. Fix an
integer $k$ with $s \ge -\beta_0$ ($\beta_0 = 0$ for $W_m$; $\beta_0 = 1$ for
$\widetilde{V}_m$). On the event $\{S_i \ge -\beta_0\ \forall i \le m,\; k_m = k\}$:

1. *Block 1:* $\beta_0 + S_i \ge 0$ for $i \le l$, with probability at most
   $C_1 (\beta_0 + 1)/\sqrt{l}$.
2. *Block 3 (reversed):* for $0 \le d \le l$,
   $(s + \beta_0) - (S_m - S_{m - d}) = S_{m - d} + \beta_0 \ge 0$, independent
   of Block 1, with probability at most $C_1 (s + \beta_0 + 1)/\sqrt{l}$.
3. *Block 2:* conditioned on Blocks 1 and 3, attaining total weight $k$ pins a
   single integer value of $\operatorname{Bin}(n_2, p)$. By Robbins's Stirling
   inequality together with Gibbs's inequality $D_{\mathrm{KL}}(k/n \| p) \ge 0$,
   $\max_j \mathbb{P}(\operatorname{Bin}(n, p) = j) \le C_{\mathrm{mode}}/\sqrt{n}$
   for all $n \ge 1$, where exact evaluation on $1 \le n \le 300$ and the
   Robbins tail at $n \ge 301$ certify $C_{\mathrm{mode}} = 0.8329046169...$
   (verified in [evidence/main.py](evidence/main.py)).

Dividing by $2^{-\alpha m} r^{-s}$ and summing over all integer $k$ with
$s = s_0 + j \ge -\beta_0$ ($j \ge 0$, $s_0 \in [-\beta_0, 1 - \beta_0)$):

- For $W_m$ ($\beta_0 = 0$),
  $\sum_{j \ge 0} (s_0 + j + 1) r^{s_0 + j} \le \sum_{j \ge 0}(j + 2) r^j = (2 - r)/(1 - r)^2$,
  yielding
  $W_m \le C_1^2 C_{\mathrm{mode}} \cdot 5\sqrt{3} \cdot \frac{2 - r}{(1 - r)^2}\, 2^{\alpha m} m^{-3/2} = (5448.300640...) 2^{\alpha m} m^{-3/2} \le 5448.31 \cdot 2^{\alpha m} m^{-3/2}$.
- For $V_m \le |\widetilde{V}_m|$ ($\beta_0 = 1$), the Block 1 factor is
  $2 C_1$ and $s_0 \ge -1$ multiplies the geometric sum by $r^{-1}$, yielding
  $V_m \le 2 C_1^2 C_{\mathrm{mode}} \cdot 5\sqrt{3} \cdot \frac{2 - r}{r(1 - r)^2}\, 2^{\alpha m} m^{-3/2} = (18627.862927...) 2^{\alpha m} m^{-3/2} \le 18627.87 \cdot 2^{\alpha m} m^{-3/2}$.

**Step 4 (Raney cyclic rotation lower bound).** For every $m \ge 1$, set
$k := \lceil p m \rceil$. For any binary word $w \in \{0, 1\}^m$ of weight $k$,
its partial sums $\sigma_j := \sum_{u = 1}^j (w_u - p)$ ($0 \le j \le m$) obey
$\sigma_0 = 0 \le k - p m = \sigma_m$. Choosing $j_* \in \{0, \dots, m - 1\}$
minimizing $\sigma_j$, the cyclic rotation $w' = (w_{j_* + 1}, \dots, w_m, w_1, \dots, w_{j_*})$
has all partial sums $\ge 0$, hence $3^{k_u(w')} \ge 2^u$ for every
$1 \le u \le m$. Because each cyclic orbit has size at most $m$,
$W_m \ge m^{-1}\binom{m}{\lceil p m \rceil}$. Writing $k = p m + \delta_m$ with
$0 \le \delta_m < 1$, exact tilting gives
$\binom{m}{k} 2^{-\alpha m} = \binom{m}{k} p^k (1 - p)^{m - k} r^{\delta_m} > r \binom{m}{k} p^k (1 - p)^{m - k}$.
Direct exact evaluation for $1 \le m \le 500$ gives
$m^{3/2} 2^{-\alpha m} m^{-1}\binom{m}{\lceil p m \rceil} \ge 0.3789525... > 0.37895$,
while for $m \ge 501$ Robbins's lower bound with
$m D_{\mathrm{KL}}(k/m \| p) \le [2 m p(1 - p - 1/501)]^{-1}$ and
$u(1 - u) \le 1/4$ certifies the tail constant $\ge 0.4643926... > 0.46439$.
Thus $W_m \ge 0.37895 \cdot 2^{\alpha m} m^{-3/2}$ for all $m \ge 1$.

**Step 5 (Exact $V_m = W_m$ mechanism at $m \in \{16, 24, 32, 48\}$).** At each
$m \in \{16, 24, 32, 48\}$: (i) $\lceil (m + 1) p \rceil = \lceil m p \rceil$,
so $W_{m + 1} = 2 W_m$ and every word counted by $W_m$ automatically satisfies
step $m + 1$ as well, hence $V_m \ge W_m$; (ii) for every $1 \le i \le m$,
setting $k_{\max} = \lceil i p \rceil - 1$, the maximum possible carry term in
$2^i T^i(n) = 3^k n + b_i$ is $b_{\max} = 2^{i - k_{\max}}(3^{k_{\max}} - 2^{k_{\max}})$,
and direct exact integer verification shows
$b_{\max} < (2^i - 3^{k_{\max}}) 2^m$ for all $1 \le i \le m$ (worst ratio
$< 8.75 \times 10^{-3}$ at $m = 16$ down to $< 1.85 \times 10^{-8}$ at $m = 48$),
ruling out any carry-assisted survivor with $3^{k_i} < 2^i$. Hence $V_m = W_m$.

### Part (a2): Proof that no single limiting constant exists

For any $m \ge 1$ satisfying $\lceil (m + 1) p \rceil = \lceil m p \rceil$, let
$k^* = \lceil m p \rceil$. Every word $w \in \{0, 1\}^m$ counted by $W_m$
already has weight $k_m(w) \ge k^* = \lceil (m + 1) p \rceil$, so both $w 0$
and $w 1$ satisfy $3^{k_{m + 1}} \ge 2^{m + 1}$ and belong to $W_{m + 1}$.
Conversely every prefix of length $m$ of a word in $W_{m + 1}$ lies in $W_m$.
Thus $W_{m + 1} = 2 W_m$ identically. Since $p$ is irrational, the fractional
parts $\{m p\}$ are equidistributed in $[0, 1)$, so the condition
$\{m p\} \in (0, 1 - p)$ (equivalently $\lceil (m + 1) p \rceil = \lceil m p \rceil$)
holds on a set of natural density $1 - p = 0.3690702464...$. At every such
$m$,

$$
\frac{(m + 1)^{3/2} 2^{-\alpha(m + 1)} W_{m + 1}}{m^{3/2} 2^{-\alpha m} W_m}
= 2^{1 - \alpha}\left(1 + \frac{1}{m}\right)^{3/2}
> 2^{\eta^*} = 1.0352968376...,
$$

preventing $m^{3/2} 2^{-\alpha m} W_m$ from converging to any finite positive
limit.

### Part (a3): Exact AP dichotomy, prescribed dyadic shells, and mirror shells

Write $q = 2^h v$ with $v$ odd. The first $h$ shortcut parities of
$n \equiv N \pmod q$ are fixed by $N \bmod 2^h$, giving $2^i T^i(n) = 3^{d_i} n + b_i$
for $1 \le i \le h$.

- *Contracting case:* If $3^{d_i} < 2^i$ for some $i \le h$, then any live
  $n \equiv N \pmod q$ must either satisfy $L(n) < i$ (i.e. $n \le 2^{i - 1} - 1$)
  or satisfy $T^i(n) \ge n$, i.e. $(2^i - 3^{d_i}) n \le b_i$. Hence
  $n \le \max(2^{i - 1} - 1, \lfloor b_i/(2^i - 3^{d_i}) \rfloor)$, giving
  $A_{q, N}(X) = O_{q, N}(1)$.
- *Cofinal case:* Suppose $3^{d_i} \ge 2^i$ for all $1 \le i \le h$. The upper
  bound follows by summing $V_m \le C_V^{\mathrm{up}} 2^{\alpha m} m^{-3/2}$
  over $m \le M = \lfloor \log_2 X \rfloor$ (splitting at $M/2$), giving
  $A_{q, N}(X) \le A_{1, 0}(X) \ll X^\alpha / (\log X)^{3/2}$. For the lower
  bound, put $C := \lceil \log_2(2 v) \rceil$ and choose minimal $r \ge 0$ with
  $(3/2)^r \ge 2^C$. For any integer $m \ge 1$, take any good word $w$ of
  length $m$ and weight $\lceil p m \rceil$ from Step 4, form the concatenated
  parity word $u = (\text{forced } h\text{ bits}) \mathbin{+\!\!+} w \mathbin{+\!\!+} 1^r$
  of length $H = h + m + r$, invert Terras's bijection to obtain a unique
  residue $r_2 \bmod 2^H$ (agreeing with $N \bmod 2^h$), and solve
  $n \equiv r_2 \pmod{2^H}$, $n \equiv N \pmod v$ by CRT to obtain a unique
  representative $n \in [v 2^H, 2 v 2^H)$. Because $n < 2 v 2^H \le 2^{H + C}$,
  we have $L(n) \le H + C$. By positivity of the $+1$ carry:
  - for $1 \le i \le h$, $T^i(n) \ge 3^{d_i} 2^{-i} n \ge n$;
  - for $1 \le j \le m$, $T^{h + j}(n) \ge 3^{k_j(w)} 2^{-j} T^h(n) \ge T^h(n) \ge n$;
  - for $1 \le t \le r$, $T^{h + m + t}(n) \ge (3/2)^t T^{h + m}(n) \ge n$,
    reaching $T^H(n) \ge (3/2)^r n \ge 2^C n$;
  - for $1 \le t \le C$, $T^{H + t}(n) \ge 2^{-t} T^H(n) \ge 2^{C - t} n \ge n$.
  Hence every such $n$ is live and lies in $N \bmod q$. Setting
  $m = \lfloor \log_2(X/(2 v)) \rfloor - h - r$ places all $\ge m^{-1}\binom{m}{\lceil p m \rceil}$
  distinct constructed starts in $[1, X]$, proving
  $A_{q, N}(X) \gg_{q, N} X^\alpha / (\log X)^{3/2}$.
- *Prescribed dyadic shells and sparse affine parents:* For a target dyadic
  shell $[2^s, 2^{s+1})$, set $d_v := \lceil \log_2 v \rceil$, $b := d_v + 1$,
  $D := s - d_v$, and $\ell := D - h - 2 b$ (for $s$ large enough that
  $\ell \ge 1$). Then $v 2^D \le 2^s$ ensures every CRT class modulo $v 2^D$
  has a representative in $[2^s, 2^{s+1})$, the horizon is $s + 1 = D + b$,
  and appending $2 b$ odd buffer letters yields $(3/2)^{2 b} = (9/4)^b > 2^b$,
  covering all $b$ remaining tail steps and yielding
  $\gg_{q, N} 2^{\alpha s} s^{-3/2}$ live integers in $N \bmod q \cap [2^s, 2^{s+1})$.
  For sparse affine parent cylinders $C + D t$ ($D > 0$), generalized CRT
  intersects $C + D t$ with any cofinal class $N \bmod q$ into a finite union
  of arithmetic progressions of modulus $\operatorname{lcm}(D, q)$ (each
  injective in $t$).
- *Mirror shells ($d \in \{-1, 5\}$):* For $d = -1$, $T_{-1}(x) \le 3 x/2$
  directly implies $3^{k_i} \ge 2^i$ on every live start, so $V_m^{(-1)} \le W_m$.
  For $d = 5$ and $n \in [2^m, 2^{m+1})$, liveness gives
  $2^i \le (3 + 5/n)^{k_i}$, so $S_i \ge -5 m/(3 \cdot 2^m \ln 3) > -1$ for all
  $m \ge 1$; prepending three `1`s adds $3(1 - p) = 1.1072107... > 1$,
  injecting all live words into $W_{m + 3}$ and proving
  $V_m^{(5)} \le W_{m + 3} \ll 2^{\alpha m} m^{-3/2}$. For the AP lower bound
  on $d = 5$, positive carry only increases iterates over the multiplicative
  bound; on $d = -1$, inserting one extra odd step immediately after the
  passing forced $h$-prefix creates a fixed multiplicative buffer $> 1$ that
  absorbs the product loss $(1 - 1/(3 n))^m = 1 - o(1)$ across the good middle
  word (with a slightly longer fixed final odd buffer covering the tail).

## Proof of (b): Quantitative all-moduli bounded-dilation physical transport

### Part (b1): Base-$3$ power-of-$2$ digit basis, $3$-adic lookahead lift, and explicit $T_*$

Let $d \in \{1, -1, 5\}$, $B = 2^a 3^b m$ with $\gcd(m, 6) = 1$ and
$\gcd(B, d) = 1$, and let $R \in [1, B]$ represent $A \bmod B$, with
$u = T_d^a(R) \ge 1$ and $w \in [0, a]$ odd steps in the $a$-step prefix from
$R$. Put $\ell = \operatorname{ord}_m(2)$ ($\ell = 1$ at $m = 1$),
$L = \operatorname{lcm}(\ell, 2 \cdot 3^{\max(0, b + w - 1)})$,
$s = 1 + v_3(L) \ge \max(1, b + w)$, and $I = \lfloor \log_2(2 u + 2) \rfloor + 1 \ge 3$.

**Step 1 (Ternary digit basis $\mathcal{D} = \{1, 2, 4, 8, 16, 32\}$).** Direct
finite exhaustion over $6^3 = 216$ triples (verified in
[evidence/main.py](evidence/main.py)) shows that every integer $n \in [12, 94]$
coprime to $3$ (all $55$ ternary units in $[l_3, h_3]$) is representable as
$d_0 + 3 d_1 + 9 d_2$ with $d_0, d_1, d_2 \in \mathcal{D}$. Inductively, set
$l_{i + 1} = 3 l_i + 32$ and $h_{i + 1} = 3 h_i + 1$. Because $\mathcal{D}$
contains all six unit classes modulo $9$, for every ternary unit
$n \in [l_{i + 1}, h_{i + 1}]$ there exists a digit $v \in \mathcal{D}$ with
$v \equiv n \pmod 3$ and $v \not\equiv n \pmod 9$; then $(n - v)/3$ is a
ternary unit lying in $[l_i, h_i]$ since $1 \le v \le 32$. The interval width
$W_i := h_i - l_i$ obeys $W_3 = 82$ and $W_{i + 1} = 3 W_i - 31$, giving exact
closed form $W_i = (133 \cdot 3^{i - 3} + 31)/2$. Taking $h \ge 3$ minimal with
$W_h \ge 2 m$, we have $h = O(\log(2 m))$, and for any target residue modulo
$m$ the least representative $n_0 \in [l_h, l_h + m - 1]$ and $n_0 + m \le l_h + 2 m - 1 < h_h$
both lie in $[l_h, h_h]$; since $3 \nmid m$, at least one of $n_0, n_0 + m$ is
a ternary unit. Thus every residue modulo $m$ has a representation
$\sum_{i = 1}^h 3^{i - 1} 2^{t_i}$ with $t_i \in \{0, \dots, 5\}$.

**Step 2 (Exact $3$-adic valuation and initial doubling alignment).** By
induction on $i \ge 0$, $v_3(4^{3^i} - 1) = i + 1$ (since
$(1 + t)^3 - 1 = 3 t + 3 t^2 + t^3$ raises $v_3$ by $1$ when $3 \mid t$), and
raising to a power coprime to $3$ preserves $v_3$. Therefore
$\operatorname{ord}_{3^s}(2) = 2 \cdot 3^{s - 1}$, and since $2 \mid L$ and
$v_3(L) = s - 1$, we obtain $v_3(2^L - 1) = s$ identically. Given any fertile
$x > 0$ ($3 \nmid x$), doubling $x$ some $j \in [I, I + 2 \cdot 3^{s - 1} - 1]$
times produces a unique $j$ with $z_0 := 2^j x \equiv -d \pmod{3^s}$ (using
$3 \nmid x, d$). Because $I \ge 3$, $j \ge 3$, so the final forward step into
$x$ is always even (`prev = 2 x`).

**Step 3 (Formal modular unrolling modulo $m$).** An inverse odd move of gap
$g \ge 1$ sends $z$ to $(2^g z - d)/3$ in $g$ physical shortcuts whenever
$2^g z \equiv d \pmod 3$. Modulo $m$ ($\gcd(m, 6) = 1$) it is always defined.
Plan $s$ preliminary formal gap-$1$ inverse odd moves from $z_0$, reaching
formal residue $v \bmod m$. Represent $(v - 3^h u) d^{-1} \bmod m$ using Step 1
with digit exponents $t_1, \dots, t_h \in \{0, \dots, 5\}$ in increasing
ternary place order. Choose $h$ subsequent gap classes
$g_i \equiv t_{i - 1} - t_i \pmod \ell$ ($t_0 := 0$) followed by
$f := t_h \bmod \ell$ ($0 \le f < \ell$) final doublings. Unrolling these $h$
inverse odd moves and $f$ doublings modulo $m$ gives numerator coefficient
$2^{f + \sum_{i = 1}^h g_i} \equiv 2^{t_h + t_0 - t_h} = 1 \pmod m$ on $v$, and
$i$-th subtracted term
$d \cdot 3^{i - 1} 2^{f + \sum_{j = i + 1}^h g_j} \equiv d \cdot 3^{i - 1} 2^{t_i} \pmod m$,
so the formal endpoint is $3^{-h}(v - d\sum_{i = 1}^h 3^{i - 1} 2^{t_i}) \equiv u \pmod m$
(vacuous when $m = 1$).

**Step 4 ($3$-adic lookahead lift in positive integers).** Lift the $s$
preliminary gaps to the representative of $1 \bmod L$ in $[4, L + 3]$, and lift
each of the $h$ digit gaps (viewed modulo $L$) to its representative in
$[4, L + 3]$. Set terminal target residue
$r_{\mathrm{end}} := 2^{-f} u \bmod 3^s$, and compute required backward
residues modulo $3^s$ via

$$
r_{\mathrm{prev}} := 2^{-g}(3 r_{\mathrm{next}} + d) \bmod 3^s.
$$

Every $r_{\mathrm{prev}}$ is a unit modulo $3$ (even if $3 \mid r_{\mathrm{end}}$,
since no inverse odd move follows the terminal residue). On the first $s$
dummy steps ($g \equiv 1 \pmod L \implies 2^g \equiv 2 \pmod{3^s}$), the
backward map satisfies $r_{\mathrm{prev}} + d \equiv \frac{3}{2}(r_{\mathrm{next}} + d) \pmod{3^s}$,
so $s$ iterations annihilate any difference from $-d$ modulo $3^s$, yielding
initial required residue $r_0 \equiv -d \equiv z_0 \pmod{3^s}$. Now execute the
$s + h$ steps physically on integers: at current unit $z \equiv r_{\mathrm{prev}} \pmod{3^s}$
with base gap $g \in [4, L + 3]$, as $i$ runs over $\{0, 1, 2\}$,
$2^{g + i L} z \equiv 2^g z (1 + i(2^L - 1)) \pmod{3^{s + 1}}$ visits all three
lifts of $3 r_{\mathrm{next}} + d \bmod 3^s$ to modulo $3^{s + 1}$ because
$v_3(2^L - 1) = s$ and $3 \nmid z$. Thus a unique $i \in \{0, 1, 2\}$ makes
$e = g + i L \le 3 L + 3$ yield integer $z' = (2^e z - d)/3 \equiv r_{\mathrm{next}} \pmod{3^s}$.
Since $e \ge 4$ and $d \le 5$, $z' \ge (16 z - 5)/3 > z \ge 1$ is strictly
increasing, positive, and odd, while $L$ is divisible by $\ell$ so the modular
plan modulo $m$ is untouched. Performing $f$ final doublings produces an
integer $y$ with $y \equiv u \pmod{3^s m}$ (hence modulo $3^{b + w} m$ as
$s \ge b + w$) and $y \ge 2^I x > 2 u + 2 > u$.

**Step 5 (Frozen $2^a$-prefix lift, boxed height, multiplicity, and asymptotics).**
Define $n := R + 2^a (y - u) / 3^w$. Since $3^{b + w} m \mid (y - u)$ and
$y > u$, $n$ is a positive integer congruent to $R \equiv A \pmod{2^a 3^b m}$.
By induction on $0 \le i \le a$, two starts differing by $2^a t$ differ after
$i$ shortcuts by $2^{a - i} 3^{w_i} t$ (where $w_i$ counts odd steps in the
prefix), so $n$ shares the exact first $a$ shortcut parities of $R$ and lands
at $T_d^a(n) = u + 3^w (y - u)/3^w = y$. Total shortcuts spent are at most

$$
T_* = I + 2 \cdot 3^{s - 1} - 1 + (s + h)(3 L + 3) + \ell - 1 + a.
$$

On any positive integer $x_{i + 1} \ge 1$, both inverse branches satisfy
$x_i \le 2 x_{i + 1}$ (even branch: $2 x_{i + 1}$; odd branch:
$(2 x_{i + 1} - d)/3 \le (2 x_{i + 1} + 1)/3 \le x_{i + 1} < 2 x_{i + 1}$,
including $x_{i + 1} = 1, d = -1$). Backward induction over $j \le T_*$ gives
$x_i \le 2^{j - i} x \le 2^{T_*} x = D x$ for every intermediate state along
the path. By forward determinism, each ancestor $n$ determines at most
$T_* + 1$ targets $T_d^j(n)$ ($0 \le j \le T_*$). For fixed $a, b$, we have
$L = O_{a, b}(\ell)$, $s = 1 + v_3(L) = O_{a, b}(\log(2 m))$,
$h = O(\log(2 m))$, $I = O_{a, b}(\log(2 m))$, and crucially

$$
2 \cdot 3^{s - 1} = 2 \cdot 3^{v_3(L)} \le 2 L = O_{a, b}(\ell),
$$

because $3^{v_3(L)} \mid L$. Substituting these bounds into $T_*$ proves
$T_*, \log_2 D = O_{a, b}(\operatorname{ord}_m(2)\log(2 m))$. Finally, on
$3x + 5$, $5 \mid T_5(n) \iff 5 \mid n$ for both parities, so no positive path
can join opposite $5$-divisibility classes, showing $5 \nmid B$ is necessary.

### Part (b2): Uniform proportional-band refinement

Fix eligible $(A, B, d)$ and $0 < \lambda < 1$. In the construction of Part
(b1), insert $P t$ additional initial dummy gap-$1$ moves ($t \ge 0$) right
after initial doubling, where $P := L \operatorname{ord}_m(2/3)$
($\operatorname{ord}_1(2/3) := 1$). Modulo $m$, each gap-$1$ inverse move
$z \mapsto (2 z - d)/3$ satisfies $z' + d \equiv \frac{2}{3}(z + d) \pmod m$,
so $P t$ extra dummy moves fix the formal residue $v \bmod m$, leave the digit
plan unchanged, and still initialize the $3$-adic lookahead to $-d \bmod 3^s$.
Moreover, adding $v L$ final doublings ($v \ge 0$) preserves both mod-$m$ and
mod-$3^{b + w}$ congruences (since $\ell \mid L$ and $2 \cdot 3^{b + w - 1} \mid L$).
Write $M_{t, v}$ for the total homogeneous multiplier of the resulting inverse
path from $x$ to $n$ (including the frozen $a$-prefix factor $2^a/3^w$). Since
every $3$-adic lift adds a multiple of $L$ to the shortcut count,
$\log_2 M_{t, v} \bmod L$ shifts by $-P t \log_2 3 \bmod L$, while incrementing
$v$ adds $L$ to $\log_2 M_{t, v}$. Because $\log_2 3$ is irrational, the
rotations $\{-P t \log_2 3 \bmod L : 0 \le t < T_{\mathrm{net}}\}$ form a
finite net of mesh $< \frac{1}{3}\log_2(1/\lambda)$ in $\mathbb{R}/L\mathbb{Z}$.
Fix a closed interior subinterval of $(\log_2 \lambda, 0)$ of length larger
than this mesh. Choosing $C_0(A, B, d, \lambda)$ large enough that
$\log_2(X/x)$ exceeds all $T_{\mathrm{net}}$ base log-multipliers at $v = 0$,
some $0 \le t < T_{\mathrm{net}}$ and bounded $v \ge 0$ (bounded by
$O(\log_2 C_1 / L)$ on $[X/C_1, X/C_0]$) place $\log_2(M_{t, v} x / X)$ inside
that closed interior subinterval. For even $B$,
$n_{\mathrm{new}} = 2^{v L} (2^a / 3^w) z_{\mathrm{old}} + (R - (2^a / 3^w) u)$,
so the finite family of affine paths has uniformly bounded additive error,
producing a relative error $O_{A, B, d, \lambda}(C_1 / X) \to 0$ that is
absorbed by the strict interior margin for all sufficiently large $X$, placing
$n \in (\lambda X, X]$ with bounded clock.

### Part (b3): Independent all-moduli quinary transport

Factor any $B \ge 1$ as $B = 2^a 5^b m$ with $\gcd(m, 10) = 1$ (no condition on
$3 \mid B$ or $5 \mid B$), represent $A \bmod B$ by $R \in [1, B]$, and let
$u = (T^{(5)})^a(R) \ge 1$ with $w$ odd steps. Put
$L = \operatorname{lcm}(\operatorname{ord}_m(2), 4 \cdot 5^{\max(0, b + w - 1)})$,
$s = 1 + v_5(L)$, and $I = \lfloor \log_2(2 u + 2) \rfloor + 1 \ge 3$. Since
$v_5(2^4 - 1) = 1$, lifting the exponent gives $\operatorname{ord}_{5^s}(2) = 4 \cdot 5^{s - 1}$
and $v_5(2^L - 1) = s$. Given any $x > 0$ with $5 \nmid x$, double $x$ some
$j \in [I, I + 4 \cdot 5^{s - 1} - 1]$ times until
$3 \cdot 2^j x \equiv -1 \pmod{5^s}$ (i.e. $2^j x \equiv -1/3 \pmod{5^s}$);
since $I \ge 3$, the final forward step into $x$ is even.

Plan $s$ formal dummy gap-$1$ inverse odd moves $z \mapsto (2 z - 1)/5$ from
$z_0 = 2^j x$, reaching $v \bmod m$. On $\mathbb{Z}/m\mathbb{Z}$, the
permutations $E(y) = 2 y$ and $O(y) = (2 y - 1)/5$ satisfy
$O E O^{-1} E^{-1}(y) = y + 1/5 \pmod m$, so the positive monoid generated by
$E, O$ acts transitively on $\mathbb{Z}/m\mathbb{Z}$; a shortest path from $v$
to $u \bmod m$ has length $\le m - 1$. Grouping each $O$ with its preceding
$E$-run gives $\le m - 1$ gaps plus $f \le m - 1$ trailing doublings. Lift each
of the $s + (\le m - 1)$ gaps to its representative in $[4, L + 3]$, set
$r_{\mathrm{end}} = 2^{-f} u \bmod 5^s$, and compute required backward residues
via $r_{\mathrm{prev}} = 2^{-g}(5 r_{\mathrm{next}} + 1) \bmod 5^s$. On the
$s$ dummy steps ($2^g \equiv 2 \pmod{5^s}$),
$r_{\mathrm{prev}} + 1/3 \equiv \frac{5}{2}(r_{\mathrm{next}} + 1/3) \pmod{5^s}$,
driving the initial required residue to $-1/3 \equiv z_0 \pmod{5^s}$. At every
step, $v_5(2^L - 1) = s$ and $5 \nmid z$ yield a unique $i \in \{0, 1, 2, 3, 4\}$
with $e = g + i L \le 5 L + 3$ and $z' = (2^e z - 1)/5 \equiv r_{\mathrm{next}} \pmod{5^s}$
(with $z' \ge (16 z - 1)/5 \ge 3 z > z$). After $f$ trailing doublings,
$y \equiv u \pmod{5^{b + w} m}$ and $y > u$, so $n = R + 2^a (y - u)/5^w$
satisfies $n \equiv A \pmod B$, $(T^{(5)})^a(n) = y$, total clock
$j \le T_*^{(5)} = I + 4 \cdot 5^{s - 1} - 1 + (s + m - 1)(5 L + 3) + (m - 1) + a$,
every intermediate state $\le 2^{T_*^{(5)}} x$, even final step into $x$, and
multiplicity $\le T_*^{(5)} + 1$.
