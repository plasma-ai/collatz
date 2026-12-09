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
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_proof

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_index|..]]

***

## Setup

At depth $d \ge 8$, set $q := d - 6$, $M := 2^q$, $\alpha := \log_2 3$,
$a := \lfloor \alpha d \rfloor - 2$, $R := 3^d$, $u := R - 2^d$,
$E := (a + 1/2) M$, $E(P) := a |P| + \mathrm{wt}(P)$, and
$v(P) := -u\sum_{j < |P|} R^{-j - 1} 2^{E(P_{< j})}$, satisfying
$v(A B) = v(A) + 2^{E(A)} R^{-|A|} v(B)$. Fixing the sign of $u$ to $+u$
and allowing $Y_0 \in \mathbb{Z} \setminus \{0\}$ with
$2^{a + b_j} Y_{j+1} = R Y_j + u$ normalizes the sign-flip symmetry
$(+u, Y) \sim (-u, -Y)$ uniquely: $Y_0 > 0$ corresponds to positive $+u$
followers $X_0 = Y_0$, while $Y_0 < 0$ corresponds to positive $-u$
followers $X_0 = -Y_0$ obeying $2^{a + b_j} X_{j+1} = R X_j - u$, unifying
both signs in the single signed interval $|Y_0| + 2 \le 2^{H_0}$.

---

## Proof of (a): depth-15 exclusions and locked-Ford onset ($3 \le q \le 9$)

- **Part (a1) (Unrestricted $H_0 > 1350$):** A signed head with
  $|Y_0| + 2 \le 2^{1350}$ following 67 bits plus $2^{21}$ divisibility of
  the next numerator forces a circular match in $v(A B)$ at modulus
  $2^{E(A) + E(B) + 21}$ ($A$ of length $32$, $B$ of length $32$, plus a
  3-bit secondary tail). Split $A = A_1 A_2$ and $B = B_1 B_2$ into four
  16-bit blocks ($2^{16}$ each). Precompute 64-bit top projections of
  $-v(A_1), -R^{-16} v(A_2)$ shifted to precision $E(A) + 704$ and of
  $R^{-32} v(B_1), R^{-48} v(B_2)$ shifted to precision $704$ (splitting
  right pairs with $\mathrm{wt}(B_1) + \mathrm{wt}(B_2) \le 10$ by one
  extra bit so every right record supplies $\ge 704$ bits of precision
  including the forced next-$2^{21}$ term, giving
  $2^{32} + \sum_{j=0}^{10}\binom{32}{j} = 4{,}402{,}561{,}509$ right
  records against $2^{32} = 4{,}294{,}967{,}296$ left records). Partition
  the 64-bit circle into $4{,}096$ buckets of width $\mathrm{SP} = 2^{52}$
  with circular boundary halo $\mathrm{HALO} = 2^{39}$ on the left stream
  (covering physical radius $2^{38 - \mathrm{wt}(A)}$ plus rounding and
  bucket-relative quantization $\le 1{,}179{,}653$). Streaming sorted rows
  through all $4{,}096$ buckets retains `59,010,808` primary pairs, and
  evaluating the exact 741-bit secondary residual over all $8$ three-bit
  extensions $T \in \{0, 1\}^3$ (plus next-$2^{21}$ guard) with circular
  threshold $|\Delta| \le 6$ (covering physical radius $\le 2$ plus four
  projection floors) returns `0` hits (full C/`ctypes` replay archived in
  `evidence/main.py --replay-d15-1350`).
- **Part (a2) (43-bit continuation-qualified uniqueness & $< 2^{-204}$):**
  Consider two distinct cheap signed heads ($|Y_0| + 2 \le 2^{1536}$, under
  the fixed-$u$ normalization) sharing a 43-bit prefix $P$ and each
  admitting a valid continuation through $\ge 35$ further steps plus the
  next $2^{21}$ divisibility (in particular, any full 512-bit word).
  (Note that without a continuation past bit 43, a bare 43-bit prefix can
  admit multiple cheap heads, e.g. $r$ and $r + 2^{904}$ on $0^{43}$.)
  Because $v(P U) = v(P) + 2^{E(P)} R^{-43} v(U)$, their aligned suffix
  residues mod $2^{682}$ lie within $2^{1537 - 21\cdot 43} = 2^{634}$ on
  the residue circle. Taking 31 suffix bits (extended by 1 bit when weight
  $< 10$) plus 21 forced next-numerator bits streams all
  $2^{31} + \sum_{w=0}^{9}\binom{31}{w} = 2{,}179{,}104{,}672$ leaves
  through 8,192 circular buckets (width $2^{51}$, halo $327{,}684$),
  retaining `84,459` packed pairs; exact mod-$2^{682}$ filtering retains
  `16,236` pairs, and extending each side by 3 further bits (34–35 suffix
  bits plus the next $2^{21}$ guard, modulus $2^{745}$) leaves `0` pairs
  (while two distinct heads sharing the same 31/32-bit leaf already agree
  mod $2^{E(P) + 682}$, strictly wider than the signed interval of length
  $2^{1537}$). Since a signed head forces all nonterminal bits by
  $2$-adic valuation (leaving $\le 2$ terminal choices for unrestricted
  words and $1$ balanced choice for a de Bruijn cycle), at most $2^{44}$
  unrestricted 512-bit words are cheap at a designated cut; conditioning
  on distinct 9-windows in the first 18 bits and applying exact 2nd-order
  Bonferroni via binary Gaussian elimination (verified live in
  `evidence/main.py`) gives
  $\le 5{,}295{,}144{,}788{,}736 < 2^{-204}\cdot 2^{247}$ cheap order-9
  cycles.
- **Part (a3) ($> 2^{195}$ order-9 family & locked-Ford onset $3 \le q \le 9$):**
  From Ford(9) rotation 426, 256 distinct Euler reorderings of the first 68
  edges (keeping the first 9-edge fixed) followed by the final 20 edges of
  the 96-bit (`88`-edge) lock produce 256 disjoint completion families
  (verified live in `evidence/main.py`), each with exact Bareiss
  outgoing-Laplacian cofactor
  `202,289,411,394,297,329,303,301,807,583,840,812,237,673,564,128,235,487,232`;
  multiplying by 256 gives the exact count $> 2^{195}$. Cuts $\ge 42$ bits
  before the 74-bit protected block ($E(B) = 1606$) have projected gap
  $> 256$ (floor `1537`), $< 42$ bits use the 96-bit lock (floor `1958`),
  and all `135,268,381` inside-cut 49-bit prefixes (`10,297` intervals)
  screen to `0` hits (`--replay-d15-1536`). For $3 \le q \le 8$, locking
  the first $t$ bits of left-rotated Ford($q$) with parameters
  $(q, \mathrm{rot}, n, t)$ equal to $(3, 7, 3, 5)$, $(4, 11, 6, 10)$,
  $(5, 26, 11, 17)$, $(6, 0, 16, 27)$, $(7, 0, 32, 53)$, and
  $(8, 0, 55, 92)$ yields exact Bareiss completion counts
  `2, 4, 40, 1088, 25141248, 5399141952589398016` (all $\ge 2^{M/100}$)
  and every-cut both-sign floors `27, 55, 106, 205, 387, 772` (all $> 3 M$,
  all verified live in `evidence/main.py`).
- **Parts (a4)–(a5) (36-bit slice & 49-bit structured screens):** For
  $P = A B$ ($|A| = |B| = 18$), the modular key
  $2^{25} + 4 \le z(P) < 2^{49} - (2^{25} + 4)$ selects `2,098,390`
  prefixes (`277,229` of weight 18, covering $> 2^{497}$ 512-bit words);
  testing all `62` near pairs among `8,388,685` right keys yields `0`
  heads. Splitting 49-bit prefixes into `13, 12, 12, 12` against the
  `67,093,588` deduplicated 26-bit suffix keys (6 floors + 22-unit radius)
  returns `0` hits across all four structured families (`--replay-d15-1536`);
  adjacent differences reduce order-$\le r$ affine recurrences to
  homogeneous ones with 2 initial-bit choices, yielding
  $2\sum_{j=0}^{15} a_j = 1{,}431{,}655{,}766$ distinct prefixes
  ($a_0 = 1, a_j = 4^j/2$ for $j \ge 1$).

---

## Proof of (b): complexity-free arithmetic-additivity encoders

### Core property: exact modular-carry additivity and Conditional Arithmetic Selection Lemma

**Arithmetic Selection Lemma (conditional on supplied guards).** Suppose a
circular order-$q$ binary de Bruijn cycle is decomposed into $r$ disjoint
fixed-edge-set guard intervals (leaving all non-guard edges fixed), each
guard having $K = M^7$ distinct Euler-trail choices with identical
endpoints, length, and Hamming weight, such that for every circular cut
there is a complete non-bisected target guard starting within $O(L)$ steps
of the end of the cycle and followed by enough fixed-length steps to
contribute at least $\lceil \log_2(32 K^2) \rceil$ exponent bits. Then a
deterministic $\operatorname{poly}(M)$-time algorithm selects one choice
per guard so that at every cut, for both signs and simultaneously for all
odd $R, u \le M^2$ and $1 \le a \le 2 q$,
$H_0 \ge E - O(q L + \log K)$.

*Proof of lemma.* At any cut, condition on the at most one guard bisected
by the cut. Reordering an Euler trail on a fixed edge multiset preserves
both length and Hamming weight, so every non-bisected guard contributes an
independent additive summand to $v(W) \bmod 2^E$ — every mixed second
difference in two non-bisected guards vanishes identically. With
$D := E - E(P) = O(q L)$ ($P$ the prefix before the target guard), two
distinct guard words first differ at a nonterminal position $j$ (equal
total weight), giving exact valuation $E(G_{< j}) + a$ and pairwise
target-offset differences of order $\ge 32 K^2$ on the $2^{-D}$ circle.
With $\eta := 1/(16 K^2)$, a uniform multiplier $0 \le h < 2^D$ sends each
pair difference within $\eta$ of $0$ with probability
$\le 2\eta + 1/(32 K^2)$, making expected close pairs $< 1$; fixing $h$'s
bits low-to-high by exact coset counting finds a separating $h$
deterministically in $\operatorname{poly}(M)$ time. Multiplying each
cut/parameter residue by its $h$ and rounding independent summands
downward on a $\operatorname{poly}(M)$-size dyadic grid (total rounding
error $< \eta/8$) leaves at most $1$ of the $K$ target choices within
$\eta/4$ of $0$ for any assignment of the other guards. Since there are
$< K$ total cut-and-parameter events, exact cyclic-grid histogram
convolution computes conditional expectations in $\operatorname{poly}(M)$
time ($O(r\log K)$-bit integer counts, averaging separately over any
bisected guard); fixing guards sequentially without increasing expectation
ends at $0$ bad events, certifying $H_0 \ge E - O(q L + \log K)$.

### Parts (b1)–(b3): support-survival, guard-spacing, and fixed-support proofs

- *(b1) Variable edge partitions (extendible-prefix & support-survival count):*
  First we bound the number of length-$(M - L)$ prefixes extendible to a
  circular order-$q$ binary de Bruijn cycle by
  $2^{M/2 - c L^2/M + O(q)}$: any $(q - 1)$-bit label visited twice in the
  omitted length-$L$ tail is absent from the prefix, cutting free
  first-visit switch bits from $U = M/2$ to $\le U - t$. In a fair
  bitstream of $N_0 = L - O(q)$ starts, let $D_j$ be $N_0$ minus the number
  of distinct $j$-windows; predicting a previously seen successor after
  each repeat gives
  $\Pr(D_j \ge u, D_{j+1} < v) \le \Pr(\mathrm{Bin}(u, 1/2) < v)$.
  Starting at $j_0 = \lfloor \log_2(N_0/2) \rfloor$ ($D_{j_0} \ge N_0/2$)
  and stepping thresholds $T_h = m_h - \frac{1}{2} m_h^{3/4} m_H^{1/4}$
  ($m_h = (N_0/2) 2^{-h}$, $H = q - 1 - j_0$, $m_H = \Theta(L^2/M)$) bounds
  each step failure by $e^{-c m_H}$, proving
  $\Pr(\text{tail has } < c' L^2/M \text{ repeated labels}) \le 2^{O(q)} e^{-c'' L^2/M}$.
  Comparing uniform binary switches to fair bits costs $\le 2^t$ on
  $s \le t$ repeats and $\le M^2$ for cycle conditioning, giving at most
  $2^{M/2 - c L^2/M + O(q)}$ extendible length-$(M - L)$ exteriors.

  Now root every order-$q$ cycle at its unique $0^q$ edge, reserve that
  edge, and cut the remaining edges at fixed positions into $r = \Theta(M/L)$
  intervals of length in $[L, 2 L]$ with $L := C\sqrt{q M}$. A seed
  specifies each ordered edge support, its endpoints, and a complete group
  of $K = M^7$ consecutive lexicographic Euler-trail ranks (computed in
  $\operatorname{poly}(M)$ time by directed matrix-tree completion counts)
  on supports having $\ge 2 r K$ trails. For any fixed interval, the number
  of rooted cycles whose interval has $< 2 r K$ trails is bounded by
  $2 r K \cdot \operatorname{poly}(M)$ times the number of possible
  exteriors, hence at most $2 r K \cdot 2^{M/2 - c L^2/M + O(q)}$; taking
  $C$ large enough and summing over all $r$ intervals leaves a positive
  constant fraction of all $2^{M/2 - q}$ rooted cycles rich on every
  interval. Conditional on a rich edge partition, dropping the last
  incomplete rank group in each interval retains a fraction
  $\ge (1 - 1/(2 r))^r \ge 1/2$, and each seed accounts for exactly $K^r$
  retained cycles, giving at least
  $2^{M/2 - q - O(1) - r\log_2 K} = 2^{M/2 - O(\sqrt{q M})}$ admissible
  seeds. The output recovers its supports and rank groups from the unique
  $0^q$ root (injectivity), and applying the Arithmetic Selection Lemma
  with the penultimate complete interval before each cut yields
  $H_0 \ge E - O(q^{3/2}\sqrt{M})$.

- *(b2) Fixed Cartesian product (component-count & guard-spacing lemma):*
  Put $k := \lceil 4\log_2 q \rceil$. Reserve the PCR necklaces with
  $\le k$ zeros as a connected backbone of $B = 2^{O(\log^2 q)}$ edges, and
  color each remaining necklace by its lexicographically minimum cyclic
  $k$-bit substring. Each connected color component has at most
  $q 2^{q - k} \le M / q^3$ edges and touches the backbone: fixing one
  occurrence of its minimum $k$-substring and flipping exterior zeros to
  ones preserves the minimum while joining necklaces at common vertices,
  so all components attach to a fixed backbone circuit at fixed vertices
  (fixing their positions and lengths). Only $O(k M / q + B)$ branching
  vertices are lost between components: a single bit-flip that raises the
  minimum must hit every occurrence of that minimum (probability $\le k/q$
  by rotation symmetry; reversing the flip bounds decreases), and backbone
  incidences cost $O(B)$.

  For any assignment of binary transition pairings on the remaining
  degree-$2$ vertices, every circuit of length $\ge q/2$ consumes $\ge q/2$
  edges while shorter circuits draw from $\sum_{j < q/2} 2^j$ periodic
  edges, so there are $O(M/q)$ circuits total. Splicing each connected
  component into a single Euler circuit changes $O(M/q)$ pairings, whose
  Hamming ball has size $2^{O(M\log q/q)}$, leaving
  $\ge 2^{M/2 - O(M\log q/q)}$ Euler-tour choices across the product.
  Applying the same circuit-repair bound exclusively to *poor* components
  (those with $< K = M^7$ Euler tours) bounds their total degree-$2$
  vertices by $O(M\log q/q) + O(B\log K)$ (since at most $2 B$ components
  attach to the backbone) and their degree-$1$ incidences by the
  $O(k M/q + B)$ boundary count, so all poor components together occupy
  only $O(M\log q/q)$ edges. Picking $r = \Theta(q/\log q)$ rich guard
  components near equally spaced positions (rounding forward over poor
  components) therefore guarantees maximum cyclic gap $O(M\log q/q)$ while
  occupying only $O(r M / q^3) = o(M)$ edges. Leaving every unselected core
  tour free retains $2^{M/2 - o(M)}$ independent inputs (ordinally
  bitstring-indexable via exact matrix-tree completion ranks), and the
  Arithmetic Selection Lemma gives $H_0 \ge E - O(M\log q)$.

- *(b3) Fixed-support obstruction:* On a fixed $m$-edge Eulerian support
  with $F$ binary branching vertices, the stationary uniform-edge walk has
  entropy rate $2 F / m$ while its $q$-window entropy is $\log_2 m$, so
  the entropy chain rule yields $2 q F / m \le \log_2 m$. Summing over
  supports of size $M^{1/2 + o(1)}$ caps total choice bits at
  $M/4 + o(M)$.

---

## Proof of (c): cyclotomic wrap obstruction and general-depth feedback exclusion

### Part (c1): cyclotomic divisibility

Equal-length rows dividing $M = 2^q$ with $k \ge 2$ force $k = 2^r$
($r \ge 1$). For equal-weight rows, the first differing nonterminal bit
creates a unique lowest $2$-adic valuation in the carry difference (and
total weight fixes the terminal bit), so the row carry determines the row
uniquely. Under the hypothesis that the combined cyclic word does not have
half-turn period $M/2$ (automatic for any circular order-$q$ binary de
Bruijn cycle), row-carry injectivity implies that the cyclic row-carry
vector cannot have period $k/2$. If $\Phi_k(S) = S^{k/2} + 1$ did not
divide $P(S)$, then $\gcd(P(S), S^k - 1)$ would divide $S^{k/2} - 1$,
forcing period $k/2$, contradiction. Hence $P(S) \bmod (S^k - 1)$ pairs
antipodal offsets separated by $k/2$ rows, losing $\ge M/2$ of the cycle.
(Without excluding half-turn period, e.g. $k = 2$ with identical rows
`01, 01`, the carry vector $(c, c)$ is annihilated by $S - 1$, which is
coprime to $\Phi_2(S) = S + 1$.)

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
