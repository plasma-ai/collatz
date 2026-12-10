---
name: theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport
desc: |
  Elementary full-horizon ballot counting proving W_m asymp 2^(alpha m) m^(-3/2)
  (alpha = H_2(log_3 2) = 0.9499555271883306348...) with explicit constants
  c_W^lo = 0.37895, C_W^up = 5448.31, C_V^up = 18627.87, non-existence of a
  single limit constant, and exact AP dichotomy; plus quantitative all-moduli
  bounded-dilation physical transport (T_*, log_2 D = O_(a,b)(ord_m(2) log(2 m))),
  annular padding, 3x-1/3x+5 mirrors, and all-moduli 5x+1 transport.
tags: []
sources: []
id: L13769
statement: |
  Use the shortcut map T_d(n) = n/2 (n even), (3 n + d)/2 (n odd) on Z_(>= 1)
  for d in {1, -1, 5} (with T := T_1) and the quinary shortcut map
  T^(5)(n) = n/2 (n even), (5 n + 1)/2 (n odd). Set p := log_3 2
  = 0.6309297535714574370..., alpha := H_2(p) = -p log_2 p - (1 - p) log_2(1 - p)
  = 0.9499555271883306348..., and eta* := 1 - alpha = 0.0500444728116693651...
  (the critical occupation exponent of L980). Write L(n) := 1 + floor(log_2 n)
  for binary length; call n >= 1 live (for T_d) iff T_d^i(n) >= n for all
  0 <= i <= L(n). For m >= 0, let W_m := #{r mod 2^m : 3^(k_i(r)) >= 2^i for
  all 1 <= i <= m} (where k_i(r) counts odd steps among the first i shortcuts
  of r under T), V_m := #{n in [2^m, 2^(m+1)) : n live under T}, and for
  integers q >= 1, N in Z, A_(q, N)(X) := #{1 <= n <= X : n = N mod q, n live}.
  Call a positive integer x fertile for T_d iff 3 nmid x (and fertile for T^(5)
  iff 5 nmid x). Every clause below is zero-import beyond L980's exponent context.
  (a) ELEMENTARY FULL-HORIZON BALLOT COUNTING, NON-CONVERGENCE, AND AP DICHOTOMY:
  (a1) Explicit two-sided ballot order: via finite-stopping martingale bounds,
  3-block exponential tilting, and Raney cyclic rotation,
    0.37895 * 2^(alpha m) m^(-3/2) <= W_m <= 5448.31 * 2^(alpha m) m^(-3/2)
  for all m >= 3 (with the lower bound c_W^lo = 0.37895 holding for all m >= 1,
  tightening to >= 0.46439 for all m >= 501), and
    V_m <= 18627.87 * 2^(alpha m) m^(-3/2)
  for all m >= 3 (with exact equality V_m = W_m at m in {16, 24, 32, 48},
  giving V_16 = 2114, V_24 = 286581, V_32 = 41347483, V_48 = 995657382851).
  (a2) Sharpness of asymp (no single limiting constant): no constant c > 0
  satisfies W_m ~ c 2^(alpha m) m^(-3/2). Whenever ceil((m + 1) p) = ceil(m p)
  (occurring on a positive density 1 - p = 0.3690702464... of integers m >= 1),
  every valid length-m word extends by both 0 and 1, forcing W_(m+1) = 2 W_m
  and upward normalized jump
    [(m + 1)^(3/2) 2^(-alpha(m + 1)) W_(m + 1)] / [m^(3/2) 2^(-alpha m) W_m]
      = 2^(1 - alpha) (1 + 1/m)^(3/2) > 2^(eta*) = 1.0352968376...
  infinitely often.
  (a3) Exact AP dichotomy, prescribed dyadic shells, and mirror shells: write
  q = 2^h v (v odd) and let d_i (1 <= i <= h) be the forced odd-step counts
  along the first h shortcuts of N mod 2^h under T, with affine law
  2^i T^i(n) = 3^(d_i) n + b_i.
    (i) Contracting case: if 3^(d_i) < 2^i for some 1 <= i <= h, then every
        live n = N mod q satisfies n <= max(2^(i-1) - 1, floor(b_i/(2^i - 3^(d_i)))),
        so A_(q, N)(X) = O_(q, N)(1).
    (ii) Cofinal case: if 3^(d_i) >= 2^i for all 1 <= i <= h, then
         A_(q, N)(X) asymp_(q, N) X^alpha / (log X)^(3/2), and every
         sufficiently large dyadic shell [2^s, 2^(s+1)) contains
         >>_(q, N) 2^(alpha s) s^(-3/2) live integers n = N mod q (extending by
         generalized CRT to sparse affine parent cylinders C + D t).
  For the mirrors d in {-1, 5}, live starts on [2^m, 2^(m+1)) likewise satisfy
  V_m^(d) << 2^(alpha m) m^(-3/2) (via 3-step odd padding for d = 5 since
  3(1 - p) > 1), with matching cofinal/contracting AP dichotomy.
  (b) QUANTITATIVE ALL-MODULI BOUNDED-DILATION PHYSICAL TRANSPORT:
  (b1) Explicit ternary clock and dilation: let d in {1, -1, 5}, let
  B = 2^a 3^b m with gcd(m, 6) = 1 and gcd(B, d) = 1 (so 5 nmid B when d = 5),
  and let A mod B be arbitrary. Choose R in [1, B] representing A mod B, set
  u = T_d^a(R) with w odd steps in this a-step prefix, ell = ord_m(2) (ell = 1
  if m = 1), L = lcm(ell, 2 * 3^max(0, b + w - 1)), s = 1 + v_3(L), and
  I = floor(log_2(2 u + 2)) + 1. Define [l_3, h_3] = [12, 94],
  l_(i+1) = 3 l_i + 32, h_(i+1) = 3 h_i + 1, and let h >= 3 be the least index
  with width W_h = h_h - l_h = (133 * 3^(h-3) + 31)/2 >= 2 m. Put
    T_* := I + 2 * 3^(s - 1) - 1 + (s + h)(3 L + 3) + ell - 1 + a,   D := 2^(T_*).
  Then every fertile positive integer x (3 nmid x) has an ancestor n > 0 with
  n = A mod B reaching x in j <= T_* shortcuts under T_d such that: (i) every
  intermediate state along n -> ... -> x is <= D x; (ii) the final forward step
  into x is even (predecessor 2 x, so odd x is a genuine run boundary); and
  (iii) each selected ancestor serves at most T_* + 1 distinct targets x.
  Moreover, since 2 * 3^(s - 1) = 2 * 3^(v_3(L)) <= 2 L = O_(a, b)(ell), for
  fixed a, b both T_* and log_2 D are O_(a, b)(ord_m(2) log(2 m)). On 3x + 5,
  the condition 5 nmid B is necessary because 5 | T_5(n) <=> 5 | n.
  (b2) Uniform proportional-band refinement: for any eligible (A, B, d) and any
  fixed 0 < lambda < 1, there exists C_0 = C_0(A, B, d, lambda) such that for
  every C_1 > C_0, every sufficiently large X, and every fertile
  x in [X/C_1, X/C_0], there exists an ancestor n = A mod B in (lambda X, X]
  reaching x within a clock bounded solely in terms of (A, B, d, lambda, C_1)
  (including all even moduli a >= 1, w >= 1).
  (b3) Independent all-moduli quinary transport: for T^(5)(n) = (5 n + 1)/2 on
  odds, every modulus B = 2^a 5^b m (gcd(m, 10) = 1; no restriction on 3 | B or
  5 | B), every A mod B, and every fertile x > 0 (5 nmid x), taking R in [1, B]
  representing A, u = (T^(5))^a(R) with w odd steps,
  L = lcm(ord_m(2), 4 * 5^max(0, b + w - 1)), s = 1 + v_5(L), and
  I = floor(log_2(2 u + 2)) + 1, there exists n > 0 with n = A mod B reaching x
  in j <= T_*^(5) := I + 4 * 5^(s - 1) - 1 + (s + m - 1)(5 L + 3) + (m - 1) + a
  shortcuts with every intermediate state <= 2^(T_*^(5)) x, even final step
  into x, and multiplicity <= T_*^(5) + 1.
  [map: shortcut T_d (d in {1, -1, 5}) and quinary T^(5)]
status: proved
tier: 0
depends_on:
  - L980
created: 2026-12-10T07:16:00Z
updated: 2026-12-10T07:16:00Z
---

# theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_proof|_proof]]: Zero-import proof of L13769: finite-stopping martingale, 3-block tilting, Raney rotation, universal constants (0.37895, 5448.31, 18627.87), non-convergence jump > 2^(eta*), exact AP dichotomy and dyadic shells; plus base-3 digit basis, 3-adic lookahead lift, O_(a,b)(ord_m(2) log(2 m)) clock and dilation (via 2*3^(s-1) <= 2 L), proportional-band padding, mod-5 mirror obstruction, and all-moduli quinary transport.

[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence/_index|evidence/]]: Zero-assert 256-bit flint.arb and exact int/Fraction verification for L13769 certifying ballot constants, stopped-martingale identities, W_m DP through m=1500, V_m=W_m at m=16,24,32,48, doubling-jump non-convergence, Table 1 census, AP/dyadic shells, contracting caps, ternary digit basis and 19-modulus replays (even final step and boxed heights), even-modulus annular padding, mirror controls, and quinary transport clocks.

***

**Proves the exact two-sided full-horizon ballot asymptotics
$W_m \asymp 2^{\alpha m} m^{-3/2}$ ($\alpha = H_2(\log_3 2) = 0.9499555271883306348...$)
with certified explicit universal constants $c_W^{\mathrm{lo}} = 0.37895$,
$C_W^{\mathrm{up}} = 5448.31$, and $C_V^{\mathrm{up}} = 18627.87$, proves that
no single limiting constant exists (making $\asymp$ sharp), establishes the
exact arithmetic-progression dichotomy $A_{q, N}(X) \asymp_{q, N} X^\alpha / (\log X)^{3/2}$
versus $O_{q, N}(1)$ with prescribed dyadic shells, and constructs quantitative
all-moduli bounded-dilation physical transport ($T_*, \log_2 D = O_{a, b}(\operatorname{ord}_m(2)\log(2 m))$)
with even final step, uniform proportional-band padding, $3x - 1$ / $3x + 5$
mirrors, and an independent all-moduli $5x + 1$ transport theorem.**

## Statement

Use the shortcut maps $T_d(n) = n/2$ ($n$ even), $(3 n + d)/2$ ($n$ odd) for
$d \in \{1, -1, 5\}$ ($T := T_1$) and the quinary map $T^{(5)}(n) = n/2$ ($n$
even), $(5 n + 1)/2$ ($n$ odd) on $\mathbb{Z}_{\ge 1}$. Put
$p := \log_3 2 = 0.6309297535714574370...$,
$\alpha := H_2(p) = -p\log_2 p - (1 - p)\log_2(1 - p) = 0.9499555271883306348...$,
and $\eta^* := 1 - \alpha = 0.0500444728116693651...$ (the critical occupation
exponent of [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]).
Write $L(n) := 1 + \lfloor \log_2 n \rfloor$ for the binary length of $n$; call
$n \ge 1$ **live** (for $T_d$) iff $T_d^i(n) \ge n$ for all
$0 \le i \le L(n)$. For $m \ge 0$, define
$W_m := \#\{r \bmod 2^m : 3^{k_i(r)} \ge 2^i \ \forall\, 1 \le i \le m\}$ (OEIS
A076227, where $k_i(r)$ counts odd steps in the first $i$ shortcuts of $r$),
$V_m := \#\{n \in [2^m, 2^{m+1}) : n \text{ live under } T\}$, and
$A_{q, N}(X) := \#\{1 \le n \le X : n \equiv N \pmod q,\; n \text{ live}\}$.
A positive integer $x$ is **fertile** for $T_d$ iff $3 \nmid x$ (and fertile
for $T^{(5)}$ iff $5 \nmid x$).

- **(a) Elementary full-horizon ballot counting, non-convergence, and AP dichotomy.**
  - *(a1) Explicit two-sided ballot order:* Via finite-stopping martingale
    bounds, $3$-block exponential tilting, and Raney cyclic rotation,

    $$
    0.37895 \cdot 2^{\alpha m} m^{-3/2} \;\le\; W_m \;\le\; 5448.31 \cdot 2^{\alpha m} m^{-3/2} \qquad (m \ge 3),
    $$

    with the lower bound $c_W^{\mathrm{lo}} = 0.37895$ valid for all $m \ge 1$
    (tightening to $\ge 0.46439$ for $m \ge 501$), and

    $$
    V_m \;\le\; 18627.87 \cdot 2^{\alpha m} m^{-3/2} \qquad (m \ge 3),
    $$

    with exact equality $V_m = W_m$ at $m \in \{16, 24, 32, 48\}$
    ($V_{16} = 2{,}114$, $V_{24} = 286{,}581$, $V_{32} = 41{,}347{,}483$,
    $V_{48} = 995{,}657{,}382{,}851$).

  - *(a2) Non-existence of a single limiting constant:* There is no constant
    $c > 0$ such that $W_m \sim c \cdot 2^{\alpha m} m^{-3/2}$. Whenever
    $\lceil (m + 1) p \rceil = \lceil m p \rceil$ (a set of positive density
    $1 - p = 0.3690702464...$), every valid length-$m$ word extends by both
    `0` and `1`, forcing $W_{m+1} = 2 W_m$ identically and upward jump

    $$
    \frac{(m + 1)^{3/2} 2^{-\alpha(m + 1)} W_{m + 1}}{m^{3/2} 2^{-\alpha m} W_m}
    = 2^{1 - \alpha}\left(1 + \frac{1}{m}\right)^{3/2}
    > 2^{\eta^*} = 1.0352968376...
    $$

    infinitely often.

  - *(a3) Exact AP dichotomy, prescribed dyadic shells, and mirror shells:*
    Write $q = 2^h v$ ($v$ odd) and let $d_i$ ($1 \le i \le h$) be the forced
    odd-step counts along the first $h$ shortcuts of $N \bmod 2^h$ under $T$,
    with affine identity $2^i T^i(n) = 3^{d_i} n + b_i$.
    1. *Contracting case:* If $3^{d_i} < 2^i$ for some $1 \le i \le h$, then
       every live $n \equiv N \pmod q$ obeys
       $n \le \max(2^{i-1} - 1, \lfloor b_i / (2^i - 3^{d_i}) \rfloor)$, so
       $A_{q, N}(X) = O_{q, N}(1)$.
    2. *Cofinal case:* If $3^{d_i} \ge 2^i$ for all $1 \le i \le h$, then
       $A_{q, N}(X) \asymp_{q, N} X^\alpha / (\log X)^{3/2}$, every
       sufficiently large dyadic shell $[2^s, 2^{s+1})$ contains
       $\gg_{q, N} 2^{\alpha s} s^{-3/2}$ live integers $n \equiv N \pmod q$,
       and generalized CRT transfers the same order to sparse affine parent
       cylinders $C + D t$ ($D > 0$).
    On the mirrors $d \in \{-1, 5\}$, live starts on $[2^m, 2^{m+1})$ obey
    $V_m^{(d)} \ll 2^{\alpha m} m^{-3/2}$ (prepending three odd steps for
    $d = 5$ since $3(1 - p) > 1$), with the corresponding contracting/cofinal
    AP dichotomy.

- **(b) Quantitative all-moduli bounded-dilation physical transport.**
  - *(b1) Explicit ternary clock and dilation:* Let $d \in \{1, -1, 5\}$,
    $B = 2^a 3^b m$ with $\gcd(m, 6) = 1$ and $\gcd(B, d) = 1$ (so $5 \nmid B$
    when $d = 5$), and $A \bmod B$ arbitrary. Take $R \in [1, B]$ representing
    $A \bmod B$, $u = T_d^a(R)$ with $w$ odd steps in this $a$-step prefix,
    $\ell = \operatorname{ord}_m(2)$ ($\ell = 1$ if $m = 1$),
    $L = \operatorname{lcm}(\ell, 2 \cdot 3^{\max(0, b + w - 1)})$,
    $s = 1 + v_3(L)$, and $I = \lfloor \log_2(2 u + 2) \rfloor + 1$. Set
    $[l_3, h_3] = [12, 94]$, $l_{i+1} = 3 l_i + 32$, $h_{i+1} = 3 h_i + 1$, and
    let $h \ge 3$ be the least index with width
    $W_h = h_h - l_h = (133 \cdot 3^{h-3} + 31)/2 \ge 2 m$. Put

    $$
    T_* := I + 2 \cdot 3^{s - 1} - 1 + (s + h)(3 L + 3) + \ell - 1 + a, \qquad D := 2^{T_*}.
    $$

    Every fertile positive integer $x$ ($3 \nmid x$) has an ancestor $n > 0$
    with $n \equiv A \pmod B$ reaching $x$ in $j \le T_*$ shortcuts under $T_d$
    such that: (i) every intermediate state along $n \to \dots \to x$ is
    $\le D x$; (ii) the final forward step into $x$ is even (predecessor
    $2 x$, so odd $x$ is a genuine run boundary); and (iii) each selected
    ancestor serves at most $T_* + 1$ distinct targets $x$. Because
    $2 \cdot 3^{s - 1} = 2 \cdot 3^{v_3(L)} \le 2 L = O_{a, b}(\ell)$, for
    fixed $a, b$ both $T_*$ and $\log_2 D$ are
    $O_{a, b}(\operatorname{ord}_m(2)\log(2 m))$. On $3x + 5$, the condition
    $5 \nmid B$ is necessary since $5 \mid T_5(n) \iff 5 \mid n$.

  - *(b2) Uniform proportional-band refinement:* For any eligible $(A, B, d)$
    and fixed $0 < \lambda < 1$, there exists $C_0 = C_0(A, B, d, \lambda)$
    such that for every $C_1 > C_0$, all sufficiently large $X$, and every
    fertile $x \in [X/C_1, X/C_0]$, there is an ancestor $n \equiv A \pmod B$
    in $(\lambda X, X]$ reaching $x$ within a clock depending only on
    $(A, B, d, \lambda, C_1)$ (valid for all eligible moduli, including even
    $B$ with $a \ge 1, w \ge 1$).
  - *(b3) Independent all-moduli quinary transport:* For $T^{(5)}(n) = (5 n + 1)/2$
    on odds, every modulus $B = 2^a 5^b m$ ($\gcd(m, 10) = 1$, including
    $3 \mid B$ and $5 \mid B$), every $A \bmod B$, and every fertile $x > 0$
    ($5 \nmid x$), taking $R \in [1, B]$ representing $A$, $u = (T^{(5)})^a(R)$
    with $w$ odd steps,
    $L = \operatorname{lcm}(\operatorname{ord}_m(2), 4 \cdot 5^{\max(0, b + w - 1)})$,
    $s = 1 + v_5(L)$, and $I = \lfloor \log_2(2 u + 2) \rfloor + 1$, there
    exists $n > 0$ with $n \equiv A \pmod B$ reaching $x$ in
    $j \le T_*^{(5)} := I + 4 \cdot 5^{s - 1} - 1 + (s + m - 1)(5 L + 3) + (m - 1) + a$
    shortcuts with every intermediate state $\le 2^{T_*^{(5)}} x$, even final
    step into $x$, and multiplicity $\le T_*^{(5)} + 1$.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) establishes the exact $m^{-3/2}$ ballot order for full-horizon live
starts and the formal ballot count $W_m$ (OEIS A076227) by an elementary
finite-stopping martingale and $3$-block exponential tilting argument,
eliminating any Diophantine or local-limit-theorem machinery. Unlike a naive
single-window Stirling estimate $O(2^{\alpha m} m^{-1/2})$, the ballot
condition saves a full factor $m^{-1}$ (total $m^{-3/2}$), with explicit
universal constants $0.37895 \le m^{3/2} 2^{-\alpha m} W_m \le 5448.31$ and
$V_m \le 18627.87 \cdot 2^{\alpha m} m^{-3/2}$. At the same time, Clause (a2)
proves that $W_m$ does **not** have a single limiting constant: on density
$1 - p = 0.3690702464...$ of all $m$, exact doubling $W_{m+1} = 2 W_m$ forces
upward normalized jumps exceeding $2^{\eta^*} = 1.0352968376...$ infinitely often
(across $m \in [1000, 1500]$, exact DP shows $m^{3/2} 2^{-\alpha m} W_m$
oscillates across $[10.00630..., 10.88536...]$, ratio $> 1.0878$). Clause (a3)
completes the classification of live starts in arithmetic progressions
$N \bmod q$ into a sharp finite-versus-$X^\alpha/(\log X)^{3/2}$ dichotomy
with constructive prescribed dyadic shells.

Clause (b) upgrades pointwise AP sufficiency to a quantitative, constructive
physical transport theorem valid for **every** modulus $B = 2^a 3^b m$
($\gcd(B, d) = 1$) rather than only $2^a 3^b$. Representing residues mod $m$
by $h = O(\log(2 m))$ base-$3$ power-of-$2$ digits from $\{1, 2, 4, 8, 16, 32\}$
and realizing the inverse moves physically via a $3$-adic lookahead lift keeps
both shortcut clock $T_*$ and log-dilation $\log_2 D$ bounded by
$O_{a, b}(\operatorname{ord}_m(2)\log(2 m))$ (avoiding exponential blowup in
word length), guarantees every intermediate state stays $\le D x$ with an even
final step into $x$, refines uniformly into any proportional band
$(\lambda X, X]$, and extends independently to $5x + 1$ for every modulus
$B \ge 1$ (including $3 \mid B$ and $5 \mid B$).

Representative certified ternary clocks $T_*$ (maximum over all residues
$A \bmod B$ and eligible carries $d \in \{1, -1, 5\}$) and largest replayed
clocks over $x \in \{1, 2, 4, 5, 7, 11, 25, 101\}$:

| $B$ | Certified $T_*$ | Largest replayed clock | Small-target BFS max |
|---:|---:|---:|---:|
| 5 | 68 | 53 | 8 |
| 7 | 117 | 96 | 11 |
| 11 | 147 | 124 | 12 |
| 13 | 216 | 191 | 10 |
| 25 | 278 | 248 | 16 |
| 35 | 218 | 193 | 14 |
| 77 | 600 | 553 | 18 |

## What it does not give

- Clause (a) tracks only a single binary-length horizon $L(n)$ and does not
  improve the multi-window or global occupation exponents of `L13583`
  ($0.9273$), `L13632` ($0.9219$), or `L13707` ($B^{-0.056032}$), nor does it
  settle `L526`–`L529`.
- Clause (b) makes no claim of optimality for $T_*$, and does not bridge
  opposite $5$-divisibility classes on $3x + 5$ (which is obstructed by
  $5 \mid T_5(n) \iff 5 \mid n$).

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
  established the single-window divergent occupation exponent
  $\eta^* = 1 - H_2(\log_3 2)$ with constant $9.0222...$ (without ballot
  conditioning or the $m^{-3/2}$ factor);
  [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2]]
  established the parity-class bijection (reproved in-card);
  [[../library/monks_2006_ap_sufficiency/_index|Monks (2006)]] established
  pointwise sufficiency of arithmetic progressions without uniform dilation or
  clock bounds; and `L13757(a)` transported residue classes only for moduli
  $Q = 2^a 3^b$.
- **New here:** elementary finite-stopping martingale proof of
  $W_m \asymp 2^{\alpha m} m^{-3/2}$ with explicit certified universal
  constants ($c_W^{\mathrm{lo}} = 0.37895$, $C_W^{\mathrm{up}} = 5448.31$,
  $C_V^{\mathrm{up}} = 18627.87$), proof of non-existence of a single limiting
  constant, exact $V_m = W_m$ proof at $m \in \{16, 24, 32, 48\}$, exact AP
  dichotomy and prescribed dyadic shells across all three carries; plus
  constructive all-moduli physical transport with
  $T_*, \log_2 D = O_{a, b}(\operatorname{ord}_m(2)\log(2 m))$, even final step,
  proportional-band refinement for all moduli, and independent all-moduli
  quinary transport.

## Standing

Proved, tier 0 (author-recorded). Completely self-contained: zero external
literature imports; `L980` is listed for the shared critical exponent
$\alpha = 1 - \eta^*$ and single-window baseline context.

**Dependency roles.**

- [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
  (proved, tier 0, zero-import): supplies the shared critical entropy exponent
  $\alpha = H_2(\log_3 2) = 1 - \eta^*$ and single-window baseline that Clause
  (a) sharpens with the exact $m^{-3/2}$ ballot order and AP dichotomy.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/evidence/main.py --quick
```

## Roadmap

- [ ] Commission independent adversarial verification of Clauses (a)–(b) for
  tier-1 promotion.
- [ ] Apply Clause (a)–(b) to lift single-AP density, physical entrance UAC,
  sink-load, Dirichlet-balance, and tilted-moment theorems to arbitrary moduli
  (carried out in
  [[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|L13770]]
  toward [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]).
