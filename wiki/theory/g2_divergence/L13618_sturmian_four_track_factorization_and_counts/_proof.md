---
name: theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_proof
desc: |
  Proof of L13618: certified Sturmian cut separation, primitive
  (B_12, B_17) factorization, Diophantine congruence and backward 2-adic
  ultrametric induction showing self-loop necessity and automatic
  intermediate track validity, exhaustive 11,124 x 565,353 cluster
  classification, and exact 119-step vs 120-step word and bridge counts.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_proof

[[theory/g2_divergence/L13618_sturmian_four_track_factorization_and_counts/_index|..]]

***

## 1. Certified Sturmian enumeration and clause (a)

For any length $m \ge 1$, the clean list
$a_i(\phi) = \lfloor \phi + (i + 1)\alpha \rfloor - \lfloor \phi + i\alpha \rfloor$
($0 \le i < m$, $\alpha = \log_2 3$) changes value across
$\phi \in [0, 1)$ solely at the $m + 1$ distinct cut points
$\{-i\alpha \bmod 1 : 0 \le i \le m\}$, which partition $[0, 1)$ into
$m + 1$ open intervals on each of which $(a_0(\phi), \dots, a_{m-1}(\phi))$
is constant.

In [the evidence script](evidence/main.py), each cut point
$\{-i\alpha \bmod 1\}$ is computed in 40-digit (~133-bit) certified
`flint.arb` ball arithmetic, checking exactness of every floor ball and
strict ball separation $c_{j+1} > c_j$ for every adjacent sorted cut.
Evaluating every floor $\lfloor \phi_j + i\alpha \rfloor$ at each
interval midpoint $\phi_j = (c_j + c_{j+1})/2$ and checking exactness
recovers all $m + 1$ clean lists of length $m$ without floating-point
ambiguity.

Applying this certified enumeration at $m = 220$ ($221$ clean lists) and
$m = 330$ ($331$ clean lists) together with exact integer replay of the
track recurrence $2^{a_i} v_{i+1} = 3 v_i + t(v_i)$ directly establishes
all five facts of clause (a):

1. All $221$ clean lists of length $220$ contain the length-$55$
   phase-$0$ marker $(a_0(0), \dots, a_{54}(0))$.
2. Across all $331$ clean lists of length $330$, the sublists between
   successive marker ends are precisely $\mathrm{rb}_{53}$ (length $53$,
   advance sum $84$) and $\mathrm{rb}_{94}$ (length $94$, advance sum
   $149$).
3. Exact integer evaluation verifies that
   $x_{53} = 142518420527169830614274334 \equiv 6 \pmod 8$ on
   $\mathrm{rb}_{53}$ and
   $x_{94} = 1876894381148901367651929822455455704122724638 \equiv 6 \pmod 8$
   on $\mathrm{rb}_{94}$ carry offsets $(0, 78, 94, 126)$ in strict
   increasing order with maximum span $215$ to ends $y + (0, 78, 94, 126)$
   with $y \equiv 6 \pmod 8$, taking at least $2$ residues modulo $4$ at
   every position.
4. Joining the first six return blocks following the first marker on the
   phase-$0$ tape ($\mathrm{rb}_{53}^5 \mathrm{rb}_{94}$, $359$ steps)
   by exact Chinese Remainder Theorem lifting yields four tracks whose
   $4 \times 360 = 1{,}440$ odd parts $v_i / t(v_i)$ are pairwise
   distinct and stay within span $215$ at every step.

---

## 2. Primitive $(B_{12}, B_{17})$ factorization and exhaustive uniqueness (clause (b))

### Factorization and minimal starts

Direct string inspection verifies that with

$$B_{12} := (1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2) \qquad (\text{length } 12,\; \text{sum } 19,\; 3^{12} - 2^{19} = 7153),$$
$$B_{17} := (1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2) \qquad (\text{length } 17,\; \text{sum } 27,\; 2^{27} - 3^{17} = 5077565),$$

the two return blocks factor identically as
$\mathrm{rb}_{53} = B_{12}^3 B_{17}$ and
$\mathrm{rb}_{94} = B_{12}^2 B_{17} B_{12}^3 B_{17}$. Since every clean
tape is a two-sided concatenation of $\mathrm{rb}_{53}$ and
$\mathrm{rb}_{94}$ (by clause (a)), every clean tape is a concatenation
of $B_{12}$ and $B_{17}$. Direct integer track verification confirms
that $x_{12} = 2{,}167{,}070 \equiv 6 \pmod 8$ on $B_{12}$ and
$x_{17} = 626{,}262{,}302 \equiv 6 \pmod 8$ on $B_{17}$ carry
$(0, 78, 94, 126)$ in strict order within maximum span $215$ back to
$y \equiv 6 \pmod 8$ with offsets $(0, 78, 94, 126)$ and at least $2$
residues modulo $4$ at every step.

### Algebraic necessity and automatic intermediate track validity

Let $B = (a_0, \dots, a_{m-1})$ be any clean block of length $m$ and
advance sum $s = \sum_{j=0}^{m-1} a_j \ge 3$, with partial sums
$A_j = \sum_{i=0}^{j-1} a_i$. For any legal label word
$w = (b_0, \dots, b_m) \in \{0, 1, 2\}^{m+1}$ ($b_{j+1} < b_j + a_j$),
put $t_j := 2^{2 - b_j} \in \{1, 2, 4\}$ and

$$C(w) := \sum_{j=0}^{m-1} 3^{m - 1 - j} 2^{A_j} t_j.$$

Iterating the track relation $2^{a_j} v_{j+1} = 3 v_j + t_j$ gives the
exact endpoint equation

$$2^s v_m = 3^m v_0 + C(w). \tag{1}$$

Three consequences follow immediately:

1. **Residue-class determination:** From (1),
   $v_0 \equiv -3^{-m} C(w) \pmod{2^s}$ is uniquely determined by $w$.
   Since $s \ge 3$, $v_0 \bmod 8$ is fixed by $w$ and must satisfy
   $v_2(v_0) = 2 - b_0 \in \{0, 1, 2\}$ (which also forces the least
   positive representative $v_0 \ge 1$, so $x_0 = v_0 + k 2^s \ge 1$ for
   every $k \ge 0$). The choice of $k \in \{0, \dots, 7\}$ in
   $x_0 \equiv v_0 + k 2^s \pmod{8 \cdot 2^s}$ determines
   $y_0 = (3^m x_0 + C(w))/2^s \pmod 8$.
2. **Diophantine offset equation and self-loop necessity:** Suppose a
   cluster of tracks starts at $x_0 + d$ ($d \in D$, $0 \in D$, with
   word $w_d$) and ends at $y_0 + d$ with $y_0 \equiv x_0 \pmod 8$.
   Subtracting (1) for $w_0$ from (1) for $w_d$ gives

   $$C(w_d) - C(w_0) = (2^s - 3^m) d. \tag{2}$$

   Hence $C(w_d) \equiv C(w_0) \pmod{|3^m - 2^s|}$, the offset
   $d = (C(w_d) - C(w_0)) / (2^s - 3^m)$ is uniquely determined by
   $(w_0, w_d)$, and $y_d = y_0 + d \equiv x_0 + d \pmod 8$ fixes
   $v_2(y_d) = v_2(x_0 + d) \in \{0, 1, 2\}$, forcing $b_m(w_d) = b_0(w_d)$
   for every $d \in D$. Every track in a self-returning cluster therefore
   uses a **self-loop** legal word ($b_0 = b_m$).
3. **Automatic intermediate-step validity (backward 2-adic induction):**
   Conversely, suppose $w = (b_0, \dots, b_m)$ is any legal word and
   $x, y \in \mathbb{Z}_{\ge 1}$ satisfy $2^s y = 3^m x + C(w)$ with
   $v_2(y) = 2 - b_m$. Define $v_0 := x$ and
   $v_{j+1} := (3 v_j + t_j)/2^{a_j}$ for $0 \le j < m$. Forward
   induction from $2^s \mid 3^m x + C(w)$ shows every $v_j$ is a
   positive integer with $v_m = y$: specifically,
   $2^{s - A_j} v_m = 3^{m - j} v_j + \sum_{r=j}^{m-1} 3^{m - 1 - r} 2^{A_r - A_j} t_r$,
   so by induction $2^{a_j} \mid 3 v_j + t_j$. Backward induction from
   $j = m$ down to $0$ then shows $v_2(v_j) = 2 - b_j$ at every step:
   assuming $v_2(v_{j+1}) = 2 - b_{j+1}$, legality $b_{j+1} < b_j + a_j$
   gives $v_2(t_j) = 2 - b_j < a_j + (2 - b_{j+1}) = v_2(2^{a_j} v_{j+1})$,
   so by the ultrametric property in $\mathbb{Q}_2$,
   $v_2(v_j) = v_2(3 v_j) = v_2(2^{a_j} v_{j+1} - t_j) = v_2(t_j) = 2 - b_j$.
   Thus $t(v_j) = t_j \le 4$ and $2^{a_j} t(v_{j+1}) > t(v_j)$ hold
   automatically at every step $0 \le j < m$. Moreover, by backward
   2-adic induction, $C(w)$ uniquely determines the legal word $w$
   (since $v_2(C(w))$ fixes $t_0$ and hence $b_0$, and dividing out
   recovers $b_1, \dots, b_{m-1}$ inductively, with $b_m = b_0$).

Therefore, grouping all self-loop legal words of $B$ by
$C(w) \bmod |3^m - 2^s|$ and testing every anchor element $w_0$ in each
class together with all $8$ choices of $k \in \{0, \dots, 7\}$ (so no
sub-cluster can hide behind a smaller global minimum) exhaustively
classifies every self-returning offset cluster with $y_0 \equiv x_0 \pmod 8$
on $B$. Executing this exact enumeration in
[the evidence script](evidence/main.py) over all $11{,}124$ self-loop
legal words of $B_{12}$ and all $565{,}353$ self-loop legal words of
$B_{17}$ proves:

- $B_{12}$ admits self-returning clusters up to size $6$;
- $B_{17}$ admits self-returning clusters up to size $4$;
- intersecting the collections across all residues $x_0 \bmod 8$,
  $(x_0 \equiv 6 \pmod 8,\; \{0, 78, 94, 126\})$ with minimal starts
  $(x_{12}, x_{17}) = (2{,}167{,}070,\, 626{,}262{,}302)$ is the unique
  simultaneous self-returning offset cluster of size $\ge 4$ on
  $(B_{12}, B_{17})$.

---

## 3. Exact bridge counts and sites-vs-steps resolution (clause (c))

Using the certified Sturmian enumeration of Section 1, all $120$ clean
lists of length $119$ ($120$ label sites $b_0, \dots, b_{119}$) and all
$121$ clean lists of length $120$ ($121$ label sites $b_0, \dots, b_{120}$)
are generated exactly. For each clean list $r = (a_0, \dots, a_{m-1})$,
exact arbitrary-precision integer dynamic programming propagates the
$3$-vector of word counts under the transition rule $b_{i+1} < b_i + a_i$
from initial vector $(1, 1, 1)$ (free $b_0$), $(0, 1, 0)$ (bridges with
$b_0 = b_m = 1$), and each basis vector $e_{b_0}$ (fixed $b_0 \in \{0, 1, 2\}$).

The exact integer counts certified in
[the evidence script](evidence/main.py) establish:

- **Bridges ($m = 120$, $b_0 = b_{120} = 1$):**
  $\min = 12{,}527{,}248{,}470{,}280{,}220{,}602{,}622{,}019{,}860{,}835{,}545{,}288{,}547 = 2^{133.202193\dots} > 2^{133}$
  and
  $\max = 23{,}639{,}196{,}005{,}814{,}174{,}198{,}989{,}492{,}844{,}045{,}843{,}174{,}288 = 2^{134.118304\dots}$.
- **Words on $120$ sites ($m = 119$, free $b_0$) and $120$ advances with
  fixed $b_0$:** Both have the identical exact maximum
  $2^{135.491149\dots} < 2^{136}$ (since fixing $b_0 = 2$ and allowing
  an initial advance $2$ transitions identically to free $b_1 \in \{0, 1, 2\}$
  on the remaining $119$ steps). This confirms
  $\delta_w = 136/(120\alpha)$, $\delta_b = 133/(120\alpha)$,
  $\gamma_1 = \frac{1}{4} - \frac{\delta_w}{8} = 0.1606182849\dots$, and
  $\gamma_2 = \frac{47}{72}\delta_b - \frac{1}{4} = 0.2064747557\dots > \gamma_1$.
- **Words on $121$ sites ($m = 120$, free $b_0$):** Every one of the
  $121$ clean lists has word count in
  $[2^{136.224950\dots}, 2^{136.788045\dots}]$, strictly above $2^{136}$.
  $\blacksquare$
