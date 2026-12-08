---
name: theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_proof
desc: |
  Proof of L13698: minimal semistable Collatz Frey curves and 3-square
  curves, Szpiro dominance and Dedekind base-change cancellation, Serre
  uniformity, CM-torsion, canonical and Faltings heights, class-group
  l-torsion vs. elementary 2-descent, and 4-part DEN(c, C) obstruction.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T06:00:00Z
---

# theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_proof

[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_index|..]]

***

This page proves
[[theory/spine_potential/L13698_collatz_frey_curves_szpiro_serre_torsion_classgroups/_index|L13698]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/_index|L13668]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/_index|L13669]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13644_class_groups_and_fields/_index|L13644]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13663_serre_uniformity_question/_index|L13663]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13670_torsion_conjecture/_index|L13670]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13660_lang_silverman_conjecture/_index|L13660]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13659_height_conjecture/_index|L13659]].
Clause (a), the Dedekind cancellation, the elementary divisor and $2$-descent
bounds, and Clause (d2) are unconditional.

## 1. Proof of Clause (a) (minimal semistable Collatz Frey and 3-square curves)

### 1.1 Clause (a1): Globally minimal semistable $W_{\min}/\mathbb{Z}$

Let $(A_0, B_0, C_0)$ be coprime nonzero integers with $A_0 + B_0 = C_0$,
$A_0 \equiv -1 \pmod 4$, and $16 \mid B_0$. Applying the
$\mathbb{Q}$-isomorphism $(X, Y) = (4x, 8y + 4x)$ ($u = 2, r = 0, s = 1, t = 0$)
to $E_{A_0, B_0} : Y^2 = X(X - A_0)(X + B_0)$ gives the integral Weierstrass
model $W_{\min} : y^2 + xy = x^3 + a_2 x^2 + a_4 x$ with
$a_1 = 1$, $a_2 = (B_0 - A_0 - 1)/4 \in \mathbb{Z}$, $a_3 = 0$,
$a_4 = -A_0 B_0 / 16 \in \mathbb{Z}$, and $a_6 = 0$. Standard Tate formulas
yield

$$
b_2 = B_0 - A_0, \quad b_4 = -\frac{A_0 B_0}{8}, \quad b_6 = 0, \quad b_8 = -\left(\frac{A_0 B_0}{16}\right)^2,
$$

$$
c_4 = A_0^2 + A_0 B_0 + B_0^2 = \frac{1}{2}(A_0^2 + B_0^2 + C_0^2), \quad c_6 = -\frac{1}{2}(B_0 - A_0)(2 A_0 + B_0)(A_0 + 2 B_0), \quad \Delta_{\min} = \frac{(A_0 B_0 C_0)^2}{256}.
$$

Writing $\{|A_0|, |B_0|, |C_0|\} = \{x, M - x, M\}$ with $x \in (0, M)$ gives
$c_4 = M^2 - x(M - x) \in [\frac{3}{4} M^2, M^2]$. Because $A_0$ is odd and
$B_0$ is even, $c_4 \equiv 1 \pmod 2$. For any odd prime $p \mid A_0 B_0 C_0$,
pairwise coprimality gives $c_4 \equiv B_0^2, A_0^2, A_0^2 \not\equiv 0 \pmod p$
according as $p \mid A_0, B_0, C_0$. Hence $\gcd(c_4, \Delta_{\min}) = 1$,
certifying global minimality (`IsGloballyMinimal`), everywhere semistable
reduction of Kodaira type $I_{v_p(\Delta_{\min})}$, and exact conductor
$N_E = \operatorname{rad}(\Delta_{\min})$ (equal to $\operatorname{rad}(A_0 B_0 C_0)$
when $32 \mid B_0$ and $\frac{1}{2}\operatorname{rad}(A_0 B_0 C_0)$ when
$16 \parallel B_0$, where $v_2(\Delta_{\min}) = 0$).

Since $n_p := v_p(\Delta_{\min})$ is always even ($2 v_2(B_0) - 8$ at $p = 2$,
$2 v_p(A_0 B_0 C_0)$ at odd $p$), the local Tamagawa number is $c_p = n_p$
(split multiplicative) or $c_p = 2$ (non-split). At $p = 2$ with $32 \mid B_0$,
$a_4$ is even and the tangent cone $y^2 + xy + a_2 x^2 \in \mathbb{F}_2[x, y]$
splits over $\mathbb{F}_2$ iff $a_2 \equiv 0 \pmod 2 \iff A_0 \equiv -1 \pmod 8$.
At odd $p \mid A_0 B_0 C_0$, reducing $-c_6 c_4 \pmod p$ gives $B_0^5$,
$-A_0^5$, or $A_0^5$ according as $p \mid A_0, B_0, C_0$, yielding the exact
Legendre symbols $\bigl(\frac{B_0}{p}\bigr)$, $\bigl(\frac{-A_0}{p}\bigr)$,
and $\bigl(\frac{A_0}{p}\bigr)$. On Family F1 ($3^k + D = 2^E$, $E \ge 4$),
$(A_0, B_0, C_0) = (3^k, -2^E, -D)$ for odd $k$ and $(-3^k, 2^E, D)$ for even
$k$ yields: at $p = 2$ ($E \ge 5$), split iff $k$ is even; at $p = 3$,
$\bigl(\frac{(-1)^k 2^E}{3}\bigr) = (-1)^{E - k}$, so split iff
$E \equiv k \pmod 2$; $v_3(j) = -v_3(\Delta_{\min}) = -2k \le -2 < 0$,
proving non-CM by Deuring's integrality theorem for CM $j$-invariants; and
$4 \cdot 2^{\omega(D)} \le \prod c_p \le (2E - 8)(2k)\prod_{p \mid D} 2 v_p(D)$
for $E \ge 5$.

### 1.2 Clause (a2): 3-square Collatz elliptic curve $E^{\mathrm{prod}}_{w; t_0, t_1, t_2}$

For shift $d \in \mathbb{Q}^\times$ and parity word $w \in \{0, 1\}^n$,
$L_t(x) = \frac{3^{o_t}}{2^t} x + \frac{d\,\rho_t(w)}{2^t}$ has root
$r_t = -d\,\rho_t(w)/3^{o_t}$. By induction on $t_j - t_i$,
$\rho_{t_j}(w) = 3^{o_{t_j} - o_{t_i}} \rho_{t_i}(w) + 2^{t_i} \rho(w[t_i : t_j))$,
so $r_{t_i} - r_{t_j} = d \cdot 2^{t_i} \rho(w[t_i : t_j))/3^{o_{t_j}}$.
Thus $r_{t_0}, r_{t_1}, r_{t_2}$ are pairwise distinct iff
$o_{t_0} < o_{t_1} < o_{t_2}$. With
$U := 3^{o_{t_2} - o_{t_1}} \rho(w[t_0 : t_1))$,
$V := 2^{t_1 - t_0} \rho(w[t_1 : t_2))$, and $W := \rho(w[t_0 : t_2)) = U + V$,
the cross-ratio is $\lambda = (r_{t_0} - r_{t_2})/(r_{t_0} - r_{t_1}) = W/U$,
so $\lambda - 1 = V/U$ and
$j(E^{\mathrm{prod}}_{w; t_0, t_1, t_2}) = 256(\lambda^2 - \lambda + 1)^3 / (\lambda^2(\lambda - 1)^2) = 256(U^2 + UV + V^2)^3 / (U^2 V^2 (U + V)^2)$,
independent of $d$. For any nonempty word $w'$ with at least one odd bit
(last odd index $k^*$), $\rho(w') = 3\rho_{k^*}(w') + 2^{k^*} \equiv 2^{k^*} \not\equiv 0 \pmod 3$.
Hence $v_3(U) = o_{t_2} - o_{t_1} \ge 1$ and $v_3(V) = v_3(U + V) = v_3(U^2 + UV + V^2) = 0$,
giving $v_3(j) = -2(o_{t_2} - o_{t_1}) \le -2 < 0$ and universal non-CM.

## 2. Proof of Clause (b) (Szpiro bounds, dominance, and Dedekind cancellation)

Substituting Clause (a1) into `L13669.OverRationals` gives
$h_F(W_{\min}) \le \log B$, $c_4^3 \le B^{12}$, and
$\prod c_p(W_{\min}) \le (2k)^{2^k} B^{12/k}$. Using $c_4 \ge \frac{3}{4} M^2$
(so $\frac{27}{64} M^6 \le B^{12}$ and $(64/27)^{1/6} = 2/\sqrt{3}$) gives
$M \le \frac{2}{\sqrt{3}} B^2 = \frac{72}{\sqrt{3}} K_{\mathrm{Szp}}(n)^{1 + \frac{5}{n + 1}} (36 N_E)^{1 + \frac{6}{n + 1}}$
(notice $|c_4|^3$ is essential when $|D| \ll 2^E$, as $|\Delta_{\min}|$ alone
loses $1/3$ of the exponent on $2^E$).

- **Dominance hierarchy:**
  1. For any target $abc$-exponent $1 + \frac{1}{m + 1}$ ($m \ge 0$),
     `L13669.OverRationals` requires $\frac{6}{n + 1} \le \frac{1}{m + 1}$,
     i.e., $n \ge 6m + 5$, giving inner tower-3 seed $12(6m + 5) + 150 = 72m + 210$
     versus `L13637`'s $12m + 90$ (at $m = 5$, exponent $7/6$: $570$ vs. $150$).
     Over $\mathbb{Q}$, `L13668.OverRationals` coincides identically with the
     first conjunct of `L13669.OverRationals`.
  2. `L13669.OverField` at $d = 1, m_{\mathrm{Szp}} = 0$ has additive
     constant $C^*(1, 0) = 7 \cdot 2^{2^{24^{160} \cdot 1764}} + 72$, whose
     exponentiation has inner tower-3 argument
     $24^{160} \cdot 1764 = 10^{224.08\dots} \gg 570$, strictly weaker than
     `L13669.OverRationals` (and `L13668.OverField` is tower-$200$).
  3. On `L4770`/`L580` ($r = 2, R = 3, d = 1, n = 0$), `L13653` gives
     $\log_2 \log_2 B(2, 3, 1, 0) = 76\log_2 96 + 14 = 514.457\dots$, whereas
     `L13637` at $m = 0$ already has $\log_2 \log_2 \log_2 K_{\mathrm{abc}}(0) = 90$,
     i.e., $\log_2 \log_2 (\log K_{\mathrm{abc}}(0)) = 2^{90} = 1.2379\dots \times 10^{27}$,
     one full exponential tower level higher.
- **Tamagawa divisor redundancy:** For any prime $p \ge 2^k$ and $n \ge 1$,
  $p^{n/k} \ge 2^n \ge n$; for $p < 2^k$ (fewer than $2^k$ primes),
  $\max_{n \ge 1} (n / p^{n/k}) \le \frac{k}{e \ln 2} < k$. Hence
  $\prod_{p \mid \Delta_{\min}} c_p \le \prod_{p \mid \Delta_{\min}} v_p(\Delta_{\min}) \le k^{2^k} |\Delta_{\min}|^{1/k} < (2k)^{2^k} B^{12/k}$
  holds unconditionally from $|\Delta_{\min}| \le B^{12}/1728$ alone.
- **Dedekind base-change cancellation:** Because $W_{\min}$ is everywhere
  semistable, for any number field $F/\mathbb{Q}$ of degree $d \ge 2$,
  $\operatorname{logMinDisc}((W_{\min})_F) = \log|\Delta_{\min}|$ and
  $\operatorname{logTameCond}((W_{\min})_F) = \frac{1}{d}\sum_{p \mid N_E}\sum_{\mathfrak{p} \mid p} f(\mathfrak{p}/p)\log p \le \log N_E$.
  By Dedekind's discriminant theorem, $v_{\mathfrak{p}}(\mathfrak{D}_{F/\mathbb{Q}}) \ge e(\mathfrak{p}/p) - 1$
  (equality iff $\mathfrak{p}$ is tamely ramified), so for every $p \mid N_E$,

  $$
  \frac{1}{d}\sum_{\mathfrak{p} \mid p} f(\mathfrak{p}/p)\bigl(1 + v_{\mathfrak{p}}(\mathfrak{D}_{F/\mathbb{Q}})\bigr) \;\ge\; \frac{1}{d}\sum_{\mathfrak{p} \mid p} f(\mathfrak{p}/p)\, e(\mathfrak{p}/p) = 1,
  $$

  while primes $p \nmid N_E$ contribute $\ge 0$ to $\frac{\log|D_F|}{d}$.
  Summing yields $\operatorname{logTameCond}((W_{\min})_F) + \frac{\log|D_F|}{d} \ge \log N_E$
  (with equality on $F = \mathbb{Q}(\sqrt{-3})$ when $3 \mid N_E$), while
  $C^*(d, m) > C^*(1, m)$ strictly worsens.

## 3. Proof of Clause (c) (`L13663`, `L13670`, `L13660`, `L13659`)

- **Clause (c1) (`L13663`):** Both $W_{\min}$ and
  $E^{\mathrm{prod}}_{w; t_0, t_1, t_2}$ satisfy `WithoutComplexMultiplication`
  by Clause (a), so `L13663.SerreUniformityRatAbove (2^2^161)` and
  `L13663.LargeImageAbove (2^2^2^20)` apply verbatim. If
  $\Delta = 2^n - 3^K = \pm z^p$ ($n \ge 5, p > 2^{2^{161}}$), Wiles's
  modularity theorem (1995) and Ribet's level-lowering theorem (1990) lower
  $\bar\rho_{W_{\min}, p}$ to $S_2(\Gamma_0(N_0))$ with $N_0 \mid 6$,
  contradicting $g_0(1) = g_0(2) = g_0(3) = g_0(6) = 0$. (Over $\mathbb{Q}$,
  irreducibility for all $p \ge 5$ is already unconditional by Mazur 1978
  since $W_{\min}$ has full rational $2$-torsion; `L13663` adds full
  $\mathrm{GL}_2(\mathbb{F}_p)$-surjectivity over $\mathbb{Q}$ and uniform
  $\mathrm{SL}_2(\mathbb{F}_p)$-containment over arbitrary degree-$D$
  number fields $F$.)
- **Clauses (c2)–(c4) (`L13670`, `L13660`, `L13659`):** `L13670` and `L13659`
  apply directly to any $g$-dimensional Collatz Jacobian $A/F$. For `L13660`
  on an elliptic curve $E/F$ and any non-torsion $P \in E(F)$, every nonempty
  Zariski open $O \subseteq E$ has finite complement whereas $\mathbb{Z} P$ is
  infinite, so $\mathbb{Z} P \cap O \neq \emptyset$, verifying `Generates {P}`
  at $n = 1$ literally and giving the stated $\hat{h}_c(P)$ floor and
  `HeightGap` count.

## 4. Proof of Clause (d) (`L13644`, 2-descent dominance, and 4-part obstruction)

- **Clause (d1):** Writing $D = d_{\mathrm{sf}} y^2$ ($d_{\mathrm{sf}} \ge 1$
  squarefree), if $d_{\mathrm{sf}} = 1$ (e.g., $D = 1, 25, 49$) then
  $K_D^+ = \mathbb{Q}$ has degree $1$ and trivial class group ($1 \le C_5(3\ell, g)(4D)^{1/(g+1)}$);
  whenever $[K_D^{\pm} : \mathbb{Q}] = 2$, $|D_{K_D^{\pm}}| \le 4 d_{\mathrm{sf}} \le 4 D$,
  and `L13644.CountsFiveExponentials` at $d = 2$ gives $(d + 1)\ell = 3\ell$
  and the stated $\ell$-torsion bound, while `UnramifiedOutsideWith` at
  $m = \operatorname{rad}(2 A_0 B_0 C_0)$ gives the field count. For rank,
  since $E_{A_0, B_0}[2] \subset E_{A_0, B_0}(\mathbb{Q})$, complete $2$-descent
  injects $E(\mathbb{Q})/2 E(\mathbb{Q}) \hookrightarrow \mathbb{Q}(S, 2)^2$
  with $S = \{\infty\} \cup \{p \mid 2 A_0 B_0 C_0\}$, yielding
  $\operatorname{rk} E(\mathbb{Q}) \le 2\omega(2 A_0 B_0 C_0) \le 2.7682 \frac{\log(2 N_E)}{\log\log(2 N_E)}$
  (Robin 1983), which strictly beats `L13644` $\ell$-descent
  $\Theta_{\ell, g}(\log N_E)$ through $K_\ell = \mathbb{Q}(E[\ell])$
  ($d_\ell \le |\mathrm{GL}_2(\mathbb{F}_\ell)|$) for every fixed odd prime
  $\ell \ge 3$ and $g \ge 0$.
- **Clause (d2) (4-part `DEN(c, C)` obstruction):**
  1. *Quadratic-twist collapse:* On $E^{\mathrm{cyc}}_w : Y^2 = X(X - 3^K x_0)(X + \rho(w))$
     with $\rho(w) = x_0 \Delta$, substituting $X = x_0 X', Y = x_0^2 Y'$
     yields $x_0 (Y')^2 = X'(X' - 3^K)(X' + \Delta)$, the $x_0$-quadratic
     twist of $E^{\mathrm{Frey}}_{n, K}$. Hence $j(E^{\mathrm{cyc}}_w)$ and
     $\mathbb{P}\bar\rho_{E^{\mathrm{cyc}}_w, p}$ are word-blind, and wild
     primes $\ell \mid x_0$ add only Kodaira type $I_0^*$ ($6/2 = 3 < 6$).
  2. *Prime/squarefree conductor controls:* When $\Delta$ is prime or
     squarefree, $v_\ell(\Delta) = 1 \not\equiv 0 \pmod p$ so zero wild
     primes drop out under Ribet level-lowering. Concrete controls:
     $3x - 1$ cycle $17$ ($n = 11, K = 7, \Delta = -139$ prime, $g_0(834) = 137 > 0$);
     $3x + 1$ rational cycle $23/5$ ($n = 5, K = 3, \Delta = 5$ prime, $g_0(30) = 3$);
     $\Delta = 2^8 - 3^5 = 13$ prime ($g_0(78) = 11$); and
     $|\Delta| = |2^{19} - 3^{12}| = 7153 = 23 \cdot 311$ squarefree.
  3. *Radical ceiling and naive-vs-canonical height gap:* `L13669`/`L13659`
     depend only on $\operatorname{rad}(\Delta)$ (maximized at squarefree
     $\Delta$ and beaten by `L13637`), while Silverman's height-difference
     constant $C_1 \gg 2^{-\operatorname{ack}(32, 1)}$ prevents `L13660` from
     giving a nontrivial naive height lower bound.
  4. *Torsion and class-group decoupling:* `L13670` bounds only torsion, and
     `L13644` constrains $\mathbb{Q}(\sqrt{\pm\Delta})$ without constraining
     $\rho(w) \bmod \Delta$. $\square$
