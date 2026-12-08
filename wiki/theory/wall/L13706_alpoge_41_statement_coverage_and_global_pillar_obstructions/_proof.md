---
name: theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_proof
desc: |
  Proof of L13706: complete 41-of-41 non-vacuous coverage matrix mapping
  L13636-L13676 onto L13677-L13705, unconditional optimality of L13533(a)
  (0.2) and H1 sharpness word for L13690 (7.679237...), five-wall
  arbitrary-circuit L526 obstruction with 1,374-card g0_cycles census, and
  six-wall almost-all / L528 / L529 / (LF) and four-global-invariant-wall
  synthesis.
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T06:30:00Z
---

# theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_proof

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|..]]

***

This page proves
[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706]].
Clauses (b)–(d) establish **unconditional** algebraic, combinatorial, and
dimension-scaling obstructions (for any theorem matching the stated
interfaces of `L13636`–`L13676`), while Clause (a) audits the complete
41-of-41 coverage matrix of the provisional statements-only archive
`L13636`–`L13676` across the 29 downstream conditional theorem cards
`L13677`–`L13705`.

## 1. Proof of Clause (a) (complete 41-of-41 non-vacuous coverage matrix)

Each of the 41 provisional Alpöge statements `L13636`–`L13676` is mapped
below to its tier classification, its exact downstream conditional theorem
cards among `L13677`–`L13705`, and its sharp domination or obstruction
boundary. The tier totals are exact: $13$ Tier-1 (irreplaceable primary
engines) $+ 19$ Tier-2 (specialized hooks) $+ 9$ Tier-3 (dominated or
non-dynamic target-slice) $+ 0$ Tier-4 (vacuous) $= 41/41$ ($100\%$)
non-vacuous.

| ID | Statement | Tier | Consuming Cards (`L13677`–`L13705`) | Sharp Boundary / Domination |
|---|---|---|---|---|
| `L13636` | `abc_inequality_fields` | Tier 3 | `L13681` | Dominated over $\mathbb{Q}$ by `L13637`; Dedekind discriminant cancellation; blind to prime $\Delta$. |
| `L13637` | `abc_inequality_rationals` | Tier 1 | `L13677`, `L13680`, `L13681`, `L13685`, `L13693`, `L13695`, `L13698`, `L13700`, `L13702`, `L13703`, `L13704`, `L13705` | Sharpest $r = 2$ / three-ascent / small-radical `3x + d` / $D_{\mathrm{sf}}$ engine; loses to `L13653` in growing $r$ and to `L328` on $2^n - 3^K$; prime $\Delta$ wall. |
| `L13638` | `abc_inequality_relative` | Tier 3 | `L13680`, `L13681` | Slope-$2$ fails $G_0$ cancellation even at $r = 2$; strictly dominated by `L13637`. |
| `L13639` | `artin_holomorphy` | Tier 1 | `L13681`, `L13687`, `L13702`, `L13705` | In triple `L13655+L13639+L13645`: powers Kummer-ERH, mod-$p$ affine expansion, and rank-2 hit-lattice densities; blocked by `L73(vi)`, `THIN-ARTIN`, and `U(y) >= 1`. |
| `L13640` | `bogomolov_miyaoka_yau` | Tier 3 | `L13700` | Existential Arakelov curvature ceiling on Collatz curves; Parshin consequences dominated by `L13637`/`L13669`. |
| `L13641` | `bombieri_lang_conjecture` | Tier 2 | `L13700` | Non-Zariski-density on general-type Collatz surfaces $S_{a,b;N}$ ($N \in \{5, 6, 8\}$) and $C_{w_1} \times C_{w_2}$; leaves 1D exceptional locus; cycle equations are genus $0$. |
| `L13642` | `bombieri_lang_heights` | Tier 2 | `L13700` | Effective `ack 17`/`19`/`21` heights on $S_{a,b;N}$ ($N = 5, 6, 8$); dominated on 1D curves by `L13649` and on $\{2, 3\}$-units by `L13653`. |
| `L13643` | `bombieri_lang_hypersurface` | Tier 2 | `L13700` | Single explicit `ack 19` hypersurface confining $S_{a,b;N}(F)$ for bounded $[F:\mathbb{Q}], |D_F|$; cannot rule out rational curves or genus-$0$ cycles. |
| `L13644` | `class_groups_and_fields` | Tier 2 | `L13698` | Explicit $\ell$-torsion bound on $\mathbb{Q}(\sqrt{\pm(2^n - 3^K)})$ and unramified field count; zero divisibility constraint on $\rho(w) \bmod \Delta$. |
| `L13645` | `dedekind_conjecture` | Tier 1 | `L13681`, `L13687`, `L13702`, `L13705` | In triple `L13655+L13639+L13645`; same `L73(vi)` / `THIN-ARTIN` / `U(y) >= 1` walls as `L13639`. |
| `L13646` | `effective_faltings` | Tier 2 | `L13699` | Rules out infinite subgroup translates on Abel–Jacobi embeddings $C \hookrightarrow J(C)$; dominated on 1D curves by `L13649`. |
| `L13647` | `effective_faltings_cosets` | Tier 2 | `L13680` | Growing-$m$ `L13499` crossover $m/\alpha_{16}(m)$; strictly beaten by `L13653` and unconditional `L13627`. |
| `L13648` | `effective_mordell` | Tier 2 | `L13699` | `PlaneGenus` formally bridges valuation genus to scheme genus; `Plane` height dominated by `L13649`. |
| `L13649` | `effective_mordell_sharp` | Tier 1 | `L13680`, `L13682`, `L13692`, `L13695`, `L13699`, `L13700` | Sharpest zero-tower curve-height engine (`SmoothPlane`, `Superelliptic`, `AllDegrees`); 1D curves only. |
| `L13650` | `effective_ridout` | Tier 2 | `L13694`, `L13700` | Quadratic Ridout proves effective `L4770`/`L4771`; constant loses to `L13651`, `L13653`, and `L13637`. |
| `L13651` | `effective_roth` | Tier 2 | `L13694`, `L13700` | Prime-degree-$p$ ($p \ge 5$) cyclotomic lift beats `L13653`/`L13637`/`L13650` on $|2^n - 3^K|$ ($\log_2\log_2 = 74.000...$ at $p = 7$); unconditionally beaten by `L328`. |
| `L13652` | `effective_shafarevich` | Tier 3 | `L13700` | Carry-radical model height (`ack 28`) on $C_{r;w}$ and $H_{w;\mathbf{t}}$; Ptolemy cross-ratios dominated by `L13653`/`L13637`. |
| `L13653` | `effective_subspace` | Tier 1 | `L13677`–`L13686`, `L13689`–`L13698`, `L13700`–`L13705` | Flagship engine powering occupation, gap floors, `H1` sub-exp, Tao budget, and cycle radical floors; capped by double-exponential $(16r)^{3r}$ in growing dimension $r$. |
| `L13654` | `erdos_szemeredi` | Tier 2 | `L13689` | Low-even-step $k$-fold orbit sumset lower bound; blocked on `L13565`/`L13607`/`L13590`–`L13634` by 9 sharp obstructions (`tower 9`, saturation, char-$0$ mismatch). |
| `L13655` | `extended_riemann_hypothesis` | Tier 1 | `L13681`, `L13687`, `L13693`, `L13702`, `L13705` | Closes all 7 Kummer-ERH gaps, mod-$p$ affine density, and rank-2 hit-lattice densities; blocked by `L73(vi)`, `THIN-ARTIN`, `U(y) >= 1`, and twin-blindness. |
| `L13656` | `four_term_equation` | Tier 1 | `L13695`, `L13699`, `L13700` | Simultaneous $N$-independent height and exponent ceilings for $N \ge 7, N \ne 8$ power triples and mantissa powers; restricted to $N$-th power loci. |
| `L13657` | `fueter_polya_conjecture` | Tier 2 | `L13700` | `RatInjective` gives shift-uniform $\le 1$ rational solution to $3 y^n + d = v^n$ across all $d \in \mathbb{Q}$; `IntegerStatement`/`NoRatPairing` pairing-only. |
| `L13658` | `fueter_polya_explicit` | Tier 2 | `L13700` | Explicit threshold $n \ge \operatorname{tower}(6, 421)$ for shift-uniform uniqueness of $3 y^n + d = v^n$ over all $d \in \mathbb{Q}$; restricted to odd $n$-th powers. |
| `L13659` | `height_conjecture` | Tier 2 | `L13698` | Sharp stable Faltings height upper bound ($\frac{1}{2} + \varepsilon$ slope) on $E^{\mathrm{Frey}}_{n,K}$ and $J(C_{w;\mathbf{t}})$; radical-governed, prime-$\Delta$ blind. |
| `L13660` | `lang_silverman_conjecture` | Tier 2 | `L13698` | Canonical Néron–Tate height lower floors on $E^{\mathrm{Frey}}_{n,K}$ and 3-square $E^{\mathrm{prod}}$; Silverman height difference blocks naive-height lift. |
| `L13661` | `mordell_plane_curves` | Tier 3 | `L13699` | Effective Mordell height on plane models; strictly dominated in every parameter by `L13649`. |
| `L13662` | `polynomial_values` | Tier 3 | `L13700` | Zero-density $O_{f,k}(N/\sqrt{\log N})$ fixed-lag polynomial target slices; non-dynamic, non-effective, blind to individual orbits. |
| `L13663` | `serre_uniformity_question` | Tier 2 | `L13698` | Uniform mod-$p$ Galois surjectivity on non-CM $E^{\mathrm{Frey}}_{n,K}$ and $E^{\mathrm{prod}}$ over all number fields; quadratic-twist and prime-conductor blind. |
| `L13664` | `shafarevich_varieties` | Tier 3 | `L13700` | Reduced model height and $\mathrm{PGL}_3(\mathbb{Q})$-class finiteness on smooth diagonal $C_{r;w}$; dominated by elementary Kummer scaling $r^{2|S|}$. |
| `L13665` | `sharp_mordell_conjecture` | Tier 2 | `L13695`, `L13699` | Sharp $(1 + \varepsilon)$-conductor Arakelov `discHeight` ceiling; additive `ack 19` loses to `L13649` on concrete heights. |
| `L13666` | `skolem_positivity` | Tier 1 | `L13684`, `L13694` | Explicit `tower 7` positivity threshold for `L269(d)` automaton traces and 1-parameter templates; single commuting LRS only. |
| `L13667` | `skolem_problem` | Tier 1 | `L13684`, `L13694` | Explicit `tower 7` zero threshold for separable integer LRS; blocked by varying $x_0$, $R^* \to \infty$, and non-commuting $\{B_0, B_1\}^\infty$. |
| `L13668` | `szpiro_conjecture` | Tier 3 | `L13681`, `L13698` | Evaluated on $E^{\mathrm{Frey}}_{n,K}$; dominated by `L13669` on `OverField`/Faltings/Tamagawa and by `L13637` on $\operatorname{rad}(\Delta)$. |
| `L13669` | `szpiro_conjecture_sharp` | Tier 2 | `L13681`, `L13698`, `L13700` | Full-slope $\operatorname{rad}(\Delta)$, Faltings height, and Tamagawa bounds on $E^{\mathrm{Frey}}_{n,K}$; $6\times$ larger tower-3 seed than `L13637`, prime-$\Delta$ blind. |
| `L13670` | `torsion_conjecture` | Tier 2 | `L13698` | Word-length- and shift-independent torsion bound over $F \cdot \mathbb{Q}^{\mathrm{CM}}$ on Collatz Frey/Jacobian families; decoupled from `DEN(c, C)` and `L526`. |
| `L13671` | `uniform_bombieri_lang` | Tier 1 | `L13688` | $k = 2$ Kummer lift into $1024$ genus-$3$ Fermat quartics uniform over $\mathbb{Q}(t)$; $3 d^2$ affine lines kill $k \ge 3$ identically. |
| `L13672` | `uniform_mordell_count` | Tier 3 | `L13699` | Uniform Mordell count on 4-square, 5-square, and $(r, s)$-power Collatz curves; strictly dominated by `L13673`. |
| `L13673` | `uniform_mordell_count_sharp` | Tier 1 | `L13699` | Word-length- and shift-independent uniform point counts (`ack 11`) on 4-square, 5-square, and $(r, s)$-power curves; pure cycle equations are genus $0$ and summing over $2^n$ words blows up by $2^n$. |
| `L13674` | `vojta_conjecture` | Tier 2 | `L13680`, `L13681`, `L13685`, `L13686`, `L13694` | All-degree effective Silverman blowup moving-GCD on $\operatorname{Bl}_{(1,1)}(\mathbb{P}^1 \times \mathbb{P}^1)$; loses by a tower level to `L13653` on BCZ; Link-7 rank wall unbroken. |
| `L13675` | `zilber_pink_conjecture` | Tier 1 | `L13688`, `L13692` | Explicit mixed Shimura $\mathbb{G}_m^d$ datum breaking the fixed-$S$ $\{2, 3\}$-unit lock to exclude wild-prime ($p \ge 5$) multiplicative resonances; fixed ambient dim $d$. |
| `L13676` | `zilber_pink_heights` | Tier 1 | `L13688`, `L13692` | Effective defining equations and Weil heights (`ack 26`) of optimal subvarieties paired with `L13675`; same fixed-dimension $d$ boundary. |

## 2. Proof of Clause (b) (unconditional sharpness of `L13533(a)` and `L13690`)

### Clause (b1): Exact pigeonhole and modular-annihilator optimality of `L13533(a)` `(0.2)`

Fix $d \ge 1$, $q \ge 1$, integers $0 \le s_1 < \dots < s_d < s_{d+1} := q$,
$0 = e_0 \le e_1 \le \dots \le e_d$, $M \ge 1$, and $D'_j \in \mathbb{Z}$
with $3^{e_j} D'_j \equiv 1 \pmod{2^{q - s_j}}$ ($1 \le j \le d$).

1. *Product-volume sharpness:* Set $K := \lceil M/2 \rceil \ge 1$ and
   partition $\mathbb{R}/\mathbb{Z}$ into $K$ half-open arcs
   $[k/K, (k + 1)/K)$ of length $1/K \le 2/M$. Whenever
   $\prod_{j=1}^d (\lfloor Y_j \rfloor + 1) > K$, pigeonhole yields two
   distinct vectors $u^{(1)} \ne u^{(2)} \in \prod_{j=1}^d ([0, \lfloor Y_j \rfloor] \cap \mathbb{Z})$
   whose sums $\sum_{j=1}^d \frac{D'_j}{2^{q - s_j}} u^{(i)}_j \bmod 1$
   fall in the same arc. Their difference $w := u^{(1)} - u^{(2)} \ne 0$
   obeys $|w_j| \le Y_j$ and
   $\bigl\|\sum_{j=1}^d \frac{D'_j}{2^{q - s_j}} w_j\bigr\| < 1/K \le 2/M$.
2. *Exact coordinate-margin annihilators:*
   - *Left endpoint ($j = 1$):* $w = 3^{e_1} e_1$ satisfies
     $\frac{D'_1 \cdot 3^{e_1}}{2^{q - s_1}} \equiv \frac{1}{2^{q - s_1}} \pmod 1$,
     distance $2^{-(q - s_1)} \le 2/M$ whenever $M \le 2^{q - s_1 + 1}$.
   - *Right endpoint ($j = d$):* $w = 2^{q - s_d} e_d$ gives $D'_d \in \mathbb{Z}$
     (distance $0$).
   - *Interior pair $(j, j + 1)$ ($1 \le j \le d - 1$):*
     $w = 2^{s_{j+1} - s_j} e_j - 3^{e_{j+1} - e_j} e_{j+1}$ gives
     $\frac{D'_j - 3^{e_{j+1} - e_j} D'_{j+1}}{2^{q - s_{j+1}}}$. Since
     $2^{q - s_{j+1}} \mid 2^{q - s_j}$,
     $3^{e_j}(D'_j - 3^{e_{j+1} - e_j} D'_{j+1}) \equiv 1 - 1 = 0 \pmod{2^{q - s_{j+1}}}$,
     and $\gcd(3^{e_j}, 2) = 1$ forces exact integrality (distance $0$).

Because `L13533(a)` is the sole Diophantine entry point in `L13533`,
`L13632`, `L13524(d)`/`L13696`, and `L13633`, replacing classical Subspace
by `L13653` yields effectivity (`L13678`, `L13679`, `L13696`) with exact
zero change to $g_L$, $\omega(p)$, $W_k(p)$, $\beta = 9219/10000$,
$\eta = 781/10000$, or `L13696`'s `c_A` slope $12.793541...$. Single-word
box separation fails at $p = 1/\alpha$ for every $L > 1$ since
$3^{e_d} = 2^{(1 - o(1)) q} > 2^{q - h} = M$; every $G \ge 2$ separated
Fourier–Hölder scheme is capped at $\beta_{\mathrm{FH}} = h/(2 - h) = 0.90468123...$
($\eta_{\mathrm{FH}} < 1/10$) by `L13607`; the gap from `0.0781` to
`~0.0826` (`L13608`/`L13630`/`L13631`) is purely unconditional finite-rank
spectral computation; and none of `L13636`–`L13676` penetrates the
$e = \Theta(h)$-term internal sparse structure of block-offset sets
$\mathcal{W}_j$.

### Clause (b2): Explicit `H1`-compatible sharpness word for `L13690` (`7.679237...`)

For $d_s, d_{s+1} \ge 16$ with $d_s \ge L + 1$, where
$L := \lfloor \sqrt{d_{s+1}} \rfloor$,
$M := \lfloor (\frac{3}{2} d_{s+1} - \frac{3}{2} L - 1)/(L + 1) \rfloor$,
$G_s := M(L + 1) + 1$, and $K_s := G_s + d_{s+1}$, the parity word
$w := 1^{d_s}(0 1^L)^M 0 1^{d_{s+1}} 0$ is realized by every positive
integer in a unique residue class modulo $2^{|w|}$.

- *Strict `H1` score check:* $B_t < B_{c_{s+1}} \iff 3 a_t + 2(c_{s+1} - t) < 3 d_{s+1}$.
  At every internal time $t \in [e_s, c_{s+1})$, even steps have $a_t = 0$
  and $2(c_{s+1} - t) \le 2 G_s$, while odd steps inside the $j$-th run
  satisfy $3 a_t + 2(c_{s+1} - t) \le 3 L + 2(G_s - 1) \le 3 d_{s+1} - 2 < 3 d_{s+1}$
  by definition of $M$. Furthermore, $G_s > \frac{3}{2} d_{s+1} - \frac{5}{2} L - 1$
  gives $B_{c_s} - B_{c_{s+1}} = 5 d_s + 2 G_s - 3 d_{s+1} > 5(d_s - L) - 2 \ge 3 > 0$.
- *Exact toll $A_s$ and asymptotics:* By `L13493` `(T1)`,
  $A_s = \sum_{j=0}^M 2^{j(L+1)} 3^{(M-j)L} = 3^{ML}\sum_{j=0}^M (2^{L+1}/3^L)^j$,
  so $3^{ML} < A_s < \frac{3^{ML}}{1 - 2(2/3)^L} < 2 \cdot 3^{ML}$ for $L \ge 4$.
  Since $G_s = \frac{3}{2} d_{s+1} - O(\sqrt{d_{s+1}})$,
  $K_s = \frac{5}{2} d_{s+1} - O(\sqrt{d_{s+1}})$, and
  $ML = G_s - O(\sqrt{d_{s+1}})$, we obtain
  $G_s/K_s = \frac{3}{5} - O(d_{s+1}^{-1/2})$,
  $(\log_2 A_s)/G_s = \alpha - O(d_{s+1}^{-1/2})$, and
  $(h_{s+1} - h_s)/(d_s + G_s) = (\alpha - 1) - O(d_{s+1}^{-1/2})$,
  confirming that both $\lambda_* = (1 - 3\alpha/5)^{-1} = 20.398796...$
  and $\Lambda_* = 1 + (\alpha - 1)\lambda_* = 12.932531...$ are exact under
  `(P4)`. Because `L13653`'s $\log_2\log_2 B(r, r+1, 1, n) \sim 3 r\log_2 r$
  strictly dominates every other growing-dimension statement in
  `L13636`–`L13676` (`L13674` `tower 5`, `L13647` `ack 16`, `L13642`–`L13643`
  `ack 17..21`, `L13675`–`L13676` `ack 26`, `L13659` `ack 28`, `L13670`
  `ack 6`), no combination of `L13636`–`L13676` improves `L13690`'s
  $3\ln\Lambda_* = 7.679237...$ inside `L13493`/`(P4)`.

## 3. Proof of Clause (c) (five-wall `L526` obstruction and `g0_cycles` census)

A complete census of `wiki/theory/g0_cycles/` counts $1{,}374$ card
directories ($1{,}375$ entries including `_index.md`), encompassing $46$
open cards across six structural families (Hercher/Simons–de Weger/Barina
finite cutoffs, cycle valuation balance and prime support, generalized
$3x + d$ / rational cycles, divisor-lattice and $2^n - 3^K$ arithmetic,
word complexity and crossing ceilings, and three-ascent/unit-source/seam
machinery). Even assuming all 41 statements `L13636`–`L13676`
simultaneously, arbitrary-circuit `L526` ($m \to \infty$, $K \to \infty$) is
blocked by five independent, quantitatively witnessed walls:

1. **Wall 1 (Growing Dimension $r = \Theta(m)$):** The $m$-circuit cycle
   equation has $r = \Theta(m)$ $\{2, 3\}$-unit summands. `L13653`'s
   $2^{(16r)^{3r}}$ caps circuit growth at $m \ll \frac{\ln K}{\ln\ln K}$,
   losing by $\Theta(\ln\ln m)$ to unconditional `L13627`
   ($5.4032...\, m/\ln m$, `L13680`); `L13674` gives $(\log^{(4)} K)^{1/5}$;
   `L13647` gives $\alpha_{16}(K)$; `L13654` hits `tower 9`; and
   `L13675`–`L13676`/`L13671` are fixed-dimension.
2. **Wall 2 (Radical Dilution & `L328` Margin):** Generic squarefree cycle
   elements satisfy $\operatorname{rad}(y_i y_{i+1}) = y_i y_{i+1} \gg (3 y_i + 1)^{1 + \varepsilon}$
   with unbounded slack against `L13637` (`L13703` excludes only low-radical,
   smooth, or $\omega \le 3$ cycles). On $D = 2^n - 3^K$, `L13637` gives
   only $D \ge c_\varepsilon 2^{(1 - \varepsilon) n}$, which is exponentially
   weaker than unconditional `L328`'s $D > \frac{\ln 2}{361} K^{-133/10} 2^n$
   (losing by $> 1200$ bits already at $K = 10^6, \varepsilon = 10^{-3}$ even
   at $K_{\mathrm{abc}} = 1$).
3. **Wall 3 (Sign-Twin & Cofactor-Fence Blindness):** Every statement in
   `L13636`–`L13676` is blind to $+1$ vs. $-1$ and to cofactor $q(w) = 1$
   vs. $q(w) > 1$ at unbounded $m$, witnessed by the `3x - 1` cycles
   $\{5, 7\}$ and $\{17, 25, 37, 55, 41, 61, 91\}$, `L13572`'s $3x + 5$
   cofactor fence ($c((32^r - 27^r)/5) = 10$ vs. $c(32^r - 27^r) = 0$ on
   every cell $(5r, 3r)$), `L13578`'s `(V2)` rational cycles, and `L13704`'s
   infinite primitive $1$-circuit sharpness family $d = 2^n - 3$ at $\theta = 1$.
4. **Wall 4 (Unbounded Degree & Exponential Carry Words):** Curve, surface,
   and recurrence statements (`L13649`, `L13673`, `L13641`–`L13643`,
   `L13656`, `L13658`, `L13665`–`L13667`) require fixed degree, genus
   $\ge 2$, or a single LRS, whereas $\rho(w)$ ranges over
   $\binom{n}{K} \sim 2^{H_2(1/\alpha) n} = 2^{0.9499555... n}$ distinct
   binary words of unbounded length $n$.
5. **Wall 5 (`THIN-ARTIN`, Orthogonality, & Tower-vs-$2^{71}$ Chasm):**
   Even with `L13705`'s exact rank-2 hit-lattice densities, `ERH` + `Artin`
   + `Dedekind` cannot control individual exponential terms $2^n - 3^K$
   (`THIN-ARTIN`) or bypass `L13687`'s $U(y) \ge 1$ orthogonality wall.
   Meanwhile the smallest explicit constant across the entire 41-statement
   archive sits at $\ge 2^{2^{54}}$ (`L13649` `SmoothPlane`
   $60^{4 \cdot 10^{15}} \approx 2^{2^{54.39...}}$ and `L13651` `EffectiveRoth`
   $\approx 2^{2^{71.92...}}$ up to `tower 9`/`ack 26`), leaving an
   unbridgeable chasm above finite verification ($2^{71}$, $m \le 98$).

## 4. Proof of Clause (d) (six-wall almost-all / `L528` / `L529` / `(LF)` & four global walls)

Even assuming all 41 statements `L13636`–`L13676` simultaneously, six
independent walls block every almost-all, backward-tree, stopping-time, and
divergence target:

1. **Krasikov–Lagarias & Backward-Tree Floors (`L102`):** `L83`/`L191` are
   finite-state difference-inequality LPs with zero Diophantine input, and
   `L102` transports every uniform-$\theta$ backward floor `KL(theta, c)` at
   any $\theta \in (0, 1]$ into two-track countermodels $S_W(m)$ with bad-set
   lower density $\ge 1 - \frac{1}{2m}$ (e.g. $m = 3, \theta = 27/64$
   G-track constant in $(17/10000, 18/10000)$).
2. **Tao Almost-All & Power-Rate Program (`L1151`, `L1153`, `L437`, `L1166`):**
   Closing `L1152` requires linear $n_0(R) = O(R)$ and beating Tao's
   $O_A(n^{-A})$ requires $n_0(R) = e^{o(R)}$, vs. `L13653`'s
   $2^{(48 R)^{3R + 70}}$ (`L13702(b3)`); `L437` shows Tao-grade axioms
   admit positive-density bad-set countermodels; `L1166` averages characters
   modulo a fixed prime power $3^n$ (invisible to prime-sum `ERH` and
   char-$0$ `L13654`).
3. **Terras Horizon, Exceptional Starts & Lau (`L13524`, `L13527`):**
   `L13524(c)` hits the `3x - 1` phase-transition wall at
   $d = 3/\ln(4/3) = 10.42817...$ (`0.6756... > 0.50` non-$1$ capture at
   $X = 10000$); `L13524(d)`'s slope is locked by Clause (b1); `L13527` `EXC`
   cores have unbounded gap count $\rho = \Theta(B)$, hitting `L13653`'s
   $(16\rho)^{3\rho}$ cap.
4. **Stopping Constant $\gamma$ & Inverse Certificates (`L934`, `L939`, `L940`):**
   Unbounded-depth operator decay (`L934`/`L939`) requires $\rho = \Theta(\ln z)$,
   outside `L13702(c)`'s bounded-$\rho$ ceiling, while `L940(a)` contains
   `L526` and inherits all five walls of Clause (c).
5. **Polynomial-Image & Fixed-Word Uniform Slices (`L13662`, `L13673`, `L13675`):**
   `L13662` applies only to fixed-lag bivariate polynomial images, while
   summing word-length-independent counts (`L13673`, `L13675`, `L13649`)
   over all $2^N$ words of length $N$ loses to $2^N$.
6. **Global `L528` / `L529` / `(LF)` (`L13624`, `L13626`, `L13684`, `L13690`, `L13701`):**
   On positive-entropy `L13624` (`L9960`) switch words $I_k = \lfloor k/\theta \rfloor$,
   forcing $I_{K+1}/I_{K-m} > \frac{2\log_2 3}{3} = 1.05664...$ requires
   $m > 0.053605...\, K$, making `L13653`'s `singleBound` double-exponential
   in $K$ against $O(K)$ height; `L13626(c)` constructs adaptive words
   evading every tame set of dimension $< 1$; `L13684` is locked to single
   commuting LRS; and `L13701`'s all-orbit gap floor
   $(\log_2 t)(\log_2\log_2 t)/\log_2\log_2\log_2 t$ stays sub-quadratic
   below $(\log_2 t)^2$ and linear `(LF)`.

Consolidating Clauses (a)–(d), all four global Collatz pillars (`L526`,
`L527`, `L528`, `L529`) and `(LF)` remain strictly open behind four global
invariant walls: **(1) Growing-Dimension Explosion**, **(2) Prime-Conductor
and Quadratic-Twist Blindness**, **(3) Genus / Locus / Parity / Non-Commuting
Locks**, and **(4) Tower / Ackermann vs. Finite-Verification Chasm**. $\square$
