---
name: theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_proof
desc: |
  Proof of L13706: 41-of-41 catalogued coverage matrix mapping L13636-L13676
  onto L13677-L13705 (with L13640 and L13647 marked unverified), unconditional
  L13533(a) (0.2) boundary witnesses and local 1-hop H1 stretch realization,
  five-wall L526 obstruction synthesis with g0_cycles inventory, and six-wall
  almost-all / L528 / L529 / (LF) synthesis.
tags: []
sources: []
created: 2026-12-08T06:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_proof

[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|..]]

***

This page proves
[[theory/wall/L13706_alpoge_41_statement_coverage_and_global_pillar_obstructions/_index|L13706]].
Clauses (b)–(d) establish **unconditional** algebraic, combinatorial, and
dimension-scaling witnesses and method-specific barriers (showing that the
displayed applications `L13677`–`L13705` leave `L526`–`L529` and `(LF)`
unresolved without claiming an impossibility theorem over arbitrary
combinations of `L13636`–`L13676`), while Clause (a) audits the 41-of-41
catalogued mapping of the provisional statements-only archive
`L13636`–`L13676` across the 29 downstream conditional cards
`L13677`–`L13705`.

## 1. Proof of Clause (a) (41-of-41 catalogued coverage matrix)

Each of the 41 provisional Alpöge statement IDs `L13636`–`L13676` is mapped
below to its tier classification, its downstream cards among
`L13677`–`L13705` (distinguishing load-bearing instantiations from
comparison/audit citations), and its boundary or specialization status. The
disjoint tier totals are exact: $12$ Tier-1 (primary engines) $+ 19$ Tier-2
(specialized or replaceable hooks) $+ 8$ Tier-3 (dominated or non-dynamic
target-slice) $+ 2$ Tier-4 (unverified/incomplete specializations: `L13640`
and `L13647`) $= 41/41$ IDs catalogued ($39$ verified conditional
applications/comparisons, $2$ unverified).

| ID | Statement | Tier | Consuming Cards (`L13677`–`L13705`; comparison-only marked `[cmp]`) | Sharp Boundary / Domination / Status |
|---|---|---|---|---|
| `L13636` | `abc_inequality_fields` | Tier 3 | `L13681` `[cmp]` | Dominated over $\mathbb{Q}$ by `L13637`; Dedekind discriminant cancellation; blind to prime $\Delta$. |
| `L13637` | `abc_inequality_rationals` | Tier 1 | `L13677`, `L13680`, `L13681`, `L13685`, `L13693`, `L13695`, `L13698`, `L13700` `[cmp]`, `L13702`, `L13703`, `L13704`, `L13705` | Sharpest modest-precision $r = 2$ / three-ascent / small-radical `3x + d` / $D_{\mathrm{sf}}$ engine; loses to `L13653` at high precision and growing $r$, and to `L328` on $2^n - 3^K$; prime $\Delta$ wall. |
| `L13638` | `abc_inequality_relative` | Tier 3 | `L13680` `[cmp]`, `L13681` `[cmp]` | Slope-$2$ fails $G_0$ cancellation even at $r = 2$; strictly dominated by `L13637`. |
| `L13639` | `artin_holomorphy` | Tier 1 | `L13681` `[cmp]`, `L13687`, `L13702`, `L13705` | Paired with `L13655` (and already suffices for the Kummer compositum in `L13687`): powers Kummer-ERH, mod-$p$ affine expansion, and rank-2 hit-lattice densities; blocked by `L73(vi)`, `THIN-ARTIN`, and `U(y) >= 1`. |
| `L13640` | `bogomolov_miyaoka_yau` | Tier 4 (unverified) | `L13700` *(unverified)* | **Unverified specialization:** `L13700(d1)` checks only good reduction outside $S_1, S_2$ and does not construct the stable nodal model over $E/\mathbb{Q}$ or pluricanonical section frames required by `BogomolovMiyaokaYau.lean`. |
| `L13641` | `bombieri_lang_conjecture` | Tier 2 | `L13700` | Non-Zariski-density on general-type Collatz surfaces $S_{a,b;N}$ ($N \in \{5, 6, 8\}$) and $C_{w_1} \times C_{w_2}$; leaves 1D exceptional locus; cycle equations are genus $0$. |
| `L13642` | `bombieri_lang_heights` | Tier 2 | `L13700` | Effective `ack 17`/`19`/`21` heights on $S_{a,b;N}$ ($N = 5, 6, 8$); dominated on 1D curves by `L13649` and on $\{2, 3\}$-units by `L13653`. |
| `L13643` | `bombieri_lang_hypersurface` | Tier 2 | `L13700` | Single explicit `ack 19` hypersurface confining $S_{a,b;N}(F)$ for bounded $[F:\mathbb{Q}], |D_F|$; cannot rule out rational curves or genus-$0$ cycles. |
| `L13644` | `class_groups_and_fields` | Tier 2 | `L13698` | Explicit $\ell$-torsion bound on $\mathbb{Q}(\sqrt{\pm(2^n - 3^K)})$ and unramified field count; zero divisibility constraint on $\rho(w) \bmod \Delta$. |
| `L13645` | `dedekind_conjecture` | Tier 2 | `L13681` `[cmp]`, `L13687`, `L13702`, `L13705` | Genuinely specializes to the Kummer compositum over $\mathbb{Q}(\zeta_{\ell^e})$ in `L13687`/`L13702`/`L13705`, **but is replaceable there by `L13639`** (the relative group is a product of two cyclic groups, so the zeta quotient factors into Artin $L$-functions already made entire by `L13639`). |
| `L13646` | `effective_faltings` | Tier 2 | `L13699` | Rules out infinite subgroup translates on Abel–Jacobi embeddings $C \hookrightarrow J(C)$; bounds Jacobian/Abel–Jacobi heights rather than affine coordinate heights directly (not ranked against `L13649`'s affine height bounds without a chart-to-affine height comparison). |
| `L13647` | `effective_faltings_cosets` | Tier 4 (unverified) | `L13680` *(unverified)* | **Unverified specialization:** `L13680(c2)` reads only the Ackermann growth rate $\alpha_{16}(m)$ without verifying the group-law / closed spanning logarithmic-form / defining-data hypotheses of `EffectiveFaltingsCosets.lean`, without ruling out the infinite-subgroup-translate branch, and without deriving a run bound from the height branch. |
| `L13648` | `effective_mordell` | Tier 2 | `L13699` | `PlaneGenus` formally bridges valuation genus to scheme genus; `Plane` height is beaten by `L13649.Special` on `SmoothPlane`/`Superelliptic` curves and at large field degree $D$, while sharper than `L13649.AllDegrees.Mordell` at fixed small $D$ on non-`Special` plane models. |
| `L13649` | `effective_mordell_sharp` | Tier 1 | `L13680`, `L13682`, `L13692`, `L13695`, `L13699`, `L13700` `[cmp]` | Sharpest zero-tower curve-height engine on `SmoothPlane` / `Superelliptic` subfamilies and at large degree $D$; 1D curves only. |
| `L13650` | `effective_ridout` | Tier 2 | `L13694`, `L13700` | Quadratic Ridout proves effective Archimedean $|2^n - 3^K|$ lower bounds (`L13700(a1)`, not 2-adic `L4770`/`L4771`) and full-range algebraic Mahler $Z_{p/q}$ bounds (`L13694(b1)`); on $|2^n - 3^K|$ its constant loses to `L13651`, `L13637`, and `L13653`. |
| `L13651` | `effective_roth` | Tier 2 | `L13694`, `L13700` | Prime-degree-$p$ ($p \ge 5$) cyclotomic lift gives sharpest conditional Archimedean $|2^n - 3^K|$ constant ($\log_2\log_2 N_{\mathrm{Roth}}(7) = 74.000\dots$, beating `L13637`'s $90/102$, `L13653`'s $514.457\dots$, and `L13650`'s $7.8125 \cdot 2^{90}$); unconditionally beaten by `L328`. |
| `L13652` | `effective_shafarevich` | Tier 3 | `L13700` | Carry-radical model height (`ack 28`) on $C_{r;w}$ and $H_{w;\mathbf{t}}$; Ptolemy cross-ratios dominated by `L13653`/`L13637`. |
| `L13653` | `effective_subspace` | Tier 1 | `L13677`–`L13686`, `L13689`–`L13698`, `L13700` `[cmp]`, `L13701`–`L13705` | Flagship engine powering occupation, gap floors, `H1` sub-exp, Tao budget, and cycle radical floors; capped by double-exponential $(16r)^{3r}$ in growing dimension $r$. |
| `L13654` | `erdos_szemeredi` | Tier 2 | `L13689` | Low-even-step $k$-fold orbit sumset lower bound; blocked on `L13565`/`L13607`/`L13590`–`L13634` by 9 sharp obstructions (`tower 9`, saturation, char-$0$ mismatch). |
| `L13655` | `extended_riemann_hypothesis` | Tier 1 | `L13681` `[cmp]`, `L13687`, `L13693` `[cmp]`, `L13702`, `L13705` | Closes all 7 Kummer-ERH gaps, mod-$p$ affine density, and rank-2 hit-lattice densities; blocked by `L73(vi)`, `THIN-ARTIN`, `U(y) >= 1`, and twin-blindness. |
| `L13656` | `four_term_equation` | Tier 1 | `L13695`, `L13699`, `L13700` `[cmp]` | Simultaneous $N$-independent height and exponent ceilings for $N \ge 7, N \ne 8$ power triples and mantissa powers; restricted to $N$-th power loci. |
| `L13657` | `fueter_polya_conjecture` | Tier 2 | `L13700` | `RatInjective` gives shift-uniform $\le 1$ rational solution to $3 y^n + d = v^n$ across all $d \in \mathbb{Q}$; `IntegerStatement`/`NoRatPairing` pairing-only. |
| `L13658` | `fueter_polya_explicit` | Tier 2 | `L13700` | Explicit threshold $n \ge \operatorname{tower}(6, 421)$ for shift-uniform uniqueness of $3 y^n + d = v^n$ over all $d \in \mathbb{Q}$; restricted to odd $n$-th powers. |
| `L13659` | `height_conjecture` | Tier 2 | `L13698` | Sharp stable Faltings height upper bound ($\frac{1}{2} + \varepsilon$ slope) on $E^{\mathrm{Frey}}_{n,K}$ and $J(C_{w;\mathbf{t}})$; radical-governed, prime-$\Delta$ blind. |
| `L13660` | `lang_silverman_conjecture` | Tier 2 | `L13698` | Canonical Néron–Tate height lower floors on $E^{\mathrm{Frey}}_{n,K}$ and 3-square $E^{\mathrm{prod}}$; Silverman height difference blocks naive-height lift. |
| `L13661` | `mordell_plane_curves` | Tier 3 | `L13699` | Effective Mordell height on plane models; dominated by `L13649.Special` on `SmoothPlane`/`Superelliptic` curves and by `L13649.AllDegrees.Mordell` at large field degrees $D$, while sharper than `L13649.AllDegrees.Mordell` at fixed small $D$ on non-`Special` plane models such as $(5, 7)$ over $\mathbb{Q}$. |
| `L13662` | `polynomial_values` | Tier 3 | `L13700` | Zero-density $O_{f,k}(N/\sqrt{\log N})$ fixed-lag polynomial target slices; non-dynamic, non-effective, blind to individual orbits. |
| `L13663` | `serre_uniformity_question` | Tier 2 | `L13698` | Uniform mod-$p$ Galois surjectivity on non-CM $E^{\mathrm{Frey}}_{n,K}$ and $E^{\mathrm{prod}}$ over all number fields; quadratic-twist and prime-conductor blind. |
| `L13664` | `shafarevich_varieties` | Tier 3 | `L13700` | Part I ($\mathrm{PGL}_3(\mathbb{Q})$-finiteness) on smooth plane $C_{r;w}$ ($r \ge 4$) and Part II (`Varieties`) on genus-2 $H_{w;\mathbf{t}}$; dominated by elementary Kummer scaling $4 r^{2|S|}$. |
| `L13665` | `sharp_mordell_conjecture` | Tier 2 | `L13695`, `L13699` | Sharp $(1 + \varepsilon)$-conductor Arakelov `discHeight` ceiling; additive `ack 19` loses to `L13649` on concrete heights. |
| `L13666` | `skolem_positivity` | Tier 1 | `L13684`, `L13694` | Explicit `tower 7` positivity threshold for `L269(d)` automaton traces and 1-parameter templates; single commuting LRS only. |
| `L13667` | `skolem_problem` | Tier 1 | `L13684`, `L13694` | Explicit `tower 7` zero threshold for separable integer LRS; blocked by varying $x_0$, $R^* \to \infty$, and non-commuting $\{B_0, B_1\}^\infty$. |
| `L13668` | `szpiro_conjecture` | Tier 3 | `L13681` `[cmp]`, `L13698` | Evaluated on $E^{\mathrm{Frey}}_{n,K}$; dominated by `L13669` on `OverField`/Faltings/Tamagawa and by `L13637` on $\operatorname{rad}(\Delta)$. |
| `L13669` | `szpiro_conjecture_sharp` | Tier 2 | `L13681` `[cmp]`, `L13698`, `L13700` `[cmp]` | Full-slope $\operatorname{rad}(\Delta)$, Faltings height, and Tamagawa bounds on $E^{\mathrm{Frey}}_{n,K}$; $6\times$ larger tower-3 seed than `L13637`, prime-$\Delta$ blind. |
| `L13670` | `torsion_conjecture` | Tier 2 | `L13698` | Word-length- and shift-independent torsion bound over $F \cdot \mathbb{Q}^{\mathrm{CM}}$ on Collatz Frey/Jacobian families; decoupled from `DEN(c, C)` and `L526`. |
| `L13671` | `uniform_bombieri_lang` | Tier 1 | `L13688` | $k = 2$ Kummer lift into $1024$ genus-$3$ Fermat quartics uniform over $\mathbb{Q}(t)$; $3 d^2$ affine lines kill $k \ge 3$ identically. |
| `L13672` | `uniform_mordell_count` | Tier 3 | `L13699` | Uniform Mordell count on 4-square, 5-square, and $(r, s)$-power Collatz curves; strictly dominated by `L13673`. |
| `L13673` | `uniform_mordell_count_sharp` | Tier 1 | `L13699` | Word-length- and shift-independent uniform point counts (`ack 11`) on 4-square, 5-square, and $(r, s)$-power curves; pure cycle equations are genus $0$ and summing over $2^n$ words blows up by $2^n$. |
| `L13674` | `vojta_conjecture` | Tier 2 | `L13680` *(cond.)*, `L13681` `[cmp]`, `L13685`, `L13686`, `L13694` | Effective Silverman blowup moving-GCD on $\operatorname{Bl}_{(1,1)}(\mathbb{P}^1 \times \mathbb{P}^1)$ (`L13686`); `L13680(c2)`'s crossover estimate is conditional on treating exceptional hypersurfaces and deriving the run bound; loses by a tower level to `L13653` on BCZ. |
| `L13675` | `zilber_pink_conjecture` | Tier 1 | `L13688`, `L13692` | Explicit mixed Shimura $\mathbb{G}_m^d$ datum breaking the fixed-$S$ $\{2, 3\}$-unit lock to exclude wild-prime ($p \ge 5$) multiplicative resonances; fixed ambient dim $d$. |
| `L13676` | `zilber_pink_heights` | Tier 1 | `L13688`, `L13692` | Effective defining equations and Weil heights (`ack 26`) of optimal subvarieties paired with `L13675`; same fixed-dimension $d$ boundary. |

## 2. Proof of Clause (b) (`L13533(a)` boundary witnesses & local 1-hop `H1` stretch realization)

### Clause (b1): Pigeonhole and box-qualified modular-annihilator witnesses for `L13533(a)` `(0.2)`

Fix $d \ge 1$, $q \ge 1$, integers $0 \le s_1 < \dots < s_d < s_{d+1} := q$,
$0 = e_0 \le e_1 \le \dots \le e_d$, $M \ge 1$, box bounds $Y_1, \dots, Y_d > 0$,
and $D'_j \in \mathbb{Z}$ with $3^{e_j} D'_j \equiv 1 \pmod{2^{q - s_j}}$ ($1 \le j \le d$).

1. *Product-volume pigeonhole witness:* Set $K := \lceil M/2 \rceil \ge 1$ and
   partition $\mathbb{R}/\mathbb{Z}$ into $K$ half-open arcs
   $[k/K, (k + 1)/K)$ of length $1/K \le 2/M$. Whenever
   $\prod_{j=1}^d (\lfloor Y_j \rfloor + 1) > K$, pigeonhole yields two
   distinct vectors $u^{(1)} \ne u^{(2)} \in \prod_{j=1}^d ([0, \lfloor Y_j \rfloor] \cap \mathbb{Z})$
   whose sums $\sum_{j=1}^d \frac{D'_j}{2^{q - s_j}} u^{(i)}_j \bmod 1$
   fall in the same arc. Their difference $w := u^{(1)} - u^{(2)} \ne 0$
   obeys $|w_j| \le Y_j$ and
   $\bigl\|\sum_{j=1}^d \frac{D'_j}{2^{q - s_j}} w_j\bigr\| < 1/K \le 2/M$.
2. *Exact coordinate-margin annihilators (subject to explicit box and $M$ bounds):*
   - *Left endpoint ($j = 1$):* $w = 3^{e_1} e_1$ lies in the box when
     $3^{e_1} \le Y_1$ and satisfies
     $\frac{D'_1 \cdot 3^{e_1}}{2^{q - s_1}} \equiv \frac{1}{2^{q - s_1}} \pmod 1$,
     giving distance $2^{-(q - s_1)} \le 2/M$ **if and only if**
     $M \le 2^{q - s_1 + 1}$ (when $M > 2^{q - s_1 + 1}$ this fails, e.g., at
     $d = 1, q = 4, s_1 = 0, e_1 = 1, D'_1 = 11, M = 64$, where
     $\|33/16\| = 1/16 > 2/64 = 1/32$).
   - *Right endpoint ($j = d$):* $w = 2^{q - s_d} e_d$ lies in the box when
     $2^{q - s_d} \le Y_d$ and gives $D'_d \in \mathbb{Z}$ (distance $0$).
   - *Interior pair $(j, j + 1)$ ($1 \le j \le d - 1$):*
     $w = 2^{s_{j+1} - s_j} e_j - 3^{e_{j+1} - e_j} e_{j+1}$ lies in the box
     when **both** $2^{s_{j+1} - s_j} \le Y_j$ and
     $3^{e_{j+1} - e_j} \le Y_{j+1}$, and gives
     $\frac{D'_j - 3^{e_{j+1} - e_j} D'_{j+1}}{2^{q - s_{j+1}}}$. Since
     $2^{q - s_{j+1}} \mid 2^{q - s_j}$,
     $3^{e_j}(D'_j - 3^{e_{j+1} - e_j} D'_{j+1}) \equiv 1 - 1 = 0 \pmod{2^{q - s_{j+1}}}$,
     and $\gcd(3^{e_j}, 2) = 1$ forces exact integrality (distance $0$).

These witnesses show precisely where the displayed `L13533(a)` `(0.2)`
separation argument can fail: because `L13533(a)` is the sole Diophantine
entry point in the `L13533` $\to$ `L13632` / `L13696` / `L13633` pipeline,
merely replacing classical Subspace by `L13653` inside that pipeline yields
effectivity (`L13678`, `L13679`, `L13696`) without changing $g_L$,
$\omega(p)$, $W_k(p)$, $\beta = 9219/10000$, $\eta = 781/10000$, or
`L13696`'s `c_A` slope $12.793541...$ (by contrast, these witnesses do not
certify global optimality of `0.9219` or `12.793541...` against mechanisms
outside `L13533(a)`). In addition, single-word box separation fails at
$p = 1/\alpha$ for every $L > 1$ since $3^{e_d} = 2^{(1 - o(1)) q} > 2^{q - h} = M$;
every $G \ge 2$ separated Fourier–Hölder scheme is capped at
$\beta_{\mathrm{FH}} = h/(2 - h) = 0.90468123...$ ($\eta_{\mathrm{FH}} < 1/10$)
by `L13607`; and the gap from `0.0781` to `~0.0826` (`L13608`/`L13630`/`L13631`)
is unconditional finite-rank spectral computation.

### Clause (b2): Local 1-hop `H1` stretch realization on $[e_s, c_{s+1})$

For $d_s, d_{s+1} \ge 16$ with $d_s \ge L + 1$, where
$L := \lfloor \sqrt{d_{s+1}} \rfloor$,
$M := \lfloor (\frac{3}{2} d_{s+1} - \frac{3}{2} L - 1)/(L + 1) \rfloor$,
$G_s := M(L + 1) + 1$, and $K_s := G_s + d_{s+1}$, the finite parity word
$w := 1^{d_s}(0 1^L)^M 0 1^{d_{s+1}} 0$ is realized by every positive
integer in a unique residue class modulo $2^{|w|}$.

- *Strict `H1` score check on the stretch $[e_s, c_{s+1})$:* For any
  $t \in [e_s, c_{s+1})$, $B_t < B_{c_{s+1}} \iff 3 a_t + 2(c_{s+1} - t) < 3 d_{s+1}$.
  Even steps in $[e_s, c_{s+1})$ have $a_t = 0$ and
  $2(c_{s+1} - t) \le 2 G_s < 3 d_{s+1}$, while odd steps inside the $j$-th
  run of length $L$ satisfy
  $3 a_t + 2(c_{s+1} - t) \le 3 L + 2(G_s - 1) \le 3 d_{s+1} - 2 < 3 d_{s+1}$
  by definition of $M$. Furthermore, $G_s > \frac{3}{2} d_{s+1} - \frac{5}{2} L - 1$
  gives $B_{c_s} - B_{c_{s+1}} = 5 d_s + 2 G_s - 3 d_{s+1} > 5(d_s - L) - 2 \ge 3 > 0$.
  (Notice that the inequality $B_t < B_{c_{s+1}}$ is restricted strictly to
  the stretch $[e_s, c_{s+1})$: inside the initial odd run $[c_s, e_s)$, $B_t$
  can exceed $B_{c_{s+1}}$; e.g., at $d_s = d_{s+1} = 16$, $L = 4, M = 3, G_s = 16$,
  at $t = c_s + 1$ we have $B_t - B_{c_{s+1}} = 3(15) + 2(31) - 3(16) = 59 > 0$.)
- *Exact toll $A_s$ and the three local 1-hop limits:* By `L13493` `(T1)`,
  $A_s = \sum_{j=0}^M 2^{j(L+1)} 3^{(M-j)L} = 3^{ML}\sum_{j=0}^M (2^{L+1}/3^L)^j$,
  so $3^{ML} < A_s < \frac{3^{ML}}{1 - 2(2/3)^L} < 2 \cdot 3^{ML}$ for $L \ge 4$.
  Since $G_s = \frac{3}{2} d_{s+1} - O(\sqrt{d_{s+1}})$,
  $K_s = \frac{5}{2} d_{s+1} - O(\sqrt{d_{s+1}})$, and
  $ML = G_s - O(\sqrt{d_{s+1}})$, we obtain the three local 1-hop limits
  $G_s/K_s = \frac{3}{5} - O(d_{s+1}^{-1/2}) \to 3/5$,
  $(\log_2 A_s)/G_s = \alpha - O(d_{s+1}^{-1/2}) \to \alpha$, and
  $(h_{s+1} - h_s)/(d_s + G_s) = (\alpha - 1) - O(d_{s+1}^{-1/2}) \to \alpha - 1$.
  However, representatives of the same parity class modulo $2^{|w|}$ can have
  arbitrarily large starting height $h_s$ (with $h_{s+1}/h_s \to 1$), and
  this finite 1-hop word does not construct a multi-anchor `H1` orbit
  jointly saturating the bank and height inequalities; accordingly, sharpness
  of the global constants $\lambda_*$, $\Lambda_*$, and
  $3\ln\Lambda_* = 7.679237\dots$ remains open pending a matching multi-anchor
  construction.

## 3. Proof of Clause (c) (five-wall `L526` barriers and `g0_cycles` inventory)

Counting directories containing their own `L.../_index.md` under
`wiki/theory/g0_cycles/` gives $1{,}381$ direct `L`-card directories ($43$
with `status: open`) and $1{,}644$ recursive `L`-card directories ($45$ with
`status: open`), spanning six structural families (Hercher/Simons–de
Weger/Barina finite cutoffs, cycle valuation balance and prime support,
generalized $3x + d$ / rational cycles, divisor-lattice and $2^n - 3^K$
arithmetic, word complexity and crossing ceilings, and
three-ascent/unit-source/seam machinery). The displayed conditional
applications `L13677`–`L13705` leave arbitrary-circuit `L526` ($m \to \infty$,
$K \to \infty$) unresolved, meeting five method-specific, quantitatively
witnessed barriers:

1. **Wall 1 (Growing Dimension $r = \Theta(m)$):** The $m$-circuit cycle
   equation has $r = \Theta(m)$ $\{2, 3\}$-unit summands. Direct 1-shot
   $r = m$ elimination in `L13653` compares $B(m, m + 1, 1, t) = 2^{(32m)^{3m + O(1)}}$
   against $h = \Theta(K)$, excluding only $m \ll \frac{\ln\ln K}{\ln\ln\ln K}$.
   Optimal block-splitting at $r_{\mathrm{opt}}(m) \sim \frac{\ln m}{3\ln\ln m}$
   (`L13680(c1)`) bounds $K$ for given $m$ by
   $\ln K \le (6\ln Q + o(1))\frac{m\ln\ln m}{\ln m}$ (which inverts to a
   lower bound on $m$ for given $K$, excluding only
   $m \ll \frac{(\ln K)(\ln\ln K)}{\ln\ln\ln K}$ and losing by
   $\Theta(\ln\ln m)$ to unconditional `L13627(c3)`'s $\ln K < 5.4033\, m/\ln m$).
   In `L13680(c2)`, lower bounds at the analogous constant scales show that
   optimizing `(R)` cannot improve the upper bound on $\ln K$ past
   $\Omega(m/(\log^{(4)} m)^{1/5})$ for `L13674` (conditional on treating
   exceptional hypersurfaces and deriving the run bound) or past
   $\Omega(m/\alpha_{16}(m))$ for `L13647` (unverified; conditional on the
   missing subgroup-translate and run-bound derivations), without implying
   those upper rates are attained absent matching upper constant bounds;
   `L13654` hits `tower 9`; and `L13675`–`L13676`/`L13671` are fixed-dimension.
2. **Wall 2 (Radical Dilution & `L328` Margin):** Generic squarefree cycle
   elements satisfy $\operatorname{rad}(y_i y_{i+1}) = y_i y_{i+1} \gg (3 y_i + 1)^{1 + \varepsilon}$
   with unbounded slack against `L13637` (`L13703` excludes only low-radical,
   smooth, or $\omega \le 3$ cycles). On $D = 2^n - 3^K$, `L13637` gives
   only $D \ge c_\varepsilon 2^{(1 - \varepsilon) n}$, which is exponentially
   weaker than unconditional `L328`'s $D > \frac{\ln 2}{361} K^{-133/10} 2^n$
   (losing by $> 1200$ bits already at $K = 10^6, \varepsilon = 10^{-3}$ even
   at $K_{\mathrm{abc}} = 1$).
3. **Wall 3 (Sign-Twin & Cofactor-Fence Blindness):** The displayed
   applications of `L13636`–`L13676` that depend only on multiplicative
   supports or local valuations do not distinguish $+1$ from $-1$ or cofactor
   $q(w) = 1$ from $q(w) > 1$ at unbounded $m$, witnessed by the `3x - 1`
   cycles $\{5, 7\}$ and $\{17, 25, 37, 55, 41, 61, 91\}$, `L13572`'s
   $3x + 5$ cofactor fence ($c((32^r - 27^r)/5) = 10$ vs. $c(32^r - 27^r) = 0$
   on every cell $(5r, 3r)$), `L13578`'s `(V2)` rational cycles, and
   `L13704`'s infinite primitive $1$-circuit sharpness family $d = 2^n - 3$ at
   $\theta = 1$.
4. **Wall 4 (Unbounded Degree & Exponential Carry Words):** Curve, surface,
   and recurrence statements (`L13649`, `L13673`, `L13641`–`L13643`,
   `L13656`, `L13658`, `L13665`–`L13667`) require fixed degree, genus
   $\ge 2$, or a single LRS, whereas for $K/n \to 1/\alpha$, $\rho(w)$ ranges
   over $\binom{n}{K} = 2^{(H_2(1/\alpha) + o(1)) n} = 2^{(0.9499555... + o(1)) n}$
   distinct binary words of unbounded length $n$ (carrying the $\Theta(n^{-1/2})$
   Stirling factor).
5. **Wall 5 (`THIN-ARTIN`, Orthogonality, & Threshold/Constant vs. $2^{71}$ Chasm):**
   Even with `L13705`'s exact rank-2 hit-lattice densities, `ERH` + `Artin`
   + `Dedekind` cannot control individual exponential terms $2^n - 3^K$
   (`THIN-ARTIN`) or bypass `L13687`'s $U(y) \ge 1$ orthogonality wall.
   Meanwhile, although not every archive theorem carries a large input height
   cutoff (for example, `L13649.Special.SmoothPlane` applies at coordinate-ratio
   height $0$, e.g. $[1 : 1 : 1]$ on $X^4 + Y^4 - 2 Z^4 = 0$, where
   $60^{4 \cdot 10^{15}} \approx 2^{2^{54.39...}}$ at $D = 1, N = 4$ enters as
   an additive **output upper-bound constant** rather than an input threshold),
   the explicit output height constants and input activation thresholds across
   the archive (such as `SmoothPlane`'s additive output constant
   $60^{4 \cdot 10^{15}}$, `L13651` `EffectiveRoth`'s input activation
   threshold $2^{2^{71.92...}}$ at $d = 2, n = 0$, and `L13653`'s `singleBound`,
   up to `tower 9`/`ack 26`, as distinct from small output ceilings such as
   `L13653`'s hyperplane height ceiling $144$ at $r = 2, h(L) = 0$) lie far
   above finite verification ($2^{71}$, $m \le 98$).

## 4. Proof of Clause (d) (six-wall almost-all / `L528` / `L529` / `(LF)` synthesis)

The displayed conditional applications `L13677`–`L13705` leave every
almost-all, backward-tree, stopping-time, and divergence pillar (`L526`–`L529`
and `(LF)`) unresolved across six method-specific families (each witness
reflects the actual hypotheses of its method family rather than an
impossibility theorem over arbitrary combinations of all 41 statements):

1. **Krasikov–Lagarias & Backward-Tree Floors (`L102`):** `L83`/`L191` are
   finite-state difference-inequality LPs with zero Diophantine input, and
   `L102` transports every uniform-$\theta$ backward floor `KL(theta, c)` at
   any $\theta \in (0, 1]$ into two-track countermodels $S_W(m)$ with bad-set
   lower density $\ge 1 - \frac{1}{2m}$ (e.g. $m = 3, \theta = 27/64$
   G-track constant in $(17/10000, 18/10000)$).
2. **Tao Almost-All & Power-Rate Program (`L1151`, `L1153`, `L437`, `L1166`):**
   Closing `L1152` via `L1153` `(M)` requires linear $n_0(R) = O(R)$ and
   beating Tao's $O_A(n^{-A})$ requires $n_0(R) = e^{o(R)}$, vs. `L13653`'s
   $2^{(48 R)^{3R + 70}}$ (`L13702(b3)`); `L437` shows Tao-grade axioms
   admit positive-density bad-set countermodels; `L1166` averages characters
   modulo a fixed prime power $3^n$ (invisible to prime-sum `ERH` and
   char-$0$ `L13654`).
3. **Terras Horizon, Exceptional Starts & Lau (`L13524`, `L13527`):**
   `L13524(c)` hits the `3x - 1` phase-transition barrier at
   $d = 3/\ln(4/3) = 10.42817...$ (finite positive cycles $\{5, 7, 10\}$ and
   $\{17, \dots\}$, verified to capture $6{,}756 / 10{,}000 = 0.6756$ of
   positive integers on $[1, 10{,}000]$); replacing Subspace by `L13653`
   inside `L13533` leaves `L13524(d)`'s slope unchanged by Clause (b1);
   `L13527` `EXC` cores have unbounded gap count $\rho = \Theta(B)$, hitting
   `L13653`'s $(16\rho)^{3\rho}$ cap.
4. **Stopping Constant $\gamma$ & Inverse Certificates (`L934`, `L939`, `L940`):**
   Unbounded-depth operator decay (`L934`/`L939`) requires $\rho = \Theta(\ln z)$,
   outside `L13702(c)`'s bounded-$\rho$ first-descent ceiling, while
   `L940(a)` contains `L526` and inherits all five barriers of Clause (c).
5. **Polynomial-Image & Fixed-Word Uniform Slices (`L13662`, `L13673`, `L13675`):**
   `L13662` applies only to fixed-lag bivariate polynomial images, while
   summing word-length-independent counts (`L13673`, `L13675`, `L13649`)
   over all $2^N$ words of length $N$ loses to $2^N$.
6. **Global `L528` / `L529` / `(LF)` (`L13624`, `L13626`, `L13684`, `L13690`, `L13701`):**
   As a ratio test on the zero-entropy, bounded-gap linear switch schedule
   $I_k = \lfloor k/\theta \rfloor$ (which has bounded gaps and therefore lies
   outside `L13624(a)(ii)`'s diverging-gap hypothesis), requiring
   $I_{K+1}/I_{K-m} > \frac{2\log_2 3}{3} = 1.05664\dots$ forces
   $m > (1 - \frac{3}{2\log_2 3}) K - O_\theta(1) = 0.053605\dots K - O_\theta(1)$
   (the additive floor error is genuine: at $\theta = 1/\sqrt{2}, K = 100, m = 5$,
   $142/134 = 1.05970... > 2\log_2 3 / 3$ despite $5 < 0.053605 K$), still
   growing linearly as $\Theta(K)$ and pushing `L13653`'s `singleBound`
   double-exponentially in $K$ against $O(K)$ height; `L13626(c)` constructs
   adaptive words evading every tame set of dimension $< 1$; `L13684` is
   locked to single commuting LRS; and `L13701`'s all-orbit gap floor
   $(\log_2 t)(\log_2\log_2 t)/\log_2\log_2\log_2 t$ stays sub-quadratic
   below $(\log_2 t)^2$ and linear `(LF)`.

Consolidating Clauses (a)–(d), the displayed applications `L13677`–`L13705`
leave `L526`, `L527`, `L528`, `L529`, and `(LF)` unresolved behind four
recurring structural obstacles: **(1) Growing-Dimension Explosion**,
**(2) Prime-Conductor and Quadratic-Twist Blindness**, **(3) Genus / Locus /
Parity / Non-Commuting Locks**, and **(4) Explicit-Constant / Input-Threshold
vs. Finite-Verification Chasm**. $\square$
