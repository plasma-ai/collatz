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
updated: 2026-12-08T22:53:40Z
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
  ($22 \le m \le 55$), $8$ ($56 \le m \le 96$), $9$ ($97 \le m \le 192$),
  $10$ ($193 \le m \le 255$), or $\lfloor \log_2(m^2) \rfloor - 3$
  ($m \ge 256$), with mutually unbordered equal-weight tags
  `0001011, 0001101, 0010011, 0010101` ($p = 7$) or $0^{p - 8}$ prepended
  to `00011011, 00101011, 00101101, 00110101` ($p \ge 8$). Mutual
  suffix-prefix nonoverlap holds for $p = 7..11$ by finite check and for
  all $p \ge 12$ by the $0^{p - 8}$ prefix (any overlap starting inside the
  leading zeros would force an 8-bit base tag to share a prefix and suffix).
  Write $L := m - p$. Payloads $Y \in \{0, 1\}^L$ avoiding all four tags
  whose zero positions do not fit inside any linear interval of length $p$
  form four disjoint tag-isomorphic cap trees rooted at $U_i 0^L$: every
  cap necklace $U_i Y$ has a unique circular tag occurrence and full period
  $m$, and clearing the rightmost `1` of $Y$ preserves both tag avoidance
  (any newly created tag would have to end at a `1` strictly to its right)
  and non-confinement; the root $U_i 0^L$ attaches to the exterior by a
  mixed bridge clearing the last bit of $U_i$.

  *Explicit $\operatorname{poly}(m)$-time exterior parent map and tie rules:*
  On every exterior necklace (identified by its lexicographically least
  rotation unless specified), define the parent by flipping a single bit
  in the following ordered cases:
  1. *$\ge 2$ circular tag occurrences:* fix the two lexicographically
     first nonoverlapping tag occurrences (disjoint by mutual nonoverlap);
     if any zero lies outside those two protected tags, raise the first
     such zero (strictly decreasing zero count while keeping $\ge 2$ tags);
     otherwise raise the leading zero of the lexicographically larger
     protected tag (destroying that tag while leaving $\le p$ zeros
     confined to a length-$p$ interval, entering Case 2 or Case 3).
  2. *Confined 1-tag necklace (unique tag occurrence $U_i$, payload zeros
     contained in a length-$p$ interval):* if any payload zero remains,
     raise the leftmost payload zero (preserving confinement and the unique
     tag); once the payload is $1^L$, raise the leftmost zero of $U_i$
     (destroying the tag and producing a tag-free word containing `11`,
     entering Case 3).
  3. *Tag-free necklace containing `11`:* route to $1^m$ by taking the
     lexicographically least rotation starting with a maximal run of
     $\ge 2$ ones followed by `0` and raising that following `0` (every tag
     starts with `0` and avoids `111`, so extending a $\ge 2$-ones run to
     the right cannot create a tag, and strictly increases the weight).
  4. *Tag-free necklace without `11`:* if the necklace contains `00`, take
     the lexicographically least rotation starting with a `1` and clear
     that `1` (routing strictly to $0^m$: for $p \ge 8$ every tag contains
     `11`, while for $p = 7$ avoiding `0010101` bounds every alternating
     `101...1` chain after `00` to at most two ones, so clearing a `1`
     cannot create a tag); if the necklace is the perfect alternating
     necklace (`01...01`, even $m$), raise the first `0` to enter Case 3.

  Because each case strictly decreases the tuple
  `(number of tags, exterior zero count)` or strictly moves weight
  monotonically toward $0^m$ or $1^m$, the map forms two disjoint trees
  rooted at $0^m$ and $1^m$ joined into a single spanning tree at the
  conjugate pair $u_{\mathrm{join}} = 1 0^{m - 2}$ (whose edges connect
  the $0^m$ and $1^m$ components). Testing membership of a conjugate pair
  in the spanning-tree switch set evaluates only two $m$-bit necklaces and
  their unique parents, taking $\operatorname{poly}(m)$ time.

  Any single-cycle exterior completion ($2^{M/2 - O(M/m)}$ circular cycles
  by the BEST theorem and boundary-flip count $O(n\log m/m)$) leaves at
  least three of the four length-$s$ caps intact past any cut. Exact
  avoidance recurrence $F_j = 2 F_{j - 1} - 4 F_{j - p}$ gives
  $s = m(F_L - (L - p + 2) 2^{p - 1})$, and Part (a1) with
  $B < 2 p D^p$ certifies $H_0 > 3 M$ (exact-phase margin $\ge 1{,}447{,}737$
  for $22 \le m \le 255$, minimum at $m = 23$, `1,983,222` at $m = 22$,
  verified live in `evidence/main.py`; for $m \ge 256$, $s \ge (11/2) M/m$
  beats $3 M$ analytically).

- *Orders $8 \le m \le 21$ (two-tag family):* Take the two mutually
  unbordered length-$5$ tags `00011, 00101` ($L = m - 5$) and exclude
  payloads whose zero set fits inside the nonleading zero positions of
  either tag at some offset $0 \le r \le L - 5$. The same four-case
  $\operatorname{poly}(m)$ exterior parent rule applies (in Case 1,
  raising the leading zero of the second protected tag confines the
  surviving payload's zeros to its nonleading zero slots; join label
  $0^{m - 5} 1001$ connects $0^{m - 4} 1001 \to 0^m$ and
  $10011 0^{m - 5} \to 1^m$). Any circular cut leaves at least one of the
  two length-$s$ caps intact; subtracting the exact drift ceiling
  $P_{\mathrm{loss}} = \lceil ((t + 1 - 256 a)(M - s) + 256 W - 128 M)/256 \rceil$
  (where $t = \lfloor 256\log_2 D \rfloor$ and $W$ is the cap weight) from
  the smaller exact cap residue floor $\lfloor \log_2(r(\mathrm{cap}) + 2) \rfloor$
  certifies $H_0 > 3 M$ for every $8 \le m \le 21$ (all 14 orders replayed
  live in `evidence/main.py`, from $981 > 768$ at $m = 8$ to
  $16{,}257{,}525 > 6{,}291{,}456$ at $m = 21$).

- *Orders $1 \le m \le 7$:* Every circular order-$m$ binary de Bruijn cycle
  (in fact every unrestricted binary word of length $M$) obeys $H_0 > 3 M$.
  Proof: if a positive integer $X_0 \le 2^{3 M} - 2$ follows a binary word
  $W$, then along every prefix $W[:l]$ we have
  $X_0 \equiv (-K(W[:l]) D^{-l}) \bmod 2^{E(W[:l])}$; additive prefix-residue
  branch-and-bound pruning whenever $E(W[:l]) \ge 3 M$ and the unique
  residue in $[1, 2^{E(W[:l])}]$ exceeds $2^{3 M} - 2$ exhaustively
  terminates with zero survivors at depth $\le 22$ across all $1 \le m \le 7$
  (`1, 3, 5, 15, 127, 3402, 2364812` visited nodes, verified live in
  `evidence/main.py`). Using Ford's $\operatorname{poly}(m)$ local rule
  for $1 \le m \le 7$, the two-tag rule for $8 \le m \le 21$, and the
  four-tag rule for $m \ge 22$ yields an explicit arithmetic-independent
  $\operatorname{poly}(m)$-time local successor rule obeying $H_0 > 3 M$
  at every cut for every $m \ge 1$.

### Part (a3): polynomial saving in low-discrepancy entropy

Work in complemented-register sign coordinates $T(x_0 u) = u(1 - x_0)$
($T^m = -I$), with $b := \lceil \log_2 m \rceil$,
$A := 10\lceil \sqrt{m b} \rceil$, $k := 2\lfloor m^{1/4} \rfloor$,
$r := 8 b$, $U := 1 + 8\lceil \sqrt{b} \rceil$, and
$q_0 := 10^4 (b + 1)^3$. On the band $V_{100 A}$ (connected component
$G$ containing an alternating word, omitting $|G^c| = O(M/m^{30})$),
bounded-difference Azuma–Hoeffding bounds non-antipodal frame
correlations $\max_{j \ne j'} \langle v_j, v_{j'} \rangle \le 1/2$
($v_j = T^j x / \sqrt{m}$) outside probability $4 m e^{-m/32}$.
Translating Gaussian Voronoi cones by $\tau v_j$
($\tau = 2(q_0 + 4 k U + 3)/\sqrt{m}$) yields disjoint regions of total
mass
$\mathbb{E}[\exp(-\tau\max_j \langle t, v_j \rangle - \tau^2/2)] \ge \exp(-\tau\sqrt{2\ln(2 m)} - \tau^2/2)$;
averaging over $(x, t)$, applying Markov, and rounding coordinates to
multiples of $1/m$ proves the existence of an integer vector $m t$ with
$\|t\|_\infty \le U$ whose top score $\langle t, T^j x \rangle$ beats the
runner-up by $> q_0 + 4 k U$ outside an $O(k\log m/\sqrt{m})$ fraction of
words.

Reserving the first $r$ coordinates of the canonical frame (disabling the
all-zero reserved face, mass $\le 2 m 2^{-r} M$), tiling the remaining
frame into complete $k$-bit cubes active whenever all $2^k$ corners lie in
$V_A$ with winning margin $\ge q_0$, and applying triangular-bijection
cube switching ($h = k/2$, odd $J \in [h, h+1]$, $Z = -2(s\bmod J) + \mathrm{wt}(a') + \mathrm{wt}(b')$,
log multiplicity $k 2^{k-1}(1 - O(\log k/k))$ in both direct and
complemented orientations) with modular offset
$z = (u + \sum Z) \bmod A$ (averaging $u \bmod A$ discards $\le 3 k/A$ of
eligible gate mass to avoid wrap) produces raw balanced permutations of
log-count
$M/2 - O(M[\frac{k\log m}{\sqrt{m}} + \frac{k + r}{m} + \frac{k}{A} + \frac{\log k}{k}])$.
Clearing reserved bits one-by-one along $\le r$ conjugacies reaches the
disabled default face without resetting active cubes; all reached face
vertices connect in one default component (via coordinate overwrite to an
alternating word), where depth-parity spanning-tree splicing gives zero
tree drift and total signed oscillation $O(A + k + r) = O(\sqrt{m\log m})$
on $G$ ($|G| = M - O(M/m^{30})$).

*Deterministic $\operatorname{poly}(M)$-time seeded family generator and
encoding bound:* Take the seed to consist of the $O(m\log m)$-bit
template/translation prefix $(m t, u)$ together with the desired routing
bits on eligible cubes. Given $(m, \text{seed})$, the generator
deterministically evaluates all template scores, cube eligibilities, and
actual endpoint-color preservation directly in $\operatorname{poly}(M)$
time, resets any invalid cube to the default register, and runs
lexicographic graph search / spanning-tree splicing to emit one circular
de Bruijn cycle. The repair alters only $O(M/m)$ conjugate switch labels
(cycles shorter than $m/4$ use $O(2^{m/4})$ periodic states and longer
cycles number $\le 4 M/m$), so the Hamming-ball preimage multiplicity of
the map from raw permutations to repaired cycles is at most
$2^{O(M\log m/m)}$. Setting $k = 2\lfloor m^{1/4} \rfloor$ yields
$\log_2 |\mathcal{F}_m| \ge M/2 - O(M\log m / m^{1/4})$.

*All-cut height floor via `L13619(a)(ii)`:* Every cycle in $\mathcal{F}_m$
has an $(M - O(M/m^{30}))$-arc of centered oscillation
$W = O(\sqrt{m\log m}) = o(d)$. Fix any circular cut and apply the
Hoeffding-sharpened two-sided divisibility engine of `L13619(a)(ii)` to
the full $M$-bit word starting at that cut (where $d = m + 6$,
$\lambda_d := \alpha d - a - 1/2 = 3/2 + \{\alpha d\} \in (3/2, 5/2)$,
and $\Lambda = \lambda_d M$). Set $s := \lfloor m^{3/4}\log_2 m \rfloor$
(so $W = o(s)$, $s = o(d)$, $1/s = o(1)$) and
$r_0 := \lfloor (1 - \varepsilon_m)\Lambda / d \rfloor$ with
$\varepsilon_m := (5 W + 3 s + 2\log_2(4 m))/d = O(m^{-1/4}\log m) = o(1)$.
Let $T \subset \{r_0, \dots, M - r_0\}$ be the set of indices $t$ whose
window $[t - r_0, t + r_0]$ lies inside the good arc and avoids the cut;
then $M - |T| \le 4 r_0 + O(M/m^{30}) = O(M/m)$, so
$\sum_{t \in T} \lambda_t \ge (1 - O(1/m))\Lambda$ and greedy
$\Lambda$-spacing yields $T_{\mathrm{sp}} \subset T$ of size
$n \ge (\sum_{t \in T} \lambda_t)/(s + 3) = (1 - O(1/s) - O(1/m))\Lambda/s$
with $n \le \Lambda/s < M$ (hence $\log_2 n < m < d$). For every
$t \in T$, $\delta_j^-, \delta_j^+ \le 2 W$ ($1 \le j \le r_0$) gives
$\Sigma_\delta \le 4 r_0 W$, so the right-hand side of `L13619(a)(ii)` is
$\Sigma_\delta + 2 r_0 s + r_0\log_2 n + r_0\log_2(4\ln(8 r_0)) + 1 \le r_0 d(1 + (4 W + 2 s + \log_2(4 m))/d) < n s$
for all large $m$. Thus `L13619(a)` yields
$H_0 + \Lambda > (a + \alpha d) r_0 + \phi_{r_0} - s = (2\alpha - o(1))\Lambda$,
giving
$$
H_0 > (2\alpha - 1 - o(1))\Lambda
    = (2\alpha - 1 - o(1))(3/2 + \{\alpha d\}) M
    \ge (3\alpha - 3/2 - o(1)) M
    = (3.254887502163... - o(1)) M
$$
at every circular cut.

*Separate table-free $\operatorname{poly}(m)$-time local rule for one
cycle:* On a complemented-register $T$-orbit, take the lexicographically
least frame with the longest alternating prefix (capped at $m$) and flip
the bit immediately after that prefix; the alternating prefix strictly
extends, yielding a parent tree of depth $\le m$ rooted at the orbit of
the two alternating words (along each path, one interval and its antipode
are overwritten by alternating bits). Call an orbit *rare* if some frame
has weight bias exceeding $3 A + 1$, and call an orbit *good* if its
entire parent path avoids rarity (every $V_A$-orbit is good). On the
complement, follow the original parent until hitting a rare orbit, then
clear a `1` in a minimum-weight frame (strictly decreasing the minimum
weight down to $0^m$ while remaining rare). Join the two trees at the
first entrance into the good set along the original parent path from
$0^m$, using the depth-parity conjugate label choice on the good tree.
Testing a conjugate switch label requires inspecting only the two
neighboring orbits, their depth-$\le m$ parent paths, and the unique
bridge, taking $\operatorname{poly}(m)$ time with no precomputed table.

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
For $0 \le j \le k$, put $W_{i j} := \sum_{v=0}^{j-1} w_{i+v}$ and
$u_j := \min_i W_{i j}$; in any interval of $j$ consecutive $p$-bit
integers, the count of ones at bit $s$ varies by at most $\min(j, 2^s)$,
so summing over $s < p$ yields $0 \le W_{i j} - u_j \le 6 k\ell_0$
uniformly in $j \le k$ for large $m$.

*Explicit additive carry decomposition:* Expanding $D^{s_* - |F_i|} K(F_i)$
by $K(U V) = D^{|V|} K(U) + 2^{E(U)} K(V)$, let $\Gamma_{i j}$ and
$e'_{i j}$ denote the combined length and exponent of the gaps
$G_i, \dots, G_{i + j - 1}$ preceding position $j$. Define the
row-independent basis integers ($0 \le j < k$, $0 \le w \le p$):
$$
B_{j, w, 1} := D^{(k - j - 1) L} 2^{j e_0 + q u_j} A_w, \qquad
B_{j, w, 2} := D^{(k - j - 1) L} 2^{j e_0 + q u_j} B_w, \qquad
B_{j, \mathrm{gap}} := D^{(k - j - 1) L} 2^{(j + 1) e_0 + q u_{j + 1}}.
$$
Then $D^{s_* - |F_i|} K(F_i) = \sum_{\nu = 1}^R c_{i, \nu} B_\nu$ holds
identically over $\mathbb{Z}$ with $R := k(2 p + 3)$ nonnegative integer
coordinates: at each $(j, w)$ with $w = w_{i + j}$,
$c_{i; j, w, 1} = D^{k G - \Gamma_{i j}} 2^{q(W_{i j} - u_j) + e'_{i j}}$ and
$c_{i; j, w, 2} = c_{i; j, w, 1} K(H_{i + j})$ (and $0$ for $w \ne w_{i + j}$),
and at the $j$-th gap,
$c_{i; j, \mathrm{gap}} = D^{k G - \Gamma_{i j} - |G_{i + j}|} 2^{q(W_{i, j + 1} - u_{j + 1}) + e'_{i j}} K(G_{i + j})$.
Because $d, k, G, m$ are polynomial in $m$ while $q$ grows exponentially,
every coordinate has bit length at most $8 q k\ell_0$ for large $m$.

Assigning each of the $n - k$ rows an independent integer digit
$0 \le x_i < 2^L$, the $R$-tuple of integer sums
$\bigl(\sum_i x_i c_{i, \nu}\bigr)_{\nu = 1}^R$ takes strictly fewer than
$2^{R(L + 8 q k\ell_0 + \lceil \log_2 n \rceil + 2)}$ values. Because
$k p = o(n)$ and $8 R q k\ell_0 \le 24\cdot 2^{-20} n L$, this count is
strictly smaller than $2^{(n - k) L}$ for large $m$. By pigeonhole, two
distinct digit vectors share the exact same $R$-tuple of coordinate sums;
their nonzero difference $c_i \in (-2^L, 2^L)$ satisfies
$\sum_i c_i D^{s_* - |F_i|} K(F_i) = \sum_\nu (\sum_i c_i c_{i, \nu}) B_\nu = 0$
identically in $\mathbb{Z}$, cancelling the carry sum completely. Since
$X_{i+1} > 2^L X_i$, $Z := \sum c_i X_i \ne 0$ and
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
$w \ge m/4 - O(1)$. On the heavy side, write $Z(g, b) := 0^g 1^b$,
$n := \lfloor (m - 76)/7 \rfloor$, and $P := m - 68 - 7 n$
($8 \le P \le 14$). The 6-tag root (in complemented heavy coordinates)
$Z(2, 2) Z(P, 1) Z(3, 1)[Z(2, 1) Z(1, 2) Z(2, 1)]^6 Z(1, 2) Z(1, 1)[Z(5, 2)]^n$
has 6 synchronized grandchild subtrees of size $\ge \frac{1}{2} m\cdot 4^n \gg m 2^{2 m/7}$
(parameterized by $\{x \in \{0, \dots, 4\}^n : \sum x_j \le \lfloor m/2 \rfloor - 33 - 2 n\}$
with blocks $Z(5 - x_j, 2 + x_j)$); any single bridge leaves at least 3
intact, and Part (a1) gives $H_0 \gg d m\, 2^{2 m/7}$.

---

## Proof of (c): killed-Laplacian birthday-scale TV law

A circular Euler tour rooted at $r$ is determined by its last-exit spanning
tree toward $r$ and first-edge choice at $r$. By row multilinearity, the
normalized tree weight is $\det((I - P)_{-r})$, whose inverse is
$G(u, v) = g(u, v) - g(r, v) - g(u, r) + g(r, r)$. Prescribing a simple
$\ell$-label path $x_0, \dots, x_n$ replaces row $P(x_i, \cdot)$ by
$2 P(x_i, \cdot) - \delta_{x_{i+1}}$ ($1 \le i < n$); the matrix determinant
lemma yields exact Radon–Nikodym density $\det A$.

Along an unconditioned fair-bit path, replace each $g(x_i, x_j)$ in $A$ by
its deterministic forward-shift part
$b(i, j) := 2^{-(j - i)}\mathbf{1}_{\{0 \le j - i < \ell\}}$, giving an
upper-triangular matrix $A^{(0)}$ with diagonal $1$ that differs from
$T := (I - S/2)^{-1}$ ($S$ the upper shift) by a strictly upper-triangular
matrix of absolute row sums $O(1/U)$. For every $(i, j)$, each omitted
overlap term at displacement $s \in \{0, \dots, \ell - 1\} \setminus \{j - i\}$
equals $2^{-s}$ times the indicator that two $(\ell - s)$-bit windows
agree, an event of probability $2^{-(\ell - s)}$ (even with self-overlap,
equality forms disjoint chains fixing $\ell - s$ bits); summing over $s$
gives expected absolute sum $\le \ell / U$ and $L^2$ norm
$\le \sum_{s=0}^{\ell-1} 2^{-s} 2^{-(\ell-s)/2} \le 4 / \sqrt{U}$ per
entry. Setting $H := T^{-1}(A - T)$ and noting that $T^{-1} = I - S/2$ is
bidiagonal (only diagonal and first superdiagonal entries, with
$\operatorname{tr}(T^{-1}(A^{(0)} - T)) = 0$), summing entrywise $L^2$
bounds over $1 \le i, j < n$ and entrywise $L^1$ bounds over the diagonal
and first superdiagonal yields
$\mathbb{E}\|H\|_F^2 = O(n^2/U)$ and
$\mathbb{E}|\operatorname{tr} H| = O(n\ell/U)$.
On $\{\|H\|_F < 1/2\}$, $(1 - \det A)_+ \le |\operatorname{tr} H| + 2\|H\|_F^2$;
adding the collision probability $\le \binom{n+1}{2}/U$ and Markov on
$\{\|H\|_F \ge 1/2\}$ proves $d_{\mathrm{TV}} = O((n^2 + n\ell)/U)$.
Paley–Zygmund on cross-matches between two disjoint fair-bit blocks shows
sharpness at $n \asymp \sqrt{M}$. When $N = o(\sqrt{M})$ contiguous
output bits are hidden, at most $N + m$ transition sources are hidden;
their $(m - 1)$-labels are distinct with probability $1 - o(1)$, so every
register label appears at least once on the visible prefix of length
$M - N$. One $\operatorname{poly}(M)$-time scan of the visible prefix
recovers the complete conjugate switch mask, after which simulating the
register reconstructs each hidden output bit in $O(m)$ time
($\operatorname{poly}(M)$ total time).

---

## Proof of (d): Ford 29 and Split 26 certificates

For Ford order 29 ($M = 536{,}870{,}912$, $d = 35$, $a = 53$), balanced
product-tree evaluation at starts $0$ and $M/2$ ($J = 46{,}137{,}344$,
cap $T = 2{,}415{,}919{,}168$, half-cycle weights $120{,}097{,}079$ and
$148{,}338{,}377$) certifies $\lfloor \log_2(R_F + 2) \rfloor = 2{,}415{,}919{,}167$
for both anchors (anchor exponents $2{,}463{,}138{,}102$ and
$2{,}468{,}602{,}964$; $R_F \bmod 10^9 + 7 \in \{194091859, 814629731\}$);
subtracting the exact half-cycle drift ceiling $543{,}930{,}057$
(from $((3^{35})^{65536}).\mathrm{bit\_length}() = 3{,}635{,}524$) yields
$H_0 > 1{,}871{,}989{,}110 > 1{,}610{,}612{,}736 = 3 M$ at every cut. For
Canonical Split order 26 ($M = 67{,}108{,}864$, $d = 32$, $a = 48$, side
lengths $28{,}354{,}132$ light and $38{,}754{,}732$ heavy), three disjoint
anchors of length $J = 7{,}689{,}559$ (cap $T = 369{,}098{,}816$) on each
side survive any single bridge and cut (floor bit-lengths
$369{,}098{,}815 / 369{,}098{,}815 / 369{,}098{,}814$ light and
$369{,}098{,}809 / 369{,}098{,}815 / 369{,}098{,}814$ heavy); subtracting
the exact `Fraction`-certified full-cycle drift ceiling $148{,}901{,}149$
gives $H_0 > 220{,}197{,}665$ (light) and $H_0 > 220{,}197{,}660$ (heavy),
both $> 201{,}326{,}592 = 3 M$. Complete self-contained C/`gmpy2`
product-tree replay code for both certificates is archived in
`evidence/main.py` (`--split26` and `--ford29`). $\blacksquare$
