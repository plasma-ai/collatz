---
name: theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_proof
desc: |
  Proof of L13700: quadratic L13650 and prime-degree-p L13651 Archimedean
  bounds on |2^n - 3^K|, shift-uniform L13658/L13657 odd-power uniqueness,
  general-type Bombieri-Lang surfaces S_(a, b; N) with zero Q-rational
  lines, Shafarevich moduli bounds and BMY stable-model scope (4 r^(2|S|)
  Kummer cosets and Ptolemy cross-ratios), and L13662 zero-density slices.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_proof

[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_index|..]]

***

This page proves
[[theory/spine_potential/L13700_prime_roth_fueter_polya_bombieri_lang_shafarevich_collatz/_index|L13700]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13651_effective_roth/_index|L13651]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13650_effective_ridout/_index|L13650]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13658_fueter_polya_explicit/_index|L13658]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13657_fueter_polya_conjecture/_index|L13657]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13641_bombieri_lang_conjecture/_index|L13641]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13642_bombieri_lang_heights/_index|L13642]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13643_bombieri_lang_hypersurface/_index|L13643]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13652_effective_shafarevich/_index|L13652]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13664_shafarevich_varieties/_index|L13664]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13640_bogomolov_miyaoka_yau/_index|L13640]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13662_polynomial_values/_index|L13662]].

## 1. Proof of Clause (a) (quadratic `L13650` and prime-degree-$p$ `L13651`)

Assume $\frac{1}{2} 2^n \le 3^K \le 2 \cdot 2^n$ (otherwise
$|2^n - 3^K| > \frac{1}{2} 2^n$ immediately).

### 1.1 Clause (a1): Quadratic `L13650` (`EffectiveRidout`)

Strip the maximal common power $2^e \parallel \gcd(n, K)$ ($e \ge 0$),
writing $n = 2^e n_0$, $K = 2^e K_0$ with at least one of $n_0, K_0$ odd.
Taking $2^e$-th roots preserves $\frac{1}{2} 2^{n_0} \le 3^{K_0} \le 2 \cdot 2^{n_0}$,
and dyadic factorization gives

$$
2^n - 3^K = (2^{n_0} - 3^{K_0})\prod_{j = 0}^{e - 1}\bigl(2^{2^j n_0} + 3^{2^j K_0}\bigr), \qquad \prod_{j = 0}^{e - 1}\bigl(2^{2^j n_0} + 3^{2^j K_0}\bigr) \ge 2^{n - n_0}.
$$

Put $N_{\mathrm{Rid}}(t) := \lceil \frac{2}{\ln 2} C_{\mathrm{Rid}}(2, t)(1 + \ln 42) + \log_2 6 \rceil$,
where $C_{\mathrm{Rid}}(2, t)$ is `L13650`'s `ridoutExplicit(2, t)`.
If $n_0 < N_{\mathrm{Rid}}(t)$, then $|2^{n_0} - 3^{K_0}| \ge 1$ gives
$|2^n - 3^K| \ge 2^{n - n_0} > 2^{n - N_{\mathrm{Rid}}(t)}$. If
$n_0 \ge N_{\mathrm{Rid}}(t)$, put $\varepsilon = 1/(t + 1)$, $\eta = \varepsilon/2$,
and apply `L13650` at $d = 2, S = \{2, 3\}$ ($\mathrm{logSum}(S) = \log 6$; in
every parity subcase below, $\log y \ge \frac{1}{2}(n_0 \ln 2 - \ln 6) \ge C_{\mathrm{Rid}}(2, t)(1 + \ln 42)$):

- *$n_0 = 2a$ even, $K_0 = 2b + 1$ odd:* $f(X) = X^2 - 3$ ($\alpha = \sqrt{3}$,
  norm $4$), $x = 2^a, y = 3^b$ ($3^b < 2^a$, $\log y \ge C_{\mathrm{Rid}}(2, t)(1 + \log 42)$)
  gives $|\sqrt{3} - 2^a/3^b| > 2^a 3^{-(1 + \varepsilon) b}$, so
  $|2^{n_0} - 3^{K_0}| = 3^b(3^b\sqrt{3} + 2^a)|\sqrt{3} - 2^a/3^b| > 2^{2a} 3^{-\varepsilon b} > 2^{(1 - \eta) n_0}$.
- *$n_0 = 2a + 1$ odd, $K_0 = 2b$ even:* $f(X) = X^2 - 2$ ($\alpha = \sqrt{2}$,
  norm $3$), $x = 3^b, y = 2^a$ ($3^b \ge 2^a$) gives
  $|2^{n_0} - 3^{K_0}| > \frac{\sqrt{2} + 1}{2} 2^{n_0 - \varepsilon a} > 2^{(1 - \eta) n_0}$.
- *$n_0 = 2a + 1$ odd, $K_0 = 2b + 1$ odd:* $f(X) = X^2 - 6$ ($\alpha = \sqrt{6}$,
  norm $7$), $x = 3^{b + 1}, y = 2^a$ ($3^{b + 1} \ge \sqrt{3} \cdot 2^a$)
  gives $|2^{n_0} - 3^{K_0}| = \frac{1}{3}|6 \cdot 2^{2a} - 3^{2b + 2}| > (\sqrt{2} + 1) 2^{2a} 2^{-\varepsilon a} > 2^{(1 - \eta) n_0}$.

Multiplying by $2^{n - n_0}$ gives $|2^n - 3^K| > 2^{(1 - \eta) n}$.

### 1.2 Clause (a2): Prime-degree-$p$ `L13651` (`EffectiveRoth`) and 4-way hierarchy

Fix any prime $p \ge 5$, strip $p^e \parallel \gcd(n, K)$ ($n = p^e n_0$,
$K = p^e K_0$, $p \nmid \gcd(n_0, K_0)$), and use the exact base-$p$
cyclotomic factorization

$$
2^n - 3^K = (2^{n_0} - 3^{K_0})\prod_{j = 0}^{e - 1}\sum_{i = 0}^{p - 1}\bigl(2^{p^j n_0}\bigr)^{p - 1 - i}\bigl(3^{p^j K_0}\bigr)^i, \qquad \prod_{j = 0}^{e - 1}(\cdots) \ge 2^{n - n_0}.
$$

Put $C_{\mathrm{Roth}}(p) := 2^{2^{64}(\lfloor \log_2 p \rfloor + 2)^5}$ and
$N_{\mathrm{Roth}}(p) := \lceil \frac{p}{\ln 2} C_{\mathrm{Roth}}(p)(1 + \ln(2^{p - 1} + 3^{p - 1})) + 1 + (p - 1)\log_2 3 \rceil$.
If $n_0 < N_{\mathrm{Roth}}(p)$, $|2^n - 3^K| \ge 2^{n - n_0} > 2^{n - N_{\mathrm{Roth}}(p)}$.
Otherwise write $n_0 = p a + r_1$, $K_0 = p b + r_2$ with
$0 \le r_1, r_2 < p$ and $(r_1, r_2) \neq (0, 0)$. Since
$3^{r_2} / 2^{r_1} \notin (\mathbb{Q}^\times)^p$, Capelli's theorem makes
$f(X) = 2^{r_1} X^p - 3^{r_2}$ irreducible over $\mathbb{Q}$ of degree
$p \ge 5$ and norm $\le 2^{p - 1} + 3^{p - 1}$. With
$\alpha = (3^{r_2}/2^{r_1})^{1/p}$, $x = 2^a$, $y = 3^b$, substituting
$3^{p b} \ge \frac{1}{2 \cdot 3^{r_2}} 2^{n_0} \ge \frac{1}{2 \cdot 3^{p - 1}} 2^{n_0}$
gives $\log y \ge \frac{1}{p}(n_0 \ln 2 - \ln 2 - (p - 1)\ln 3) \ge C_{\mathrm{Roth}}(p)(1 + \log(2^{r_1} + 3^{r_2}))$,
so `L13651` at $n_{\mathrm{Roth}} = 0$ ($\varepsilon = 1$) gives
$|\alpha - 2^a/3^b| > 3^{-3 b}$. Since $2^{-1/p}\alpha \le 2^a/3^b \le 2^{1/p}\alpha$,
$\sum_{i = 0}^{p - 1}\alpha^{p - 1 - i}(2^a/3^b)^i > \frac{p}{2}\alpha^{p - 1}$,
and substituting $3^{pb} \ge \frac{1}{2 \cdot 3^{r_2}} 2^{n_0}$ yields

$$
|2^{n_0} - 3^{K_0}| > \frac{p}{4}\, 2^{(r_1 + 3)/p}\, 3^{2 r_2 / p}\, 2^{(1 - 3/p) n_0} > 2^{(1 - 3/p) n_0} \qquad (p \ge 5).
$$

Multiplying by $2^{n - n_0}$ gives $|2^n - 3^K| > 2^{(1 - 3/p) n}$. Note that
both Clauses (a1) and (a2) are purely Archimedean bounds on $|2^n - 3^K|$; they
do not control $2$-adic valuations $v_2(X + Y)$ for arbitrary wild-prime
integers $X, Y$ and therefore do not discharge `L4770` or `L4771`.

Comparing $\log_2 \log_2 N$ across all four conditional routes on $|2^n - 3^K|$:
at $p = 7$ (exponent $4/7 = 0.5714... > 1/2$),
$C_{\mathrm{Roth}}(7) = 2^{2^{64} \cdot 4^5} = 2^{2^{74}}$, so
$\log_2 \log_2 N_{\mathrm{Roth}}(7) = 74.000\dots$. Under `L13637` at
$\varepsilon = 1/(n_{\mathrm{abc}} + 1)$ (exponent $1/(1 + \varepsilon) = (n_{\mathrm{abc}} + 1)/(n_{\mathrm{abc}} + 2)$),
$K_{\mathrm{abc}}(n_{\mathrm{abc}}) = 2^{2^{2^{12 n_{\mathrm{abc}} + 90}}}$
enters multiplicatively, so taking $\log_2$ yields
$N_{\mathrm{abc}}(n_{\mathrm{abc}}) = \frac{1}{1 + \varepsilon}\log_2 K_{\mathrm{abc}}(n_{\mathrm{abc}}) + O(1) \asymp 2^{2^{12 n_{\mathrm{abc}} + 90}}$,
hence $\log_2 \log_2 N_{\mathrm{abc}}(n_{\mathrm{abc}}) = 12 n_{\mathrm{abc}} + 90 + o(1)$
($90$ at $n_{\mathrm{abc}} = 0$ for exponent $1/2$; $102$ at
$n_{\mathrm{abc}} = 1$ for exponent $2/3 > 4/7$). Under `L13653`
($r = 2, R = 3, d = 1$), $\log_2 \log_2 N_{\mathrm{Sub}}(0) = 514.457\dots$
($524.552\dots$ at $n = 1$). Under `L13650` ($d = 2, t = 0$, exponent $1/2$),
$\log_2 \log_2 N_{\mathrm{Rid}}(0) = 7.8125 \cdot 2^{90} = 9.67\dots \times 10^{27}$.
Thus `L13651` ($74.000\dots$) strictly beats all three (`74 < 90/102 < 514.457/524.552 < 7.8125 * 2^90`),
while `L13637` beats `L13653` throughout the modest-precision regime
$n_{\mathrm{abc}} \le 39$ ($558 < 559.254\dots$) before `L13653` overtakes
`L13637` at $n_{\mathrm{abc}} \ge 40$. As $\eta \to 0^+$,
$\log_2 \log_2 N_{\mathrm{Roth}}(p) = 64 + 5\log_2(\lfloor\log_2 p\rfloor + 2) + o(1)$
grows **doubly-logarithmically** in $1/\eta$, whereas `L13653` grows
**logarithmically** in $1/\eta$, `L13637` grows **linearly** in $1/\eta$, and
`L13650` grows **super-exponentially**
($\sim 1{,}024{,}000 \cdot 8^{24(t + 1)^2} \log_2(t + 4) \asymp 8^{24(t + 1)^2} \log_2(t + 4)$)
in $1/\eta$.
(Unconditionally, `L328` beats all four on $|2^n - 3^K|$ alone.)

## 2. Proof of Clause (b) (`L13658` / `L13657` shift-uniform uniqueness)

Since $n$ is odd, $(-v)^n = -v^n$. If $(y_1, v_1), (y_2, v_2) \in \mathbb{Q}^2$
both satisfy $3 y_i^n + d = v_i^n$, then
$(-v_1)^n + 3 y_1^n = -d = (-v_2)^n + 3 y_2^n$. Injectivity of
$(x, y) \mapsto x^n + 3 y^n$ on $\mathbb{Q}^2$ (`L13658.InjectiveFrom 421`
or `L13657.RationalCase.RatInjective`) forces $(-v_1, y_1) = (-v_2, y_2)$,
hence $(y_1, v_1) = (y_2, v_2)$. Absorbing $2^k$ into $v = 2^k w$ gives
uniqueness across all $k \in \mathbb{Z}$ simultaneously. When $d = m^n$,
$(y, v) = (0, m)$ is the unique solution, ruling out all $y \neq 0$ for
$2^{kn} w^n = 3 y^n \pm 1$. (The fixed points $3 \cdot 1^n + 1 = 2^2 \cdot 1^n$
and $3(-1)^n + 1 = -2^1 \cdot 1^n$ have $a \in \{1, 2\} \not\equiv 0 \pmod n$.)

## 3. Proof of Clause (c) (general-type surfaces $S_{a, b; N}$)

All four coefficients of $S_{a, b; N}$ are nonzero in $\mathbb{Q}$, so the
partial derivatives $N c_i U_i^{N - 1}$ vanish simultaneously only at
$U = 0$. Hence $S_{a, b; N}$ is smooth and geometrically integral in
$\mathbb{P}^3_\mathbb{Q}$, with very ample canonical bundle
$\omega_S \cong \mathcal{O}_S(N - 4)$ for every $N \ge 5$ (`IsGeneralType`).
A geometric Fermat line $c_i U_i^N + c_j U_j^N = c_k U_k^N + c_l U_l^N = 0$
is defined over $\mathbb{Q}$ iff both $-c_i/c_j$ and $-c_k/c_l$ lie in
$(\mathbb{Q}^\times)^N$. Across all $3$ partitions of $\{0, 1, 2, 3\}$:

- For $a = 1$, $c = (-9, 3, 2^b, -4)$: $-c_0/c_1 = 3$, $-c_1/c_3 = 3/4$,
  $-c_1/c_2 = -3/2^b$ all have $v_3 = 1 \not\equiv 0 \pmod N$.
- For $a \ge 2$, $c = (-3, 2^a - 3, 2^b, -2)$ (with $3 \nmid (2^a - 3)$):
  $-c_0/c_1 = 3/(2^a - 3)$, $-c_0/c_2 = 3/2^b$, $-c_0/c_3 = -3/2$ all have
  $v_3 = 1 \not\equiv 0 \pmod N$.

Thus none of the $3 N^2$ Fermat lines is defined over $\mathbb{Q}$; by
Segre (1943) and Boissière–Sarti (2007), smooth diagonal surfaces of degree
$N \ge 5$ in $\mathbb{P}^3$ contain no other lines, so $S_{a, b; N}$ has
zero $\mathbb{Q}$-rational lines. Instantiating `L13641`, `L13642`, and
`L13643` yields non-Zariski-density, single-hypersurface confinement, and
the 3-way disjunction (including the hyperplane at infinity $U_3 = 0$,
matching `x b = 0`).

## 4. Proof of Clause (d) (Shafarevich, BMY, and `L13662` zero-density slices)

- **Clause (d1):** For $r \ge 4$, $o_n \ge 1$, and $d \in \mathbb{Z} \setminus \{0\}$,
  smoothness of $C_{r; w} : 2^n V^r - 3^{o_n} U^r = d \rho(w) Z^r \subset \mathbb{P}^2_{\mathbb{Q}}$
  (genus $(r - 1)(r - 2)/2 \ge 3$) modulo every prime $p \notin S_1 := \{p \mid 6 r d \rho(w)\}$
  is immediate from the Jacobian $(r 2^n V^{r - 1}, -r 3^{o_n} U^{r - 1}, -r d \rho(w) Z^{r - 1})$;
  hence `L13652` and `L13664` Part I (`Hypersurfaces`, $\mathrm{PGL}_3$-finiteness)
  apply to $C_{r; w}$. For $\widetilde{H}_{w; \mathbf{t}} : s^2 = \prod_{i = 0}^4 (3^{o_{t_i}} x + d\rho_{t_i}(w))$,
  set $S_2 := \{p \mid 6 d \prod_{0 \le i < j \le 4} \rho(w[t_i : t_j))\}$. The
  discriminant of $\prod_{i = 0}^4 (3^{o_{t_i}} x + d\rho_{t_i}(w))$ is
  $\prod_{i < j}(d \cdot 3^{o_{t_i}} 2^{t_i} \rho(w[t_i : t_j)))^2$, a unit
  outside $S_2$; $H_{w; \mathbf{t}}$ is the $2^{\sum t_i \bmod 2}$-quadratic
  twist of $\widetilde{H}_{w; \mathbf{t}}$ over $\mathbb{Q}$ (isomorphic over
  $\mathbb{Q}$ whenever $\sum_{i = 0}^4 t_i$ is even, and non-isomorphic on
  odd-sum examples such as $w = (1, 0, 1, 1, 0, 1, 0, 1, 1)$,
  $\mathbf{t} = (0, 1, 3, 4, 7)$, $\sum t_i = 15$, $d = 1$: modulo the smooth
  prime $p = 13 \notin S_2$, the five branch roots $\{0, 4, 5, 10, 8\} \subset \mathbb{F}_{13}$
  are pairwise distinct and the smooth projective point counts satisfy
  $\#\widetilde{H}(\mathbb{F}_{13}) = 10 \neq 18 = \#H(\mathbb{F}_{13})$),
  sharing good reduction outside $S_2$ since
  $2 \in S_2$. Because a smooth genus-$2$ curve never embeds smoothly in
  $\mathbb{P}^2$, `L13664` Part I does not apply to $H_{w; \mathbf{t}}, \widetilde{H}_{w; \mathbf{t}}$;
  instead `L13652` and `L13664` Part II (`Varieties`, canonically polarized
  isomorphism classes) apply. By contrast, `L13640` (`BogomolovMiyaokaYau`)
  requires constructing a stable nodal model over a finite semistable-reduction
  extension $E/\mathbb{Q}$ together with pluricanonical section frames
  $(\xi_1, \xi_2)$ and local invariants $\nu(C, \ell), \tau(C, \ell)$ at
  primes in $S_1, S_2$; because those stable-model and frame specializations
  are not carried out here, `L13640` is recorded as uninstantiated rather
  than deduced from good reduction alone. Unconditionally,
  $C_{r; w}$ with $S$-smooth carry is parametrized by
  $(\mathbb{Q}_S^\times / (\mathbb{Q}_S^\times)^r)^2$, which has exact size
  $4 r^{2|S|}$ for even $r$ (due to $\{\pm 1\}$ signs; $r^{2|S|}$ on the
  positive cone), and Ptolemy's identity gives $u + (1 - u) = 1$ for every
  4-root cross-ratio $u$ of $H_{w; \mathbf{t}}$ in $S_2$-units, strictly
  dominated by `L13653` and `L13637`.
- **Clause (d2):** Induction on $k$ gives $T^k(n) + 1 \le (3/2)^k (n + 1)$,
  so $n \in [1, N]$ with $T^k(n) \in f(\mathbb{Z}^2)$ maps into
  $S_M := f(\mathbb{Z}^2) \cap [1, M]$ with $M = (3/2)^k (N + 1)$. Since
  each integer has at most $2$ preimages under $T$ ($2m$ and possibly
  $(2m - 1)/3$), $|T^{-k}(m)| \le 2^k$, and `L13662.FewIfBelow` yields
  $\#\{n \in [1, N] : T^k(n) \in f(\mathbb{Z}^2)\} \le 2^k |S_M| \le C_f 3^k (N + 1)/\sqrt{\log N}$. $\square$
