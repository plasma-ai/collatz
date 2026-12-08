---
name: theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_proof
desc: |
  Complete zero-import proof of L13730: depth-15 four-block streaming join
  (H_0 > 1350), 43-bit signed-head uniqueness and 2nd-order Bonferroni
  bound (< 2^(-204)), 256-trail Bareiss family (> 2^195), 36-bit slice and
  structured 49-bit screens, arithmetic-additivity poly-time encoders
  (E - O(q^(3/2) sqrt(M)) and E - O(M log q)), cyclotomic wrap obstruction,
  and general-depth d >= 8 feedback-polynomial exclusion.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_proof

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_index|..]]

***

## Setup

At depth $d \ge 8$, set $q := d - 6$, $M := 2^q$, $\alpha := \log_2 3$,
$a := \lfloor \alpha d \rfloor - 2$, $R := 3^d$, $u := R - 2^d$,
$E := (a + 1/2) M$, $E(P) := a |P| + \mathrm{wt}(P)$, and
$v(P) := -u\sum_{j < |P|} R^{-j - 1} 2^{E(P_{< j})}$, satisfying
$v(A B) = v(A) + 2^{E(A)} R^{-|A|} v(B)$. Reflection $Y = \pm X$ unifies
both signs $+u$ and $-u$ in the single signed interval
$|Y_0| + 2 \le 2^{H_0}$.

---

## Proof of (a): depth-15 exclusions and all-$q \ge 3$ onset

- **Part (a1) (Unrestricted $H_0 > 1350$):** A signed head with
  $|Y_0| + 2 \le 2^{1350}$ following 67 bits plus $2^{21}$ divisibility of
  the next numerator forces a circular match in $v(A B)$. Streaming four
  16-bit blocks through 4,096 circular buckets (`4,294,967,296` left
  $\times$ `4,402,561,509` right records) at 704-bit packed precision yields
  `59,010,808` primary pairs, and exact 741-bit secondary checking returns
  `0` hits.
- **Part (a2) (43-bit uniqueness & $< 2^{-204}$):** Two cheap signed heads
  ($H_0 \le 1536$) sharing a 43-bit prefix $P$ place their aligned suffix
  residues mod $2^{682}$ within $2^{1537 - 21\cdot 43} = 2^{634}$. Taking
  31 suffix bits (32 when weight $< 10$) plus 21 forced next-numerator bits
  streams all `2,179,104,672` leaves to `84,459` packed pairs, `16,236`
  exact mod-$2^{682}$ pairs, and `0` pairs after 3-bit extension mod
  $2^{745}$. Since a signed head forces all nonterminal bits (leaving
  $\le 2$ terminal unrestricted choices and $1$ balanced de Bruijn choice),
  at most $2^{44}$ unrestricted words are cheap; conditioning on distinct
  9-windows in the first 18 bits and applying exact 2nd-order Bonferroni
  gives $\le 5{,}295{,}144{,}788{,}736 < 2^{-204}\cdot 2^{247}$ cheap
  order-9 cycles.
- **Part (a3) ($> 2^{195}$ order-9 family & all-$q \ge 3$ onset):** From
  Ford(9) rotation 426, 256 distinct Euler reorderings of the first 68 edges
  followed by the final 20 edges of the 96-bit lock produce 256 disjoint
  completion families, each with exact Bareiss outgoing-Laplacian cofactor
  `202,289,411,394,297,329,303,301,807,583,840,812,237,673,564,128,235,487,232`;
  multiplying by 256 gives the exact count $> 2^{195}$. Cuts $\ge 42$ bits
  before the 74-bit protected block ($E(B) = 1606$) have projected gap
  $> 256$ (floor `1537`), $< 42$ bits use the 96-bit lock (floor `1958`),
  and all `135,268,381` inside-cut 49-bit prefixes screen to `0` hits. For
  $q = 3..8$, locking the first $t$ bits of rotated Ford($q$) gives exact
  Bareiss counts `2, 4, 40, 1088, 25141248, 5399141952589398016`
  (all $\ge 2^{M/100}$) with every-cut floors $> 3 M$.
- **Parts (a4)–(a5) (36-bit slice & 49-bit structured screens):** For
  $P = A B$ ($|A| = |B| = 18$), the modular key
  $2^{25} + 4 \le z(P) < 2^{49} - (2^{25} + 4)$ selects `2,098,390`
  prefixes (`277,229` of weight 18, covering $> 2^{497}$ 512-bit words);
  testing all `62` near pairs among `8,388,685` right keys yields `0`
  heads. Splitting 49-bit prefixes into `13, 12, 12, 12` against the
  `67,093,588` deduplicated 26-bit suffix keys returns `0` hits across all
  four structured families; adjacent differences reduce order-$\le r$
  affine recurrences to homogeneous ones with 2 initial-bit choices,
  yielding $2\sum_{j=0}^{15} a_j = 1{,}431{,}655{,}766$ distinct prefixes
  ($a_0 = 1, a_j = 4^j/2$ for $j \ge 1$).

---

## Proof of (b): complexity-free arithmetic-additivity encoders

### Core property: exact modular-carry additivity and Arithmetic Selection Lemma

At any cut, condition on the at most one guard bisected by the cut.
Reordering an Euler trail on a fixed edge multiset preserves both length
and Hamming weight, so every non-bisected guard contributes an independent
additive summand to $v(W) \bmod 2^E$ — every mixed second difference in two
non-bisected guards vanishes identically. With $K = M^7$ trail choices per
guard and $D := E - E(P) = O(q L)$ before the target guard, two distinct
guard words first differ at a nonterminal position $j$ (equal total weight),
giving exact valuation $E(G_{< j}) + a$ and pairwise target-offset
differences of order $\ge 32 K^2$ on the $2^{-D}$ circle.

With $\eta := 1/(16 K^2)$, a uniform multiplier $0 \le h < 2^D$ sends each
pair difference within $\eta$ of $0$ with probability $\le 2\eta + 1/(32 K^2)$,
making expected close pairs $< 1$; fixing $h$'s bits low-to-high by exact
coset counting finds a separating $h$ deterministically in $\operatorname{poly}(M)$
time. Multiplying each cut/parameter residue by its $h$ and rounding
independent summands downward on a $\operatorname{poly}(M)$-size dyadic
grid leaves at most $1$ of the $K$ target choices within $\eta/4$ of $0$
for any assignment of the other guards. Since there are $< K$ total
cut-and-parameter events, exact cyclic-grid histogram convolution computes
conditional expectations in $\operatorname{poly}(M)$ time; fixing guards
sequentially without increasing expectation ends at $0$ bad events,
certifying $H_0 \ge E - O(q L + \log K)$.

### Parts (b1)–(b3)

- *(b1) Variable edge partitions:* Root at the unique $0^q$ edge and split
  remaining edges into intervals of length in $[L, 2 L]$ ($L = C\sqrt{q M}$).
  Each seed specifies ordered edge supports, endpoints, and a complete
  group of $K = M^7$ consecutive lexicographic Euler-trail ranks (computed
  in $\operatorname{poly}(M)$ time by directed matrix-tree completion
  counts). Retaining rich supports gives $\ge 2^{M/2 - O(\sqrt{q M})}$
  seeds, and the Arithmetic Selection Lemma on the penultimate complete
  interval before each cut gives $H_0 \ge E - O(q^{3/2}\sqrt{M})$.
- *(b2) Fixed Cartesian product:* With $k := \lceil 4\log_2 q \rceil$,
  reserve PCR necklaces with $\le k$ zeros as a connected backbone of
  $B = 2^{O(\log^2 q)}$ edges and color remaining necklaces by their
  minimum cyclic $k$-bit substring. Each color component has
  $\le q 2^{q - k} \le M/q^3$ edges and touches the backbone; repairing
  components to single circuits costs $O(M/q)$ pairings, leaving
  $2^{M/2 - o(M)}$ independent core tours. Placing $r = \Theta(q/\log q)$
  rich guard components at spacing $O(M\log q / q)$ gives
  $H_0 \ge E - O(M\log q)$ by the Arithmetic Selection Lemma.
- *(b3) Fixed-support obstruction:* On a fixed $m$-edge Eulerian support
  with $F$ binary branching vertices, the stationary uniform-edge walk has
  entropy rate $2 F / m$ while its $q$-window entropy is $\log_2 m$, so
  the entropy chain rule yields $2 q F / m \le \log_2 m$. Summing over
  supports of size $M^{1/2 + o(1)}$ caps total choice bits at
  $M/4 + o(M)$.

---

## Proof of (c): cyclotomic wrap obstruction and general-depth feedback exclusion

### Part (c1): cyclotomic divisibility

Equal-length rows dividing $M = 2^q$ force $k = 2^r$. For equal-weight
rows, the first differing nonterminal bit creates a unique lowest $2$-adic
valuation in the carry difference (and total weight fixes the terminal bit),
so the row carry determines the row uniquely. Thus the cyclic row-carry
vector cannot have period $k/2$. If $\Phi_k(S) = S^{k/2} + 1$ did not
divide $P(S)$, then $\gcd(P(S), S^k - 1)$ would divide $S^{k/2} - 1$,
forcing period $k/2$, contradiction. Hence $P(S) \bmod (S^k - 1)$ pairs
antipodal offsets separated by $k/2$ rows, losing $\ge M/2$ of the cycle.

### Part (c2): general-depth $d \ge 8$ arbitrary-word feedback exclusion

Put $h := \log_2 R = \alpha d$. For any depth $d \ge 8$ and any binary
word $b$ of length $M = 2^{d - 6}$ with period $p < M$, subtracting the
two length-$(M - p)$ plateau recurrences starting at $0$ and $p$ cancels
the identical carry block and yields $2^{E(b_{p : M})} \mid (Y_p - Y_0)$,
where $|Y_p| > |Y_0|$ by monotone plateau growth (for both signs $+u$ and
$-u$; note $|Y_0| = 1$ cannot take a $-u$ step since $v_2(R - u) = d < a$).
Meanwhile $|Y_p| + 2 \le (|Y_0| + 2) 2^{h p - E(b_{0 : p})}$, forcing
$2^{E(b_{p : M})} \le |Y_p - Y_0| < (|Y_0| + 2) 2^{h p - E(b_{0 : p})}$,
i.e. $H_0 > E(b) - h p$.

When $p \le M/2$, $E(b) - h p \ge (a - h/2) M$. Since
$a = \lfloor \alpha d \rfloor - 2 > \alpha d - 3$, we have
$a - h/2 > \alpha d / 2 - 3 > 3$ for every $d \ge 8$ (because
$4\alpha = 6.3398500028... > 6$, and at $d = 8$ directly
$a = 10$, $a - 4\alpha = 3.660149... > 3$). For an invertible degree-$q$
homogeneous feedback polynomial $F = \prod f_i^{e_i}$ over $\mathbb{F}_2$
($\sum e_i r_i = q, r_i = \deg f_i$), every state's shift period divides
$2^{\lceil \log_2 \max e_i \rceil}\operatorname{lcm}_i(2^{r_i} - 1)$:

- If $\max e_i \ge 2$, then $\sum r_i(e_i - 1) \ge \lceil \log_2 \max e_i \rceil + 1$
  whenever all $r_i \ge 2$ (and any linear factor $r_i = 1$ has $2^1 - 1 = 1$,
  supplying the spare bit directly), giving $p \le 2^{q - 1} = M/2$.
- If $F$ is squarefree and some $f_i$ is nonprimitive, its odd order
  divides $(2^{r_i} - 1)/m$ ($m \ge 3$), giving $p < 2^q / 3 < M/2$.
- If $F$ is squarefree and $g := \gcd(r_i, r_j) > 1$, then
  $2^g - 1 \ge 3 \mid \gcd(2^{r_i} - 1, 2^{r_j} - 1)$, giving
  $p \le 2^q / 3 < M/2$.

Finally, any affine recurrence with $F(1) = 1$ shifts by $(1, \dots, 1)$
into the homogeneous recurrence $F$, preserving every period. $\blacksquare$
