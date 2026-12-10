---
name: theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_proof
desc: |
  Complete proof of L13767: hypergeometric Pade polynomials at z=-8,9, Beta
  integral remainder, shifted numerator, closed-form Wronskian, defect-2
  Kummer prime-cell divisibility at both p and p+1, concave entropy tangent
  bounds with prefactors (54, 72, 2), prime-free 1.55478 growth and
  counterfamilies, Chebyshev Triple B 77-cell divisor and headroom / 0.891
  kill, and Chebyshev Triple A 1.4409 growth, restricted graphs, and W1-W4
  simultaneous floors.
tags: []
sources: []
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T20:15:39Z
---

# theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_proof

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|..]]

***

Clause `(a)` is completely self-contained (zero external imports, zero
primes). Clause `(b)` consumes **Chebyshev Triple B**
([[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW 2021 Corollary 2.1]],
[[../library/rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6|Rosser–Schoenfeld 1975 Theorem 6]],
and
[[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld 1976 Theorem 6*]]).
Clause `(c)` consumes **Chebyshev Triple A**
(BKLNW 2021 Corollary 2.1, Schoenfeld 1976 Theorem 6\*, and
[[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|BKLNW 2021 Theorem 1 / Table 14]]
for $x > e^{20}$). Throughout, $\log$ means $\log_2$, $\ln$ is natural
logarithm, and $\theta := \log_2 3 = 1.5849625007...$.

## 1. Proof of Clause (a1): Exact Padé engine and defect-$2$ Kummer divisibility

### Step 1. Shifted numerator, Beta integral remainder, and Wronskian

Fix integers $0 \le p < N - 1$ and $q \ge 0$, and put $s := p + q + 1$,
$c_0 := N - p - 1 \ge 1$. Consider

$$
P_{N, p, q}(z) := \sum_{j = 0}^p (-z)^j \binom{p + q - j}{q} \binom{N + q}{j},
\qquad
Q_{N, p, q}(z) := \sum_{j = 0}^q z^j \binom{p + q - j}{p} \binom{N - p - 1 + j}{j}.
$$

Extend the second sum formally to all $j \ge 0$ using generalized binomial
coefficients $\binom{p + q - j}{p} = [t^p](1 + t)^{p + q - j}$ (which
vanishes identically for $q < j < s$). Summing the geometric series
$\sum_{j \ge 0} \binom{N - p - 1 + j}{j} \bigl(\frac{z}{1 + t}\bigr)^j = \bigl(1 - \frac{z}{1 + t}\bigr)^{-(N - p)}$
gives the generating-function identity

$$
(1 - z)^N \sum_{j \ge 0} z^j \binom{p + q - j}{p} \binom{N - p - 1 + j}{j}
= [t^p]\, (1 + t)^{N + q} (1 - z)^N (1 + t - z)^{p - N}.
$$

Expanding $(1 + t - z)^{p - N} = (1 - z)^{p - N} \bigl(1 + \frac{t}{1 - z}\bigr)^{p - N}$
and extracting $[t^p]$ yields the shifted polynomial in $w := 1 - z$:

$$
[t^p]\, (1 + t)^{N + q} (1 - z)^N (1 + t - z)^{p - N}
= \sum_{k = 0}^p (-1)^{p - k} \binom{N + q}{k} \binom{N - 1 - k}{p - k} (1 - z)^k.
$$

On the other hand, expanding $(1 + t - z)^{p - N}$ in powers of $z$ shows
that for every $0 \le k \le p$ the coefficient of $z^k$ is
$(-1)^k \binom{N + q}{k} [t^{p - k}] (1 + t)^{p + q - k} = (-1)^k \binom{N + q}{k} \binom{p + q - k}{q}$,
matching $P_{N, p, q}(z)$ identically! This simultaneously proves the shifted
numerator identity $P_{N, p, q}(1 - w) = \sum_{k = 0}^p (-1)^{p - k} \binom{N + q}{k} \binom{N - 1 - k}{p - k} w^k$
and shows that $E_{N, p, q}(z) := (1 - z)^N Q_{N, p, q}(z) - P_{N, p, q}(z)$
equals minus the $j \ge s$ tail of $(1 - z)^N \sum_{j \ge 0} \dots$, so
$z^s \mid E_{N, p, q}(z)$ in $\mathbb{Z}[z]$. More precisely, expanding the
Beta integral

$$
(-1)^{p + 1} \frac{(N + q)!}{p!\, q!\, (N - p - 1)!} z^s \int_0^1 t^q (1 - t)^p (1 - t z)^{N - p - 1}\, dt
$$

via $(1 - t z)^{N - p - 1} = \sum_{m = 0}^{N - p - 1} (-1)^m \binom{N - p - 1}{m} t^m z^m$
and $\int_0^1 t^{q + m} (1 - t)^p\, dt = \frac{(q + m)!\, p!}{(p + q + m + 1)!}$
gives the exact integer coefficient
$[z^{s + m}] E_{N, p, q}(z) = (-1)^{p + 1 + m} \binom{N + q}{s + m} \binom{q + m}{q}$
for $0 \le m \le N - p - 1$, with leading term
$(-1)^{p + 1} \binom{N + q}{s} z^s$.

For the Wronskian $\Delta(z) := P_p(z) Q_{p + 1}(z) - P_{p + 1}(z) Q_p(z)$
($p + 1 < N$), we have $\deg \Delta \le p + q + 1 = s$ and
$\Delta(z) = -E_p(z) Q_{p + 1}(z) + E_{p + 1}(z) Q_p(z) \equiv -E_p(z) Q_{p + 1}(0) \pmod{z^{s + 1}}$.
Since $Q_{p + 1}(0) = \binom{s}{q}$ and the leading term of $E_p$ is
$(-1)^{p + 1} \binom{N + q}{s} z^s$, it follows identically that

$$
P_p(z) Q_{p + 1}(z) - P_{p + 1}(z) Q_p(z)
= (-1)^p \binom{N + q}{s} \binom{s}{q} z^s \ne 0 \qquad (z \ne 0). \tag{1}
$$

### Step 2. Place-2 and Place-3 forms, defect-$2$ Kummer divisibility, and entropy rates

Given $a \cdot 3^M + c = b \cdot 2^L$ with nonzero integers $a, b, c$:

- **Place 2 ($z = -8$, $1 - z = 9 = 3^2$, $N = \lfloor M/2 \rfloor$, $r_2 = M - 2 N \in \{0, 1\}$):**
  Form $F^{(2)}_{p^*} := a \cdot 3^{r_2} P_{N, p^*, q}(-8) + c\, Q_{N, p^*, q}(-8)$.
  Modulo $2^{3 s}$, $P_{N, p^*, q}(-8) \equiv 9^N Q_{N, p^*, q}(-8)$, so
  $F^{(2)}_{p^*} \equiv (a \cdot 3^M + c) Q_{N, p^*, q}(-8) = b \cdot 2^L Q_{N, p^*, q}(-8) \pmod{2^{3 s}}$,
  yielding $2^{\min(L, 3 s)} \mid F^{(2)}_{p^*}$.
- **Place 3 ($z = 9$, $1 - z = -8 = -2^3$, $N = \lfloor L/3 \rfloor$, $r_3 = L - 3 N \in \{0, 1, 2\}$):**
  Form $F^{(3)}_{p^*} := (-1)^N b \cdot 2^{r_3} P_{N, p^*, q}(9) - c\, Q_{N, p^*, q}(9)$.
  Modulo $3^{2 s}$, $P_{N, p^*, q}(9) \equiv (-8)^N Q_{N, p^*, q}(9)$, so
  $F^{(3)}_{p^*} \equiv (b \cdot 2^L - c) Q_{N, p^*, q}(9) = a \cdot 3^M Q_{N, p^*, q}(9) \pmod{3^{2 s}}$,
  yielding $3^{\min(M, 2 s)} \mid F^{(3)}_{p^*}$.

By (1), at least one choice $p^* \in \{p, p + 1\}$ produces a nonzero integer
form $F_{p^*} \ne 0$.

Now let $\ell \ge 5$ be a prime satisfying the **defect-$2$ Kummer inequality
at BOTH $p^* = p$ and $p^* = p + 1$**:

$$
\left\lfloor \frac{p^*}{\ell} \right\rfloor + \left\lfloor \frac{q}{\ell} \right\rfloor + \left\lfloor \frac{N - p^* - 1}{\ell} \right\rfloor + 2 \le \left\lfloor \frac{N + q}{\ell} \right\rfloor. \tag{2}
$$

We prove $\ell$ divides every coefficient of both $P_{N, p^*, q}(z)$ and
$Q_{N, p^*, q}(z)$ (hence all four polynomials at $p$ and $p + 1$): write
$P_0 := p^*$ and $c_0 := N - P_0 - 1$. By Legendre's formula, if
$\ell \nmid \binom{u + v}{u}$ then $\lfloor (u + v)/\ell \rfloor = \lfloor u/\ell \rfloor + \lfloor v/\ell \rfloor$
(no base-$\ell$ carry in the first digit). Suppose for contradiction that
some index-$t$ numerator product $\binom{P_0 + q - t}{q} \binom{N + q}{t}$
is not divisible by $\ell$. Splitting $N + q = t + (N + q - t)$, then
$N + q - t = c_0 + (P_0 + q - t) + 1$, and $P_0 + q - t = (P_0 - t) + q$:
the outer two splits have zero first-digit carry by assumption, while the
middle split $c_0 + (P_0 + q - t) + 1$ creates at most one first-digit carry
(since remainders satisfy $r_1 + r_2 + 1 \le 2 \ell - 1 < 2 \ell$). Thus
$\lfloor (N + q)/\ell \rfloor \le \lfloor P_0/\ell \rfloor + \lfloor q/\ell \rfloor + \lfloor c_0/\ell \rfloor + 1$,
contradicting (2). Similarly, if a denominator product
$\binom{P_0 + q - t}{P_0} \binom{c_0 + t}{t}$ were not divisible by $\ell$,
splitting $N + q = (P_0 + q - t) + (c_0 + t) + 1$ would again yield at most
one first-digit carry, contradicting (2).

Because every prime $\ell \ge 5$ is coprime to $6$, any product $D$ of
distinct such primes divides $F_{p^*}$ without changing $v_2(F^{(2)}_{p^*})$
or $v_3(F^{(3)}_{p^*})$. Taking $p = \lfloor a_* N \rfloor$,
$q = \lfloor b_* N \rfloor$ ($N \ge N_0$) gives $s = p + q + 1 > (a_* + b_* - 1/N_0) N$,
so $D_{\mathrm{rate}} = (3 \text{ or } 2\theta)(a_* + b_* - 1/N_0)$ bounds
the contact bits per $N$ from below. For any cell $(i, j, k) \in \mathbb{Z}_{\ge 0}^3$,
setting
$l := \max\bigl((a_* + 1/N_0)/(i + 1), b_*/(j + 1), (1 - a_*)/(k + 1)\bigr)$
and $u := (1 + b_* - 1/N_0)/(i + j + k + 2)$ with $l N_0 \ge 5$ ensures
that for every $N \ge N_0$, every prime $\ell \in (l N, u N]$ obeys
$\lfloor (p + 1)/\ell \rfloor \le i$, $\lfloor q/\ell \rfloor \le j$,
$\lfloor (N - p - 1)/\ell \rfloor \le k$, and
$\lfloor (N + q)/\ell \rfloor \ge i + j + k + 2$, so (2) holds for **both**
$p^* = p$ and $p^* = p + 1$ simultaneously.

For the Archimedean upper bounds, use the shifted representation for $P(9)$
(eliminating cancellation), the elementary binomial entropy inequality
$\binom{u + v}{u} \le e^{F(u, v)}$ where
$F(u, v) := (u + v) \ln(u + v) - u \ln u - v \ln v$ is concave and
increasing in both arguments, and the adjacent-degree switching factors:
for $p \mapsto p + 1$, old-index terms of $P(-8)$ and shifted $P(9)$ grow by
at most $N + q$, the new last term is at most $8(N + q)$ times the prior
last term (total factor $9(N + q)$), while $Q$ grows by at most $N + q$.
Combining the sum-to-max factor $2$, residue multipliers $3^{r_2} \le 3$
(Place 2) and $2^{r_3} \le 4$ (Place 3), the switching factors $(9, 9, 1)$,
and term counts $\le \mathrm{top}\,N + 1$ gives total polynomial prefactors
$(54, 72, 2)(1 + b_*) N (\mathrm{top}\,N + 1)$ whose $\ln(\cdot)/N$ is
strictly decreasing in $N \ge N_0$. Evaluating the global concave tangent
bound at a rational interior point $t \in (0, \mathrm{top})$, subtracting
$\sigma$, and dividing by $\ln 2$ certifies $P_{\mathrm{rate}}, Q_{\mathrm{rate}}$
obeying

$$
\min(K, D_{\mathrm{rate}} N) \le \max\bigl(H_{\mathrm{active}} + P_{\mathrm{rate}} N,\; \log_2 |c| + Q_{\mathrm{rate}} N\bigr). \tag{3}
$$

## 2. Proof of Clauses (a2)–(a5): Prime-free growth, single-hop floor, vanishing cofactors, and counterfamilies

- **Clause (a2) (prime-free $\mu = 1.55478$ growth, $h_i \ge 20{,}000$, zero
  cyclicity):** On any consecutive true-trough edge $x \to y$ of an
  arbitrary positive integer orbit (using the complete-run master equation
  $2^L m' = 3^M m + c$, $0 < c < 2^S$, $0 < e < 2^{-40}$ for $h' \ge 43$),
  introduce normalized coordinates
  $A = H/h$, $B = H'/h'$, $r = h'/K_p$ ($K_p = h + \beta(d - 1)$),
  $\lambda = (2 - \theta) v / (S - \theta v) \in (0, 1]$, $t = 1/h \le 1/20000$,
  and $\eta = e / K_p \in [0, 2^{-40}]$. All physical quantities in units of
  $h$ — $u = 1 - A - t$, $p = 1 + \beta u$, $y = r p$, $f = (1 - r + \eta) p$,
  $v_* = \lambda f / (2 - \theta)$, $S_* = f + \theta v_*$, $M_* = u + v_*$,
  $L_* = (1 - B) y - t + S_*$, and active banks $(A, B y)$ — are affine in
  each separate coordinate for fixed $\theta$. On the $29$-state cofactor
  partition in `evidence/certificates.json.gz`, `evidence/pade_cert.py`
  certifies all $7$ prime-free rows ($N_0 = 250, \sigma = 0$), checks the
  low-ratio region $r \le 7/10$ directly, traverses all $841$ roots on
  $r \in [7/10, 1]$ verifying every direct leaf and all $477$ active Padé
  witness boxes (plus all $498$ memo entries) at all $64$ corners (contradicting
  (3)), and checks all $841$ exact
  integer Lyapunov inequalities
  $50000\, W_{ij} V_j < 77739 \cdot 2^{40} V_i$ and $20 V_i \le 21 V_j$.
  Telescoping $V_i$ yields $h_r \le \frac{21}{20}(77739/50000)^{r - b} h_b$
  with zero cyclicity and zero primes.
- **Clause (a3) (prime-free single-hop floor):** Evaluating (3) at Place 3,
  $(13/25, 21/50)$, $N_0 = 2000$ ($L \ge 6000$), $\sigma = 0$ gives
  $D < 3$, $N/L \ge 2000/6002$, and certified $(D - Q) \cdot 2000/6002 > 0.23304$
  and $(D - P) \cdot 2000/6002 > 0.003136$ (while at $L = 3 N$,
  $(D - P)/3 = 0.003137941... < 0.003138$).
- **Clause (a4) (vanishing-cofactor limits, prime-free and Chebyshev B):**
  Put $w := v/h$ and $y := h'/h$. Since $S \ge 2 v$ and $K_p = h + \beta(d - 1)$,
  we have $y \le \theta - (2 - \theta) w + o(1)$, so $w$ is bounded. Since
  $H, H' = o(h)$, we have $L = \theta M + o(h)$ and $L/h = \theta(1 + w) + o(1)$,
  bounded away from $0$ and $\infty$. Applying (3) at Place 3 with active
  bank $o(L)$ forces the carry branch: $S/L \ge \gamma - o(1)$ with
  $\gamma = 0.23304$ (prime-free) or $\gamma = 0.43834$ (Chebyshev B). Since
  $d' - 1 = L - S$, we get $y \le K(1 + w) + o(1)$ with
  $K := (1 - \gamma)\theta$. Maximizing $\min(\theta - (2 - \theta) w, K(1 + w))$
  over $w \ge 0$ attains $2 K / (K + 2 - \theta)$ at
  $w = (\theta - K)/(K + 2 - \theta)$, giving $1.490951512... < 1.49096$
  (prime-free) and $1.364047834... < 1.36405$ (Chebyshev B). For consecutive
  ordinary deep starts, $v = 1$ eventually (so $w \to 0$), giving $y \le K + o(1)$:
  $1.215602839... < 1.216$ (prime-free) and $0.890210038... < 0.891 < 1$
  (Chebyshev B, so no divergent orbit has $\alpha_i \to 0$ with $v_i = 1$
  eventually).
- **Clause (a5) (zero-height counterfamilies):** Because
  $v_2(9^{2^t} - 1) = 3 + t$, the powers of $9$ generate every residue
  $\equiv 1 \pmod 8$ modulo $2^{n + 1}$ ($n \ge 4$), so
  $9^j \equiv -7 + 2^n \pmod{2^{n + 1}}$ has arbitrarily large solutions $j$;
  taking $d = 2 j, m = 1$ gives $3^d + 7 = 2^n m'$ with $m'$ odd, $g = 3$,
  $d' = n - 3$, $L = n$, $c = 7$, and $H = 0$. Conversely, for $t \ge 1$ set
  $d' = 2 \cdot 3^t - 1$, $d = t + 1$, $g = 1$, and
  $m = (2^{d' + 1} - 1)/3^{t + 1}$: since $2^{2 \cdot 3^t} \equiv 1 \pmod{3^{t + 1}}$
  by lifting-the-exponent on $4 = 1 + 3$, $m$ is a positive odd integer
  giving $3^d m + 1 = 2^{d' + 1}$ with $m' = 1$, $c = 1$, and $H' = 0$.

## 3. Proof of Clause (b): Chebyshev Triple B analytic divisor and headroom

For disjoint valid cells $(l_r, u_r]$ with $l_r N_0 \ge 5$, summing
$\ln D_N = \sum_r [\vartheta(u_r N) - \vartheta(l_r N)]$ and applying
BKLNW (2021) Corollary 2.1 ($\vartheta(x) \le B_u x$ with
$B_u = 1 + 193378/10^{13}$, or relaxed $10001/10000$ in (b1)) at each lower
endpoint and Schoenfeld (1976) Theorem 6\* ($B_l = 998697/10^6$ for
$u_r N_0 \ge 1{,}155{,}901$) or Rosser–Schoenfeld (1975) Theorem 6
($B_l = 499/500$ for $487{,}381 \le u_r N_0 < 1{,}155{,}901$) at each upper
endpoint certifies $\ln D_N \ge \sigma N$ with
$\sigma = \sum_r \max(0, B_l u_r - B_u l_r)$ for all $N \ge N_0$.

- **Clause (b1):** At $(13/25, 13/25)$ and $N_0 = 6.25 \times 10^7$ with
  $B_u = 10001/10000$, the $77$ disjoint cells $(A, A, C)$ verified in
  `evidence/main.py` sum to the exact rational
  $\sigma_{\mathrm{new}} = 48224704325246366139376816929131166882564264019741925923016621 / 146729325221100053831565392184795351479248956100000000000000000 = 0.328664391... > 16433/50000 = 0.32866$.
- **Clause (b2):** At $N_0 = 6.25 \times 10^7$, `evidence/main.py` certifies
  the three Triple B rows via (3):
  - Place 2 $(3/5, 2/5)$ ($45$ cells): $D = 2.999999952$, $P \le 2.892023658$,
    $Q \le 1.713536757$. Since $L \ge 3 N - 1 \ge D N$ and $M \le 2 N + 1$,
    $(D - P) N > 0.03406\,\theta M$ and $(D - Q) N > 0.4058\,\theta M$.
  - Place 3 $(3/5, 9/25)$ ($48$ cells): $D = 3.043127950... > 3 + 2/N_0$,
    $P \le 2.942375608$, $Q \le 1.684959728$. Since $\theta M \ge L$ and
    $D N \ge L$, $1 - P/3 = 0.019208130... > 0.019208$ and
    $1 - Q/3 = 0.438346757... > 0.43834$.
  - Place 3 $(11/25, 13/25)$ ($54$ cells): $D = 3.043127950... > 3 + 2/N_0$,
    $P \le 2.322315956$, $Q \le 2.404336105$, giving
    $1 - P/3 = 0.225894681... > 0.22589$ and
    $1 - Q/3 = 0.198554631... > 0.19855$.
  Dividing $a, b, c$ by $\gcd(a, b, c)$ preserves $a \cdot 3^M + c = b \cdot 2^L$
  and can only decrease $|a|, |b|, |c|$.
- **Clause (b3):** Proved in Section 2 above with $\gamma = 0.43834$.

## 4. Proof of Clause (c): Chebyshev Triple A `1.4409` transport, restricted graphs, and `W1`–`W4`

- **Clause (c1) ($\mu = 1.4409$, $h_i \ge 5 \times 10^{10}$, zero cyclicity):**
  Using BKLNW Corollary 2.1, Schoenfeld Theorem 6\* ($5{,}026$ cells), and
  BKLNW Theorem 1 / Table 14 ($96$ cells with $u_r N_0 > e^{20}$) at
  $N_0 = 6.25 \times 10^8$, `evidence/pade_cert.py` validates every Kummer
  cell triple as nonnegative integers and certifies all $182$ rate rows in
  `evidence/certificates.json.gz`. On the $31$-state partition of $[0, 1]$,
  it verifies $r \le 7/10$ directly for all $961$ bin pairs, checks containment
  of every outer box on $r \in [7/10, 1]$ in one of the $848$ certified roots,
  traverses the complete binary splitting forest checking every direct leaf
  ($4{,}310$) and every witness box ($5{,}053$) at all $64$ corners against
  (3) via coordinatewise multiaffine interpolation, and confirms
  $10000\, W_{ij} V_j < 14409 \cdot 2^{40} V_i$ and $10 \max V \le 11 \min V$.
  Telescoping gives $h_N \le \frac{11}{10}(14409/10000)^N h_0$ for arbitrary
  consecutive true troughs with $h_i \ge 5 \times 10^{10}$.
- **Clause (c2) (restricted cofactor-cap bases):** For each cap
  $A \in \{1/50, 1/10, 1/4\}$, retain the bin indices $i$ whose lower endpoint
  satisfies $a_{\mathrm{lo}, i} < A$ (least-bin tie breaking includes every
  $\alpha \le A$). Iterating dict-keyed weights
  $w_i \leftarrow \max\bigl(w_i, \max_{j \in S} W_{ij} w_j / (2^{40} \mu_A)\bigr)$
  from $w_i = 1$ produces exact rational Lyapunov weights verified directly
  against every edge in $S \times S$, with exact ratios
  $\max w / \min w = 1$ ($A = 1/50, \mu = 1.372$), $1$ ($A = 1/10, \mu = 1.385$),
  and $9972785485275/9826885173248 = 1.0148470557... < 1.014848$ ($A = 1/4, \mu = 1.43$).
- **Clause (c3) (`W1`–`W4` simultaneous floors at $d \ge 2 \times 10^9$):**
  Each schedule in `L13743(b2)` has $M = d$, $d' \in \{d, d + 1\}$, and
  $|g - t d| \le 1$ with $t = 1/2$ (`W1`, `W3`), $t = 29/50$ (`W2`), and
  $t = 0$ (`W4`), so $(1 + t) d - 1 \le L \le (1 + t) d + 2$ and
  $\log_2 c \le t d + 1$. Thus $N/d \in [1/2 - 1/d, 1/2]$ at Place 2 and
  $N/d \in [(1 + t)/3 - 2/d, (1 + t)/3 + 2/(3 d)]$ at Place 3, ensuring
  $N \ge 6.25 \times 10^8$ at $d \ge 2 \times 10^9$. Applying the six
  designated rows from the certified $182$-row table in (3) — bounding $D N$
  at the lower endpoint of $N/d$ and $P N, Q N$ at the upper endpoint —
  certifies all six simultaneous floors (`evidence/main.py`). Since
  $H \ge h_2 d$ implies $H / Z_{\mathrm{card}} \ge h_2 / (U + h_2)$ and
  $L / d \le 1 + t + 2/d$, all four schedules simultaneously satisfy
  $H > 0.03406\, Z_{\mathrm{card}}$ and $H' > 0.01921 L$. $\square$
