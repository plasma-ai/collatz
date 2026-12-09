---
name: theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion
desc: |
  Zero-import depth-15 plateau exclusions (unrestricted H_0 > 1350 across
  all 2^512 words for both signs, 43-bit continuation-qualified signed-head
  uniqueness giving < 2^(-204) cheap order-9 de Bruijn fraction, > 2^195
  certified order-9 cycles and > 2^497 36-bit slice at full H_0 > 1536,
  > 2.1B structured presentations), locked-Ford 2^(M/100) onset for
  3 <= q <= 9, complexity-free arithmetic-additivity poly-time encoders
  (E - O(q^(3/2) sqrt(M)) and E - O(M log q)), cyclotomic wrap obstruction
  (k >= 2, no half-turn period), and general-depth d >= 8 arbitrary-word
  feedback-polynomial exclusion on three structural classes.
tags: []
sources: []
id: L13730
statement: |
  At depth d >= 8, put q = d - 6, M = 2^q, alpha = log_2 3,
  a = floor(alpha d) - 2, R = 3^d, u = R - 2^d, E = (a + 1/2) M,
  E(P) = a |P| + wt(P), and H_0 = log_2(|Y_0| + 2) for signed plateau
  followers 2^(a + b_j) Y_(j+1) = R Y_j + u with Y_0 in Z \ {0}, using the
  fixed-u sign normalization (+u with Y_0 > 0 encodes positive +u followers
  X_0 = Y_0, and +u with Y_0 < 0 encodes positive -u followers X_0 = -Y_0
  obeying 2^(a + b_j) X_(j+1) = R X_j - u, modding out (+u, Y) ~ (-u, -Y)).
  (a) DEPTH-15 UNRESTRICTED, UNIQUENESS, FAMILY, SLICE, AND STRUCTURED
  EXCLUSIONS (d = 15, q = 9, M = 512, a = 21, 3 M = 1536, BOTH SIGNS):
  (a1) Unrestricted all-word cutoff: every one of the 2^512 binary words
  at depth d = 15 obeys H_0 > 1350 for both +u and -u.
  (a2) 43-bit signed-head uniqueness (full-word / >= 78-step continuation):
  every 43-bit prefix admits at most one cheap signed entry head Y_0 with
  H_0 <= 1536 (both signs combined under the fixed-u normalization) that
  admits a valid continuation through >= 35 further steps plus the next
  2^21 divisibility (in particular, any full 512-bit word), bounding cheap
  unrestricted 512-bit words at any designated cut by <= 2^44 and cheap
  circular order-9 binary de Bruijn cycles by <= 5,295,144,788,736
  (< 2^(-204) of all 2^247 cycles).
  (a3) Explicit certified order-9 family > 2^195 and locked-Ford onset
  3 <= q <= 9: 256 disjoint 96-bit locked trails from Ford(9) rotation 426
  certify exactly
  51,786,089,316,940,116,301,645,262,741,463,247,932,844,432,416,828,284,731,392
  > 2^195 circular order-9 binary de Bruijn cycles obeying H_0 > 1536 at
  every cyclic cut for both signs; more generally, for every 3 <= q <= 9
  (9 <= d <= 15), an explicit locked-Ford family of size >= 2^(M/100) obeys
  H_0 > 3 M at every cut for both signs (sharp lower onset at q = 3, since
  q = 2 has only 1 cycle while 2^(4/100) > 1).
  (a4) Computable 36-bit full-height slice (> 2^497 words): 2,098,390
  explicit 36-bit prefixes (277,229 of balanced weight 18, covering > 2^497
  unrestricted 512-bit words) satisfy H_0 > 1536 for both signs.
  (a5) Structured 49-bit full-height exclusions: every 512-bit word whose
  first 49 bits have minority weight <= 8 (1,106,001,752 prefixes), at
  most 8 bit transitions (930,349,870 prefixes), order <= 15 homogeneous
  or affine binary linear recurrence (2,147,483,648 presentations /
  1,431,655,766 distinct prefixes), or period <= 28 (536,870,910
  presentations) obeys H_0 > 1536 for both signs.
  (b) COMPLEXITY-FREE ARITHMETIC-ADDITIVITY POLY-TIME ENCODERS:
  Simultaneously avoiding all odd affine parameters R, u <= M^2 and
  1 <= a <= 2 q for all sufficiently large q = d - 6 (every cyclic cut,
  both signs, zero universal interpreters):
  (b1) A uniform deterministic poly(M)-time injective encoder on a
  variable-edge-partition domain of size >= 2^(M/2 - O(sqrt(q M))) outputs
  circular order-q binary de Bruijn cycles obeying
  H_0 >= E - O(q^(3/2) sqrt(M)).
  (b2) A uniform deterministic poly(M)-time injective encoder on a fixed
  Cartesian product of independent core tours (2^(M/2 - o(M)) inputs,
  ordinally bitstring-indexable) outputs circular order-q binary de Bruijn
  cycles obeying H_0 >= E - O(M log q).
  (b3) Fixed-support entropy obstruction: any fixed m-edge Eulerian
  support with F binary branching vertices obeys 2 q F / m <= log_2 m,
  capping fixed supports of size M^(1/2 + o(1)) at M/4 + o(M) choice bits.
  (c) CYCLOTOMIC WRAP OBSTRUCTION AND GENERAL-DEPTH FEEDBACK EXCLUSION:
  (c1) Any cyclic wrap of k >= 2 equal-length equal-weight rows filling
  M = 2^q whose combined cyclic word does not have half-turn period M/2
  (in particular, any circular order-q binary de Bruijn cycle) forces
  k = 2^r (r >= 1) and Phi_k(S) = S^(k/2) + 1 | P(S) for every nonzero
  rational annihilator P(S) of the row-carry vector, losing >= M/2 via
  antipodal offsets.
  (c2) For every depth d >= 8 and every arbitrary binary word b of length
  M = 2^(d - 6) with period p < M, both signs obey H_0 > E(b) - (alpha d) p;
  in particular p <= M/2 implies H_0 > (a - alpha d / 2) M > 3 M.
  Consequently, for every invertible binary homogeneous feedback
  polynomial F = prod f_i^(e_i) of degree q (and every affine feedback with
  F(1) = 1), every initial state obeys H_0 > 3 M for both signs whenever F
  is nonsquarefree, has a nonprimitive irreducible factor, or has two
  distinct irreducible factors with gcd(deg f_i, deg f_j) > 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13619
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/_proof|_proof]]: Complete zero-import proof of L13730: depth-15 four-block streaming join (H_0 > 1350), 43-bit signed-head uniqueness and 2nd-order Bonferroni bound (< 2^(-204)), 256-trail Bareiss family (> 2^195), 36-bit slice and structured 49-bit screens, arithmetic-additivity poly-time encoders (E - O(q^(3/2) sqrt(M)) and E - O(M log q)), cyclotomic wrap obstruction, and general-depth d >= 8 feedback-polynomial exclusion.

[[theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence/_index|evidence/]]: Exact integer, Fraction, and 60-digit mpmath.iv verification suite for
L13730 checking q = 3..8 locked-Ford Bareiss counts and every-cut both-sign
floors, q = 9 256-trail enumeration and Bareiss cofactor (> 2^195), exact
2nd-order Bonferroni 43-bit bound (< 2^(-204)), modular-carry additivity
and q = 6 / q = 8 encoder controls, cyclotomic Phi_k(S) divisibility
(k = 2, 4, 8), a - alpha d / 2 > 3 for d = 8..50, exhaustive deg 2..7
feedback-polynomial exclusion, plus optional full C/ctypes replays of all
depth-15 screens (--replay-d15-1350, --replay-d15-1536).

***

**Establishes depth-15 unrestricted all-word $H_0 > 1350$ (both signs),
43-bit continuation-qualified signed-head uniqueness ($< 2^{-204}$ cheap
order-9 de Bruijn fraction), $> 2^{195}$ certified order-9 cycles and
$> 2^{497}$ 36-bit unrestricted words plus $> 2.1\text{B}$ structured
presentations at full $H_0 > 1536$, locked-Ford $2^{M/100}$ onset for
$3 \le q \le 9$, complexity-free arithmetic-additivity $\operatorname{poly}(M)$-time
full-entropy encoders ($E - O(q^{3/2}\sqrt{M})$ and $E - O(M\log q)$),
the cyclotomic $\Phi_k(S)$ wrap obstruction ($k \ge 2$, no half-turn period),
and general-depth $d \ge 8$ arbitrary-word feedback-polynomial exclusion on
three structural classes.**

## Statement

At depth $d \ge 8$, set $q = d - 6$, $M = 2^q$, $\alpha = \log_2 3$,
$a = \lfloor \alpha d \rfloor - 2$, $R = 3^d$, $u = R - 2^d$,
$E = (a + 1/2) M$, $E(P) = a |P| + \mathrm{wt}(P)$, and
$H_0 = \log_2(|Y_0| + 2)$ for signed plateau followers
$2^{a + b_j} Y_{j+1} = R Y_j + u$ ($Y_0 \in \mathbb{Z} \setminus \{0\}$),
under the fixed-$u$ sign normalization ($Y_0 > 0$ encodes positive $+u$
followers $X_0 = Y_0$; $Y_0 < 0$ encodes positive $-u$ followers
$X_0 = -Y_0$ obeying $2^{a + b_j} X_{j+1} = R X_j - u$, identifying the
sign-flip symmetry $(+u, Y) \sim (-u, -Y)$).

- **(a) Depth-15 exclusions ($d = 15, q = 9, M = 512, a = 21, 3 M = 1536$, both signs) and locked-Ford onset ($3 \le q \le 9$).**
  - *(a1) Unrestricted all-word cutoff:* Every one of the $2^{512}$ binary
    words obeys $H_0 > 1350$ for both $+u$ and $-u$.
  - *(a2) 43-bit signed-head uniqueness (full-word / $\ge 78$-step continuation):*
    Every 43-bit prefix admits at most one cheap signed entry head $Y_0$
    with $H_0 \le 1536$ (both signs combined under the fixed-$u$
    normalization) admitting a valid continuation through $\ge 35$ further
    steps plus the next $2^{21}$ divisibility (in particular, any full
    512-bit word), bounding cheap unrestricted 512-bit words at any
    designated cut by $\le 2^{44}$ and cheap circular order-9 binary de
    Bruijn cycles by $\le 5{,}295{,}144{,}788{,}736$ ($< 2^{-204}$ of all
    $2^{247}$ cycles).
  - *(a3) Explicit certified order-9 family $> 2^{195}$ & locked-Ford onset $3 \le q \le 9$:*
    256 disjoint 96-bit locked trails from Ford(9) rotation 426 certify
    $51{,}786{,}089{,}316{,}940{,}116{,}301{,}645{,}262{,}741{,}463{,}247{,}932{,}844{,}432{,}416{,}828{,}284{,}731{,}392 > 2^{195}$
    circular order-9 binary de Bruijn cycles obeying $H_0 > 1536$ at every
    cyclic cut for both signs. For every $3 \le q \le 9$ ($9 \le d \le 15$),
    an explicit locked-Ford family of size $\ge 2^{M/100}$ obeys
    $H_0 > 3 M$ at every cut for both signs (sharp lower onset at $q = 3$,
    since $q = 2$ has only $1$ cycle while $2^{4/100} > 1$).
  - *(a4) Computable 36-bit full-height slice ($> 2^{497}$ words):*
    $2{,}098{,}390$ explicit 36-bit prefixes ($277{,}229$ of balanced weight
    18, covering $> 2^{497}$ unrestricted 512-bit words) satisfy
    $H_0 > 1536$ for both signs.
  - *(a5) Structured 49-bit full-height exclusions:* Every 512-bit word
    whose first 49 bits have minority weight $\le 8$ ($1{,}106{,}001{,}752$
    prefixes), at most 8 bit transitions ($930{,}349{,}870$ prefixes), any
    homogeneous or affine binary linear recurrence of order $\le 15$
    ($2{,}147{,}483{,}648$ presentations / $1{,}431{,}655{,}766$ distinct
    prefixes), or period $\le 28$ ($536{,}870{,}910$ presentations) obeys
    $H_0 > 1536$ for both signs.

- **(b) Complexity-free arithmetic-additivity $\operatorname{poly}(M)$-time encoders.**
  Simultaneously avoiding all odd affine parameters $R, u \le M^2$ and
  $1 \le a \le 2 q$ at every cyclic cut for both signs (all large
  $q = d - 6$, zero universal interpreters):
  - *(b1)* A uniform deterministic $\operatorname{poly}(M)$-time injective
    encoder on a variable-edge-partition domain of size
    $\ge 2^{M/2 - O(\sqrt{q M})}$ outputs circular order-$q$ binary
    de Bruijn cycles obeying $H_0 \ge E - O(q^{3/2}\sqrt{M})$.
  - *(b2)* A uniform deterministic $\operatorname{poly}(M)$-time injective
    encoder on a fixed Cartesian product of independent core tours
    ($2^{M/2 - o(M)}$ inputs, ordinally bitstring-indexable) outputs
    circular order-$q$ binary de Bruijn cycles obeying
    $H_0 \ge E - O(M\log q)$.
  - *(b3) Fixed-support entropy obstruction:* Any fixed $m$-edge Eulerian
    support with $F$ binary branching vertices obeys
    $2 q F / m \le \log_2 m$, capping fixed supports of size
    $M^{1/2 + o(1)}$ at $M/4 + o(M)$ choice bits.

- **(c) Cyclotomic wrap obstruction and general-depth $d \ge 8$ feedback exclusion.**
  - *(c1)* Any cyclic wrap of $k \ge 2$ equal-length equal-weight rows
    filling $M = 2^q$ whose combined cyclic word does not have half-turn
    period $M/2$ (in particular, any circular order-$q$ binary de Bruijn
    cycle) forces $k = 2^r$ ($r \ge 1$) and $\Phi_k(S) = S^{k/2} + 1 \mid P(S)$
    for every nonzero rational annihilator $P(S)$ of the row-carry vector,
    losing $\ge M/2$ via antipodal offsets.
  - *(c2)* For every depth $d \ge 8$ and every arbitrary binary word $b$ of
    length $M = 2^{d - 6}$ with period $p < M$, both signs obey
    $H_0 > E(b) - (\alpha d) p$; in particular, $p \le M/2$ forces
    $H_0 > (a - \alpha d / 2) M > 3 M$. Hence for every invertible binary
    homogeneous feedback polynomial $F = \prod f_i^{e_i}$ of degree $q$
    (and every affine feedback with $F(1) = 1$), every initial state obeys
    $H_0 > 3 M$ for both signs whenever $F$ is nonsquarefree, has a
    nonprimitive irreducible factor, or has two distinct irreducible factors
    with $\gcd(\deg f_i, \deg f_j) > 1$.

The complete proof is on [the proof page](_proof.md).

## What it says

Combines the strongest finite depth-15 plateau certificates (within 186 bits
of full $3 M = 1536$ across all $2^{512}$ unrestricted words, and full
$1536$-bit exclusion on $> 2^{195}$ order-9 cycles, $> 2^{497}$ 36-bit
unrestricted words, and $> 2.1\text{B}$ structured presentations) with two
structural breakthroughs: exact modular-carry additivity for non-bisected
guards removes all complexity-theoretic universal interpreters from
full-entropy $\operatorname{poly}(M)$-time encoders, and Clause (c2)
eliminates all three structural classes of invertible feedback polynomials
(nonsquarefree, containing a nonprimitive irreducible factor, or having two
irreducible factors of non-coprime degrees) across every depth $d \ge 8$ with
zero de Bruijn assumption.

## What it does not give

- Unrestricted all-word exclusion at depth 15 across the remaining range
  $1350 < H_0 \le 1536$ remains open.
- Direct fixed-length bitstring indexing of the variable-edge-partition
  domain in Clause (b1) remains open.
- Locked-Ford $2^{M/100}$ both-sign certification in Clause (a3) is proved
  here for $3 \le q \le 9$ (extending the explicit locked-Ford family to
  $q \ge 10$ for both signs is outside this card's proof).
- In Clause (c2), squarefree products of primitive irreducible factors of
  pairwise coprime degrees can have shift period $> M/2$ (for example,
  degree $12 = 5 + 7$ gives product period $31 \cdot 127 = 3937 > 2^{11}$)
  and lie outside the three proved structural classes.

## What was on file and what is new

- **On file:**
  [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]
  formalized the depth-$d$ plateau recurrence and two-sided divisibility
  framework.
- **New here:** depth-15 unrestricted `H_0 > 1350` (both signs), 43-bit
  continuation-qualified signed-head uniqueness (`< 2^{-204}`), `> 2^{195}`
  order-9 family, `> 2^{497}` 36-bit slice, and `> 2.1B`-presentation
  structured exclusions; locked-Ford $2^{M/100}$ onset for $3 \le q \le 9$;
  complexity-free arithmetic-additivity encoders ($E - O(q^{3/2}\sqrt{M})$
  and $E - O(M\log q)$); cyclotomic $\Phi_k(S)$ wrap obstruction; and
  general-depth $d \ge 8$ arbitrary-word feedback-polynomial exclusion on
  three structural classes.

## Standing

Proved, tier 0 (author-recorded). **100% zero-import** (zero external
literature, zero Diophantine black boxes); builds only on zero-import
`L13619`.

**Dependency roles.**

- [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]:
  supplies the depth-$d$ plateau recurrence and height conventions.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13730_depth_fifteen_uniqueness_additivity_encoders_and_cyclotomic_feedback_exclusion/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Close the remaining 186-bit unrestricted depth-15 gap
  ($1350 < H_0 \le 1536$) via structural prefix pruning.
