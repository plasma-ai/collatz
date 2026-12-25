---
name: theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure
desc: |
  Exact 1-step Christoffel rotation dictionary for convergent standard words
  and all-levels (j >= 3) exclusion of letter-valid r in {1, 2, 3} distinct
  signed unit seam moves using L328 alone.
tags: []
sources: []
id: L13576
statement: |
  Let p_j/q_j be the continued-fraction convergents of theta = log2 3 with
  p_0/q_0 = 1/1, p_1/q_1 = 2/1, p_j = a_j p_(j-1) + p_(j-2), q_j = a_j q_(j-1)
  + q_(j-2), D_j = 2^(p_j) - 3^(q_j), and standard exponent words s_0 = (1),
  s_1 = (2), s_j = s_(j-1)^(a_j) s_(j-2) over {1, 2}. For any coprime (p, q)
  with 1 < p/q < 2, define the lower and upper Christoffel words c_lo(p, q) =
  (e_0, ..., e_(q-1)) and c_hi(p, q) = (e'_0, ..., e'_(q-1)) by e_i =
  floor((i+1)p/q) - floor(ip/q) and e'_i = ceil((i+1)p/q) - ceil(ip/q) for
  0 <= i < q. Let R(u) denote the cyclic rotation of u one step to the right.
  (1) Exact 1-step Christoffel dictionary: for every coprime (p, q) with
  1 < p/q < 2, c_lo(p, q) = 1 pi(p, q) 2 and c_hi(p, q) = 2 pi(p, q) 1 share
  one interior word pi(p, q) and are cyclic rotations of each other; and for
  every convergent level j >= 2, R(s_j) = c_lo(p_j, q_j) when j is even and
  R(s_j) = c_hi(p_j, q_j) when j is odd. In particular, every s_j (j >= 0) is a
  cyclic rotation of the exponent word of the balanced binary word w_bal(p_j,
  q_j).
  (2) All-levels letter-valid unit-seam closure (under L328): for every
  convergent level j >= 3, every r in {1, 2, 3}, every cyclic rotation of s_j,
  and every letter-valid exponent word w' obtained by r signed unit seam moves
  (e_(s-1), e_s) -> (e_(s-1) + d, e_s - d) (d in {-1, 1}) at r distinct cyclic
  seams (every letter of w' stays positive), D_j does not divide rho(w').
  Consequently no nontrivial integer cycle of x -> (3x +- 1)/2^e (either sign)
  lies in the r-unit-defect shell of any convergent standard necklace for
  r in {1, 2, 3} and any j >= 3. Non-letter-valid formal words are outside this
  claim.
  [map: exact (3x +- 1)/2^e steps]
status: proved
tier: 0
depends_on: [L328, L13575]
created: 2026-12-07T08:02:00Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_proof|_proof]]: Proof of the Christoffel 1-step rotation dictionary for all convergent
standard words s_j (j >= 2) and all-levels letter-valid closure of
r in {1, 2, 3} distinct signed unit seam moves for j >= 3.

[[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence/_index|evidence/]]: Exact checks for L13576: R(s_j) in {c_lo, c_hi} for j = 2..11, analytic
margins for j = 5..7 and j >= 8, and exhaustive integer verification of
all 515 letter-valid configurations at j = 3 and j = 4.

***

**Every convergent standard word $s_j$ ($j\ge2$) rotates in one step to
a Christoffel word of $(p_j,q_j)$, closing all letter-valid $r$-distinct
signed unit seam perturbations ($r\in\{1,2,3\}$) at every level $j\ge3$
using L328 alone.**

## Statement

Let $p_j/q_j$ be the continued-fraction convergents of $\theta=\log_2 3$,
with $p_0/q_0=1/1$, $p_1/q_1=2/1$, $p_j=a_jp_{j-1}+p_{j-2}$,
$q_j=a_jq_{j-1}+q_{j-2}$ ($a_2=1, a_3=2, a_4=2, a_5=3, a_6=1, a_7=5, a_8=2,\dots$),
$D_j=2^{p_j}-3^{q_j}$, and standard words $s_0=(1)$, $s_1=(2)$,
$s_j=s_{j-1}^{a_j}s_{j-2}$ over $\{1,2\}$. For coprime $(p,q)$ with
$1<p/q<2$, define the lower and upper Christoffel words
$c_{\mathrm{lo}}(p,q)=(e_0,\dots,e_{q-1})$ and
$c_{\mathrm{hi}}(p,q)=(\bar e_0,\dots,\bar e_{q-1})$ by

$$
e_i=\left\lfloor\frac{(i+1)p}{q}\right\rfloor-\left\lfloor\frac{ip}{q}\right\rfloor,\qquad
\bar e_i=\left\lceil\frac{(i+1)p}{q}\right\rceil-\left\lceil\frac{ip}{q}\right\rceil
\qquad(0\le i<q).
$$

Let $R(u)$ denote the cyclic rotation of a word $u$ one step to the right.

**Claim.**

- **(1) Exact 1-step Christoffel dictionary.** For every coprime $(p,q)$
  with $1<p/q<2$, $c_{\mathrm{lo}}(p,q)=1\cdot\pi(p,q)\cdot2$ and
  $c_{\mathrm{hi}}(p,q)=2\cdot\pi(p,q)\cdot1$ share one interior word
  $\pi(p,q)$ and are cyclic rotations of each other. For every
  convergent level $j\ge2$,

  $$
  R(s_j)=\begin{cases}
  c_{\mathrm{lo}}(p_j,q_j) & \text{if } j \text{ is even,}\\
  c_{\mathrm{hi}}(p_j,q_j) & \text{if } j \text{ is odd.}
  \end{cases}
  $$

  Hence for every $j\ge0$, $s_j$ is a cyclic rotation of the exponent
  word of $w_{\mathrm{bal}}(p_j,q_j)$.

- **(2) All-levels letter-valid unit-seam closure (under L328).** For
  every convergent level $j\ge3$, every $r\in\{1,2,3\}$, every rotation
  of $s_j$, and every letter-valid word $w'$ obtained by $r$ signed unit
  seam moves $(e_{s-1},e_s)\mapsto(e_{s-1}+d,e_s-d)$ ($d\in\{-1,1\}$) at
  $r$ distinct cyclic seams (every letter of $w'$ stays positive), $D_j$
  does not divide $\rho(w')$. Consequently no nontrivial integer cycle
  of $x\mapsto(3x\pm1)/2^e$ (either sign) lies in the $r$-unit-defect
  shell of any convergent standard necklace for $r\in\{1,2,3\}$ and any
  $j\ge3$.

## What it says

**Bypasses the usable-depth selector obstruction on letter-valid words.**
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/selector_l328_obstruction|The door on r distinct signed unit seams]]
hit an obstruction at $r=3$ where `Cond_3` fails and no usable collapse
depth was supplied. By supplying a self-contained proof of the balanced
necklace dictionary (clause 1) and combining
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (3b)]]
with exact $t/|t-1|$ evaluation at $j=5,6,7$ and exact finite
verification of all $515$ letter-valid configurations at $j=3,4$, clause
(2) closes every letter-valid word for $r\in\{1,2,3\}$ across all levels
$j\ge3$ using
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
alone, with zero Wronskians and zero selector conditions.

## What it does not give

- **Nothing for formal non-letter-valid words.** Words where a unit move
  creates a letter $e_m\le0$ are excluded from clause (2). Both
  [[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]]
  and
  [[theory/g0_cycles/L372_area1_shell/_index|L372]]
  include formal words. Clause (2) does not settle those cases.
  [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]] treats the formal words with one or two unit
  changes. A nonpositive gap cannot occur on an integer cycle.
- **Nothing for $r\ge4$ at low levels or arbitrary non-unit magnitudes
  at $j\le6$.** At $j\ge8$, the proof of clause (2) already covers
  $r\le6$, and at $j=7$ exact $t/|t-1|$ covers $r\le20$, but the
  statement here is fixed to $r\in\{1,2,3\}$ for all $j\ge3$.

## What was on file and what is new

- **On file:**
  [[research/g0_cycles/integer_root_arithmetic/denominator_floor|The denominator-floor research page]]
  compared definitions for $j\le8$ by computation without proving the
  Christoffel dictionary for all $j$ and left $j\le6$ ($r=2$) and
  $j\le7$ ($r=3$) unclosed.
- **New here:** the self-contained proof of the 1-step Christoffel
  rotation identity for all $j\ge2$, analytic closure of $j=5,6,7$ via
  exact $t/|t-1|$ without configuration search, monotone `L328` closure
  for all $j\ge8$ via the convergent distance bound, and exact finite
  closure of all $515$ letter-valid configurations at $j=3,4$.

**The search behind "new".** Checked on 2026-12-07 across
`wiki/lemmas.md`, `wiki/research/g0_cycles/area1_shell_l372/`, and
`wiki/research/g0_cycles/integer_root_arithmetic/` for `Christoffel`,
`R(s_j)`, `c_lo`, `515`, and `letter-valid`. No claim card proved the
all-levels letter-valid closure for $r=2,3$.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is
filed in the corpus, and no Lean proof covers this claim. An independent
second reader audited the proof line by line on 2026-12-07 and ran a
structurally disjoint exponent-word enumeration across all cyclic
rotations of $s_3$ and $s_4$ confirming `6, 15, 18` and `14, 92, 370`
configurations with `0` hits (`refutation-failed`).

**Dependency roles.**
[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 (tier 0)]]
supplies clause (3b), and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1)]]
underlies the $j\ge8$ threshold.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/evidence/main.py

## Roadmap

- [ ] File an independent review under `docs/verification.md` alongside
  `L13575` to promote both to tier 1.
- [ ] Extend the small-level finite closure to $r\ge4$ if needed for
  higher defect shells.
