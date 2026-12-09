---
name: theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_proof
desc: |
  Proof of L13702: 100% effective L1151 and L1153 §1 crossing budget with
  parameterized top-height constant B_0 (worked example B_0 = 20),
  quantitative fixed-R sublinear excess, growing-R(n) uniform exponential
  decay via L1153 §2 (O), sharp L1152/Tao dimension chasm, linear-slope
  bounded-gap stopping ceiling and witness gap floors, and zero-entanglement
  mod-p affine expansion density 0.6975013584... with 3x - 1 sign-twin group
  identity and finite cycle census.
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_proof

[[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|..]]

***

This page proves
[[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]].

## 1. Proof of Clause (a) (100% effective `L1151` and `L1153` §1)

Follow `L1151` notation: fix $\epsilon \in (0, 1/100)$, $B > 0$, $\eta > 0$,
$r \ge 2$, and $n \ge n_0(r, B, \eta)$, where

$$
C_0(r) := \left\lfloor \frac{4^r(r + 1)^2}{\ln 2} \right\rfloor + 1, \qquad t'(B, \eta) := \left\lceil \frac{B\ln 2 + \ln 3}{\eta} \right\rceil,
$$

$$
n_0(r, B, \eta) := \left\lceil \frac{r - 1}{\eta}\Bigl(B\bigl(r,\, 2r - 1,\, 1,\, t'(B, \eta)\bigr)(1 + \ln 6) + \ln 2\Bigr) \right\rceil.
$$

Suppose for contradiction that $r$ black-triangle corners with strictly
increasing normalized top heights $0 = D_1 < D_2 < \dots < D_r \le B n$,
consecutive gaps $D_{i+1} - D_i \ge C_0(r)$, conductors $1 \le N_i \le n$,
odd $3$-coprime numerators $|\rho_i| \le \epsilon 3^{N_i} e^{-s_i}$
($s_i \ge 0$), and $x_i := 2^{D_i} \rho_i \equiv \xi_0 \pmod{3^{N_i}}$
satisfy $\sum_{i=1}^r s_i > N_p \ln 3 + \eta n$, where $p \in \{1, \dots, r\}$
attains $N_p = \max_i N_i \le n$.

1. *Primitive reduction preserving all $\{2, 3\}$-valuations:* Set
   $x := (x_1, \dots, x_r) \in (\mathbb{Z} \setminus \{0\})^r$,
   $g := \gcd(x_1, \dots, x_r) \ge 1$, and $x' := x/g \in \mathbb{Z}^r$.
   Because $v_2(x_1) = D_1 = 0$ and $3 \nmid x_i$ for all $i$, we have
   $\gcd(g, 6) = 1$. Hence $v_2(x'_i) = D_i$, $3 \nmid x'_i$, and
   $3^{N_i} \mid (x'_i - x'_p)$ for every $i \ne p$ (since
   $x_i \equiv \xi_0 \equiv x_p \pmod{3^{N_i}}$ and $N_i \le N_p$). Because
   $x'$ is primitive, $H_{\mathbb{Q}}(x') = \|x'\|_\infty$ and
   $h_{\mathrm{proj}}(x') = \ln \|x'\|_\infty$.
2. *Two-sided height bounds on $x'$:*
   - *Upper bound:* $\|x'\|_\infty \le \|x\|_\infty \le 2^{B n} 3^n$, so
     $h_{\mathrm{proj}}(x') \le (B\ln 2 + \ln 3) n$.
   - *Unconditional lower bound (closing the small-height branch):* Since
     $|\rho_i| \ge 1$ and $\epsilon < 1$, every $i$ obeys
     $s_i \le N_i \ln 3 + \ln \epsilon < N_i \ln 3$. Subtracting
     $s_p < N_p \ln 3$ from $\sum_{i=1}^r s_i > N_p \ln 3 + \eta n$ yields
     $\sum_{i \ne p} N_i \ln 3 > \sum_{i \ne p} s_i > \eta n$. By pigeonhole
     over the $r - 1$ indices $i \ne p$, some $j \ne p$ satisfies
     $N_j \ln 3 > \frac{\eta n}{r - 1}$. Because
     $v_2(x'_j) = D_j \ne D_p = v_2(x'_p)$, the integer $x'_j - x'_p$ is
     **nonzero** and divisible by $3^{N_j}$, whence

     $$
     2 \|x'\|_\infty \;\ge\; |x'_j - x'_p| \;\ge\; 3^{N_j} \;>\; \exp\!\left(\frac{\eta n}{r - 1}\right) \implies h_{\mathrm{proj}}(x') \;>\; \frac{\eta n}{r - 1} - \ln 2.
     $$

3. *`L13653` linear-form frame ($R_{\mathrm{forms}} = 2r - 1$, $h(L) = 0$):*
   Over $K = \mathbb{Q}$ ($d = 1$) with $T = \{2, 3\}$, take the $2r - 1$
   linear forms $L_i(z) := z_i$ ($1 \le i \le r$) and
   $L_{r+j}(z) := z_j - z_p$ ($j \ne p$). Every coefficient lies in
   $\{-1, 0, 1\}$, so $h(L) = 0$. Choose the coordinate frame
   $\{L_1, \dots, L_r\}$ at $\infty$ and $2$ ($\det = 1$), and
   $\{L_p\} \cup \{z_j - z_p : j \ne p\}$ at $3$ (unitriangular after
   permuting row $0$ to row $p$, so $|\det| = 1$). Then:
   - At $\infty$: $\prod_{i=1}^r |x'_i|_\infty = g^{-r} \prod_{i=1}^r 2^{D_i}|\rho_i|$;
   - At $2$: $\prod_{i=1}^r |x'_i|_2 = \prod_{i=1}^r 2^{-D_i}$;
   - At $3$: $|x'_p|_3 \prod_{i \ne p} |x'_i - x'_p|_3 \le \prod_{i \ne p} 3^{-N_i} = 3^{-(\sum N_i - N_p)}$.

   Multiplying and dividing by $H_{\mathbb{Q}}(x')^r$ (using $g \ge 1$,
   $\epsilon < 1$, and $\sum s_i > N_p \ln 3 + \eta n$) yields

   $$
   \Lambda(x') \;\le\; \frac{g^{-r}\prod_{i=1}^r |\rho_i|}{3^{\sum N_i - N_p} H_{\mathbb{Q}}(x')^r} \;\le\; \epsilon^r \exp\!\bigl(N_p \ln 3 - \sum_{i=1}^r s_i\bigr) H_{\mathbb{Q}}(x')^{-r} \;<\; e^{-\eta n} H_{\mathbb{Q}}(x')^{-r}.
   $$

   With $t' := \lceil (B\ln 2 + \ln 3)/\eta \rceil$, we have
   $t' + 1 > (B\ln 2 + \ln 3)/\eta$, so
   $\frac{1}{t' + 1} h_{\mathrm{proj}}(x') < \eta n$, establishing
   `L13653` Condition (1): $\Lambda(x') < H_{\mathbb{Q}}(x')^{-(r + 1/(t' + 1))}$.
   Since $n \ge n_0(r, B, \eta)$, the lower bound gives
   $h_{\mathrm{proj}}(x') > \frac{\eta n}{r - 1} - \ln 2 \ge B(r, 2r - 1, 1, t')(1 + \ln 6)$,
   establishing Condition (2).
4. *Hyperplane exclusion via $C_0(r)$:* `L13653` yields a primitive
   $c = (c_1, \dots, c_r) \in \mathbb{Z}^r \setminus \{0\}$ with
   $\sum_{i=1}^r c_i x'_i = 0$ and
   $\ln \|c\|_\infty = h_{\mathrm{proj}}(c) \le 4^r(r + 1)^2 (1 + h(L)) = 4^r(r + 1)^2$.
   Let $i_0$ be the smallest index with $c_{i_0} \ne 0$. Then
   $v_2(c_{i_0} x'_{i_0}) = v_2(c_{i_0}) + D_{i_0} \le \frac{4^r(r + 1)^2}{\ln 2} + D_{i_0} < C_0(r) + D_{i_0}$,
   whereas every $i > i_0$ with $c_i \ne 0$ satisfies
   $v_2(c_i x'_i) \ge D_i \ge D_{i_0} + C_0(r)$. Hence $c_{i_0} x'_{i_0}$ has
   strictly unique minimum $2$-adic valuation, contradicting
   $\sum c_i x'_i = 0$. This proves Clause (a1) (with $C_0(2) = \lfloor 144/\ln 2 \rfloor + 1 = 208$).
5. *Arbitrary stopped marked chains and `L1153` §1 (Clause (a2)):* Discard
   any index with $u_i := (l_i - e_i)\ln 2 < \frac{\eta n}{2 R}$; discarded
   terms total at most $\frac{\eta n}{2}$. If $r \le 1$ indices remain, the
   bound is trivial ($u_i \le s_i < n\ln 3$). If $2 \le r \le R$ remain, every
   consecutive top-height gap obeys
   $l_{i'} - l_i > l_{i'} - e_{i'} = u_{i'}/\ln 2 \ge \frac{\eta n}{2 R\ln 2}$.
   Since $n \ge n_0(R, B, \eta/2)$ implies both $n \ge n_0(r, B, \eta/2)$ and
   $\frac{\eta n}{2 R\ln 2} > \frac{B(R, 2R - 1, 1, t')}{R\ln 2} \gg C_0(R) \ge C_0(r)$,
   applying Clause (a1) at $\eta/2$ gives
   $\sum_{\mathrm{kept}} u_i \le n\ln 3 + \frac{\eta n}{2}$, hence total
   $\le n\ln 3 + \eta n$. In `L1153` §1, for any sufficiently large top-height
   constant $B_0 > 0$ meeting §1's truncation condition (explicit worked
   specialization $B_0 = 20$, $\eta = (\ln 2)/1000$, $\zeta = 1/1000$,
   supermartingale ratio $(\log_2 3 + 3/1000)/4 < 1.588/4 = 0.3970 < 1/2$),
   setting $B = B_0$ and $\eta = (\ln 2)/1000$ yields explicit threshold
   $n_0(R, B_0, (\ln 2)/2000)$.
6. *$r = 2$ comparison (`L13653` vs. `L13637`, Clause (a3)):* On
   $2^D q - r = 3^N h$ ($D \le B n$, $|r|, |q| \le 3^n$, $|q r| < 3^N e^{-\eta n}$),
   dividing through by $g := \gcd(2^D q, r, 3^N h)$ (coprime to $6$) and
   applying `L13637` at $\varepsilon = 1/(n_{\mathrm{abc}} + 1)$ to the
   coprime triple $(2^D q', -r', 3^N h')$ with $M := \max(2^D |q'|, |r'|, 3^N |h'|) \le 2^{B n + 1} 3^n$
   gives $M \le K_{\mathrm{abc}}(n_{\mathrm{abc}})(6 |q' r' h'|)^{1 + \varepsilon}$.
   Taking $(1 + \varepsilon)$-th roots and canceling $|h'|$ against
   $M^{1/(1+\varepsilon)} \ge (3^N |h'|) M^{-\varepsilon/(1+\varepsilon)}$ yields
   $3^N \le K_{\mathrm{abc}}(n_{\mathrm{abc}})^{1/(1+\varepsilon)} \cdot 6 |q' r'| \cdot M^{\varepsilon/(1+\varepsilon)}$.
   Substituting $|q' r'| < 3^N e^{-\eta n}$ and taking logarithms gives
   $\eta n < \ln 6 + \frac{1}{1+\varepsilon}\ln K_{\mathrm{abc}}(n_{\mathrm{abc}}) + \frac{\varepsilon}{1+\varepsilon}((B\ln 2 + \ln 3) n + \ln 2)$.
   Setting $u := (B\ln 2 + \ln 3)/\eta$, $t' := \lceil u \rceil$, and
   $n_{\mathrm{abc}} := \max(0, \lceil 2 u \rceil - 2)$ ensures
   $\frac{\varepsilon}{1+\varepsilon}(B\ln 2 + \ln 3) = \frac{B\ln 2 + \ln 3}{n_{\mathrm{abc}} + 2} \le \frac{\eta}{2}$,
   giving the derived crossing threshold
   $n_0^{\mathrm{abc}}(2, B, \eta) := \lceil C_{\mathrm{abc}}(n_{\mathrm{abc}})/\eta \rceil$
   with
   $C_{\mathrm{abc}}(n_{\mathrm{abc}}) := 2\bigl(\frac{n_{\mathrm{abc}} + 1}{n_{\mathrm{abc}} + 2}(\ln 2) 2^{2^{12 n_{\mathrm{abc}} + 90}} + \ln 12\bigr)$,
   compared against $n_0(2, B, \eta) = \lceil C_{\mathrm{sub}}(t')/\eta \rceil$
   with $C_{\mathrm{sub}}(t') := B(2, 3, 1, t')(1 + \ln 6) + \ln 2$.
   For the unscaled constants, taking double logarithms drops one tower level
   from $K_{\mathrm{abc}}$:
   $\log_2\log_2 C_{\mathrm{abc}}(n_{\mathrm{abc}}) = 12 n_{\mathrm{abc}} + 90 + O(2^{-90})$,
   whereas `L13653` at $r = 2, R = 3$ gives
   $\log_2\log_2 C_{\mathrm{sub}}(t') = 514.457\dots + 6\log_2(t' + 1) + 7\log_2\bigl(\frac{\lfloor\log_2(2(t' + 1))\rfloor + 1}{2}\bigr) + O(2^{-500})$,
   which grows unboundedly as $u \to \infty$ (there is no precision-independent
   ceiling such as $10^3$; e.g., $B = 1, \eta = 2^{-100}$ exceeds $1100$).
   For every $u \le 20$, $n_{\mathrm{abc}} \le 38$ gives
   $12 n_{\mathrm{abc}} + 90 \le 546$, whereas
   $\log_2\log_2 C_{\mathrm{sub}}(t') \ge 524.55\dots$ (and at $u \in (19, 20]$,
   $t' = 20$ gives $551.90\dots > 546$, while $u \le 19$ gives
   $12 n_{\mathrm{abc}} + 90 \le 522 < 524.55\dots$), so
   $C_{\mathrm{abc}}(n_{\mathrm{abc}}) < C_{\mathrm{sub}}(t')$. For every
   $u > 20$, $n_{\mathrm{abc}} \ge 39$ gives $12 n_{\mathrm{abc}} + 90 \ge 558$
   while $\log_2\log_2 C_{\mathrm{sub}}(21) = 552.30\dots$ and
   $12(2 t' - 3) + 90$ grows linearly in $t'$ against logarithmic growth in
   $\log_2\log_2 C_{\mathrm{sub}}(t')$, so
   $C_{\mathrm{sub}}(t') < C_{\mathrm{abc}}(n_{\mathrm{abc}})$. Dividing by
   $\eta > 0$ and applying $\lceil \cdot \rceil$ therefore gives
   $n_0^{\mathrm{abc}}(2, B, \eta) \le n_0(2, B, \eta)$ for all $u \le 20$ and
   $n_0(2, B, \eta) \le n_0^{\mathrm{abc}}(2, B, \eta)$ for all $u > 20$,
   allowing ties after rounding (for example, when
   $\eta \ge \max(C_{\mathrm{abc}}(n_{\mathrm{abc}}), C_{\mathrm{sub}}(t'))$,
   both thresholds round up to $1$ and their double logarithms are undefined).
   Because the ratio between the larger and smaller unscaled constant always
   exceeds $2^{2^{550}}$, strict inequality holds whenever the larger
   threshold exceeds $1$. On the domain where both thresholds exceed $2$ with
   $\eta \le 1$, we have $1/\eta < (B\ln 2 + \ln 3)/\eta = u$, so
   $0 \le \log_2(1/\eta) < \log_2 u$ is negligible compared to both
   $\log_2 C_{\mathrm{abc}}(n_{\mathrm{abc}})$ and $\log_2 C_{\mathrm{sub}}(t')$;
   hence the same double-logarithmic formulas hold for
   $\log_2\log_2 n_0^{\mathrm{abc}}(2, B, \eta)$ and
   $\log_2\log_2 n_0(2, B, \eta)$ with strict separation (e.g., at $B = 1, \eta = 1$,
   $t' = 2, n_{\mathrm{abc}} = 2$: $114.0$ vs. $528.06\dots$; at worked
   $B = 20, \eta = (\ln 2)/1000$, $t' = 21585, n_{\mathrm{abc}} = 43168$:
   $621.84\dots$ vs. $518{,}106$; and at $B = 20, \eta/2 = (\ln 2)/2000$:
   $628.46\dots$ vs. $1{,}036{,}146$).

## 2. Proof of Clause (b) (quantitative excess, growing $R(n)$, and `L1152`/Tao chasm)

### Clause (b1): Quantitative fixed-$R$ sublinear excess

For fixed $R \ge 2$ and $B > 0$, observe that

$$
E(R, 2R - 1, 1, t'_2) = (48 R)^{3R + 70} \cdot 2^7 (t'_2 + 1)^6 \bigl(\lfloor \log_2(2(t'_2 + 1)) \rfloor + 1\bigr)^7 = \frac{1}{2} M_R (t'_2 + 1)^6 \bigl(\lfloor \log_2(2(t'_2 + 1)) \rfloor + 1\bigr)^7.
$$

With $\eta = \eta_{R, B}(n)$, set
$u := \frac{2(B\ln 2 + \ln 3)}{\eta} = M_R^{-1/6}(\log_2 n)^{1/6}(\log_2\log_2 n)^{-7/6}$
and $t'_2 := \lceil u \rceil$. Choose explicit $n_1(R, B)$ large enough that
$u \ge 10$ (so $t'_2 + 1 \le 1.2 u \implies (t'_2 + 1)^6 < 3 u^6$),
$\log_2\log_2 n \ge 6$ (so
$\lfloor \log_2(2(t'_2 + 1)) \rfloor + 1 \le \frac{1}{6}\log_2\log_2 n + 2 \le \frac{1}{2}\log_2\log_2 n$),
$\frac{\eta_{R, B}(n) n}{2(R - 1)} > n^{1/2}(1 + \ln 6) + \ln 2$, and
$\frac{\eta_{R, B}(n) n}{2 R\ln 2} \ge C_0(R)$. Then

$$
E(R, 2R - 1, 1, t'_2) \;\le\; \frac{1}{2} M_R \cdot \frac{3}{M_R}\frac{\log_2 n}{(\log_2\log_2 n)^7}\left(\frac{1}{2}\log_2\log_2 n\right)^7 = \frac{3}{256}\log_2 n < \frac{1}{2}\log_2 n.
$$

Hence $B(R, 2R - 1, 1, t'_2) < n^{1/2}$, verifying $n \ge n_0(R, B, \eta/2)$
and the gap-separation hypothesis for all $n \ge n_1(R, B)$. Applying
Clause (a2) proves Clause (b1), bracketing `L1155`'s $\Omega(\log_2 n)$ lower
excess.

### Clause (b2): Growing $R(n)$ and uniform exponential decay via `L1153` §2 `(O)`

Fix $B > 0$, $\eta > 0$, and $\delta > 0$. Here
$t'_2 = \lceil 2(B\ln 2 + \ln 3)/\eta \rceil$ is fixed, so
$\log_2\log_2 n_0(R, B, \eta/2) = (3 R + 70)\log_2(48 R) + O_{B, \eta}(1)$.
Substituting $R(n) = \lfloor \frac{\ln\ln n}{(3 + \delta)\ln\ln\ln n} \rfloor$
makes $(3 R(n) + 70)\log_2(48 R(n)) + O_{B, \eta}(1) < \frac{3 + \delta/2}{3 + \delta}\log_2\log_2 n < \log_2\log_2 n$
for all explicit $n \ge n_*(B, \eta, \delta)$. Thus
$n \ge n_0(R(n), B, \eta/2)$ holds, which automatically forces
$\frac{\eta n}{2 R(n)\ln 2} > \frac{B(R(n), 2R(n) - 1, 1, t'_2)}{R(n)\ln 2} \gg C_0(R(n))$,
so Clause (a2) holds uniformly across all chains of $\le R(n)$ triangles.

To obtain uniform ($R$-independent) exponential decay on $\{R_n \le R(n)\}$,
fix any admissible `L1153` §1 top-height constant $B_0 > 0$ (worked example
$B_0 = 20$), $\eta = (\ln 2)/1000$, and $\zeta = 1/1000$. By `L1153` §2 `(O)`
(which uses only renewal holding-height tails and zero `L1152` hypothesis),
there exist absolute constants $\lambda > 0$ and $M < \infty$ such that
$\mathbb{E}\exp(\lambda \sum_{j=1}^r \text{overshoot}_j) \le M^r$ for every
$r \ge 1$. Applying Markov's inequality at $r = R(n) = o(n)$ gives

$$
\mathbb{P}\!\left(\sum_{j=1}^{R(n)} \text{overshoot}_j \ge \zeta n\right) \;\le\; \exp\bigl(R(n)\ln M - \lambda \zeta n\bigr) \;\le\; \exp\!\left(-\frac{\lambda\zeta}{2} n\right)
$$

for all sufficiently large $n$ (since $R(n)\ln M \le \frac{1}{2}\lambda\zeta n$).
Hence on $\{R_n \le R(n)\}$, outside an $\exp(-\frac{\lambda\zeta}{2} n)$
event, the total covered vertical sum is at most
$(\log_2 3 + \frac{1}{1000} + \zeta) n < 1.59 n$. Feeding this into the two
$R$-independent predictable supermartingales of `L1153` §1 (with
$(\log_2 3 + 3/1000)/4 < 1.588/4 = 0.3970 < 1/2$) gives
$\mathbb{P}(W_n \le c_1 n,\, R_n \le R(n)) \le C \exp(-c_2 n)$ with
$C, c_1, c_2 > 0$ independent of $n$ and $R(n)$. (Using §1's naive
$R \cdot \max L_k$ bound instead of §2 `(O)` would degrade decay to
$\exp(-c' n/R(n))$.)

### Clause (b3): Sharp chasm vs. `L1152` and Tao (2019) Prop. 1.17

In `L1153` §2 `(M)`, $\mathbb{E}[\mathbf{1}_{R_n > R} e^{-\epsilon^3 W_n}] \le C^{\epsilon^3} e^{-\epsilon^3 c_3 R}$.
Evaluating at $R = R(n)$ yields only
$\exp(-c' \frac{\ln\ln n}{\ln\ln\ln n}) \gg n^{-A}$ for every $A > 0$,
super-polynomially slower than Tao's unconditional $O_A(n^{-A}) = e^{-A\ln n}$.
Beating $O_A(n^{-A})$ via `(M)` requires $R(n)/\ln n \to \infty$, i.e.
$n_0(R) = e^{o(R)}$, while closing `L1152` ($R(n) = \delta n$) requires
linear $n_0(R) = O(R)$, contrasted with `L13653`'s $2^{(48 R)^{3R + 70}}$.

## 3. Proof of Clause (c) (linear-slope bounded-gap stopping ceiling)

Let $a \ge 1$ have at most $\rho$ gaps in $[0, \sigma(a))$, and pick any
integer $1 \le N < \sigma(a)$ (so $T^N(a) \ge a$, hence $b(T^N(a)) \ge b(a)$)
with $\rho_N(a) \le \rho$. Suppose $N \ge (\alpha + \varepsilon) b(a)$. Then

$$
N + b(T^N(a)) \;\ge\; (\alpha + \varepsilon) b(a) + b(a) \;=\; (1 + \alpha + \varepsilon) b(a).
$$

- If $\rho_N(a) = 0$, then $2^N \mid (a + 1) \implies N \le b(a) < (\alpha + \varepsilon) b(a)$, contradiction.
- If $1 \le \rho_N(a) \le \rho$, the convex-combination inequality `(W3.8)`
  from the proof of `L13701` (valid for all $N \ge 1/\varepsilon$; if
  $N < 1/\varepsilon$ then $N < C_{\mathrm{stop}}(\rho, \varepsilon)$
  trivially) gives

  $$
  \frac{\varepsilon}{2(1 + \alpha + \varepsilon)} N - 2 \;<\; \rho_N(a) + \alpha(\log_2 e) L_{\mathrm{eff}}(\rho_N(a), \{2, 3\}, \delta_\varepsilon) \;\le\; \rho + \alpha(\log_2 e) L_{\mathrm{eff}}(\rho, \{2, 3\}, \delta_\varepsilon),
  $$

  so $N < C_{\mathrm{stop}}(\rho, \varepsilon)$. Taking the supremum over
  $N < \sigma(a)$ gives
  $\sigma(a) \le 1 + \max((\alpha + \varepsilon) b(a), C_{\mathrm{stop}}(\rho, \varepsilon))$,
  with natural-log slope $(\alpha + \varepsilon)/\ln 2 = 2.286617... + O(\varepsilon)$
  independent of $\rho$ (note that $\sigma(a) = \inf\{N \ge 1 : T^N(a) < a\}$
  is the first-descent stopping time, distinct from the total stopping time
  $\sigma_\infty(a)$ until reaching $1$ in `L934`/`L939`, so no ratio against
  $\gamma_{\mathrm{LW}}$ is taken).

For the three witness corollaries: (i) any $N < \sigma(a)$ satisfies
$b(T^N(a)) \ge b(a)$, triggering `L13701(a)` at $N \ge (\alpha + \varepsilon) b(a)$;
(ii) for any `L13524` finite-horizon witness $(s, y)$ with ordinary
$C^k(y) \ge y$ ($1 \le k \le \kappa \ln n$), each shortcut step consumes $1$
or $2$ ordinary steps, so $T^m(y) \ge y$ for
$1 \le m \le N_T := \lfloor \frac{\kappa}{2}\ln n \rfloor$, triggering
`L13701(a)`; (iii) every `L13527` `EXC` core of length $j \ge 32 b(y)$ odd
steps has shortcut length $N_{\mathrm{core}} \ge 32 b(y) > 3 b(y)$,
triggering `L13701(b1)` directly when $32 b(y) \ge 2^{2^{10^4}}$.

## 4. Proof of Clause (d) (mod-$p$ affine expansion and `3x - 1` sign-twin group identity)

1. *Exact affine group $G_p = \mathbb{F}_p \rtimes \langle 2, 3 \rangle$:*
   For every prime $p \ge 5$, let $f_0(x) = 2^{-1} x$ and
   $f_1(x) = 3 \cdot 2^{-1} x + 2^{-1}$ on $\mathbb{F}_p$. Then
   $(f_1 \circ f_0)(x) = \frac{3}{4} x + \frac{1}{2}$ and
   $(f_0 \circ f_1)(x) = \frac{3}{4} x + \frac{1}{4}$, so the commutator
   $(f_1 f_0)(f_0 f_1)^{-1}(x) = x + \frac{1}{4}$ is a nonzero translation
   modulo $p \ge 5$ and generates the full translation kernel
   $\mathbb{F}_p \trianglelefteq \operatorname{Aff}(\mathbb{F}_p)$. The
   linear-part projection maps $G_p$ onto
   $\langle 2^{-1}, 3 \cdot 2^{-1} \rangle = \langle 2, 3 \rangle$, so
   $G_p = \mathbb{F}_p \rtimes \langle 2, 3 \rangle$. For `3x - 1`,
   $f_1^-(x) = 3 \cdot 2^{-1} x - 2^{-1}$ gives
   $(f_1^- f_0)(f_0 f_1^-)^{-1}(x) = x - \frac{1}{4}$, generating the exact
   same group $G_p^- = \mathbb{F}_p \rtimes \langle 2, 3 \rangle$.
2. *Zero quadratic entanglement $[F_n : \mathbb{Q}] = n^2 \varphi(n)$:*
   Write squarefree $n = 2^e m$ with $e \in \{0, 1\}$ and $m$ odd squarefree.
   Then $\mathbb{Q}(\zeta_n) = \mathbb{Q}(\zeta_m)$ has degree
   $\varphi(m) = \varphi(n)$ and is unramified at $2$.
   - If $e = 1$, all three quadratic subfields of $\mathbb{Q}(\sqrt{2}, \sqrt{3})$
     have discriminants $8, 12, 24$ (all ramified at $2$), so
     $\mathbb{Q}(\sqrt{2}, \sqrt{3}) \cap \mathbb{Q}(\zeta_m) = \mathbb{Q}$
     and $[K_0 : \mathbb{Q}] = 4^e \varphi(n)$ for
     $K_0 := \mathbb{Q}(\zeta_m, 2^{e/2}, 3^{e/2})$.
   - For odd $m$, if $[F_n : K_0] < m^2$, Kummer theory over
     $K_0 \supseteq \mathbb{Q}(\zeta_m)$ gives an odd prime $q \mid m$,
     $(a, b) \not\equiv (0, 0) \pmod q$, and $\alpha \in K_0^\times$ with
     $2^a 3^b = \alpha^q$. Taking $N_{K_0/\mathbb{Q}(\zeta_m)}$ gives
     $(2^a 3^b)^{4^e} = (N_{K_0/\mathbb{Q}(\zeta_m)}(\alpha))^q$; since
     $\gcd(4^e, q) = 1$, $2^a 3^b = \beta^q$ for some
     $\beta \in \mathbb{Q}(\zeta_m)^\times$. At any prime $\mathfrak{p} \mid 2$
     of $\mathbb{Q}(\zeta_m)$ (unramified over $2$),
     $a = v_{\mathfrak{p}}(2^a 3^b) = q\, v_{\mathfrak{p}}(\beta) \implies q \mid a$.
     Dividing out $2^a$ yields $3^b = \gamma^q$ with $q \nmid b$, hence
     $3 = \delta^q$ in $\mathbb{Q}(\zeta_m)^\times$, embedding the non-Galois
     field $\mathbb{Q}(3^{1/q})$ inside abelian $\mathbb{Q}(\zeta_m)$ —
     contradiction. Thus $[F_n : \mathbb{Q}] = 4^e \varphi(n) m^2 = n^2 \varphi(n)$.
3. *Rank-$2$ Artin density and `3x - 1` sign-twin group identity:* A prime $p \ge 5$ fails
   $G_p = \operatorname{Aff}(\mathbb{F}_p)$ iff $\langle 2, 3 \rangle \ne \mathbb{F}_p^\times$,
   iff $p$ splits completely in $F_q$ for some prime $q \mid (p - 1)$. Under
   `L13655` + `L13639` + `L13645` (supplying GRH for Artin $L$-functions via
   `L13687`), the higher-rank Artin density theorem of Cangelmi–Pappalardi
   (1999) and Moree–Stevenhagen (2000, Theorem 4.6) — distinct from Matthews
   (1976), which requires each generator individually to be a primitive root
   (e.g. $p = 7$ has $\langle 2, 3 \rangle = \mathbb{F}_7^\times$ while
   $\operatorname{ord}_7(2) = 3$) — together with Hooley's four-range sieve
   and Serre's (1981) effective Chebotarev error under GRH gives
   $\#\{5 \le p \le x : G_p = \operatorname{Aff}(\mathbb{F}_p)\} = \delta_{\mathrm{Aff}}\operatorname{li}(x) + O(x\log\log x / (\log x)^2)$
   with $\delta_{\mathrm{Aff}} = \sum_{n=1}^\infty \mu(n)/[F_n : \mathbb{Q}] = \prod_q (1 - \frac{1}{q^2(q - 1)}) = 0.6975013584\dots$
   (also established via commutator-subgroup disjointness in `L13705`).
   Unconditionally, $G_p^- = G_p = \mathbb{F}_p \rtimes \langle 2, 3 \rangle$
   for every prime $p \ge 5$ (hence the full-expansion prime sets are
   identical and share the same conditional density $\delta_{\mathrm{Aff}}$),
   whereas `3x - 1` admits nontrivial positive cycles $\{5, 7, 10\}$ and
   $\{17, 25, \dots\}$ (verified on the finite range $1 \le n \le 10{,}000$
   to capture $6{,}756 / 10{,}000 = 0.6756$ of positive integers in non-$1$
   cycles, without claiming an asymptotic density bound). $\square$
