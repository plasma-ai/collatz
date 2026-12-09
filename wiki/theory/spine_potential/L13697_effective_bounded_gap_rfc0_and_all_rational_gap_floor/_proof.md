---
name: theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_proof
desc: |
  Proof of L13697: fixed-n = 1 pure-{2, 3}-unit linear-form Master
  Elimination Lemma, separated t = 0 merge analysis for gap and
  individual-even-step identities, Clauses (a)-(d), and negative/sign-twin
  controls.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_proof

[[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_index|..]]

***

This page proves
[[theory/spine_potential/L13697_effective_bounded_gap_rfc0_and_all_rational_gap_floor/_index|L13697]],
conditional on the provisional statements-only import
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]].

## 1. Master Elimination Lemma (fixed-$n = 1$ pure-$\{2, 3\}$-unit linear-form engine)

**Lemma 1.** *Assume `L13653`. Let $N \ge 1$, $r_0 \ge 1$, $C_0 \ge 1$, and
$R_{\mathrm{rhs}} \in \mathbb{Z} \setminus \{0\}$ with
$2^N \mid R_{\mathrm{rhs}}$. Suppose pairwise distinct $\{2, 3\}$-units
$u_i = 2^{a_i} 3^{b_i}$ ($i \in I_0$, $|I_0| \le r_0$,
$a_i, b_i \in \mathbb{Z}_{\ge 0}$, $a_i + b_i \le N$) and nonzero integers
$c_i^{(0)}$ ($|c_i^{(0)}| \le C_0$) satisfy*

$$
\sum_{i \in I_0} c_i^{(0)} u_i = R_{\mathrm{rhs}}.
$$

*Then there exist $i_* \in I_0$ and nonzero integers $c_*, M_* \in \mathbb{Z} \setminus \{0\}$ such that*

$$
c_* \cdot u_{i_*} = M_* \cdot R_{\mathrm{rhs}}, \qquad \log |c_*| \;\le\; \left(\prod_{m = 2}^{r_0}\bigl(B(m, m + 1, 1, 1) + 2\bigr)\right)\bigl(1 + \log C_0 + \log 6\bigr).
$$

*Proof.* Set $U_0 := 1 + \log C_0 + \log 6$ and maintain at step $k \ge 0$ a
nonempty subset $I_k \subseteq I_0$ of size $m := |I_k|$, nonzero integers
$c_i^{(k)}$ ($|c_i^{(k)}| \le C_k$, $U_k := 1 + \log C_k + \log 6$), and
$M_k \in \mathbb{Z} \setminus \{0\}$ with
$\sum_{i \in I_k} c_i^{(k)} u_i = M_k R_{\mathrm{rhs}}$ (initially $M_0 = 1$).
If $m = 1$, stop with $I_k = \{i_*\}$, $c_* = c_{i_*}^{(k)}$, and $M_* = M_k$.

While $m = |I_k| \ge 2$:

1. **Primitive reduction and choice of $i_0$:** Put
   $A := \min_{i \in I_k} a_i$, $B := \min_{i \in I_k} b_i$,
   $g_k := 2^A 3^B$, and $u'_i := u_i / g_k = 2^{a_i - A} 3^{b_i - B}$.
   Since every $u_i$ is a pure $\{2, 3\}$-unit, $\gcd_{i \in I_k}(u_i) = g_k$,
   so $\mathbf{x}' := (u'_i)_{i \in I_k} \in \mathbb{Z}^m$ is primitive
   ($\|\mathbf{x}'\|_2 = \|\mathbf{x}'\|_3 = 1$,
   $H_{\mathbb{Q}}(\mathbf{x}') = \|\mathbf{x}'\|_\infty$). Pick $i_0 \in I_k$
   with $a_{i_0} = A$, so $u'_{i_0} = 3^{b_{i_0} - B}$ is odd
   ($|u'_{i_0}|_\infty |u'_{i_0}|_3 = 1$). We have $A < N$ strictly: if
   $A = N$, then $a_i \ge N$ and $a_i + b_i \le N$ would force $a_i = N$ and
   $b_i = 0$ for all $i \in I_k$, contradicting $|I_k| \ge 2$ pairwise
   distinct $u_i$. Moreover, $(a_i - A) + (b_i - B) \le N - A$ for all
   $i \in I_k$, so

   $$
   H_{\mathbb{Q}}(\mathbf{x}') = \max_{i \in I_k} 2^{a_i - A} 3^{b_i - B} \;\le\; 3^{N - A}.
   $$

2. **Linear forms, frames, and Condition (1) of `L13653` at $d = 1, n = 1$:**
   On $\mathbb{Q}^m$ (indexed by $I_k$), define the $R = m + 1$ forms
   $L_i := e_i$ ($i \in I_k$) and $L_{\mathrm{sum}} := (c_i^{(k)})_{i \in I_k}$.
   Then $h_{\mathrm{aff}}(e_i) = 0$ and
   $h_{\mathrm{aff}}(L_{\mathrm{sum}}) = \log\max(1, \max_i |c_i^{(k)}|) \le \log C_k$
   (the prepended coordinate $1$ makes $(1, L_{\mathrm{sum}})$ primitive at
   every prime), so $h(L) \le \log C_k$. Take $T = \{2, 3\}$ and frames
   $f_I(\infty) = \{e_i : i \in I_k\}$ ($\det = 1$),
   $f_F(3) = \{e_i : i \in I_k\}$ ($\det = 1$), and
   $f_F(2) = \{L_{\mathrm{sum}}\} \cup \{e_i : i \in I_k \setminus \{i_0\}\}$
   ($|\det| = |c_{i_0}^{(k)}| \ge 1$). Because
   $L_{\mathrm{sum}} \cdot \mathbf{x}' = M_k R_{\mathrm{rhs}} / (2^A 3^B)$
   and $2^N \mid R_{\mathrm{rhs}}$, we have
   $|L_{\mathrm{sum}} \cdot \mathbf{x}'|_2 \le 2^{-(N - A)}$. Since
   $|u'_i|_\infty |u'_i|_2 |u'_i|_3 = 1$ for $i \neq i_0$ and
   $|u'_{i_0}|_\infty |u'_{i_0}|_3 = 1$,

   $$
   \Lambda(\mathbf{x}') = H_{\mathbb{Q}}(\mathbf{x}')^{-m} \cdot |L_{\mathrm{sum}} \cdot \mathbf{x}'|_2 \;\le\; H_{\mathbb{Q}}(\mathbf{x}')^{-m} \cdot 2^{-(N - A)} \;<\; H_{\mathbb{Q}}(\mathbf{x}')^{-(m + 1/2)},
   $$

   because $H_{\mathbb{Q}}(\mathbf{x}')^{1/2} \le 3^{(N - A)/2} < 2^{N - A}$
   ($\sqrt{3} < 2$ and $N - A \ge 1$). Thus Condition (1) of `L13653` holds
   at $d = 1, n = 1$.

3. **Unified hyperplane extraction:** Set $B_m := B(m, m + 1, 1, 1)$.
   - *Large-height branch ($h_{\mathrm{proj}}(\mathbf{x}') > B_m(1 + h(L) + \log 6)$):*
     `L13653` returns $\mathbf{y} \in \mathbb{Q}^m \setminus \{0\}$ with
     $\mathbf{y} \cdot \mathbf{x}' = 0$ and
     $h_{\mathrm{proj}}(\mathbf{y}) \le 4^m (m + 1)^2 (1 + \log C_k)$.
     Scaling $\mathbf{y}$ to a primitive integer vector gives
     $\|\mathbf{y}\|_\infty \le \exp(4^m (m + 1)^2 (1 + \log C_k)) < \exp(B_m U_k)$
     (as $4^m (m + 1)^2 < B_m$ for all $m \ge 2$).
   - *Small-height branch ($h_{\mathrm{proj}}(\mathbf{x}') \le B_m(1 + h(L) + \log 6) \le B_m U_k$):*
     Pick any two distinct $p, q \in I_k$ and set $y_p = u'_q$, $y_q = -u'_p$,
     and $y_i = 0$ otherwise. Then $\mathbf{y} \cdot \mathbf{x}' = 0$ and
     $\|\mathbf{y}\|_\infty \le H_{\mathbb{Q}}(\mathbf{x}') \le \exp(B_m U_k)$.

4. **Elimination step:** Choose $j_k \in I_k$ with $y_{j_k} \neq 0$.
   Multiplying $\sum_{i \in I_k} c_i^{(k)} u_i = M_k R_{\mathrm{rhs}}$ by
   $y_{j_k}$ and substituting
   $y_{j_k} u_{j_k} = -\sum_{i \in I_k \setminus \{j_k\}} y_i u_i$ yields

   $$
   \sum_{i \in I_k \setminus \{j_k\}} \bigl(y_{j_k} c_i^{(k)} - y_i c_{j_k}^{(k)}\bigr)\, u_i = \bigl(y_{j_k} M_k\bigr)\, R_{\mathrm{rhs}}.
   $$

   Put $M_{k + 1} := y_{j_k} M_k \neq 0$,
   $c_i^{(k + 1)} := y_{j_k} c_i^{(k)} - y_i c_{j_k}^{(k)}$, and
   $I_{k + 1} := \{i \in I_k \setminus \{j_k\} : c_i^{(k + 1)} \neq 0\}$.
   Since $M_{k + 1} R_{\mathrm{rhs}} \neq 0$, we have
   $1 \le |I_{k + 1}| \le m - 1$ and $|c_i^{(k + 1)}| \le 2 \|\mathbf{y}\|_\infty C_k$,
   so $U_{k + 1} \le \log 2 + B_m U_k + U_k \le (B_m + 2) U_k$. Because $|I_k|$
   strictly decreases, each size $m \in \{2, \dots, r_0\}$ occurs at most
   once, giving $\log |c_*| < U_k \le (\prod_{m = 2}^{r_0}(B_m + 2)) U_0$ at
   termination. $\square$

## 2. Exact rational identities and separated $t = 0$ merge branches

Multiplying the shifted rational orbit identity of `L13582` by
$q \cdot 3^{N - e}$ yields both the exact positive-integer gap identity and
the individual-even-step identity:

$$
2^N P_N = 3^{N - e} P_0 + q \sum_{\gamma = 1}^\rho \bigl(2^{\sigma_\gamma + g_\gamma} 3^{O_\gamma} - 2^{\sigma_\gamma} 3^{O_\gamma}\bigr) = 3^{N - e} P_0 + q \sum_{k = 1}^e 2^{t_k} 3^{(N - e) - t_k + k - 1},
$$

where $O_\gamma = (N - e) - (\sigma_\gamma - j_\gamma) \ge 0$, every
exponent pair $(a_i, b_i)$ satisfies $a_i + b_i \le N$, and positivity of
$+1$ gives $R_{\mathrm{rhs}} = 2^N P_N \ge 3^{N - e} P_0 > 0$. The two
$t = 0$ merge behaviors are distinct and must be tracked separately:

- **Gap identity ($t = 0$ branch $\sigma_1 = 0$):** All $a_i$ for $i \ge 1$
  are strictly distinct; if $\sigma_1 = 0$, the negative term
  $-q \cdot 3^{N - e}$ merges with $P_0 \cdot 3^{N - e}$ to give coefficient
  $P_0 - q = a_0 \in [1, P_0 - 1]$. Thus $|I_0| \le 2\rho + 1$ and
  $C_0 = P_0$ always.
- **Individual-even-step identity ($t = 0$ branch $t_1 = 0$):** All $t_k$ are
  strictly increasing. If $t_1 > 0$ (odd start or $e = 0$), all $e + 1$
  terms are pairwise distinct with $|I_0| = e + 1$ and $C_0 = P_0$. If
  $t_1 = 0$ (even start, $e \ge 1$), the positive $k = 1$ term
  $+q \cdot 3^{N - e}$ merges with $P_0 \cdot 3^{N - e}$ to give coefficient
  $P_0 + q \in (P_0, 2 P_0)$ while **reducing the term count from $e + 1$ to
  $|I_0| = e$**.

## 3. Proof of Clauses (a)–(d)

### 3.1 Clause (a): effective bounded-gap and bounded-even-step `(RF_{c_0})`

Set $L_* := 4.03 \min(\Pi(\rho), \Pi_{\mathrm{even}}(e))(1 + \log_2 P_0)$,
noting $(1 + \ln 6)/\ln 2 = 4.027657\dots < 4.03$. Apply Lemma 1 to the
representation with fewer terms:

- For the gap identity or odd-start ($t_1 > 0$ or $e = 0$) even-step
  identity, Lemma 1 directly produces $c_* \cdot 2^{a_*} 3^{b_*} = M_* \cdot 2^N P_N$
  with $\log_2 |c_*| \le \frac{1}{\ln 2}\min(\Pi(\rho), \Pi_{\mathrm{even}}(e))(1 + \ln P_0 + \ln 6) < L_*$.
- For the even-start ($t_1 = 0, e \ge 1$) even-step identity, merging gives
  $|I_0| = e$ and $C_0 = P_0 + q < 2 P_0$. If $e = 1$, $|I_0| = 1$
  terminates immediately with $c_* = P_0 + q < 2 P_0$, so
  $\log_2 |c_*| < 1 + \log_2 P_0 < L_*$. If $e \ge 2$, Lemma 1 runs at
  $r_0 = e$ with $C_0 < 2 P_0$, dropping the top factor
  $B(e + 1, e + 2, 1, 1) + 2 \gg 2$ from $\Pi_{\mathrm{even}}(e)$ and giving

  $$
  \log_2 |c_*| \;\le\; \frac{1}{\ln 2}\left(\prod_{m = 2}^{e}\bigl(B(m, m + 1, 1, 1) + 2\bigr)\right)\bigl(1 + \ln(2 P_0) + \ln 6\bigr) \;<\; \frac{5.03}{B(e + 1, e + 2, 1, 1) + 2}\,\Pi_{\mathrm{even}}(e)(1 + \log_2 P_0) \;<\; L_*.
  $$

Thus $\log_2 |c_*| \le L_*$ in every branch. Taking $v_2$ with $|M_*| \ge 1$
gives $N - a_* \le v_2(c_*) \le L_*$.

- If $a_* = 0$: then $N \le L_*$, so $c_0 N - e \le c_0 L_* < (1 + \log_3 2) L_*$
  and $P_N \le 3^N P_0 \le 2^{\alpha L_*} P_0 \le 2^{(1 + \alpha) L_*}$.
- If $a_* > 0$: since $a_* + b_* \le N$, we have $b_* \le N - a_* \le L_*$,
  so $2^N P_N \le |M_*| 2^N P_N = |c_*| 2^{a_*} 3^{b_*} \le 2^{L_*} \cdot 2^N \cdot 3^{L_*} = 2^N 2^{(1 + \alpha) L_*}$,
  giving $P_N \le 2^{(1 + \alpha) L_*}$. Since $2^N P_N \ge 3^{N - e} P_0$
  and $P_0 \ge 2$, we have
  $3^{c_0 N - e} = 3^{N - e} / 2^N \le P_N / P_0 < 2^{(1 + \alpha) L_*}$,
  whence
  $c_0 N - e < \frac{1 + \alpha}{\alpha} L_* = (1 + \log_3 2) L_* < 6.57 \min(\Pi(\rho), \Pi_{\mathrm{even}}(e))(1 + \log_2 P_0) < 7 \min(\Pi(\rho), \Pi_{\mathrm{even}}(e))(1 + \log_2 P_0)$.

### 3.2 Clause (b): individual gap, odd-run, and horizon ceilings

For $u_0$, $2^{u_0} \mid P_0$ gives $u_0 \le \log_2 P_0$. For each odd run
$u_\gamma$ ending at $N_2 = \sigma_\gamma + g_\gamma + u_\gamma$, every term
in the $(2\gamma + 1)$-term gap identity on $[0, N_2)$ has
$a_i \le \sigma_\gamma + g_\gamma = N_2 - u_\gamma$, so Lemma 1 yields
$u_\gamma \le N_2 - a_* \le v_2(c_*) \le 4.03\,\Pi(\gamma)(1 + \log_2 P_0)$.

For each gap $g_\gamma$ ending at $N_1 = s_0 + g_\gamma$ ($s_0 = \sigma_\gamma$),
the terminal-gap subtraction identity of `L13582` multiplied by
$q \cdot 3^{s_0 - e^*}$ reads

$$
2^{s_0} a_{s_0} = 3^{s_0 - e^*} P_0 + q \sum_{j = 1}^{\gamma - 1}\bigl(2^{\sigma_j + g_j} 3^{O_j^*} - 2^{\sigma_j} 3^{O_j^*}\bigr) - q \cdot 2^{s_0},
$$

with $|I_0| \le 2\gamma$, $C_0 = P_0$, $2^{N_1} \mid 2^{s_0} a_{s_0}$
($a_{s_0} \ge 1$), and $a_i + b_i \le s_0 = N_1 - g_\gamma < N_1$ for every
term. Lemma 1 at $r_0 = 2\gamma$ gives
$g_\gamma \le N_1 - a_* \le v_2(c_*) \le 4.03\,\Pi^*(\gamma)(1 + \log_2 P_0)$.
Summing $N = u_0 + \sum_{\gamma = 1}^\rho (g_\gamma + u_\gamma)$ and using
$\Pi^*(\gamma) < 2^{-100} \Pi(\gamma)$ and $\Pi(\gamma - 1) < 2^{-100} \Pi(\gamma)$
yields $N \le 5\,\Pi(\rho)(1 + \log_2 P_0)$.

### 3.3 Clauses (c)–(d): non-`(V2)` gap floor, cycle period ceiling, and dichotomy

Suppose $R = N/(1 + \log_2 P_0) \ge R_0 = 2^{2^{10^4}}$ (or
$R_\Delta = \Delta/(1 + \log_2 P_0) \ge R_0$) and
$\rho < \frac{1}{7} \frac{\log_2 \log_2 R}{\log_2 \log_2 \log_2 R}$.
If $\rho = 0$, then $5\,\Pi(0) = 5 < 7\,\Pi(0) = 7 < R_0$, immediately
contradicting $R \le 5\,\Pi(0)$ (Clause (c)) and $R_\Delta \le 7\,\Pi(0)$
(Clause (d)). For $\rho \ge 1$, $2\rho + 1 \ge 3$ lies inside the $r \ge 2$
domain of `L13653`; from
$\log_2 \log_2 B(r, r + 1, 1, 1) = (3r + 70)\log_2(16(2r + 2)) + 13 + 7\log_2 3$,
both $5\,\Pi(\rho)$ and $7\,\Pi(\rho)$ satisfy

$$
\log_2 \log_2\bigl(5\,\Pi(\rho)\bigr) < \log_2 \log_2\bigl(7\,\Pi(\rho)\bigr) \le \log_2 \log_2 B(2\rho + 1, 2\rho + 2, 1, 1) + \log_2(2\rho + 3) < \log_2 \log_2 R,
$$

contradicting $R \le 5\,\Pi(\rho)$ (Clause (c)) and
$R_\Delta \le 7\,\Pi(\rho)$ when $E_N(x_0) < c_0 N - \Delta$ (Clause (d)).
For any positive rational cycle of period $n$ with $m$ cyclic gaps, its
least element $x_{\min}$ must be odd (an even element $a/q$ satisfies
$T(a/q) = a/(2q) < a/q$), so rotating the starting phase to $x_{\min}$
keeps all $m$ cyclic gaps unsplit inside $[0, n)$ and satisfies
$P_{\min} \le P_0$ for every cycle element; applying Clause (b) at
$x_{\min}$ gives $n \le 5\,\Pi(m)(1 + \log_2 P_{\min}) \le 5\,\Pi(m)(1 + \log_2 P_0)$.
On 1-circuit cycles $x = (3^u - 2^u)/(2^{u + g} - 3^u)$ ($u, g \ge 1$,
$2^{u + g} > 3^u$), putting $d := \gcd(3^u - 2^u, 2^{u + g} - 3^u)$ gives
the reduced numerator $P_0 = 2^u(2^g - 1)/d$ (e.g., at $u = 2, g = 4$,
$d = 5$ and $x = 1/11, P_0 = 12$). Because $d$ is odd and $1 \le d < 3^u$,
we have $2^u \mid P_0 \implies u \le \log_2 P_0$ and
$2^{u + g - 1}/3^u < P_0 < 2^{u + g}$, yielding
$\log_2 P_0 < n = u + g < (1 + \alpha)\log_2 P_0 + 1$ and confirming
linear-in-$\log_2 P_0$ optimality from both sides.

## 4. Controls and sign-twin boundary

- **`L13582(3)` witness $y_0 = 32768/5921$ ($x_0 = 26847/5921$, non-`(V2)`):**
  $E_{98} = 20$ and $(98 c_0 - 20)/(1 + \log_2 P_0) = 1.0105\dots \ll 7\,\Pi(\rho_{98})$.
- **Non-`(V2)` small-$y_0$ controls ($x_0 = 2^{10}/(2^j + 1)$, $j \to \infty$, e.g. $j = 30$):**
  Violate `L13580` because $\log_2(P_0/q) = \log_2(1 + 2^{10}/(2^j + 1)) \to 0$
  as $j \to \infty$, yet obey Clauses (a)–(d) via arithmetic height $1 + \log_2 P_0$.
- **Rational cycle $1^{41} 0^{24}$ ($11$ periods, $N = 715$, $1 + \log_2 P_0 = 66$):**
  $R = 715/66 = 10.83... \ll R_0$, consistent with Clause (c).
- **$3x - 1$ sign-twin:** Clause (a)'s $2^N P_N \ge 3^{N - e} P_0$ uses the
  $+1$ sign essentially (under $3x - 1$, the gap sum is subtracted and can
  cancel $3^{N - e} P_0$ on cycles such as $\{5, 7, 10\}$), while Clause (b)'s
  $v_2$ run/gap bounds still hold whenever $R_{\mathrm{rhs}} \neq 0$. $\square$
