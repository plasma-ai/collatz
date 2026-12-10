---
name: theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom
desc: |
  Effective hypergeometric Pade approximants at z=-8,9 with defect-2 Kummer
  prime-cell divisor D_N (at both p and p+1): (a) zero-import engine,
  mu=1.55478 growth (H>=20,000), single-hop 0.23304/0.003136 (L>=6000),
  vanishing-cofactor 1.49096/1.216, counterfamilies; (b) Chebyshev Triple B
  77-cell sigma>0.32866, single-hop 0.019208/0.22589/0.03406, and 0.891<1
  kill if v_i=1; (c) Triple A mu=1.4409 growth, restricted 1.372/1.385/1.43,
  and simultaneous W1-W4 floors (d>=2e9).
tags: []
sources:
  - "Samuel Broadbent, Habiba Kadiri, Allysa Lumley, Nathan Ng, and Kirsten Wilk, Sharper bounds for the Chebyshev function theta(x), Math. Comp. 90 (2021), no. 331, 2281-2315 (arXiv:2002.11068v2), Corollary 2.1, p. 3 (library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1; Clauses (b) and (c))."
  - "Samuel Broadbent, Habiba Kadiri, Allysa Lumley, Nathan Ng, and Kirsten Wilk, Sharper bounds for the Chebyshev function theta(x), Math. Comp. 90 (2021), no. 331, 2281-2315 (arXiv:2002.11068v2), Theorem 1 (p. 2) and Table 14 (p. 31, log X_0 = 20) (library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14; Clause (c) Triple A only)."
  - "J. Barkley Rosser and Lowell Schoenfeld, Sharper bounds for the Chebyshev functions theta(x) and psi(x), Math. Comp. 29 (1975), no. 129, 243-269, Theorem 6 / eq. (5.2) (library/rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6; Clause (b) Triple B only)."
  - "Lowell Schoenfeld, Sharper bounds for the Chebyshev functions theta(x) and psi(x). II, Math. Comp. 30 (1976), no. 134, 337-360, Theorem 6* / eq. (5.2*), p. 356 (library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star; Clauses (b) and (c))."
id: L13767
statement: |
  Let theta := log_2 3 = 1.5849625007... . For integers 0 <= p < N - 1 and
  q >= 0, define the hypergeometric Pade polynomials
    P_(N,p,q)(z) := sum_(j=0)^p (-z)^j binom(p+q-j, q) binom(N+q, j),
    Q_(N,p,q)(z) := sum_(j=0)^q z^j binom(p+q-j, p) binom(N-p-1+j, j),
  and let s := p + q + 1. On any integer linear form a 3^M + c = b 2^L
  (M, L >= 1; nonzero integers a, b, c of either sign), Place 2 evaluates at
  z = -8, N = floor(M/2) and Place 3 evaluates at z = 9, N = floor(L/3).
  On an ordinary shortcut-T hop 2^(g + d') m' = 3^d m + 2^g - 1, write
  H = log_2 m, H' = log_2 m', Z_card = theta d + H, L = g + d'; on
  consecutive true-trough runs (d >= 2, height h = log_2(x + 1), cofactor
  fraction alpha = H/h), no cyclicity or F_71 hypothesis is assumed anywhere.
  (a) ZERO-IMPORT PRIME-FREE PADE ENGINE, ARBITRARY-ORBIT mu = 1.55478
  GROWTH, SINGLE-HOP FLOOR, VANISHING-COFACTOR LIMITS, AND COUNTERFAMILIES
  (100% zero-import, prime-free, D_N = 1):
  (a1) Exact algebraic engine: P_(N,p,q)(1 - w) = sum_(k=0)^p (-1)^(p-k)
  binom(N+q, k) binom(N-1-k, p-k) w^k; the remainder E_(N,p,q)(z) =
  (1 - z)^N Q_(N,p,q)(z) - P_(N,p,q)(z) equals (-1)^(p+1) ((N+q)! /
  (p! q! (N-p-1)!)) z^s int_0^1 t^q (1 - t)^p (1 - t z)^(N-p-1) dt and is
  divisible by z^s in Z[z]; the Wronskian satisfies P_p Q_(p+1) - P_(p+1) Q_p
  = (-1)^p binom(N+q, s) binom(s, q) z^s != 0; and every prime ell >= 5
  satisfying the defect-2 Kummer inequality
    floor(p*/ell) + floor(q/ell) + floor((N - p* - 1)/ell) + 2 <= floor((N + q)/ell)
  at BOTH p* = p and p* = p + 1 divides all four polynomials P_p, Q_p,
  P_(p+1), Q_(p+1) coefficientwise. For any positive integer D coprime to 6
  dividing all four polynomials with ln D >= sigma N (sigma >= 0) and
  p = floor(a_* N), q = floor(b_* N) (N >= N_0), concave entropy tangents
  with explicit prefactors (54, 72, 2)(1 + b_*) N (top N + 1) certify rates
  D_rate, P_rate, Q_rate obeying the master inequality
    min(K, D_rate N) <= max(H_active + P_rate N, log_2 |c| + Q_rate N),
  where (K, H_active) = (L, log_2 |a|) at Place 2 and (theta M, log_2 |b|)
  at Place 3.
  (a2) Prime-free arbitrary-orbit growth: On any consecutive segment of true
  troughs with all heights h_i >= 20,000,
    h_r <= (21/20) (77739/50000)^(r - b) h_b   (mu = 1.55478),
  giving cycle-floor constant 1/ln(1.55478) = 2.265857314... > 2.26585.
  (a3) Prime-free single-hop floor (Place 3, (13/25, 21/50), L >= 6000,
  theta M >= L): log_2 |c| <= 0.23304 L implies log_2 |b| >= 0.003136 L
  (safe rounding; unrounded L = 3 N slope is 0.003137941... < 0.003138).
  (a4) Prime-free vanishing-cofactor limits: Along a divergent sequence of
  true troughs with alpha_i -> 0, limsup h_(i+1)/h_i <= 1.49096 (unbounded
  contraction counts v_i) and <= 1.216 on consecutive ordinary deep starts.
  (a5) Zero-height counterfamilies: Solutions to 9^j == -7 + 2^n (mod 2^(n+1))
  (n >= 4, d = 2 j, m = 1, g = 3, d' = n - 3, c = 7) give arbitrarily large
  exponents with H = 0, while d' = 2 * 3^t - 1, d = t + 1, g = 1, m' = 1,
  c = 1 (t >= 1) give arbitrarily large exponents with H' = 0.
  (b) KUMMER ANALYTIC DIVISOR, CERTIFIED ONE-SIDED HEADROOM, AND VANISHING-
  COFACTOR DIVERGENCE KILL (conditional strictly on Chebyshev Triple B:
  BKLNW 2021 Corollary 2.1, Rosser-Schoenfeld 1975 Theorem 6, and Schoenfeld
  1976 Theorem 6*):
  (b1) Exact 77-cell analytic divisor at (13/25, 13/25), N_0 = 6.25 * 10^7
  (valid even under upper factor 10001/10000): the disjoint defect-2 prime
  cells certify saving sigma_new = 0.328664391... > 16433/50000 = 0.32866.
  (b2) Certified one-sided single-hop headroom at N_0 = 6.25 * 10^7 on
  a 3^M + c = b 2^L (invariant under dividing a, b, c by gcd(a, b, c);
  exceeding L13743's 2^(-48) by > 5.40 * 10^12 x to > 6.35 * 10^13 x):
  - Place 2 (3/5, 2/5), N = floor(M/2) >= 6.25 * 10^7, L >= 3 N - 1:
    log_2 |c| <= 0.4058 theta M implies log_2 |a| >= 0.03406 theta M;
  - Place 3 (3/5, 9/25), N = floor(L/3) >= 6.25 * 10^7, theta M >= L:
    log_2 |c| <= 0.43834 L implies log_2 |b| >= 0.019208 L (unrounded
    0.019208130... < 0.01921);
  - Place 3 (11/25, 13/25), N = floor(L/3) >= 6.25 * 10^7, theta M >= L:
    log_2 |c| <= 0.19855 L implies log_2 |b| >= 0.22589 L (unrounded
    clearance 0.198554631... < 0.1986).
  (b3) Vanishing-cofactor Chebyshev B limits: Along a divergent sequence of
  true troughs with alpha_i -> 0, limsup h_(i+1)/h_i <= 1.36405 (unbounded
  v_i), while on consecutive ordinary deep starts limsup h_(i+1)/h_i <=
  0.891 < 1, so no divergent positive integer orbit has alpha_i -> 0 with
  v_i = 1 eventually.
  (c) ARBITRARY-ORBIT mu = 1.4409 GROWTH, RESTRICTED COFACTOR BASES, AND
  SIMULTANEOUS W1-W4 LINEAR HEADROOM (conditional strictly on Chebyshev
  Triple A: BKLNW 2021 Corollary 2.1, Schoenfeld 1976 Theorem 6*, and BKLNW
  2021 Theorem 1 / Table 14 for x > e^20; Rosser-Schoenfeld 1975 not used):
  (c1) Arbitrary-orbit true-trough transport: Whenever N + 1 consecutive true
  troughs have h_i >= 5 * 10^10 (arbitrary intermediate depth-one runs, zero
  cyclicity),
    h_N <= (11/10) (14409/10000)^N h_0   (mu = 1.4409),
  certified over 182 rate rows (5,122 Kummer cells), 848 roots, 5,053 witness
  boxes, and a 31-state Lyapunov matrix (cycle-floor constant
  1/ln(1.4409) = 2.737716480... > 2.7377).
  (c2) Restricted cofactor-cap per-true-trough bases (h_i >= 5 * 10^10):
  under alpha_i <= A at every true trough, h_N <= C_A mu_A^N h_0 with
  (A, mu_A, C_A) = (1/50, 1.372, 1), (1/10, 1.385, 1), and
  (1/4, 1.43, 9972785485275/9826885173248 = 1.0148470557... < 1.014848).
  (c3) Simultaneous source and target linear headroom for W1-W4 (L13743(b2)):
  For any single scheduled ordinary hop of W1-W4 with source depth
  d >= 2 * 10^9 (and likewise after dividing m, m', c by gcd(m, m')), both
  floors hold simultaneously:
  - W1, W3: H >= 0.231 d and H' >= 0.316 d (rows (13/25, 12/25));
  - W2: H >= 0.075 d and H' >= 0.108 d (Place 2 (3/5, 11/25), Place 3 (14/25, 2/5));
  - W4: H >= 0.065 d and H' >= 0.668 d (Place 2 (7/25, 8/25), Place 3 (12/25, 26/25)).
  In particular every single hop of W1-W4 at d >= 2 * 10^9 simultaneously
  satisfies H > 0.03406 Z_card and H' > 0.01921 L (with unbalanced W4 handled
  via its dedicated custom rows rather than balanced Place-2 (3/5, 2/5)).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L577
  - L13743
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T20:15:39Z
---

# theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_proof|_proof]]: Complete proof of L13767: hypergeometric Pade polynomials at z=-8,9, Beta
integral remainder, shifted numerator, closed-form Wronskian, defect-2
Kummer prime-cell divisibility at both p and p+1, concave entropy tangent
bounds with prefactors (54, 72, 2), prime-free 1.55478 growth and
counterfamilies, Chebyshev Triple B 77-cell divisor and headroom / 0.891
kill, and Chebyshev Triple A 1.4409 growth, restricted graphs, and W1-W4
simultaneous floors.

[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence/_index|evidence/]]: Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite
for L13767 checking exact Pade Beta/Wronskian identities, the complete
prime-free mu=1.55478 forest (841 roots, 498 witnesses), defect-2 Kummer
divisibility, 77-cell analytic divisor, Triple B single-hop rows and
rounding controls, the complete Triple A mu=1.4409 forest (182 rows, 848
roots, 5,053 witnesses), restricted graphs, and W1-W4 simultaneous floors.

***

**Establishes the effective hypergeometric $p$-adic Padé method at $z = -8, 9$ with defect-$2$ Kummer prime-cell divisor $D_N$ (certified at both adjacent degrees $p$ and $p + 1$), strictly fenced into three dependency tiers: (a) 100% zero-import prime-free engine, arbitrary-orbit growth $\mu = 1.55478$ ($H \ge 20{,}000$), single-hop floor `0.23304 / 0.003136` ($L \ge 6000$), vanishing-cofactor limits `1.49096 / 1.216`, and both zero-height counterfamilies; (b) Chebyshev Triple B $77$-cell analytic divisor $\sigma_{\mathrm{new}} = 0.328664391... > 0.32866$, one-sided linear headroom up to `0.22589 L` and `0.019208 L` / `0.03406 Z` ($> 5.40 \times 10^{12}\times$ to $6.35 \times 10^{13}\times$ sharper than `L13743`'s $2^{-48}$), and the vanishing-cofactor limit `0.891 < 1` at $v_i = 1$; and (c) Chebyshev Triple A arbitrary-orbit growth $\mu = 1.4409$ ($H \ge 5 \times 10^{10}$), restricted cofactor-cap bases `1.372 / 1.385 / 1.43`, and simultaneous source/target linear headroom on `W1`–`W4` ($d \ge 2 \times 10^9$).**

## Statement

Let $\theta := \log_2 3 = 1.5849625007...$. For integers $0 \le p < N - 1$
and $q \ge 0$, define the hypergeometric Padé polynomials

$$
P_{N, p, q}(z) := \sum_{j = 0}^p (-z)^j \binom{p + q - j}{q} \binom{N + q}{j},
\qquad
Q_{N, p, q}(z) := \sum_{j = 0}^q z^j \binom{p + q - j}{p} \binom{N - p - 1 + j}{j},
$$

and put $s := p + q + 1$. On any integer relation $a \cdot 3^M + c = b \cdot 2^L$
($M, L \ge 1$; nonzero integers $a, b, c$ of either sign), **Place 2** takes
$z = -8, N = \lfloor M/2 \rfloor$ and **Place 3** takes
$z = 9, N = \lfloor L/3 \rfloor$. On an ordinary shortcut-$T$ hop
$2^{g + d'} m' = 3^d m + 2^g - 1$, write $H = \log_2 m$, $H' = \log_2 m'$,
$Z_{\mathrm{card}} = \theta d + H$, and $L = g + d'$. No cyclicity or $F_{71}$
hypothesis is used in any clause.

- **(a) Zero-import prime-free Padé engine, $\mu = 1.55478$ growth, single-hop
  floor, vanishing-cofactor limits, and counterfamilies (100% zero-import,
  prime-free, $D_N = 1$).**
  1. *(Exact algebraic engine & defect-2 Kummer divisibility)* The shifted
     numerator obeys
     $P_{N,p,q}(1 - w) = \sum_{k=0}^p (-1)^{p-k} \binom{N+q}{k} \binom{N-1-k}{p-k} w^k$;
     the remainder
     $E_{N,p,q}(z) := (1 - z)^N Q_{N,p,q}(z) - P_{N,p,q}(z)$ has the exact
     Beta integral representation
     $(-1)^{p+1} \frac{(N+q)!}{p!\,q!\,(N-p-1)!} z^s \int_0^1 t^q (1 - t)^p (1 - t z)^{N-p-1}\, dt$
     and satisfies $z^s \mid E_{N,p,q}(z)$ in $\mathbb{Z}[z]$; the Wronskian
     satisfies
     $P_p Q_{p+1} - P_{p+1} Q_p = (-1)^p \binom{N+q}{s} \binom{s}{q} z^s \ne 0$;
     and every prime $\ell \ge 5$ satisfying the **defect-2 Kummer inequality
     at BOTH $p^* = p$ and $p^* = p + 1$**,
     $\lfloor p^*/\ell \rfloor + \lfloor q/\ell \rfloor + \lfloor (N - p^* - 1)/\ell \rfloor + 2 \le \lfloor (N + q)/\ell \rfloor$,
     divides all four polynomials $P_p, Q_p, P_{p+1}, Q_{p+1}$
     coefficientwise. For any positive integer $D$ coprime to $6$ dividing
     all four polynomials with $\ln D \ge \sigma N$ ($\sigma \ge 0$) and
     $p = \lfloor a_* N \rfloor$, $q = \lfloor b_* N \rfloor$ ($N \ge N_0$),
     concave entropy tangents with explicit prefactors
     $(54, 72, 2)(1 + b_*) N (\mathrm{top}\,N + 1)$ certify rates
     $D_{\mathrm{rate}}, P_{\mathrm{rate}}, Q_{\mathrm{rate}}$ satisfying
     $\min(K, D_{\mathrm{rate}} N) \le \max(H_{\mathrm{active}} + P_{\mathrm{rate}} N, \log_2 |c| + Q_{\mathrm{rate}} N)$,
     where $(K, H_{\mathrm{active}}) = (L, \log_2 |a|)$ at Place 2 and
     $(\theta M, \log_2 |b|)$ at Place 3.
  2. *(Prime-free arbitrary-orbit growth)* On any consecutive segment of true
     troughs with all heights $h_i \ge 20{,}000$,
     $h_r \le \frac{21}{20}(77739/50000)^{r - b} h_b$ ($\mu = 1.55478$,
     certified via $7$ prime-free rows, $841$ roots, $477$ active witness
     boxes across $498$ memo entries, and a $29$-state Lyapunov matrix;
     cycle-floor constant $1/\ln(1.55478) = 2.265857314... > 2.26585$).
  3. *(Prime-free single-hop floor)* At Place 3, $(a_*, b_*) = (13/25, 21/50)$,
     $L \ge 6000$ ($N_0 = 2000$), $\theta M \ge L$:
     $\log_2 |c| \le 0.23304 L \implies \log_2 |b| \ge 0.003136 L$ (safe
     rounding; unrounded $L = 3 N$ slope is $0.003137941... < 0.003138$).
  4. *(Prime-free vanishing-cofactor limits)* Along a divergent sequence of
     true troughs with $\alpha_i \to 0$,
     $\limsup h_{i+1}/h_i \le 1.49096$ (unbounded $v_i$) and $\le 1.216$ on
     consecutive ordinary deep starts.
  5. *(Zero-height counterfamilies)* Solutions to
     $9^j \equiv -7 + 2^n \pmod{2^{n+1}}$ ($n \ge 4$, $d = 2 j$, $m = 1$,
     $g = 3$, $d' = n - 3$, $c = 7$) realize arbitrarily large exponents with
     $H = 0$, while $d' = 2 \cdot 3^t - 1$, $d = t + 1$, $g = 1$, $m' = 1$,
     $c = 1$ ($t \ge 1$) realize arbitrarily large exponents with $H' = 0$.

- **(b) Kummer analytic divisor, certified one-sided headroom, and
  vanishing-cofactor divergence kill** *(conditional strictly on **Chebyshev
  Triple B**:
  [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW (2021) Corollary 2.1]],
  [[../library/rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6|Rosser–Schoenfeld (1975) Theorem 6]],
  and
  [[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld (1976) Theorem 6*]])*.
  1. *(77-cell analytic divisor)* At $(13/25, 13/25)$ and
     $N_0 = 6.25 \times 10^7$ (even with upper factor $10001/10000$), the
     $77$ disjoint defect-$2$ prime cells certify
     $\sigma_{\mathrm{new}} = 0.328664391... > 16433/50000 = 0.32866$.
  2. *(Certified one-sided single-hop headroom at $N_0 = 6.25 \times 10^7$)*
     On any integer relation $a \cdot 3^M + c = b \cdot 2^L$ (and after
     dividing $a, b, c$ by $\gcd(a, b, c)$), with safe lower-bound roundings:
     Place 2 $(3/5, 2/5)$ ($N = \lfloor M/2 \rfloor \ge 6.25 \times 10^7, L \ge 3 N - 1$)
     gives $\log_2 |c| \le 0.4058\,\theta M \implies \log_2 |a| \ge 0.03406\,\theta M$;
     Place 3 $(3/5, 9/25)$ ($N = \lfloor L/3 \rfloor \ge 6.25 \times 10^7, \theta M \ge L$)
     gives $\log_2 |c| \le 0.43834 L \implies \log_2 |b| \ge 0.019208 L$
     (unrounded $0.019208130... < 0.01921$); and Place 3 $(11/25, 13/25)$
     (same scale) gives
     $\log_2 |c| \le 0.19855 L \implies \log_2 |b| \ge 0.22589 L$ (unrounded
     clearance $0.198554631... < 0.1986$). Relative to
     [[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743]]'s
     $2^{-48}$, the Place-3 headroom gains exceed $5.40 \times 10^{12}\times$
     and $6.35 \times 10^{13}\times$.
  3. *(Vanishing-cofactor Chebyshev B limits)* Along a divergent sequence of
     true troughs with $\alpha_i \to 0$, $\limsup h_{i+1}/h_i \le 1.36405$
     (unbounded $v_i$), whereas on consecutive ordinary deep starts
     $\limsup h_{i+1}/h_i \le 0.891 < 1$, so no divergent positive integer
     orbit has $\alpha_i \to 0$ with $v_i = 1$ eventually.

- **(c) Arbitrary-orbit $\mu = 1.4409$ growth, restricted cofactor bases, and
  simultaneous `W1`–`W4` linear headroom** *(conditional strictly on
  **Chebyshev Triple A**:
  [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW (2021) Corollary 2.1]],
  [[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld (1976) Theorem 6*]],
  and
  [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|BKLNW (2021) Theorem 1 / Table 14]]
  for $x > e^{20}$; Rosser–Schoenfeld 1975 is not used)*.
  1. *(Arbitrary-orbit $\mu = 1.4409$ transport)* Whenever $N + 1$
     consecutive true troughs have $h_i \ge 5 \times 10^{10}$ (arbitrary
     intermediate depth-one contractions, zero cyclicity),
     $h_N \le \frac{11}{10}(14409/10000)^N h_0$, certified over $182$ rate
     rows ($5{,}122$ Kummer cells, of which $96$ use BKLNW $e^{20}$ and
     $5{,}026$ use Sch 76), $848$ roots, $5{,}053$ witness boxes, $4{,}310$
     direct leaves, and a $31$-state Lyapunov matrix (cycle-floor constant
     $1/\ln(1.4409) = 2.737716480... > 2.7377$).
  2. *(Restricted cofactor-cap bases)* Under $\alpha_i \le A$ at every true
     trough ($h_i \ge 5 \times 10^{10}$), $h_N \le C_A \mu_A^N h_0$ with
     $(A, \mu_A, C_A) = (1/50, 1.372, 1)$, $(1/10, 1.385, 1)$, and
     $(1/4, 1.43, 9972785485275/9826885173248 = 1.0148470557... < 1.014848)$.
  3. *(Simultaneous `W1`–`W4` linear headroom at $d \ge 2 \times 10^9$)* For
     any single scheduled ordinary hop of `W1`–`W4` (`L13743(b2)`) with
     $d \ge 2 \times 10^9$ (and after dividing $m, m', c$ by $\gcd(m, m')$),
     both source and target floors hold simultaneously:

| Schedule | Source $H = \log_2 m$ | Target $H' = \log_2 m'$ | Place-2 row | Place-3 row |
|---|---:|---:|---|---|
| `W1`, `W3` | $\ge 0.231 d$ | $\ge 0.316 d$ | $(13/25, 12/25)$ | $(13/25, 12/25)$ |
| `W2` | $\ge 0.075 d$ | $\ge 0.108 d$ | $(3/5, 11/25)$ | $(14/25, 2/5)$ |
| `W4` | $\ge 0.065 d$ | $\ge 0.668 d$ | $(7/25, 8/25)$ | $(12/25, 26/25)$ |

     In particular, every single hop of `W1`–`W4` at $d \ge 2 \times 10^9$
     simultaneously obeys $H > 0.03406\, Z_{\mathrm{card}}$ and
     $H' > 0.01921 L$ (with unbalanced `W4`, where $L = d + 2 < 3 \lfloor d/2 \rfloor - 1$,
     handled by its dedicated unbalanced rows rather than balanced Place-2
     `(3/5, 2/5)`).

The complete proof is on [the proof page](_proof.md).

## What it says

Evaluating hypergeometric Padé approximants to $(1 - z)^N$ at the $2$-adic
and $3$-adic points $z = -8$ ($1 - z = 3^2$) and $z = 9$ ($1 - z = -2^3$)
lets degree scale linearly with the exponents $M/2$ or $L/3$. Consequently,
in the master inequality
$\min(K, D N) \le \max(H_{\mathrm{active}} + P N, \log_2 |c| + Q N)$,
the active cofactor height ($\log_2 |a|$ at Place 2 or $\log_2 |b|$ at
Place 3) enters **additively** rather than multiplicatively as in Matveev's
linear forms in logarithms. This delivers one-sided linear headroom of order
$10^{-2}$–$10^{-1}$ (over $10^{12}$–$10^{13}\times$ sharper than `L13743`'s
$2^{-48}$) and proves exponential lower bounds on $|2^L b - 3^M a|$ even when
one cofactor has positive linear height in $L$. Dividing out the product
$D_N$ of primes $\ell \ge 5$ lying in disjoint defect-$2$ Kummer cells at
both $p$ and $p + 1$ lowers $P$ and $Q$ simultaneously by $\sigma / \ln 2$
bits per $N$, sharpening arbitrary-orbit growth from $\mu = 1.55478$
(prime-free) to $\mu = 1.4409$ (Triple A), pushing the ordinary
vanishing-cofactor limit below $1$ (`0.891 < 1`), and certifying
simultaneous source and target floors on all four schedules `W1`–`W4`.

## What it does not give

- **Single-hop clearance wall strictly below $0.50$ and $0.60$.** Even
  asymptotically as $N \to \infty$ with full Prime Number Theorem savings,
  single-hop defect-$2$ Kummer Padé at $z = -8, 9$ stalls near
  $g / L \le 0.4591$ (Place 3) and $0.4352$ (Place 2), leaving the
  `[0.46, 0.60]` band inside `L13743(a1)`'s `2 G <= 3 d'` untouched on a
  single hop. (See
  [[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
  for the two-hop differencing bridge across `[0.46, 0.60]`.)
- **No replacement for Rhin / Baker on pure $|2^L - 3^M|$ ($a = b = 1$).**
  Here Padé gives $|2^L - 3^M| \ge 2^{0.43834 L}$, whereas Rhin gives
  $2^{L - O(\log L)}$; Padé wins when cofactors have positive linear height.
- **Strict rounding sensitivity and conditional Chebyshev imports.** Rounding
  `0.019208` up to `0.01921`, `0.19855` up to `0.1986`, or `0.003136` up to
  `0.003138` breaks the single-hop certificates at $N_0$. Clauses `(b)` and
  `(c)` depend on the named published Chebyshev $\vartheta(x)$ bounds at
  their library read status (*claims checked; proofs not verified*), while
  Clause `(a)` has zero external imports.

## What was on file and what is new

- **On file:** `L13743` proved two-sided linear headroom $\max(1, H, H') > 2^{-48} Z$
  on `2 G <= 3 d'` via Matveev (2000) and source-only $\ln \max(2, m) > 2^{-48} d$
  for $d' \ge d/2$ via Bugeaud–Laurent (1996), plus `W1`–`W4` exclusions.
- **New here:** the self-contained $p$-adic hypergeometric Padé engine at
  $z = -8, 9$ with defect-$2$ Kummer divisibility at both $p$ and $p + 1$;
  zero-cyclicity arbitrary-orbit growth $\mu = 1.55478$ (zero-import) and
  $\mu = 1.4409$ (Triple A) plus restricted cofactor-cap bases
  `1.372 / 1.385 / 1.43`; the exact $77$-cell analytic divisor
  $\sigma_{\mathrm{new}} > 0.32866$; safe-rounded one-sided single-hop
  headroom floors ($> 10^{12}$–$10^{13}\times$ sharper than `L13743`),
  vanishing-cofactor limits including `0.891 < 1` at $v_i = 1$ (whose
  divergence exclusion `L13766(b1)` already gives zero-import), both
  zero-height counterfamilies, and simultaneous source/target linear floors
  on `W1`–`W4` (fixing unbalanced `W4` via custom rows).

## Standing

Proved, tier 0 (author-recorded by Plasma AI), strictly fenced by clause:
Clause `(a)` is 100% zero-import and prime-free; Clause `(b)` is conditional
on Chebyshev Triple B; Clause `(c)` is conditional on Chebyshev Triple A.
No independent review record is filed, and no Lean declaration covers this
card.

**Dependency roles.**

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)]]
  supplies the shortcut-$T$ anchor-bank hop identity used to frame the
  ordinary-hop and `W1`–`W4` specializations.
- [[theory/g1_tower/L13743_effective_linear_headroom_and_sharp_return_finiteness/_index|L13743 (tier 0)]]
  supplies the `W1`–`W4` schedule definitions (`L13743(b2)`) and the $2^{-48}$
  headroom benchmark compared in Clauses `(b2)` and `(c3)`.
- [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW (2021), Corollary 2.1 (read status: claims checked, proof not verified)]]
  supplies $\vartheta(x) \le (1 + 193378/10^{13}) x$ ($x \ge 0$) consumed in
  Clauses `(b)` and `(c)`.
- [[../library/rosser_schoenfeld_1975_sharper_bounds_chebyshev/theorem_6|Rosser–Schoenfeld (1975), Theorem 6 (read status: claims checked, proof not verified)]]
  supplies $\vartheta(x) \ge (499/500) x$ ($x \ge 487{,}381$) consumed
  strictly in Clause `(b)` (load-bearing on all three Triple B rows at
  $N_0 = 6.25 \times 10^7$; unused in Clauses `(a)` and `(c)`).
- [[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld (1976), Theorem 6* (read status: claims checked, proof not verified)]]
  supplies $\vartheta(x) \ge (998697/10^6) x$ ($x \ge 1{,}155{,}901$)
  consumed in Clauses `(b)` and `(c)` ($5{,}026/5{,}122$ Triple A cells).
- [[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/theorem_1_table_14|BKLNW (2021), Theorem 1 and Table 14 (read status: claims checked, proof not verified)]]
  supplies $\vartheta(x) \ge (1 - 91639/10^9) x$ ($x > e^{20}$) consumed
  strictly in Clause `(c)` (load-bearing on $96/182$ Triple A rows; unused in
  Clauses `(a)` and `(b)`).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/evidence/main.py
```

Default (full) mode finishes in under five seconds using exact Python
`int`/`Fraction` arithmetic and 256-bit `flint.arb` ball arithmetic (zero
bare `assert`s). Pass `--quick` for a faster check skipping only the
prime-sieve boundary loop and shortening the small-$N$ sweep.

## Roadmap

- [ ] File an independent adversarial review under `docs/verification.md` to
      promote to tier 1 (and independently verify the three Chebyshev
      $\vartheta(x)$ bounds if clearing external read-status debt for Clauses
      `(b)` and `(c)`).
- [ ] Extend the two-hop differencing technique of
      [[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|L13768]]
      and multi-edge Padé cuts toward closing the remaining cofactor regimes
      of [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
