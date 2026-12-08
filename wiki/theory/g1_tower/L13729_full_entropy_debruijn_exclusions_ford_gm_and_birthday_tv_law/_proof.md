---
name: theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_proof
desc: |
  Complete proof of L13729: terminal-drift recovery, all-order m >= 1
  poly(m) local successor rule, Gaussian Voronoi-translation framing for
  M/2 - O(M log m / m^(1/4)) low-discrepancy entropy, overlapping-factor
  pigeonhole carry cancellation for Ford g_m, unbordered core almost-all-cut
  light split and 6-tag heavy split, killed-Laplacian birthday-scale TV law,
  and Ford 29 / Split 26 certificates.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_proof

[[theory/g1_tower/L13729_full_entropy_debruijn_exclusions_ford_gm_and_birthday_tv_law/_index|..]]

***

## Setup

For order $m \ge 1$, put $M := 2^m$, $d := m + 6$, $D := 3^d$,
$C := D - 2^d$, $a := \lfloor \log_2 D \rfloor - 2$. For any binary word
$F$ of length $l$ with weight $B_l$, set $E(F) := a l + B_l$,
$L(F) := l\log_2 D - E(F)$, and
$K(F) := C\sum_{j=0}^{l-1} D^{l-1-j} 2^{a j + B_j}$, obeying
$K(U V) = D^{|V|} K(U) + 2^{E(U)} K(V)$. Every positive integral follower
of $2^{a + b} X' = D X + C$ satisfies $2^{E(F)} X_l = D^l X_0 + K(F)$,
$X' > 2 X$, and $X_t + 2 \le 2^{H_0 + L(\mathrm{prefix}\; t)}$ with
$L(t) < 3 t$ and full balanced drift $\Lambda := M\log_2 D - a M - M/2 < 5 M/2$.

---

## Proof of (a): terminal-drift recovery, all-order local rule, and optimal entropy

### Part (a1): terminal-drift recovery

For three disjoint equal-length $s$-bit factors $F_1, F_2, F_3$ (in
traversal order) with aligned equal-weight blocks and carries $A_j + B_j k_i$,
the primitive annihilator $c \propto (k_2 - k_3, k_3 - k_1, k_1 - k_2)$
gives $Z := \sum c_i X$ obeying $2^{E_j} Z' = D^{\mathrm{len}} Z$, hence
$2^{E(F_3)} \mid Z_0$. Since $X' > 2 X$ and $F_3$ starts $\ge s$ steps after
$F_2$, $2^s > B := \sum |c_i|$ forces $Z_0 \ne 0$, while
$|Z_0| < B\cdot 2^{H_0 + L(\mathrm{prefix}\; t)}$. Because every bit adds
positive drift and $F_3$ lies after $t$ inside the $M$-bit cycle,
$L(\mathrm{prefix}\; t) \le \Lambda - L(F_3)$; combining with
$E(F_3) + L(F_3) = s\log_2 D$ yields $H_0 > s\log_2 D - \Lambda - \log_2 B$
(and $L(\mathrm{prefix}\; t) < 3 t$ gives $H_0 > a s - 3 t - \log_2 B$).

### Part (a2): all-order $m \ge 1$ $\operatorname{poly}(m)$ local successor rule

- *Orders $m \ge 22$ (four-tag full-entropy family):* Choose $p = 7$
  ($22 \le m \le 55$), $8$ ($56..96$), $9$ ($97..192$), $10$ ($193..255$),
  or $\lfloor \log_2(m^2) \rfloor - 3$ ($m \ge 256$), with mutually
  unbordered equal-weight tags `0001011, 0001101, 0010011, 0010101` ($p = 7$)
  or $0^{p - 8}$ prepended to `00011011, 00101011, 00101101, 00110101`
  ($p \ge 8$). Payloads $Y \in \{0, 1\}^{m - p}$ avoiding all four tags whose
  zeros do not fit in a linear interval of length $p$ form four tag-isomorphic
  trees rooted at $U_i 0^L$ (clearing the rightmost `1` preserves avoidance
  and non-confinement). Any exterior single-cycle completion ($2^{M/2 - O(M/m)}$
  cycles, with an explicit $\operatorname{poly}(m)$ parent forest routing
  exterior vertices to $0^m$ and $1^m$ joined at $1 0^{m-2}$) leaves three
  tags intact past any cut, and Part (a1) certifies $H_0 > 3 M$ (exact-phase
  margin $\ge 1{,}447{,}737$ for $22 \le m \le 255$, analytic tail $m \ge 256$).
- *Orders $8 \le m \le 21$ (two-tag family):* Taking the two length-$5$ tags
  `00011, 00101` with the analogous $\operatorname{poly}(m)$ exterior tree
  (join label $0^{m-5} 1001$) leaves at least one cap intact past every cut;
  exact residue certification confirms $H_0 > 3 M$ at every $8 \le m \le 21$.
- *Orders $1 \le m \le 7$:* Every circular de Bruijn cycle obeys $H_0 > 3 M$
  (using Ford's $\operatorname{poly}(m)$ local rule).

### Part (a3): polynomial saving in low-discrepancy entropy

Work in complemented-register sign coordinates ($T^m = -I$), with
$b := \lceil \log_2 m \rceil$, $A := 10\lceil \sqrt{m b} \rceil$,
$k := 2\lfloor m^{1/4} \rfloor$, $r := 8 b$, $U := 1 + 8\lceil \sqrt{b} \rceil$,
and $q_0 := 10^4 (b + 1)^3$. On the band $V_{100 A}$ (connected component
$G$ containing `alt`), Azuma–Hoeffding bounds non-antipodal frame
correlations $\max_{j \ne j'} \langle v_j, v_{j'} \rangle \le 1/2$ outside
$4 m e^{-m/32}$. Translating Gaussian Voronoi cones by $\tau v_j$ yields
disjoint regions of total mass
$\mathbb{E}[\exp(-\tau\max_j \langle t, v_j \rangle - \tau^2/2)] \ge \exp(-\tau\sqrt{2\ln(2 m)} - \tau^2/2)$,
producing a rational template $t$ ($\|t\|_\infty \le U$) whose top score
beats the runner-up by $> q_0 + 4 k U$ outside an $O(k\log m/\sqrt{m})$
fraction of words.

Reserving the first $r$ coordinates of the canonical frame, tiling the rest
into $k$-bit cubes active whenever all $2^k$ corners lie in $V_A$ with
winning margin $\ge q_0$, and applying triangular-bijection cube switching
(loss $O(\log k / k)$) with modular offset $z = (u + \sum Z) \bmod A$
produces raw permutations of log-count
$M/2 - O(M[\frac{k\log m}{\sqrt{m}} + \frac{k + r}{m} + \frac{k}{A} + \frac{\log k}{k}])$.
Clearing reserved bits one-by-one reaches the disabled default face without
resetting cubes, where depth-parity spanning-tree splicing gives zero tree
drift and total signed oscillation $O(A + k + r) = O(\sqrt{m\log m})$ on
$G$ ($|G| = M - O(M/m^{30})$). Setting $k = 2\lfloor m^{1/4} \rfloor$ yields
$\log_2 |\mathcal{F}_m| \ge M/2 - O(M\log m / m^{1/4})$. Independently,
choosing the lex-least frame with longest alternating prefix and flipping the
bit after it defines a depth-$\le m$ spanning tree giving a table-free
$\operatorname{poly}(m)$-time local successor rule.

---

## Proof of (b): Ford $g_m$ improvement and canonical split bounds

### Part (b1): overlapping-factor pigeonhole carry cancellation on Ford

Using the ordered-Lyndon characterization of Ford's sequence
(Fredricksen–Maiorana 1978, *Discrete Math.* 23; Cooper–Heitsch 2010,
*Discrete Math.* 310), set $b := \lfloor \log_2 m \rfloor$, $p \equiv m \pmod 2$
minimal with $n := 2^p \ge m b^2$, $r := (m - p - 2)/2$, $q := 2^r - 2^p$,
and $L := m q$. For $0 \le i < n$ with $p$-bit binary $U_i$ and
$H_i := 0^r 1 U_i$, Ford contains the contiguous block $V_i$ of $q$ Lyndon
words $H_i Y 1$ ($2^p \le \operatorname{int}(Y) < 2^r$), separated by gaps
$|G_i| \le G = \operatorname{poly}(m)$, all within an $O(n L) = o(M)$ prefix
of `0^m`. With $w_i := \mathrm{wt}(U_i)$, $E(V_i) = e_0 + q w_i$ and
$K(V_i) = A_{w_i} + B_{w_i} K(H_i)$.

Set $\ell_0 := \log_2(p + 2)$,
$k := \lfloor 2^{-10}\sqrt{m n / (p\ell_0)} \rfloor$,
$F_i := V_i G_i \cdots V_{i+k-1} G_{i+k-1}$ ($0 \le i < n - k$), and
$s_* := k(L + G)$. Modulo $2^{a k L}$,
$D^{s_*} X_i + D^{s_* - |F_i|} K(F_i) \equiv 0 \pmod{2^{a k L}}$.
Consecutive $p$-bit weight sums obey $0 \le W_{i j} - u_j \le 6 k\ell_0$, so
$R := k(2 p + 3)$ coordinates of at most $8 q k\ell_0$ bits each capture
$D^{s_* - |F_i|} K(F_i)$ exactly. Assigning each row an independent digit
$0 \le x_i < 2^L$ gives fewer than $2^{(n - k) L}$ coordinate-sum records,
forcing a nonzero difference $c_i \in (-2^L, 2^L)$ that cancels the carry
sum. Since $X_{i+1} > 2^L X_i$, $Z := \sum c_i X_i \ne 0$ and
$2^{a k L} \mid Z$, giving
$a k L \le H_{\mathrm{canonical}} + O(n L) + L + \log_2 n$. As
$k L \asymp m\sqrt{M}\, g_m$, $H_{\mathrm{canonical}} \gg d m\sqrt{M}\, g_m$.
Combining with class traversal to `0^m` ($T \ll H_0 + m^3 + ((H_0 + m^3)/(d m))^2$
or $O(m^2\rho^m)$ with $\rho^4 = \rho^3 + 1$) yields both
$\min_{\mathrm{cuts}} H_0 \gg (d m)^{3/2} M^{1/4}\sqrt{g_m}$ and the
$O(M^{1 - 2\eta})$ terminal-arc confinement. The four traversal obstructions
follow from direct Lyndon checks, $2^p - 1$ raw-interval pigeonhole,
cylinder-depth counting $(2 v + 3) 2^c \le 4\sqrt{M}$, and the greedy
base-$\sqrt{2}$ expansion of $1$.

### Part (b2): almost-all-cut light split and heavy-side $2^{2 m/7}$

For canonical light tours, fix $\varepsilon > 0$, $r := \lfloor \log_2 m \rfloor - B$,
$h := \lfloor m/2 \rfloor - r + 1$. Outside an $\varepsilon$-small fraction
of words, the core $C$ of length $n \in [h, h + B_0]$ has every
$P_g := 0^g C$ ($g \ge r$) unbordered of length $> m/2$. Appending three
equal-weight tags $T_i = 0^{b_0} 1 q_i$ ($q_i \in \{\texttt{0011}, \texttt{0101}, \texttt{1001}\}$)
produces tag-synchronized subtrees of size $s \asymp_\varepsilon m\sqrt{M}$
inside a parent subtree of size $O_\varepsilon(s)$, so Part (a1) gives
$H_0 \gg_\varepsilon d m\sqrt{M}$ on all but $\varepsilon M$ light cuts.
Optimality of $(3/4) H_2(1/3)$ follows from the tied-gap comparison
$0^G C_i 0^G C_2 1^\delta$ forcing $c + z \ge \lfloor m/2 \rfloor$ or
$w \ge m/4 - O(1)$. On the heavy side, the 6-tag root
$Z(2, 2) Z(P, 1) Z(3, 1)[Z(2, 1) Z(1, 2) Z(2, 1)]^6 Z(1, 2) Z(1, 1)[Z(5, 2)]^n$
($n = \lfloor (m - 76)/7 \rfloor$) has 6 synchronized grandchild subtrees of
size $\ge \frac{1}{2} m\cdot 4^n \gg m 2^{2 m/7}$; any single bridge leaves
at least 3 intact, and Part (a1) gives $H_0 \gg d m\, 2^{2 m/7}$.

---

## Proof of (c): killed-Laplacian birthday-scale TV law

A circular Euler tour rooted at $r$ is determined by its last-exit spanning
tree toward $r$ and first-edge choice at $r$. By row multilinearity, the
normalized tree weight is $\det((I - P)_{-r})$, whose inverse is
$G(u, v) = g(u, v) - g(r, v) - g(u, r) + g(r, r)$. Prescribing a simple
$\ell$-label path $x_0, \dots, x_n$ replaces row $P(x_i, \cdot)$ by
$2 P(x_i, \cdot) - \delta_{x_{i+1}}$ ($1 \le i < n$); the matrix determinant
lemma yields exact Radon–Nikodym density $\det A$.

Approximating $A$ by $T := (I - S/2)^{-1}$ via $H := T^{-1}(A - T)$ gives
$\operatorname{tr}(T^{-1}(A^{(0)} - T)) = 0$,
$\mathbb{E}\|H\|_F^2 = O(n^2/U)$, and $\mathbb{E}|\operatorname{tr} H| = O(n\ell/U)$.
On $\{\|H\|_F < 1/2\}$, $(1 - \det A)_+ \le |\operatorname{tr} H| + 2\|H\|_F^2$;
adding the collision probability $\le \binom{n+1}{2}/U$ and Markov on
$\{\|H\|_F \ge 1/2\}$ proves $d_{\mathrm{TV}} = O((n^2 + n\ell)/U)$.
Paley–Zygmund on cross-matches between two disjoint fair-bit blocks shows
sharpness at $n \asymp \sqrt{M}$, and for $N = o(\sqrt{M})$ all hidden
$(m - 1)$-labels are distinct with probability $1 - o(1)$, leaving every
register switch visible on the prefix.

---

## Proof of (d): Ford 29 and Split 26 certificates

For Ford order 29 ($M = 536{,}870{,}912$, $d = 35$, $a = 53$), balanced
product-tree evaluation at starts $0$ and $M/2$ ($J = 46{,}137{,}344$,
cap $T = 2{,}415{,}919{,}168$) certifies $\lfloor \log_2(R_F + 2) \rfloor = 2{,}415{,}919{,}167$
for both anchors; subtracting the certified half-cycle drift ceiling
$543{,}930{,}057$ yields $H_0 > 1{,}871{,}989{,}110 > 1{,}610{,}612{,}736 = 3 M$
at every cut. For Canonical Split order 26 ($M = 67{,}108{,}864$, $d = 32$,
$a = 48$), three disjoint anchors of length $J = 7{,}689{,}559$ (cap
$T = 369{,}098{,}816$) on each side survive any single bridge and cut;
subtracting the exact full-cycle drift ceiling $148{,}901{,}149$ gives
$H_0 > 220{,}197{,}665$ (light) and $H_0 > 220{,}197{,}660$ (heavy), both
$> 201{,}326{,}592 = 3 M$. $\blacksquare$
