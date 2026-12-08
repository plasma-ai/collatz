---
name: theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_proof
desc: |
  Complete proof of L13705: squarefree-powerful split and linear smoothness of
  D = 2^n - 3^K from L13653, L13637, and L328, plus commutator-subgroup,
  Kronecker-Weber, and F_{r+1} Kummer-disjointness proof of exact rank-2
  hit-lattice prime densities and mod-24 parity laws.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_proof

[[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|..]]

***

This page proves [[theory/g0_cycles/L13705_cycle_denominator_powerful_split_and_hit_lattice_densities/_index|L13705]] conditionally on `L13637`, `L13653`, `L13655`, `L13639`, and `L13645`, building on `L13687`, `L73`, and `L328`.

## 1. Proof of Clause (a) (Arithmetic of $D = 2^n - 3^K > 0$)

Let $n, K \ge 1$ with $D := 2^n - 3^K > 0$. Since $\gcd(2^n, 3^K) = 1$, $\gcd(D, 6) = 1$, and $D$ factors uniquely as $D = D_{\mathrm{sf}} \cdot D_{\mathrm{pow}}$ with $\gcd(D_{\mathrm{sf}}, D_{\mathrm{pow}}) = 1$, $D_{\mathrm{sf}} := \prod_{p \parallel D} p$, and $D_{\mathrm{pow}} := \prod_{p^2 \mid D} p^{v_p(D)}$.

- **Clause (a1) (`L13653` at $r = 2, R = 3, d = 1, n = 0$):** Put $T := \{2, 3\} \cup \{p \mid D\}$ (so $\sum_{v \in T} \ln N(\mathfrak{p}_v) = \ln(6\operatorname{rad}(D))$) and $\mathbf{x} := (3^K, D) \in \mathbb{Z}^2$. Then $\mathbf{x}$ is primitive with $H_{\mathbb{Q}}(\mathbf{x}) = \max(3^K, D) < 2^n$ strictly and $\|\mathbf{x}\|_v = 1$ for every $v \in T$. Apply `L13653` over $\mathbb{Q}$ with forms $L_0 = e_0$, $L_1 = e_1$, $L_2 = (1, 1)$ ($h_{\mathrm{aff}}(L) = 0$, $L_2 \cdot \mathbf{x} = 2^n$) and frames $f_I(\infty) = \{L_0, L_1\}$, $f_F(2) = \{L_0, L_2\}$, and $f_F(p) = \{L_0, L_1\}$ for all $p \in T \setminus \{2\}$. The infinite-place product $3^K D$ cancels identically against $|3^K|_3 \prod_{p \mid D} |D|_p = 3^{-K} D^{-1}$, leaving
  $$\Lambda(\mathbf{x}) = H_{\mathbb{Q}}(\mathbf{x})^{-2} \cdot |2^n|_2 = H_{\mathbb{Q}}(\mathbf{x})^{-2} \cdot 2^{-n} \;<\; H_{\mathbb{Q}}(\mathbf{x})^{-3},$$
  discharging Condition (1) of `L13653` at $n = 0$ strictly. As in `L13703`, Condition (2) for $r = 2$ would force $h_{\mathrm{proj}}(\mathbf{x}) \le 144 < B_{2,3,1,0}$, impossible; hence $h_{\mathrm{proj}}(\mathbf{x}) \le B_{2,3,1,0}(1 + \ln(6\operatorname{rad}(D)))$. Because $2^n = 3^K + D \le 2 H_{\mathbb{Q}}(\mathbf{x})$, taking logs gives $n\ln 2 \le \ln 2 + B_{2,3,1,0}(1 + \ln(6\operatorname{rad}(D)))$. Applying Schoenfeld (1976, Theorem 10: $\ln\operatorname{rad}(D) \le \theta(P^+(D)) < 1.000081 P^+(D)$) yields the stated linear $P^+(2^n - 3^K)$ floor.
- **Clause (a2) (`L13637` + `L328`):** Fix any integer $n_{\mathrm{abc}} \ge 0$ and $\varepsilon = 1/(n_{\mathrm{abc}} + 1)$. Applying `L13637` to the coprime positive $abc$-triple $(3^K, D, 2^n)$ yields $2^n \le K_{\mathrm{abc}}(n_{\mathrm{abc}})(6\operatorname{rad}(D))^{1 + \varepsilon}$, giving the $\operatorname{rad}(D)$ lower bound and (via $\ln\operatorname{rad}(D) < 1.000081 P^+(D)$) the $P^+(2^n - 3^K)$ floor. Since $\operatorname{rad}(D_{\mathrm{pow}}) \le D_{\mathrm{pow}}^{1/2}$, we have
  $$\operatorname{rad}(D) = D_{\mathrm{sf}}\operatorname{rad}(D_{\mathrm{pow}}) \;\le\; D_{\mathrm{sf}} D_{\mathrm{pow}}^{1/2} = D \cdot D_{\mathrm{pow}}^{-1/2} \;<\; 2^n D_{\mathrm{pow}}^{-1/2}.$$
  Substituting into $2^n \le K_{\mathrm{abc}}(n_{\mathrm{abc}})(6\operatorname{rad}(D))^{1 + \varepsilon}$ gives $D_{\mathrm{pow}}^{1/2} < 6 K_{\mathrm{abc}}(n_{\mathrm{abc}})^{1/(1 + \varepsilon)} 2^{\frac{\varepsilon}{1 + \varepsilon} n}$, and squaring yields $D_{\mathrm{pow}} \le 36 K_{\mathrm{abc}}(n_{\mathrm{abc}})^{2/(1 + \varepsilon)} 2^{\frac{2\varepsilon}{1 + \varepsilon} n}$.

  By `L328`, $\Lambda := n\ln 2 - K\ln 3 > \Lambda_0 := \frac{\ln 2}{360} K^{-133/10}$ for all $K \ge 1$. Since $0 < \Lambda_0 \le \frac{\ln 2}{360}$,
  $$1 - e^{-\Lambda} \;>\; 1 - e^{-\Lambda_0} \;>\; \Lambda_0\left(1 - \frac{\Lambda_0}{2}\right) \;\ge\; \left(1 - \frac{\ln 2}{720}\right)\Lambda_0 \;>\; \frac{360}{361}\Lambda_0 = \frac{\ln 2}{361} K^{-133/10},$$
  so $D = 2^n(1 - e^{-\Lambda}) > \frac{\ln 2}{361} K^{-133/10} 2^n$. Dividing this lower bound by the $D_{\mathrm{pow}}$ upper bound (with $36 \cdot 361 = 12996$) yields
  $$D_{\mathrm{sf}} = \frac{D}{D_{\mathrm{pow}}} \;\ge\; \frac{\ln 2}{12996\, K_{\mathrm{abc}}(n_{\mathrm{abc}})^{2/(1 + \varepsilon)}}\, K^{-133/10}\, 2^{\frac{1 - \varepsilon}{1 + \varepsilon} n}.$$
  At $n_{\mathrm{abc}} = 2$ ($\varepsilon = 1/3$, $\frac{1 - \varepsilon}{1 + \varepsilon} = 1/2$, $\frac{2}{1 + \varepsilon} = 3/2$), if $D$ is powerful ($D_{\mathrm{sf}} = 1$), then $2^{n/2} < \frac{12996}{\ln 2} K^{133/10} K_{\mathrm{abc}}(2)^{3/2} < \frac{12996}{\ln 2} n^{133/10} K_{\mathrm{abc}}(2)^{3/2}$ (since $K < n$). Because $n^{133/10} < 2^{n/4}$ for all $n \ge 473$ (derivative of $n/4 - 13.3\log_2 n$ is positive for $n \ge 77$; $n = 472$ fails and $n = 473$ passes) and $n_{\mathrm{pow}} \gg 473$, any $n \ge n_{\mathrm{pow}}$ forces $2^{n/4} < \frac{12996}{\ln 2} K_{\mathrm{abc}}(2)^{3/2}$, contradicting the definition of $n_{\mathrm{pow}}$.

## 2. Proof of Clause (b) (Exact Rank-2 Hit-Lattice Prime Densities)

For every prime $p \ge 5$, $\Lambda_p = \ker(\mathbb{Z}^2 \to \mathbb{F}_p^\times,\; (n, K) \mapsto 2^n 3^{-K})$ has index $[\mathbb{Z}^2 : \Lambda_p] = |\langle 2, 3 \rangle \bmod p| = \operatorname{lcm}(\operatorname{ord}_p(2), \operatorname{ord}_p(3))$ (`L73`). Projecting $\Lambda_p$ onto the first and second coordinates gives $s_p \mathbb{Z}$ and $t_p \mathbb{Z}$ where $s_p = [\langle 2, 3 \rangle : \langle 3 \rangle]$ and $t_p = [\langle 2, 3 \rangle : \langle 2 \rangle]$ (so $\gcd(s_p, t_p) = 1$, $t_p = 1 \iff \operatorname{ord}_p(3) \mid \operatorname{ord}_p(2) \iff 3 \in \langle 2 \rangle \bmod p$, and $s_p = 1 \iff 2 \in \langle 3 \rangle \bmod p$).

By `L13687` Theorem 2.1, `L13655` + `L13639` + `L13645` gives GRH for every Artin $L$-function and every layer of the rank-$2$ Kummer tower $K^{(m)} := \mathbb{Q}(\zeta_m, 2^{1/m}, 3^{1/m})$, justifying the Matthews (1976) density for $\mathcal{M}_{2, 3}$ and the Moree–Stevenhagen (2000) densities for $\mathcal{U}_K$, $\mathcal{U}_n$, and $\mathcal{E}_{2, 3}$ from their exact Kummer field degrees.

### 2.1 Clause (b1): Zero Entanglement for $\mathcal{M}_{2, 3}$

For squarefree $m \ge 1$, put $M_m := \mathbb{Q}(\zeta_m, 2^{1/m}, 3^{1/m})$. For odd squarefree $m$, $[M_m : \mathbb{Q}(\zeta_m)] = m^2$: for each odd prime $q \mid m$, $2$ has valuation $1$ above $2$ in unramified $\mathbb{Q}(\zeta_m)$ (so $2 \notin (\mathbb{Q}(\zeta_m)^\times)^q$), and $\mathbb{Q}(3^{1/q})/\mathbb{Q}$ is non-Galois so $3^{1/q} \notin \mathbb{Q}(\zeta_m)$ (and similarly for $2^a 3^b$ with $(a, b) \not\equiv (0, 0) \pmod q$ by valuation at $2$ or $3$). Thus $[M_m : \mathbb{Q}] = m^2 \varphi(m)$.

For even squarefree $n = 2 m$ ($m$ odd), any quadratic subfield of $M_m$ lies inside $\mathbb{Q}(\zeta_m)$ (since $[M_m : \mathbb{Q}(\zeta_m)] = m^2$ is odd) and is therefore unramified at $2$. In contrast, all three quadratic subfields $\mathbb{Q}(\sqrt{2})$, $\mathbb{Q}(\sqrt{3})$, and $\mathbb{Q}(\sqrt{6})$ of $M_2 = \mathbb{Q}(\sqrt{2}, \sqrt{3})$ ramify at $2$. Hence $M_2 \cap M_m = \mathbb{Q}$, giving $[M_{2m} : \mathbb{Q}] = 4 m^2 \varphi(m) = n^2 \varphi(n)$ for all squarefree $n \ge 1$. Inclusion-exclusion over squarefree $n$ yields
$$\delta(\mathcal{M}_{2, 3}) = \sum_{n \ge 1} \frac{\mu(n)}{n^2 \varphi(n)} = \prod_{\ell\text{ prime}}\left(1 - \frac{1}{\ell^2(\ell - 1)}\right) = 0.69750135...$$
(Note that [[theory/models_computation/tao_power_rate/L13702_effective_tao_crossing_budget_stopping_and_modp_affine/_index|L13702]] Clause (d) encounters the identical density $\delta_{\mathrm{Aff}}$ for mod-$p$ Collatz backward-tree affine expansion.)

### 2.2 Commutator-Subgroup & Kronecker–Weber Disjointness Across Primes

For any odd prime $\ell \ge 3$ and $e \ge \max(j, k) \ge 1$, put $K^{(\ell)} := \mathbb{Q}(\zeta_{\ell^e}, 2^{1/\ell^j}, 3^{1/\ell^k})$. Its Galois group is $G_\ell \cong (\mathbb{Z}/\ell^j\mathbb{Z} \times \mathbb{Z}/\ell^k\mathbb{Z}) \rtimes (\mathbb{Z}/\ell^e\mathbb{Z})^\times$, where $u \in (\mathbb{Z}/\ell^e\mathbb{Z})^\times$ acts by multiplication by $u$. Choosing $u = 2 \in (\mathbb{Z}/\ell^e\mathbb{Z})^\times$ gives $u - 1 = 1$, which is invertible mod $\ell^e$; hence the commutator subgroup $[G_\ell, G_\ell]$ equals the entire Kummer kernel $\mathbb{Z}/\ell^j\mathbb{Z} \times \mathbb{Z}/\ell^k\mathbb{Z}$ (an $\ell$-group), and the maximal abelian subfield is $(K^{(\ell)})^{\mathrm{ab}} = \mathbb{Q}(\zeta_{\ell^e})$.

- **Distinct odd primes $\ell_1 \ne \ell_2$:** Any common Galois subfield $F \subseteq K^{(\ell_1)} \cap K^{(\ell_2)}$ has commutator subgroup $[\operatorname{Gal}(F/\mathbb{Q}), \operatorname{Gal}(F/\mathbb{Q})]$ simultaneously a quotient of an $\ell_1$-group and an $\ell_2$-group, hence trivial. Thus $F$ is abelian over $\mathbb{Q}$, so $F \subseteq \mathbb{Q}(\zeta_{\ell_1^{e_1}}) \cap \mathbb{Q}(\zeta_{\ell_2^{e_2}}) = \mathbb{Q}$. There is **zero odd-prime entanglement**.
- **$\ell = 2$ versus odd $m$:** Since $[K^{(2)} : \mathbb{Q}]$ is a power of $2$ while $[K^{(m)} : \mathbb{Q}(\zeta_m)]$ is odd, $K^{(2)} \cap K^{(m)} \subseteq K^{(2)} \cap \mathbb{Q}(\zeta_m)$ is an abelian $2$-power extension of $\mathbb{Q}$ ramified only at primes dividing $\gcd(6, m) \mid 3$. By Kronecker–Weber, its maximal possibility is $\mathbb{Q}(\zeta_3) = \mathbb{Q}(\sqrt{-3})$, which is achieved because $i, \sqrt{3} \in K^{(2)}$. Thus **$\mathbb{Q}(\sqrt{-3})$ is the sole entanglement** in the entire infinite rank-$2$ Kummer tower.

### 2.3 Exact Odd-$\ell$ Local Factors ($\ell \ge 3$)

For odd $\ell$, write $i_2 := (p - 1)/\operatorname{ord}_p(2)$ and $i_3 := (p - 1)/\operatorname{ord}_p(3)$. Then $v_\ell(\operatorname{ord}_p(3)) \le v_\ell(\operatorname{ord}_p(2)) \iff v_\ell(i_2) \le v_\ell(i_3)$. Conditioning on $v_\ell(p - 1) = r \ge 1$ (density $\ell^{-r}$ for $r \ge 1$; $r = 0$ has density $\frac{\ell - 2}{\ell - 1}$), full Kummer degree makes $a := v_\ell(i_2)$ and $b := v_\ell(i_3)$ independent in $\{0, \dots, r\}$ with $\mathbb{P}(a \ge k \mid r) = \ell^{-k}$ ($0 \le k \le r$). Direct summation gives
$$\mathbb{P}(a \le b \mid r) = \left(1 - \ell^{-1}\right)\frac{1 - \ell^{-2r}}{1 - \ell^{-2}} + \ell^{-2r} = \frac{\ell}{\ell + 1} + \frac{\ell^{-2r}}{\ell + 1}, \qquad \mathbb{P}(a = b \mid r) = \frac{\ell - 1}{\ell + 1} + \frac{2\ell^{-2r}}{\ell + 1}.$$
Averaging over $r \ge 0$ simplifies identically to
$$c_\ell = \frac{\ell - 2}{\ell - 1} + \sum_{r \ge 1}\frac{1}{\ell^r}\left(\frac{\ell}{\ell + 1} + \frac{\ell^{-2r}}{\ell + 1}\right) = 1 - \frac{\ell}{\ell^3 - 1}, \qquad \mathrm{eq}_\ell = 1 - \frac{2\ell}{\ell^3 - 1}.$$
For $\ell = 3$, conditioning on $p \equiv 2 \pmod 3$ gives $r = 0$ (pass probability $1$), while conditioning on $p \equiv 1 \pmod 3$ ($r \ge 1$ with conditional weights $2/3^r$) gives conditional pass rates $\frac{3}{4} + \frac{1}{4}\cdot\frac{2}{26} = \frac{10}{13}$ (for $a \le b$) and $\frac{1}{2} + \frac{1}{2}\cdot\frac{2}{26} = \frac{7}{13}$ (for $a = b$).

### 2.4 Exact Mod-$24$ Parity Laws & Coupled $\{2, 3\}$-Adic Entanglement (Clauses (b2)–(b4))

For $\ell = 2$, quadratic reciprocity fixes $(2 \mid p)$ and $(3 \mid p)$ on all $8$ residue classes $p \pmod{24}$ ($p \ge 5$):

- $p \equiv 7, 17 \pmod{24}$ (density $1/4$): $(2 \mid p) = 1$, $(3 \mid p) = -1$, forcing $v_2(\operatorname{ord}_p(2)) < v_2(\operatorname{ord}_p(3))$, hence $2 \mid t_p$ and $p \notin \mathcal{U}_K$ deterministically.
- $p \equiv 11, 13 \pmod{24}$ (density $1/4$): $(2 \mid p) = -1$, $(3 \mid p) = 1$, forcing $v_2(\operatorname{ord}_p(3)) < v_2(\operatorname{ord}_p(2))$, hence $2 \mid s_p$ and $p \notin \mathcal{U}_n$ deterministically.
- $p \equiv 5, 19 \pmod{24}$ (density $1/4$): $(2 \mid p) = (3 \mid p) = -1$, forcing $v_2(\operatorname{ord}_p(2)) = v_2(\operatorname{ord}_p(3)) = v_2(p - 1) \ge 1$ deterministically.
- $p \equiv 23 \pmod{24}$ (density $1/8$): $v_2(p - 1) = 1$ and $(2 \mid p) = (3 \mid p) = 1$, forcing $v_2(\operatorname{ord}_p(2)) = v_2(\operatorname{ord}_p(3)) = 0$ deterministically.

On $p \equiv 1 \pmod{24}$, $v_2(p - 1) = r \ge 3$ holds iff $p$ splits completely in $F_r := \mathbb{Q}(\zeta_{2^r}, \sqrt{3})$ and not in $F_{r+1} := \mathbb{Q}(\zeta_{2^{r+1}}, \sqrt{3})$. Work over the abelian extension $F_{r+1}/\mathbb{Q}$ (which contains $i, \sqrt{2}, \sqrt{3}$): for every $\alpha \in \{2, 3, 6\}$, $\alpha^{1/4} \notin F_{r+1}$ (otherwise multiplying by $\zeta_4^{-k} \in F_{r+1}$ puts the positive real fourth root $\alpha^{1/4} \in F_{r+1} \cap \mathbb{R} = F_{r+1}^+$, contradicting that $F_{r+1}^+/\mathbb{Q}$ is abelian while $\mathbb{Q}(\alpha^{1/4})/\mathbb{Q}$ is non-Galois). Thus $\sqrt{2}, \sqrt{3}$ are $\mathbb{F}_2$-independent in $F_{r+1}^\times/(F_{r+1}^\times)^2$. Because $\zeta_{2^s} = (\zeta_{2^{s+1}})^2 \in (F_{r+1}^\times)^2$ for every $s \le r$, no torsion twist $\zeta_{2^{s-1}}^c (\sqrt{2})^u (\sqrt{3})^v$ lies in $(F_{r+1}^\times)^2$ for $(u, v) \not\equiv (0, 0) \pmod 2$. Hence $[F_{r+1}(2^{1/2^{j+1}}, 3^{1/2^{k+1}}) : F_{r+1}] = 2^{j+k}$ for all $0 \le j, k \le r - 1$, simultaneously proving full Kummer degree $[F_r(2^{1/2^{j+1}}, 3^{1/2^{k+1}}) : F_r] = 2^{j+k}$ and linear disjointness $F_r(2^{1/2^{j+1}}, 3^{1/2^{k+1}}) \cap F_{r+1} = F_r$.

Therefore, given $v_2(p - 1) = r \ge 3$, $(a - 1, b - 1) \in \{0, \dots, r - 1\}^2$ are independent with conditional probabilities $\mathbb{P}(a \le b \mid r) = \frac{2}{3} + \frac{4^{-(r-1)}}{3}$ and $\mathbb{P}(a = b \mid r) = \frac{1}{3} + \frac{2 \cdot 4^{-(r-1)}}{3}$. Summing against conditional weights $2^{-(r-2)}$ over $r \ge 3$ yields exact conditional $p \equiv 1 \pmod{24}$ pass rates
$$\sum_{r \ge 3} 2^{-(r - 2)}\left(\frac{2}{3} + \frac{4^{-(r - 1)}}{3}\right) = \frac{2}{3} + \frac{1}{3}\cdot\frac{1}{28} = \frac{19}{28}, \qquad \sum_{r \ge 3} 2^{-(r - 2)}\left(\frac{1}{3} + \frac{2\cdot 4^{-(r - 1)}}{3}\right) = \frac{1}{3} + \frac{2}{3}\cdot\frac{1}{28} = \frac{5}{14}.$$
Now condition on $p \pmod 3$ (the splitting of $\mathbb{Q}(\sqrt{-3})$):

- For $\mathcal{U}_K$: on $p \equiv 2 \pmod 3$ (classes $5, 11, 17, 23 \pmod{24}$), $\ell = 3$ passes with probability $1$ and $\ell = 2$ passes on $\{5, 11, 23\}$ (fraction $3/4$); on $p \equiv 1 \pmod 3$ (classes $1, 7, 13, 19 \pmod{24}$), $\ell = 3$ passes with probability $10/13$ and $\ell = 2$ passes on $\{13, 19\}$ plus $19/28$ of $\{1\}$, giving $(2 + 19/28)/4 = 75/112$. By symmetry ($7, 17 \leftrightarrow 11, 13$), $\mathcal{U}_n$ has the identical coupled factor:
  $$c_{\{2, 3\}} = \frac{1}{2}\cdot\frac{3}{4} + \frac{1}{2}\cdot\frac{10}{13}\cdot\frac{75}{112} = \frac{921}{1456} \qquad \left(\text{excess } +\frac{27}{5824}\text{ over naive }\frac{159}{224}\cdot\frac{23}{26}\right).$$
- For $\mathcal{E}_{2, 3}$: on $p \equiv 2 \pmod 3$, $\ell = 2$ passes on $\{5, 23\}$ (fraction $1/2$); on $p \equiv 1 \pmod 3$, $\ell = 3$ passes with probability $7/13$ and $\ell = 2$ passes on $\{19\}$ plus $5/14$ of $\{1\}$, giving $(1 + 5/14)/4 = 19/56$:
  $$c_{\{2, 3\}}^{\mathrm{eq}} = \frac{1}{2}\cdot\frac{1}{2} + \frac{1}{2}\cdot\frac{7}{13}\cdot\frac{19}{56} = \frac{71}{208} \qquad \left(\text{excess } +\frac{27}{1456}\text{ over naive }\frac{47}{112}\cdot\frac{10}{13}\right).$$

Multiplying by $\prod_{\ell \ge 5} c_\ell$ and $\prod_{\ell \ge 5} \mathrm{eq}_\ell$ (with elementary wheel-$30$ tail bound beyond $P = 300{,}000$ certifying $0.282951 < \delta(\mathcal{E}_{2, 3}) < 0.282952$) gives $\delta(\mathcal{U}_K) = \delta(\mathcal{U}_n) = 0.576586...$ and $\delta(\mathcal{E}_{2, 3}) = 0.282951...$. $\square$
