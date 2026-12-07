---
name: theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_proof
desc: |
  Proof of L13599: bit-length growth bound and sub-window partition
  reduction of k marked gaps at entrance C_k directly to L13564(a).
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_proof

[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|..]]

***

Throughout, $\alpha := \log_2 3$, $\delta := \alpha - 1 = \log_2(3/2)$,
and $b(n) := \lfloor \log_2 n \rfloor + 1$ (so $n + 1 \le 2^{b(n)}$).
Exact integer powers $2^{1054} < 3^{665}$ and $3^{306} < 2^{485}$ give
the certified brackets
$$\alpha_- := \frac{1054}{665} < \alpha < \frac{485}{306} =: \alpha_+, \qquad \delta_- := \frac{389}{665} < \delta < \frac{179}{306} =: \delta_+.$$

## Proof of clause (a) (bit-length growth)

Put $y_i := T^i(x) + 1 \ge 2$. At an odd step $y_{i+1} = \frac{3}{2} y_i$;
at an even step $y_{i+1} = \frac{y_i + 1}{2} \le y_i < \frac{3}{2} y_i$.
Since $y_0 = x + 1 \le 2^{b(x)}$, induction on $L \ge 0$ yields
$T^L(x) + 1 = y_L \le (3/2)^L 2^{b(x)} = 2^{b(x) + \delta L}$. Hence
$T^L(x) < 2^{b(x) + \delta L}$, so
$\lfloor \log_2 T^L(x) \rfloor \le b(x) + \delta L$, and therefore
$b(T^L(x)) = \lfloor \log_2 T^L(x) \rfloor + 1 \le b(x) + \delta L + 1$.

## Proof of clause (b) (elementary multi-gap floor `(MG_k(C_k))`)

Put $\gamma := 1 + 5\delta = 5\alpha - 4$ and
$C_k^* := (\gamma^{k+1} - 1)/\delta$.

For $k = 0$, $C_0 = 5$, so $N \ge 50 \cdot 2^{1000} > 2^{1000}$ and
$N \ge 5(1 + b(n))$. Applying
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a)]]
directly gives $\rho_N(n) > (\log_2 N)/100 > \log_2(N / 50)/100$ or
$E' = E_N(n) \ge E_N(n) - G_{\mathrm{end}} > 2.25 \cdot 10^{-7} N 2^{-20 \rho_N(n)} > 2.25 \cdot 10^{-8}(N/5) 2^{-20\rho_N(n)}$.

Now let $k \ge 1$. If the first $N$ terms have $r < k$ gaps in total,
mark all $r$ gaps; since $C_r \le C_k$, replacing $k$ by $r$ only
strengthens both alternatives. Assume therefore that $k$ distinct marked
gaps $G_1, \dots, G_k$ exist, ordered as $G_i = [p_i, t_i)$ with
$0 \le p_1 < t_1 < p_2 < t_2 < \cdots < p_k < t_k \le N$. Set
$t_0 := 0$ and $t_{k+1} := N$, and partition $[0, N)$ into the $k + 1$
sub-windows $I_i := [t_{i-1}, t_i)$ of lengths $L_i := t_i - t_{i-1} \ge 0$
($1 \le i \le k + 1$), so $\sum_{i=1}^{k+1} L_i = N$.

For $0 \le i \le k$, set $x_i := T^{t_i}(n)$ and
$B_i := 1 + b(x_i) \ge 2$. By clause (a),
$$B_i \le B_{i-1} + \delta L_i + 1 \qquad (1 \le i \le k).$$

Put $L_{\min} := \lceil N / (10 C_k) \rceil \ge 2^{1000}$.

**Claim.** There exists $j \in \{1, \dots, k + 1\}$ such that
$L_j \ge \max(5 B_{j-1},\, L_{\min})$.

*Proof of Claim.* Suppose for contradiction that
$L_i < \max(5 B_{i-1},\, L_{\min})$ for every $i \in \{1, \dots, k+1\}$.
Define $U_0, \dots, U_k$ recursively by
$$U_0 := \max(B_0,\, L_{\min}/5), \qquad U_i := \gamma U_{i-1} + 1 \quad (1 \le i \le k).$$

Since $\gamma > 1$, $U_{i-1} \ge L_{\min}/5$ for all $i \ge 1$. By
induction on $i \in \{0, \dots, k\}$, $B_i \le U_i$: the base $i = 0$
is immediate, and if $B_{i-1} \le U_{i-1}$ then
$\max(5 B_{i-1}, L_{\min}) \le 5 U_{i-1}$, so $L_i < 5 U_{i-1}$ and
$$B_i \le B_{i-1} + \delta L_i + 1 < U_{i-1} + 5\delta U_{i-1} + 1 = \gamma U_{i-1} + 1 = U_i.$$

Hence $L_i < 5 U_{i-1}$ for all $1 \le i \le k + 1$. Solving the linear
recurrence $U_i + \frac{1}{5\delta} = \gamma^i(U_0 + \frac{1}{5\delta})$
and summing over $0 \le i \le k$ gives the exact identity
$$N = \sum_{i=1}^{k+1} L_i < 5 \sum_{i=0}^k U_i = C_k^*\left(U_0 + \frac{1}{5\delta}\right) - \frac{k + 1}{\delta} < C_k^*\left(U_0 + \frac{1}{5\delta}\right).$$

For $k \ge 1$, the function
$f_k(d) := ((1 + 5d)^{k+1} - 1)/d = \sum_{m=1}^{k+1}\binom{k+1}{m} 5^m d^{m-1}$
is strictly increasing in $d > 0$. Since
$\delta_+/\delta > 1 + 8.2 \cdot 10^{-6}$ and for every $m \ge 2$ we
have $(\delta_+/\delta)^{m-1} \ge \delta_+/\delta$, while the $m \ge 2$
terms form at least $\frac{25\delta}{10 + 25\delta} > 0.59$ of
$f_k(\delta)$, we obtain
$$\frac{f_k(\delta_+)}{f_k(\delta)} \ge \frac{5(k+1) + \binom{k+1}{2} 25\delta_+}{5(k+1) + \binom{k+1}{2} 25\delta} > 1 + 10^{-6}.$$

Meanwhile $U_0 \ge L_{\min}/5 \ge 2^{1000}/5 > 2^{997}$ and
$\frac{1}{5\delta} < 0.35 < 2^{-997} U_0$, so
$$C_k^*\left(U_0 + \frac{1}{5\delta}\right) < C_k^*(1 + 2^{-997}) U_0 < f_k(\delta_+) U_0 \le C_k U_0.$$

On the other hand, $U_0 = \max(B_0, L_{\min}/5)$ gives
$C_k B_0 \le N$ by hypothesis and
$$C_k \frac{L_{\min}}{5} < \frac{C_k}{5}\left(\frac{N}{10 C_k} + 1\right) = \frac{N}{50} + \frac{C_k}{5} < N,$$
so $C_k U_0 \le N$, contradicting $N < C_k U_0$. This proves the Claim.

Fix $j \in \{1, \dots, k + 1\}$ from the Claim; then
$L_j \ge 2^{1000}$, $L_j \ge 5(1 + b(x_{j-1}))$, and
$L_j \ge N/(10 C_k)$. Every boundary index $t_i$ ($1 \le i \le k$) is
either $N$ or immediately follows the maximal even block $G_i$, so
$T^{t_i}(n)$ is odd whenever $t_i < N$. Thus no gap of $[0, N)$
crosses $t_{j-1}$ or $t_j$, every gap of $I_j = [t_{j-1}, t_j)$ is an
exact gap of $[0, N)$, and $\rho(I_j) \le \rho_N(n)$.

- If $1 \le j \le k$, the final term $T^{t_j - 1}(n)$ of $I_j$ lies in
  $G_j = [p_j, t_j) \subseteq I_j$, so $G_{\mathrm{end}}(I_j) = t_j - p_j$
  is the length of $G_j$ and no other marked gap meets $I_j$; hence
  $E_{L_j}(x_{j-1}) - G_{\mathrm{end}}(I_j) \le E'$.

- If $j = k + 1$, $I_{k+1} = [t_k, N)$ meets no marked gap at all, so
  $E_{L_{k+1}}(x_k) - G_{\mathrm{end}}(I_{k+1}) \le E_{L_{k+1}}(x_k) \le E'$.

Applying [[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564(a)]]
to the $L_j$ terms starting at $x_{j-1}$ yields
$$\rho(I_j) > \frac{\log_2 L_j}{100} \qquad \text{or} \qquad E_{L_j}(x_{j-1}) - G_{\mathrm{end}}(I_j) > 2.25 \cdot 10^{-7} L_j 2^{-20 \rho(I_j)}.$$

Substituting $\rho_N(n) \ge \rho(I_j)$ and $L_j \ge N/(10 C_k)$ yields
both alternatives of clause (b).

For the final corollary: if $\rho := \rho_N(n) \le (\log_2 N)/101$ and
$N \ge (10 C_k)^{101}$, then $\log_2(10 C_k) \le (\log_2 N)/101$, so
$\log_2(N/(10 C_k))/100 \ge (\log_2 N)/101 \ge \rho$. The first
alternative fails, so the second gives
$2^{-20\rho} \ge (N/(10 C_k))^{-1/5}$ and
$$E' > 2.25 \cdot 10^{-8} \frac{N}{C_k}\left(\frac{N}{10 C_k}\right)^{-1/5} = 2.25 \cdot 10^{-8} \cdot 10^{1/5} C_k^{-4/5} N^{4/5} > 3.5 \cdot 10^{-8} C_k^{-4/5} N^{4/5}. \qquad \square$$
