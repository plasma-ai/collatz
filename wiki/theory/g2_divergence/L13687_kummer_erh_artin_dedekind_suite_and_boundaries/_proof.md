---
name: theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_proof
desc: |
  Proof of L13687: Artin-Kummer GRH from L13655 + L13639, Galois
  degrees and discriminant bounds across all three Kummer families with
  L13645 Compositum, discharge of all seven corpus Kummer-ERH gaps, and
  proof of the four sharp structural boundaries.
tags: []
sources: []
created: 2026-12-08T05:25:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_proof

[[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|..]]

***

This page proves
[[theory/g2_divergence/L13687_kummer_erh_artin_dedekind_suite_and_boundaries/_index|L13687]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]].

## 1. Proof of Clause (a) (Artin–Kummer GRH and exact Kummer factorizations)

### 1.1 Clause (a1): GRH for every Artin $L$-function

Let $L/K$ be a finite Galois extension of number fields with Galois
group $G = \operatorname{Gal}(L/K)$. On $\operatorname{Re}(s) > 1$,
the regular representation decomposition of $G$ (matching
$\mathbb{C}[G]^{I_Q} \cong \mathbb{C}[G/I_Q]$ at every finite place,
ramified or unramified) gives the exact Dedekind zeta factorization

$$
\zeta_L(s) = \zeta_K(s) \prod_{\substack{\rho \in \widehat{G} \\ \rho \ne 1}} L(s, \rho)^{\dim \rho}.
$$

Multiplying by $(s - 1)$ yields
$Z_L(s) = Z_K(s)\prod_{\rho \ne 1} L(s, \rho)^{\dim \rho}$ on
$\operatorname{Re}(s) > 1$. By `L13655`, both $Z_L(s)$ and $Z_K(s)$
extend to entire functions on $\mathbb{C}$; by `L13639`, every
$L(s, \rho)$ ($\rho \ne 1$ irreducible) extends to an entire function
on $\mathbb{C}$. By the identity theorem, this factorization holds for
all $s \in \mathbb{C}$. Because every factor on the right-hand side is
entire (no poles exist anywhere in $\mathbb{C}$ to cancel a zero), any
zero $s_0$ of $L(s, \rho_0)$ with $\operatorname{Re}(s_0) > 0$
satisfies $Z_L(s_0) = 0$, whence $\operatorname{Re}(s_0) = 1/2$ by
`L13655`.

### 1.2 Clause (a2): Exact Kummer degrees, `L13645` compositum, and discriminants

- **Family I ($K_n = \mathbb{Q}(\zeta_n, 2^{1/n})$, $n \ge 1$ squarefree):**
  Write $n = m$ ($n$ odd) or $n = 2 m$ ($m$ odd). For standard roots
  of unity $\zeta_k = e^{2\pi i / k}$, odd $m$ obeys
  $\zeta_{2m} = -\zeta_m^{(m + 1)/2}$, so $\mathbb{Q}(\zeta_n) = \mathbb{Q}(\zeta_m)$
  has degree $\varphi(m) = \varphi(n)$ and is unramified at $2$. If
  $2$ were a $q$-th power in $\mathbb{Q}(\zeta_m)$ for a prime
  $q \mid n$, then $\mathbb{Q}(2^{1/q}) \subset \mathbb{Q}(\zeta_m)$
  would be unramified at $2$, contradicting Eisenstein total
  ramification of $2$ in $\mathbb{Q}(2^{1/q})$. By Kummer theory,
  $[K_n : \mathbb{Q}(\zeta_n)] = n$ and
  $[K_n : \mathbb{Q}] = n\varphi(n)$. For an odd prime $\ell$,
  $\operatorname{Gal}(K_\ell/\mathbb{Q}) \cong \operatorname{Aff}_1(\mathbb{F}_\ell)$
  has a unique $(\ell - 1)$-dimensional irreducible representation
  $\rho_\ell$, giving
  $\zeta_{K_\ell}(s) = \zeta_{\mathbb{Q}(\zeta_\ell)}(s) L(s, \rho_\ell)^{\ell - 1}$.
- **Family II ($K_{2, n} = \mathbb{Q}(\zeta_{2n}, (-2)^{1/n})$ and $\widetilde{K}_{4m} = \mathbb{Q}(\zeta_{8m}, 2^{1/(4m)})$):**
  Since $\sqrt{2} = \zeta_8 + \zeta_8^{-1} \in \mathbb{Q}(\zeta_8)$
  while the Galois closure $\mathbb{Q}(i, 2^{1/4})$ of
  $\mathbb{Q}(2^{1/4})$ over $\mathbb{Q}$ is non-abelian with Galois
  group $D_4$, $2^{1/4} \notin \mathbb{Q}(\zeta_8)$, so
  $[\mathbb{Q}(\zeta_8, 2^{1/4}) : \mathbb{Q}(\zeta_8)] = 2$. For odd
  squarefree $m$, $\mathbb{Q}(\zeta_m)$ is unramified at $2$, so $2$
  and $-2$ generate maximal Kummer degrees $m$ over
  $\mathbb{Q}(\zeta_{8m})$.
- **Family III ($L_{\ell, e} = \mathbb{Q}(\zeta_{\ell^e}, 3^{1/\ell^e})$ and $M_{\ell, e} = \mathbb{Q}(\zeta_{\ell^e}, 2^{1/\ell^e}, 3^{1/\ell^e})$):**
  Let $\ell \ge 3$ be an odd prime and $e \ge 1$. Suppose
  $2^a 3^b = \alpha^\ell$ in $\mathbb{Q}(\zeta_{\ell^e})^\times$.
  Taking valuations at a prime $\mathfrak{p} \mid 2$ (unramified in
  $\mathbb{Q}(\zeta_{\ell^e})/\mathbb{Q}$ since $\ell$ is odd) gives
  $\ell \mid a$; then $3^b = \beta^\ell$, and if $\ell \nmid b$ then
  $\mathbb{Q}(3^{1/\ell}) \subset \mathbb{Q}(\zeta_{\ell^e})$ would
  be an abelian Galois extension of $\mathbb{Q}$ of degree $\ell$,
  impossible because $\mathbb{Q}(3^{1/\ell})/\mathbb{Q}$ has only one
  real embedding and is not Galois. Hence $2, 3$ are independent
  modulo $\ell$-th powers in $\mathbb{Q}(\zeta_{\ell^e})^\times$, so
  $[M_{\ell, e} : \mathbb{Q}(\zeta_{\ell^e})] = \ell^{2e}$,
  $[L_{\ell, e} : \mathbb{Q}] = \ell^{2e - 1}(\ell - 1)$,
  $[M_{\ell, e} : \mathbb{Q}] = \ell^{3e - 1}(\ell - 1)$, and
  $\operatorname{Gal}(M_{\ell, e}/\mathbb{Q}) \cong (\mathbb{Z}/\ell^e\mathbb{Z})^2 \rtimes (\mathbb{Z}/\ell^e\mathbb{Z})^\times$.
  Linear disjointness over $\mathbb{Q}(\zeta_{\ell^e})$ directly
  triggers `L13645` (`Compositum`), making
  $\zeta_{M_{\ell, e}}(s)\zeta_{\mathbb{Q}(\zeta_{\ell^e})}(s)/(\zeta_{\mathbb{Q}(\zeta_{\ell^e}, 2^{1/\ell^e})}(s)\zeta_{L_{\ell, e}}(s))$
  entire (note that because $\operatorname{Gal}(M_{\ell, e}/\mathbb{Q}(\zeta_{\ell^e})) \cong (\mathbb{Z}/\ell^e\mathbb{Z})^2$
  is abelian, this quotient is also the product of characters nontrivial
  on both factors and thus follows from `L13639` as well). Because $M_{\ell, e}/\mathbb{Q}$ ramifies only at primes
  dividing $6\ell$, Hensel's bound for a degree-$N$ extension gives
  $\frac{1}{N}\log |D_{M_{\ell, e}}| \le \sum_{p \mid 6\ell}\log p + \log N \le \log(6\ell) + 3 e \log \ell = (3e + 1)\log\ell + \log 6$.

## 2. Proof of Clause (b) (discharge of all seven corpus Kummer-ERH gaps)

1. **Clause (b1) (Hooley $\mathcal{A}_2$ and exact index-$2$ $\mathcal{I}_2$):**
   Applying Hooley (1967) with Family I of Clause (a2) yields
   $\#\{p \le x : \operatorname{ord}_p(2) = p - 1\} = A\operatorname{li}(x) + O(x\log\log x / (\log x)^2)$
   with $A = \prod_q (1 - 1/(q(q - 1))) = 0.3739558136...$. For
   $\mathcal{I}_2 = \{p : \operatorname{ord}_p(2) = (p - 1)/2\}$, an
   odd prime $p$ lies in $\mathcal{I}_2$ iff $p$ splits in
   $\mathbb{Q}(\sqrt{2})$ ($p \equiv 1, 7 \pmod 8$), does not split in
   $\mathbb{Q}(\zeta_8, 2^{1/4})$ (automatic for $p \equiv 7 \pmod 8$,
   density $1/4$; holds for half of $p \equiv 1 \pmod 8$, density
   $1/8$, since $[\mathbb{Q}(\zeta_8, 2^{1/4}) : \mathbb{Q}(\zeta_8)] = 2$),
   and splits in no $K_\ell$ for odd primes $\ell \ge 3$ (independent
   of the $2$-power layer since $\gcd(2, \ell) = 1$, contributing
   $\prod_{\ell \ge 3}(1 - 1/(\ell(\ell - 1))) = 2 A$). By Lenstra
   (1977) / Moree (2012) with Family II of Clause (a2),
   $\delta(\mathcal{I}_2 \cap \{7 \bmod 8\}) = \frac{1}{4}\cdot 2 A = \frac{1}{2}A$
   and $\delta(\mathcal{I}_2 \cap \{1 \bmod 8\}) = \frac{1}{8}\cdot 2 A = \frac{1}{4}A$,
   summing to $\frac{3}{4}A = 0.2804668602...$.
2. **Clause (b2) (average and almost-all multiplicative orders):**
   Substituting `L13655` directly into Erdős–Murty (1999), Kurlberg
   (2003, Thm. 1), and Kurlberg–Pomerance (2013, Thm. 1) discharges all
   three almost-all / average-order bounds.
3. **Clause (b3) ($|C| = 1$ inclusion-exclusion Chebotarev):**
   In $L_{\ell, e}$, $\mathcal{P}_{\ell, e}^{(3)}$ is the
   complete-splitting set ($\mathrm{Frob} = \{1\}$, $|C| = 1$). Inside
   $M_{\ell, e}$, $\mathcal{P}_{\ell, e}^{(3, \neg 2)}$ corresponds to
   the single conjugacy class $C = \{(a, 0; 1) : \ell \nmid a\}$ of
   size $|C| = \ell^{e-1}(\ell - 1)$ (conjugation by $(0, 0; u)$ acts
   transitively on $\ell \nmid a$). To avoid any $|C|$-factor loss in
   Serre (1981, Thm. 4), pass to the intermediate Galois subfield
   $M'_{\ell, e} := \mathbb{Q}(\zeta_{\ell^e}, 3^{1/\ell^e}, 2^{1/\ell}) \subset M_{\ell, e}$
   of degree $\ell^{2e}(\ell - 1)$ and root discriminant
   $\le (2e + 1)\log\ell + \log 6$, where
   $\mathcal{P}_{\ell, e}^{(3, 2)} := \{p \in \mathcal{P}_{\ell, e}^{(3)} : 2 \in (\mathbb{F}_p^\times)^\ell\}$
   is the complete-splitting set ($|C| = 1$). Writing
   $\mathcal{P}_{\ell, e}^{(3, \neg 2)} = \mathcal{P}_{\ell, e}^{(3)} \setminus \mathcal{P}_{\ell, e}^{(3, 2)}$
   and subtracting Serre's effective Chebotarev theorem at $|C| = 1$
   on $L_{\ell, e}$ and $M'_{\ell, e}$ gives

   $$
   \pi_{\mathcal{P}_{\ell, e}^{(3)}}(x) = \frac{1}{\ell^{2e - 1}(\ell - 1)}\operatorname{li}(x) + O\!\left(x^{1/2}\log(3\ell^e x)\right),
   $$

   $$
   \pi_{\mathcal{P}_{\ell, e}^{(3, \neg 2)}}(x) = \left(\frac{1}{\ell^{2e - 1}(\ell - 1)} - \frac{1}{\ell^{2e}(\ell - 1)}\right)\operatorname{li}(x) + O\!\left(x^{1/2}\log(6\ell^e x)\right) = \frac{1}{\ell^{2e}}\operatorname{li}(x) + O\!\left(x^{1/2}\log(6\ell^e x)\right).
   $$

4. **Clause (b4) (exact Hasse partition and summed ERH error):**
   By Hasse (1966) over the $2$-power Kummer layers
   $\mathbb{Q}(\zeta_{2^r}, 2^{1/2^j})$:
   - $k = 0$: $d_0 = \frac{1}{4} + \sum_{r \ge 3} 2^{-(2r - 1)} = \frac{7}{24}$;
   - $k = 1$: every $p \equiv 5 \pmod 8$ has $(2|p) = -1$ and hence
     $v_2(\operatorname{ord}_p(2)) = v_2(p - 1) = 2$ (contributing $0$
     to $k = 1$ and $1/4$ to $k = 2$), so
     $d_1 = \frac{1}{4} + \sum_{r \ge 3} 2^{-(2r - 1)} = \frac{7}{24}$;
   - $k = 2$: $d_2 = \frac{1}{4} + \sum_{r \ge 3} 2^{-(2r - 2)} = \frac{1}{3}$;
   - $k \ge 3$: $d_k = \sum_{r \ge k + 1} 2^{k - 2r} = \frac{1}{3 \cdot 2^k}$
     (summing to $1/12$; total even-order side
     $\sum_{k \ge 1} d_k = \frac{7}{24} + \frac{1}{3} + \frac{1}{12} = \frac{17}{24}$).

   Under `L13655`, each finite layer
   $\{p \le x : v_2(p - 1) = r,\, v_2(\operatorname{ord}_p(2)) = k\}$
   has Chebotarev error $O(x^{1/2}\log(2^r x))$. Summing over
   $r \le R$ with $2^R \asymp x^{1/2}/\log x$ together with the ERH
   tail $p \equiv 1 \pmod{2^{R + 1}}$ yields summed error
   $O_k(x^{1/2}(\log x)^2)$ (and $O(x^{1/2}(\log x)^2)$ for the full
   $17/24$ vs. $7/24$ split). Moreover, $\mathcal{A}_2$ sits inside
   the $17/24$ transport side, $\mathcal{I}_2 \cap \{7 \bmod 8\}$
   ($A/2 = 0.186977...$, $64.1\%$ of $7/24$) sits inside the $7/24$
   thin-wall side, and $\mathcal{I}_2 \cap \{1 \bmod 8\}$
   ($A/4 = 0.093488...$) sits inside the $17/24$ transport side.

## 3. Proof of Clause (c) (four sharp structural boundaries)

1. **Clause (c1) (`L73(vi)` unimodular parity fence):** Consecutive
   convergents $p_n/q_n, p_{n+1}/q_{n+1}$ of $\log_2 3$ satisfy
   $|p_n q_{n+1} - p_{n+1} q_n| = 1$. Hence $(p_n, q_n)$,
   $(p_{n+1}, q_{n+1})$, and $(p_n + p_{n+1}, q_n + q_{n+1})$ hit all
   three nonzero classes of $(\mathbb{Z}/2\mathbb{Z})^2$, producing
   infinitely many convergent/mediant rungs $(E, k)$ with $E$ odd and $k$
   even (including the lower convergent $(19, 12)$ with
   $|2^{19} - 3^{12}| = 7153 = 23\cdot 311$ and the upper convergent
   $(149, 94)$; note that the parity argument itself yields no fixed
   side of approximation). For every prime $p \mid (2^E - 3^k)$ on such a
   rung, $(2|p) = (2|p)^E = (3|p)^k = +1$, forcing
   $\operatorname{ord}_p(2) \mid (p - 1)/2$ and $p \notin \mathcal{A}_2$.
2. **Clause (c2) (exponential thin-sequence sparsity):** Because
   $D_n = |2^{E_n} - 3^{k_n}|$ grows exponentially, there are only
   $O(\log X)$ conductors $\le X$ (density $0$ among integers and
   primes), so density-$1$ and positive-density theorems over all
   primes or moduli place zero constraint on $D_n$.
3. **Clause (c3) (universal short-window character-sum orthogonality wall):**
   Expand the indicator of $\mathcal{W} = \{a 2^j \bmod D : 0 \le j < W\}$
   in Dirichlet characters $\chi \bmod D$:

   $$
   \mathbf{1}_{\mathcal{W}}(n) = \frac{W}{\varphi(D)} + \sum_{\chi \ne \chi_0} c_\chi \chi(n), \qquad
   \sum_{n \le y} \mathbf{1}_{\mathcal{W}}(n) = \frac{W c(y)}{\varphi(D)} + \sum_{\chi \ne \chi_0} c_\chi S_\chi(y).
   $$

   Let $B$ be any uniform bound with $|S_\chi(y)| \le B$ for every
   $\chi \ne \chi_0$. By character orthogonality on
   $(\mathbb{Z}/D\mathbb{Z})^\times$,
   $\sum_{\chi \ne \chi_0} |S_\chi(y)|^2 = c(y)(\varphi(D) - c(y))$,
   whence

   $$
   B^2 \ge \frac{c(y)(\varphi(D) - c(y))}{\varphi(D) - 1} = 1 + \frac{(c(y) - 1)(\varphi(D) - 1 - c(y))}{\varphi(D) - 1} \ge 1
   $$

   for every $1 \le c(y) \le \varphi(D) - 1$. Evaluating
   $\mathbf{1}_{\mathcal{W}}(n) = 1$ at any $n \in \mathcal{W}$ gives
   $\sum_{\chi \ne \chi_0} |c_\chi| \ge 1 - W/\varphi(D)$. Therefore

   $$
   U(y) = \frac{W c(y)}{\varphi(D)} + B \sum_{\chi \ne \chi_0} |c_\chi| \ge \frac{W}{\varphi(D)} + 1 \cdot \left(1 - \frac{W}{\varphi(D)}\right) = 1
   $$

   always! Moreover, whenever $W^2(\varphi(D) - 1) \le (\varphi(D) - W)^2$
   and $1 \le c(y) \le \varphi(D)/2$,
   $B \sum_{\chi \ne \chi_0} |c_\chi| \ge (1 - W/\varphi(D))\sqrt{c(y)(\varphi(D) - c(y))/(\varphi(D) - 1)} \ge W c(y)/\varphi(D)$.
4. **Clause (c4) (twin-blindness):** Every assertion in Clauses
   (a)–(b) depends only on $2^E - 3^k$ and never distinguishes
   $3x + 1$ from $3x - 1$. $\square$
