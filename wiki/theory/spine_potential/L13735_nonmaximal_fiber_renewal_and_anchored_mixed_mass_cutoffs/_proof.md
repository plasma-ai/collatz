---
name: theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof
desc: |
  Proof of L13735: exact-interval dual-spectral and zero-import record-fiber mixed-mass
  excess-exponent cutoffs, actual-interval horizon exclusion, uniform mod-3^13
  single-endpoint fiber bound, non-maximal p = 2, 3, 4 moments at a/b = 1/4, moving-cut
  and anchored z = 8/5 cutoffs, critical shell z_* cutoffs, and anchored K = 6 cutoffs.
tags: []
sources: []
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T15:35:00Z
---

# theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_proof

[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|..]]

## Step 0: Definitions and common certification rules

For odd carry $d \in \{1, -1, 5\}$, let $T_d(n) = n/2$ ($n$ even) and $(3n + d)/2$ ($n$ odd). Set $\alpha := \log_2 3$, $t := \log_2 z$, $D(z) := \log_2((1 + z)/2)$, $B := 2^L$, $a_q(n) := \#\{0 \le i < q : T_d^i(n)\text{ odd}\}$, and $e := q - a_q(n)$. For a class $\mathcal{S}_L$ of starts, the exponential-mass loss (excess exponent) is
$$
\limsup_{L \to \infty} \left[ L^{-1} \log_2 \sum_{n \in \mathcal{S}_L} z^{a_{\lfloor KL \rfloor}(n)} - 1 - K D(z) \right],
$$
taking the supremum over all length-$B$ integer intervals $I$ before the $\limsup$ for all-interval assertions $M(z, K, \eta)$, and restricting to $[B, 2B)$ with terminal $y = T_d^{\lfloor KL \rfloor}(n)$ for anchored assertions. Every terminating decimal bound below is an exact rational.

Write $A(s) := a_{\lfloor sL \rfloor}/L$, $p := A'$, $g(s) := s - \alpha A(s)$, and $H_2(x) := -x \log_2 x - (1 - x)\log_2(1 - x)$. Backward affine iteration at fixed terminal $y$ and odd total $a_q$ yields
$$
n = 2^q 3^{-a_q} y - \frac{d}{3} \sum_{\substack{0 \le i < q \\ i\text{ odd step}}} 2^{i - \alpha a_i}. \tag{1}
$$
Thus with $U := \max_{v \le s} g(v)$, any physical fiber has log-width $\le U + o(1)$ in units of $L$, and the image of a length-$B$ interval at fixed odd total has log-width $\le \max(1, U) - g(s) + o(1)$ uniformly over translates. For spectral inputs (`L13533`, `L13609`, `L13630`, `L13631`), rational orders $k = A/B \ge 1$ follow by batching $A$ equal cells and retaining $B$ at each cyclic position (Hölder with reciprocal inclusion frequency $B/A$, Minkowski on nonnegative lift histograms). For every linear program $\max c \cdot x$ subject to $A x \le b$, $0 \le x_j \le u_j$ (or group sum $\sum_{j \in G} x_j = K$), any nonnegative rational multiplier vector $y \ge 0$ certifies in pure `Fraction` arithmetic:
$$
c \cdot x \le y \cdot b + \sum_j u_j (c_j - (y A)_j)_+ \qquad \Big(\text{resp. } + K \max_{j \in G} (c_j - (y A)_j)_+\Big). \tag{2}
$$
All $140$ exact rational LP duals used in Steps 1, 2, and 5 are archived in `evidence/assets/lp_duals.json` and verified from scratch via (2) in `evidence/main.py`; all high-depth integer Perron and spectral witnesses are archived in `evidence/assets/certs.c`.

## Step 1: All-interval $z = 17/16$ through $K = 3.6419$ and removal of the $3.89$ witness (Clause (a))

1. **Interlaced stopping-time LPs (`L13533`, `L13630`).** Set $a := 1.584962500$, $G(s) := s - a A(s)$, $C(s) := \int_0^s (1 - a p)_+$, $E := C - G$, and $M(s) := \max_{v \le s} G(v)$. Assign spectral order $k = 32$ on $0.32 \le p \le 0.630$ ($\Omega = 33/64$) and order $1$ elsewhere ($\Omega = 1$), with $S(s) := \int_0^s \Omega$ and $d(p) \le \Omega - V$. Define the accumulated-width stopping time $T(s)$ by
   $$
   S(T(s)) = S(s) + \max(1, C(s)) - G(s). \tag{3}
   $$
   Because $\Omega - G' = a p - W/2 \ge 0$, $T$ is continuous and nondecreasing with $T(s) \ge s$ and width budget exact on $[s, T(s)]$. Equation (1) bounds the incoming multiplicity by $B^{\min(1, M(s)) + o(1)}$, paying at most $K(\alpha - a) < 4 \times 10^{-9}$ width error once across all heads, so the count deficit $n = 1 - L^{-1}\log_2(\#\text{starts})$ obeys
   $$
   n \ge \int_s^{T(s)} d - E(s), \tag{4}
   $$
   with $E(s)$ tightened to $M(s) - G(s)$ whenever $C(s) \le 1$. Interlacing $0, r, T(0), T(r), \dots, T^m(0), K$ for $m \in \{1, 2, 3\}$ (with $T^m(r) = K$) plus the four-head remainder $0, T(0), \dots, T^4(0), K$ partitions every profile into $2 + 7 + 21 + 4 = 34$ LP branches (tracking crossing index $c_*$ and, in the interlaced no-crossing case, running record masks for $M_i \le G_l + C_{l+1} - C_l$). Generating all $53$ depth-$2$ $k = 32$ binary rows $z_b = i/32$ ($i = 16, \dots, 68$; CSV SHA-256 `7a7f897bde553446815f44fb882009a4488a753a3166d738eb851efa2e75b85b`) builds $224$ atoms at $N = 128$ and $608$ atoms at $N = 512$ (used on the single binding no-crossing mask-zero branch at $K = 3.64$). Exact `Fraction` dual verification (2) certifies the following group caps in units of $10^{-9}$ before the $4 \times 10^{-9}$ height correction:
   - $K = 3.50$: $(-4054136, 3179683, 2412019, -2256780) \implies \max \le 3179683 \le 3180000$;
   - $K = 3.63$: $(-12182629, 3639665, 3595989, 3360738) \implies \max \le 3639665 \le 3640000$;
   - $K = 3.64$: $(-12876296, 3675048, 3821484, 3791425) \implies \max \le 3821484 \le 3821486$.

   Appending $0.0019 L + O(1)$ arbitrary letters costs at most $0.0019 \log_2(34/33)$, giving total excess-exponent loss at $K = 3.6419$ strictly below $19516602859 / 5000000000000 < 0.003903321 < 1/256$.
2. **Independent prefix-renewal check (`L13533`, `L13609`, `L13630`–`L13632`).** Applying the prefix-renewal bound (10) of Step 5 at $J = 1.91$, $t' = \log_2(17/16)$ with all $144$ depth-$5$ binary rows, $3$ retained binary rows, $11$ ternary rows, and nested inner children $(203, 172), \dots, (265, 185)$ certifies upper loss numerators $\le 382605$ at $K = 3.50$ and $\le 388598$ at $K = 3.52$ (scale $10^8$).
3. **Elimination of the six-phase $K = 3.89$ witness (`L13533`, `L13630`).** On the six-phase durations $(9942, 9984, 7498, 75, 6074, 5327)/10000$ and contracting densities $(53417, 52837, 54056, 52746, 53460, 54799)/100000$, at $s = 3.0377$, $b = 3.89 - s$, the explicit depth-$2$ positive vector $(100000000, 98547092, 99025871, 98547092, 99444589, 99027658, 99578696, 98066525)$ certifies the $k = 4, z_b = 23/20$ spectral eigenvalue bound $\Lambda = 274857990 / 10^8$, yielding $10^9$-scaled exact triple $(\mathrm{budget\_slack}_{\mathrm{flr}}, R_{\mathrm{flr}}, \mathrm{loss}_{\mathrm{ceil}}) = (37443, 1556098, 3706451)$ (SHA-256 `84649c47b1183dd09671d908a3a01c96f684c118a221cd6cdfd0d535e76d4bc0`), strictly below $1/256 = 0.00390625$.

## Step 2: Zero-import record-fiber renewal and actual-interval exclusion (Clause (b))

1. **Record-fiber inequality and $K = 2.9185$.** Partition $[0, s]$ into dyadic cells. On each cell where the running record $M(u) = \max_{v \le u} G(v)$ increases by $\Delta > 0$, start a block at the first attainment of the old record and end at an attainment of the new record. By (1), inputs for fixed endpoint and block odd total lie in log-width $\Delta + o(1)$, so their first $\Delta L$ parity bits cost at most $\Delta H_2((A(u+\Delta) - A(u))/\Delta) + o(1)$, while sub-record segments between blocks have subexponential conditional fibers. Differentiability $dM$-a.e. and dominated convergence prove that the log fiber multiplicity at time $s$ is at most
   $$
   M(s) - F(s), \qquad F(s) := \int_0^s (1 - H_2(p))\,dM. \tag{5}
   $$
   Setting $T(s) := 1 + a A(s)$ and interlacing $m \in \{2, 3, 4\}$ ($b_0 + b_1 = 1$, $b_{i+2} = a x_i$, $\sum b_i = K$; $m = 1$ is impossible since $1 + a < 2.9185$) plus the remainder ($m = 0$), every interlaced head start has $M \le 1$, so tiling the image and applying the first complete parity period gives
   $$
   n \ge G_{<i} - M_{<i} + F_{<i} + D_i + D_{i+1} - K \cdot 10^{-8}, \qquad D_i := \int_i (1 - H_2(p)). \tag{6}
   $$
   Discretizing on $S = 1024 \cdot 10^7$ with record ($R$), early-nonrecord ($P$, obeying $P_i + G_{<i} = M_{<i}$ on `1`-bits), and remaining nonrecord ($Q$) atoms across all $13$ leaves ($N = 64$, except $N = 1024$ on leaf `3:11111`; leaf table SHA-256 `b5c932bfaf3811f88e53e087cd816a98c280851acdbb399b08667cb719876015`), exact `Fraction` duals (2) certify every leaf strictly below its target, with global maximum $3904684 / 10^9 < 3904732 / 10^9 < 1/256$.
2. **Record-only constant-profile ceiling at $K = 3$.** Maximizing $3 t p - 3 D(17/16) - (1 - H_2(p))$ over constant contracting densities $p$ yields $\log_2(364/363) > 1/256$, verified directly by the exact integer inequality $364^{256} > 2 \cdot 363^{256}$.
3. **Actual-interval horizon exclusion.** For $z = 17/16$, let $C > 0$ solve $2^C + z(2/3)^C = 2z$, and set $r := z 3^{-C} / (1 + z 3^{-C})$. A balanced contracting prefix of duration $L / (1 - \alpha r)$ has, by translation averaging, a length-$B$ interval containing at least $B \cdot 2^{-L(1 - H_2(r))/(1 - \alpha r) - o(L)}$ starts at one fixed odd total, whose image width is $2^{o(L)}$ by (1). Translating by a multiple of the prefix parity period shifts that common endpoint by a multiple of odd $3^a$, placing it in the all-odd suffix residue class modulo $2^{\lfloor KL \rfloor - \text{prefix}}$. This yields excess-exponent loss $\ge K(t - D(z)) - C > 1/256$ whenever $K > (C + 1/256)/\log_2(34/33) = 4.532794355834977968\dots$.

## Step 3: Uniform single-endpoint fibers, non-maximal moments, and inside-shell visits (Clause (c), zero-import)

1. **Uniform single-endpoint fiber bound $\mathrm{poly}(q) \cdot 2^{0.615 e}$.** Fix $d \in \{1, -1, 5\}$. We prove by induction on the shortcut length $q \ge 0$ that $F_d(q, e) := \sup_{y \in \mathbb{Z}} \#\{n \in \mathbb{Z} : T_d^q(n) = y,\; q - a_q(n) = e\} \le C_d (q + 1)^A \cdot 2^{c e}$ for all $0 \le e \le q$, where $A := \lceil 4/w \rceil$ and $C_d$ is a sufficiently large constant depending only on $(d, m, w)$. Base case $q = 0$ is trivial ($F_d(0, 0) = 1$). For $q \ge 1$, fix $y \in \mathbb{Z}$ and $e \in [0, q]$ (fixing $a_q = q - e$), and partition the fiber over the at most $(q + 1)^3$ triples $(s, b, j)$ where $s \in [0, q]$ attains $U := \max_{0 \le i \le q} (i - \alpha a_i)$, $b := a_s$ ($e_0 := s - b \le e$, $U = s - \alpha b = e_0 - (\alpha - 1)b \ge 0$, $k := \lfloor U \rfloor \in [0, s]$), and $j := a_k \in [0, \min(k, b)]$. The sole branch with $k = q$ forces $s = q, b = 0$ and the unique start $n = 2^q y$ (contributing $\le 1$). For every branch with $k < q$:
   - By (1) on the suffix $[s, q]$ (where $(i - s) - \alpha(a_i - b) \le 0$ by maximality of $s$), only $O_d(q)$ intermediate values $z = T_d^s(n)$ occur at time $s$.
   - Weighting reverse even-gap runs by $v^h$ ($v = 69/100$) on units modulo $3^m$ yields positive supersolutions $U_r \le G W_r$ certified in `evidence/assets/certs.c` (and live in Python for $m = 4, 5, 6$) at moduli $3^4, 3^5, 3^6, 3^{12}, 3^{13}$ with $G = 1209364/10^6, 1175162/10^6, 1156490/10^6, 1095865/10^6, 1091958/10^6$ (mod-$3^{13}$ vector SHA-256 `6f354573614d96ceee1d23b5c075cf2f7d25e829850db10ed7d05f65254208c7`).

   Mix two bounds on the $(s, b, j)$-slice with weights $w \in (0, 1)$ and $1 - w$:

   - *First-$k$-bit interval bound (weight $w$):* At fixed $y, q, a_q$, equation (1) confines all starts $n$ in the slice to a single interval of length $O_d(q \cdot 2^U) = O_d(q \cdot 2^k)$. Because each first-$k$ parity word determines $n \bmod 2^k$ uniquely, each prefix of length $k$ and odd weight $j$ allows at most $O_d(q)$ starts; summing over all $\binom{k}{j} \le (1 + x)^k x^{-j} \le (1 + x)^U x^{-j}$ prefixes ($x > 0$) bounds the slice by $K_1 (q + 1) (1 + x)^U x^{-j}$.
   - *Prefix induction on $k < q$ plus reverse-gap Perron bound (weight $1 - w$):* For each of the $O_d(q)$ intermediate values $z = T_d^s(n)$, the certified reverse-gap supersolution $U_r \le G W_r$ bounds the count of intermediate states $u = T_d^k(n)$ reachable backward across $[k, s]$ ($b - j$ odd steps, $e_0 - (k - j)$ even steps) by $O_{d, m}(1) G^{b - j} v^{-(e_0 - (k - j))}$. Applying the induction hypothesis at strictly smaller length $k < q$ ($k + 1 \le q$) to each $u$ bounds the slice by $K_2 (q + 1) C_d q^A \cdot 2^{c(k - j)} G^{b - j} v^{-(e_0 - (k - j))}$.

   Since $c + \log_2 v > 0$ at all five $c \ge 0.615$ ($\log_2(69/100) = -0.53533\dots$), we have $(c + \log_2 v) k \le (c + \log_2 v) U$; substituting $U = e_0 - (\alpha - 1)b$ and collecting the coefficients of $e_0$, $b$, and $j$ yields exponent $\le J e_0 + P b + Q' j$ where
   $$
   J := w \log_2(1 + x) + (1 - w) c < c, \qquad
   P := -(\alpha - 1) J + (1 - w)\bigl(-(\alpha - 1)\log_2 v + \log_2 G\bigr) < 0,
   $$
   $$
   Q' := -w \log_2 x + (1 - w)(-c - \log_2 v - \log_2 G) < 0. \tag{7}
   $$
   Because $e_0 \le e$ and $b, j \ge 0$, $(J < c, P < 0, Q' < 0)$ gives $J e_0 + P b + Q' j \le c e$. Summing over the $\le (q + 1)^3$ slices plus the $k = q$ term yields
   $$
   F_d(q, e) \le 1 + (q + 1)^3 \bigl(K_1(q + 1)\bigr)^w \bigl(K_2(q + 1) C_d q^A\bigr)^{1 - w} 2^{c e} \le \bigl(1 + K_1^w K_2^{1 - w} C_d^{1 - w}\bigr)(q + 1)^{4 + A(1 - w)} 2^{c e} \le C_d (q + 1)^A 2^{c e}
   $$
   for $A = \lceil 4/w \rceil$ and $C_d := \max(2, (2 K_1^w K_2^{1 - w})^{1/w})$, closing the induction on $q$. Outward 80-digit interval arithmetic verifies $(J < c, P < 0, Q' < 0)$ at all five moduli with $c = 0.663, 0.653, 0.646, 0.617, 0.615$; at $3^{13}$ ($G = 1091958/10^6$, $w = 1836/10000$, $x = 5298/10000$), $\lceil 10^8 J \rceil = 61469579 < 61500000$, $\lceil 10^8 P \rceil = -30381 < 0$, and $\lceil 10^8 Q' \rceil = -39073 < 0$. Conversely, averaging $\binom{3m}{m}/3^m$ over $y \bmod 3^m$ yields $2^{2m \log_2(3/2) - O(\log m)}$, so no uniform exponent can beat $\log_2(3/2) = 0.5849625007\dots$.
2. **Non-maximal $p$-th moments at $a/b = 1/4$.** Modeling reversed gaps with geometric probability $(1 - t_0) t_0^{g - 1}$ ($t_0 = 3/4$), Minkowski's inequality over gaps and $3$-lift $\ell^p$-summation give
   $$
   \sum_y m_y^p \ll t_0^{-p b} \left(\frac{t_0}{1 - t_0}\right)^{p a} \lambda^a, \tag{8}
   $$
   so at $a = b/4$ the exponent satisfies $E \le p \log_2(4/3) + (p/4)\alpha + (1/4)\log_2 \lambda$. Exact 256-bit integer Perron certification in `evidence/assets/certs.c` establishes the following $(10^8 \lambda, 10^7 E)$ upper table:
   - Depth $d = 7$: $p = 2 \mapsto (33337313, 12263587)$, $p = 3 \mapsto (11115104, 16414828)$, $p = 4 \mapsto (3706374, 20566506)$;
   - Depth $d = 8$: $p = 2 \mapsto (33334921, 12263329)$, $p = 3 \mapsto (11112701, 16414048)$, $p = 4 \mapsto (3704765, 20564940)$;
   - Depth $d = 9$: $p = 2 \mapsto (33333974, 12263226)$, $p = 3 \mapsto (11111752, 16413740)$, $p = 4 \mapsto (3704132, 20564324)$.

   For the lower comparison on a full parity period of length $2^b$ at $a = b/4$, Terras's bijection supplies exactly $\binom{b}{b/4} = 2^{(2 - 3\alpha/4)b - O(\log b)}$ qualifying starts while (1) confines their physical endpoints to an interval of length $O_d(3^{b/4})$ (so at most $C_d 3^{b/4}$ distinct endpoints occur); Hölder's inequality therefore gives $\sum m_y^p \ge \binom{b}{b/4}^p / (C_d 3^{b/4})^{p - 1} = \Omega_{d, p}(2^{(p H_2(1/4) - (p - 1)\alpha/4)b - O(\log b)})$, yielding asymptotic lower exponents $4 - 7\alpha/4 = 1.226315623737976\dots$ ($p = 2$, within $7 \times 10^{-6}$ of $1.2263226$), $1.6413531$ ($p = 3$), and $2.0563906$ ($p = 4$). Conversely, on a full parity period with $1/2 \le a/b \le 3/4$, splitting into a $1/2$-density prefix and a $3/4$-density suffix of length $4a - 2b$ and applying Cauchy-Schwarz over residue classes mod $3^{a_1}$ (using $H_2(3/4) = 2 - 3\alpha/4$ and $O_d(1)$ physical values per residue) gives $\sum_y m_y^2 \ge 2^{2b - \alpha a - O(\log b)}$.
3. **Prescribed inside-shell visits.** Applying (7) at the maximum-deficit time $s$ through the visit gives cutoff $A_* + (t - c) X$ for $s \ge L$ (where $c = 0.615$, $\beta = \alpha - 1$, $X = \beta/(\alpha - c)$, $A_* = 1 + \eta - K(t - D(z))$), and mixing with the first-period binomial count (weight $h = 0.0636$ for $z = 8/5$ and $h = 0.1826$ for $z = z_*$) yields $(A_* - \max\{h H_2(X) + ((1 - h)c - t)X, h \log_2(1 + 2^{-t/h})\})/(1 - h)$ for $s \le L$. Outward 80-digit interval arithmetic certifies all four cutoffs $0.11881943$, $0.41253320$, $0.40983493$, and $0.40880588$.

## Step 4: All-interval $z = 8/5, K = 3$ and marginal-window walls (Clause (d))

1. **Moving-cut bound $M(8/5, 3, 0.265515)$ (`L13533`, `L13609`, `L13631`).** Four depth-$7$ ternary rows certified bit-for-bit in `evidence/assets/certs.c` — $(2, 7/25) \mapsto 60726752$, $(5/2, 33/100) \mapsto 53140406$, $(3, 9/25) \mapsto 48906390$, $(4, 2/5) \mapsto 44164118$ (SHA-256 `2add43f08a3b443778ec548fcd4cbcf5c09051eabab77d0b71b6860accb8afce`) — enter the moving-cut stopping time $\alpha A(J) = 2$. Mixing the prefix spectral head (weight $\beta$) with the suffix parity-type plus image-width bound $\int_0^J (1 - \alpha p)_+ + \int_J^3 H_2(p)$ (weight $1 - \beta$, suffix tilt factor $K_\beta = (1 - \beta)\log_2(1 + (8/5)^{1/(1 - \beta)})$) over $N = 2048$ cells, $P_0 = 800$, $l = 0, \dots, 399$, and $14$ mixing weights $\beta \in \{0.60, \dots, 0.99\}$ achieves certified integer maximum $2655144 / 10^7 < 0.265515$ at $l = 235$.
2. **Real-order and 224-row marginal-window walls (zero-import).** Direct exact-rational concave-hull evaluation on the $7$-phase knots $(0, 940998, 1034661, 1165702, 1444214, 1517497, 1600573, 3000000)/10^6$ and densities $(816767, 740567, 717984, 694094, 729431, 807203, 888000)/10^6$ across all $28$ phase-pair polygons certifies formal loss $> 0.21225$ (excess $1794365078838777 / 10^{21} > 0$, ordinate SHA-256 `aa05859330bdce2302f7135fa20b5c079fcbd9ac79e1523ea9f1ecd4f0c83a3d`); since $\max m_y = 2^{o(L)}$ on these expanding phases, $\sum m_y^{1+s} \le 2^{o(L)} \sum m_y$, so marginal fiber $p$-th moments cannot improve this example. Against the $224$-row menu ($40$ ternary $+ 184$ binary rows, including all $144$ depth-$5$ binary rows with SHA-256 `135960357aa22504f5699ef2a78e86830553efd055f839581a188bd7fda45df6`), exact rational polygon clipping on the $5$-phase knots $(0, 19, 22, 30, 32, 60)/20$ and densities $(1611, 1573, 1489, 1587, 1779)/2000$ empties all $15$ phase-pair polygons at 0-based price indices `3 3 3 3 1 2 2 1 1 1 1 2 1 2 2` (20 lower ordinates SHA-256 `6be0567e11253aa2aa68e4985cce250e217cccfceb428ccbf94cb549c4c3f871`), certifying formal loss $> 0.252$.

## Step 5: Anchored $z = 8/5, K = 3$ cutoffs and obstructions (Clause (e))

1. **Low endpoints $y \le B^{0.737}$ (`L13533`, `L13537`, `L13609`, `L13630`–`L13632`).**
   - *Prefix renewal:* Using all $144$ depth-$5$ binary rows, $3$ retained binary rows, and $11$ depth-$7$ ternary rows (`evidence/assets/certs.c`, SHA-256 `e661e62ef1887532371fd65442110b0d67d872fadc6a02d3cdabb6569c4e0a32`), conditional spectral counting inside inverse fibers yields
     $$
     J \mu t' + \frac{J C_s(\mu) + s(1 + m D(u) + B_0)}{1 + s} + (t - t')\frac{2 + \theta}{\alpha} - 1 - 3 D(8/5), \tag{9}
     $$
     clearing every prefix mean $\mu \le 0.5417$ ($\le 0.00997606$) and $\mu \ge 0.5651$ ($\le 0.00999488$) and leaving solely cells $5417, \dots, 5650$, where $0.20 \le g(1.92) \le 0.28$.
   - *25-chamber chronological LPs on the remaining strip:* If $G := \max_{s \le 1.92} g(s) \ge 0.79$, the initial $0.79 L$ bits have density $< 0.21$ and elementary deficit $> 0.79(1 - H_2(0.21)) > 0.2042$, sufficient directly. For $G \le 0.79$, counting the prefix inside the fiber of log-width $G$ and the suffix inside the physical image of log-width $h_v$ ($v \in \{u, J\}$) with $j, k \in \{1, 1.71\}$ (supported by `L13537`'s `rates_171_100.txt`, SHA-256 `efc1aa22...`, $37$ exact intercepts and verified zero-line validity for $k \le 1.92$) yields
     $$
     M \ge \int_0^{\min(v, j G)} S_j(p) + \int_v^{\min(3, v + k h_v)} S_k(p) - (G - g(v)). \tag{10}
     $$
     Partitioning $0 \le u \le 1.92$, $0.20 \le G \le 0.79$, $G \le u$ by $\min$-switches and knot-ordering swaps produces exactly $25$ closed 2D chambers. Exact `Fraction` duals (2) (archived in `lp_duals.json`, with chamber 12 certified infeasible via exact Farkas dual) bound every chamber by $9769082 / 10^9 < 0.00977 < 1/100$.
   - *Restricted $\theta = 0.78$ subclass:* Substituting the $13$ `rates_171_100.txt` entries over all $2{,}000$ suffix cells certifies maximum loss $< 0.009960054$.
2. **High endpoints $y \ge B^{2.67365}$ (`L13533`, `L13630`).** For positive starts with $y \ge B^\theta$, small repeated states $v \le q$ force cycle periods $\gg_\theta L$, so $y \le \mathrm{poly}_\theta(L) \cdot n \cdot 3^{a_q} 2^{-q}$ and the even mass $m$ obeys $m \le 3 - 4.67365/\alpha + o(1)$. Testing the $5$ windows $[0, 1], [0, 1.6], [0, 1.8], [0.7, 3], [1, 3]$ across stage knots $0, 0.7, 1, 1.6, 1.8, 3$ with $9$ rational depth-$8/10$ binary rows (`evidence/assets/certs.c`) and the explicit sparse dual (window-$0$ Markov tilts $z = 55, 38$ giving $4 U$ gain; $E_0 + E_1 \le 0.0165$ ruled out by $H_2(0.0165) < C_{\mathrm{lo}} + t \cdot 0.0165$) certifies in exact `Fraction` arithmetic via (2) that
   $$
   m \ge \frac{2563995972821513}{50000000000000000} > 3 - \frac{4.67365}{\alpha},
   $$
   contradiction.
3. **Method obstructions (zero-import).** Direct exact `Fraction` evaluation certifies: (i) the periodic contracting profile of period $\kappa = 1.97444$ ($x = 0.592673$ on $3 - \kappa$, $y = 0.539010$ on the rest) has $10^{12}$-scaled triple $(\alpha A_3 - 2, R, t A_3 - 3 D - R) = (737387550332, 25561687851, 10000922890)$ (SHA-256 `34fd871a4664d8d9cbe6e4db889979de0e2ac017a5c13a5b2c3b22b5775a51f2`); (ii) the $2$-phase expanding profile ($0.970$ on $[0, 1.65]$, $0.987$ on $[1.65, 3]$) has exact marginal-window cost minimum $1813599021229843759 / 11530542506790000000$ (SHA-256 `3a5fbd049509b3470df9f5ce2d458a21ca5561814829f779a3973880bbed512b`), giving terminal $> B^{2.64861576}$ and formal loss $> 0.01050265$.

## Step 6: Critical shell cutoffs, continuous interior wall, and sparse interior cutoffs (Clause (f))

Set $p_0 := 1/\alpha$, $z_* := p_0/(1 - p_0)$, $t := \log_2 z_*$, and critical shell gap
$$
\Delta(\nu) := 2(1 - H_2(p_0)) + \nu - 1, \tag{11}
$$
giving $\lfloor 10^{12} \Delta(\nu_i) \rfloor = 21924506615, 19718945623, 18877795623$ at $\nu_1 = 5761472256199 / 6250000000000$ (`L13632`), $\nu_2 = 0.91963$, and $\nu_3 = 0.91878885$.

1. **Low and high anchored cutoffs (`L13533`, `L13609`, `L13630`, `L13631`).** All $15$ distinct depth-$10$ binary rows ($11$ high rows with CSV SHA-256 `16365187cdb16a238ea613b662288fa4b228e6a206ba03c5be16ac193473deb0` plus $4$ low rows, all certified in `evidence/assets/certs.c`) plus ternary $(3, 3/8, 0.48680790)$ feed the exact $N = 131{,}072$, $M = 4096$, $Q = 10^7$, $40$-squaring grid kernel for the excess-exponent functional
   $$
   h - 1 - 2 D(z_*) + (t - \phi)\frac{1 + \theta}{\alpha}. \tag{12}
   $$
   - *Low side:* $3$ observations at $1.90, 1.94, 2.00$ across $9$ price bands on the first observation certify all $36$ segment caps (SHA-256 `28ec9c8ff1c8dd9896226707a714fe0577f2a884bc359048822aab634ddbc294`), giving upper losses $\times 10^{12}$ at $\theta_{\mathrm{lo}} = (0.94863, 0.94006, 0.93679)$ bounded by $(21922098589, 19718534804, 18877735087) < \lfloor 10^{12}\Delta(\nu_i) \rfloor$.
   - *High side:* $6$ observations at $1.55, \dots, 2.00$ certify all $6$ segment caps $(15199897, 15165525, 14797640, 14604553, 14345722, 14282476)$, giving upper losses $\times 10^{12}$ at $\theta_{\mathrm{hi}} = (1.76299, 1.76842, 1.77050)$ bounded by $(21921560215, 19717935119, 18873820902) < \lfloor 10^{12}\Delta(\nu_i) \rfloor$.
2. **Continuous interior wall and 12 sparse interior cutoffs (zero-import).** Exact integer concave hulls over $n = 0, \dots, 999$ and $40$ subintervals of length $0.05$ across all $331$ indices $i = 1270, \dots, 1600$ (SHA-256 `b2c2a754185cc85666cc7bd58a579388d15e8f1bab968a5858b5e6bda54626fa`) certify minima $22280$, $19820$, and $19041$ ($\times 10^{-6}$) on the three benchmark bands. Conversely, Step 3's single-endpoint bound (7) plus the affine height bound prove that arbitrary terminal sets of size $\le B^\delta$ and height $\le B^\theta$ pass $\Delta(\nu)$ whenever
   $$
   \delta < 1 + 2 D(z_*) + \Delta(\nu) - 2 t + (t - 0.615)\Bigl[2 - \frac{1 + \theta}{\alpha}\Bigr]_+,
   $$
   yielding the $12$ certified $10^8 \delta$ floors $(46787915, 46567359, 46483244)$ ($\theta = 1$), $(44286532, 44065976, 43981861)$ ($\theta = 1.25$), $(41785149, 41564593, 41480478)$ ($\theta = 1.5$), and $(40084208, 39863652, 39779537)$ ($\theta = 1.67$) in $(\nu_1, \nu_2, \nu_3)$ order (SHA-256 `747cf08e9e4c19ef7ef94f2878f93aa088ebfa846a7af5b92bd5523197a02d37`).

## Step 7: Zero-import anchored $z = 17/16, K = 6$ cutoffs and controls (Clause (g))

1. **High terminal $y \ge B^{3.255}$ via ranked renewal.** Ranking distinct offsets congruent mod $3^a$ within each fiber gives
   $$
   \sum_y m_y^{1 + s} \le (1 + s) \sum_w \bigl(1 + C(w)/3^a\bigr)^s. \tag{13}
   $$
   Bounding $C(w)/3^a$ by the maximum prefix deficit yields $C_s(w) := \max\{P(w), s + P(w - s\alpha)\}$ ($P(w) := \log_2(1 + 2^w)$) and recursive suffix planes
   $$
   \left(\frac{C_s(w) - s b}{1 + s},\; \frac{s b}{1 + s}\right), \qquad w = (1 + s) u_i + s A \alpha. \tag{14}
   $$
   First-period densities outside $[0.22, 0.78]$ pass directly via $H_2(r) + (5 + r)t - 1 - 6 D(17/16) < 1/256$. Partitioning $[0.22, 0.78]$ into the $6$ bands $[0.22, 0.40], [0.40, 0.50], [0.50, 0.60], [0.60, 0.70], [0.70, 0.75], [0.75, 0.78]$ (parameter SHA-256 `bb8bb821a810c9f12647981c060eaca00f2698d696c8ad04d00af3ff7e695b83`) certifies exact $10^6$-scaled upper losses $(-29098, -13214, -3382, -1188, 3409, 93)$, all strictly below $3906.25 = 10^6 / 256$.
2. **Sparse and smooth terminals.** Direct from (7) with $a/L \ge (5 + \mu)/\alpha - o(1)$ (giving $< 0.00389656 < 1/256$ at $\mu = 2.270$), and Rankin's trick at exponent $0.001$ for $L^{1.001}$-smooth integers ($\delta = 0.001 \mu$, yielding the one-sided upper bound $\le 3876868340/10^{12} < 1/256$ at $\mu = 2.2769$, with the verifier's Rankin-exponent-$0.001$ scalar expression enclosed in $(3876868339, 3876868340)/10^{12}$).
3. **Fixed-time visit hypothesis $|T_d^L(n)| \le B^{0.46443}$.** Exact $Q = 3^{14}$ tilted Perron iteration (`evidence/assets/certs.c`) certifies eigenvalue bound $14186755 / 10^7$ at tilt $5/4$ (vector SHA-256 `dcec5e0b28a4a38dd690ec47b9a811356097820799668567fcb9e494163bcebe`; and at tilt $17/16$, depths $13$ and $14$ give $13546874$ and $13545082$, SHA-256 `34911d1efa05da52e7ea4b1e2140003a14729dcc7489f3e3cf277e55e852bb97`). Tilting back from $5/4$ to $17/16$ gains $y_1^{-\kappa}$ ($\kappa := \log_2(20/17)/\alpha$) where $y_1 = |T_d^L(n)| \le B^{0.46443}$ by hypothesis. Eight-stage ranked renewal (14) certifies $A - \kappa > 0.706$ on every plane and $\max(0.46443(A - \kappa) + 5 b) < 0.76571750077007472$, yielding total excess-exponent loss $< 0.003897418 < 1/256$.
4. **$T_1$ basin absorption ($d = 1$ only).** Binomial counting limits $m$ to $2^{o(L)}$ choices. Under the hypothesis that earlier terms stay $\ge m^{t/\alpha}$, protected pullback confines predecessors to $O(1 + L X / m^\lambda)$ ($\lambda = t/\alpha$), so $m^\lambda$ cancels with the prefix tilt weight $(2^r m / X)^\lambda$, while reaching the $T_1$ cycle $\{1, 2\}$ in $o(L)$ odd steps caps suffix odd steps by $o(L) + (6L - r - \log_2 m)_+/2$. This gives total loss $\le (\tau - 1)(t/\alpha) + (6 - \tau - \mu)_+ t/2 - 6 D(17/16) + o(1)$, certified in 80-digit outward interval arithmetic to be $< 0.003906248536 < 1/256$ at $\tau = 5.507175$ (general $\mu \ge 0$) and $< 0.003905720314 < 1/256$ at $\tau = 5.89772$ when $\mu \ge 6 - \tau$.
5. **Signed and $\mathbb{Z}[1/5]$ controls.** Splitting into residue classes mod $|d|$ and translating by multiples of $2^q$ transfers all-interval bounds and (via (1) and polynomial-height removal) anchored cutoffs to $d = -1, 5$ and fixed-$5^j$ denominator layers, while single-endpoint (7) transfers to all of $\mathbb{Z}[1/5]$. Exhaustive $q = 7$ fiber enumeration over all $0 \le y < 2187$ confirms entry-by-entry transfer $v_{-1}(y) = v_1(-y \bmod 2187)$ and $v_5(y) = v_1(5^{-1} y \bmod 2187)$ (SHA-256 `b66fd873b86d214506c551914ee5a83e444ef6499c3f5712dff79705e933ddfa`), alongside explicit cycles $5 \to 7 \to 10 \to 5$ ($d = -1$) and $19 \to 31 \to 49 \to 76 \to 38 \to 19$ ($d = 5$, yielding a positive $T_1$ cycle in $\mathbb{Z}[1/5]$). Because $T_{-1}(1) = 1$ has odd density $1$ rather than $1/2$, the suffix factor $t/2$ in Step 7.4 is specific to $T_1$. $\blacksquare$
