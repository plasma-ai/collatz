---
name: theory/g2_divergence/L14381_collision_spread_on_edited_words
desc: |
  Flip the first bit of a repeated binary word from a finite
  field. Every collision passes the evaluation test of L13773,
  yet their minimum spread tends to infinity, uniformly in the
  phase. In odd degree a growing interval of edits is allowed.
  The test on arbitrary words remains undecided.
tags: []
sources: []
id: L14381
statement: |
  For a binary word w of length 2k-1, k>=1, a collision is a
  nonzero integer c in [-8,8]^k with D dividing
  sum_(h<k) 9^(k-1-h)8^h B_h, where D=9^k-8^k and
  B_h=sum_(j<k) c_j w_(j+h). Indices begin at zero.
  Put J(c)=sum_(j<k) 8^(k-1-j)9^j c_j and H(c)=sum_j |c_j|.
  Spread means max_h B_h-min_h B_h. Collisions exist and
  have spread zero or at least 17. The minimum over collisions
  is 17 for w=110000101110010.
  For k>=3 repeat a binary k-word e to length 2k-1 and flip
  a nonempty set of bits with last flipped index d<=k-2.
  Write delta_d=w_d-e_d, r=8/9 and P_v(X)=sum_(i<k) v_i X^i.
  (a) Suppose a binary k-word u, integer Q and positive integers
  ell,N satisfy Q=P_e(r)P_u(1/r) mod D,
  Q=-(1-2u_d)delta_d mod 3, 8^N divides Q,
  8 sum_(i=0..d) (d+1-i)8^i 9^(d-i)<9^ell, ell+2^ell<=N<=k-1.
  Then every collision has |J(c)|>=8^(k-1)/(9^d |Q|).
  If 9^d |Q|<8^(k-1), every integer X>=2 following w under
  X_0=X, 8 X_(i+1)=9 X_i-w_i with all states integral has
  X>9^ell (64/9)^k/(8 times 9^(d+1)).
  (b) Take m>=5, k=2^m-1, q=2^(m-2) and e_i=L(g^i) for
  any multiplicative generator g of the field of size 2^m and
  any nonzero binary linear form L. For d=0 every collision
  has |J(c)|>=8^(k-1)/q>72k>=9H(c). For fixed 0<eta<1
  and all sufficiently large odd m, uniformly for
  d<=(1-eta)log2 m, (a) applies with u=e, Q=q,
  N=floor((m-2)/3), ell=floor(log2(N/2)) and gives
  |J(c)|>72k. For fixed d the lower bound on X then has
  order m^(log2 9)(64/9)^k.
  (c) For the same field words, for each fixed C>0, all
  sufficiently large m of either parity and d<=C ln m,
  every collision has spread >sqrt(m/ln m)/20-16(d+1),
  with 16(d+1) replaceable by 8 for d=0.
  [map: X -> X+floor(X/8) on integers]
status: proved
tier: 0
depends_on: [L13773]
created: 2026-12-23T00:40:36Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14381_collision_spread_on_edited_words

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14381_collision_spread_on_edited_words/_proof|_proof]]: A short integer orbit determines an extra digit modulo nine.
Shift correlations give the required product for every phase.
A rounded cyclic inverse would turn small spread into an
unedited collision, which the coefficient box excludes.

***

**A single flip can make every collision pass the evaluation test
while the minimum spread of the shifted sums grows without bound.**
This works at every phase of the same periodic binary sequence.

## Statement

Number letters from zero. For a binary word $w$ of length $2k-1$
and an integer vector $c$ of length $k$, put
$$
 D=9^k-8^k,\qquad B_h=\sum_{j<k}c_jw_{h+j}\quad(0\le h<k),
 \qquad A(B)=\sum_{h<k}9^{k-1-h}8^h B_h,
$$
$$
 J(c)=\sum_{j<k}8^{k-1-j}9^j c_j,\qquad H(c)=\sum_{j<k}|c_j|.
$$
A **collision** is a nonzero such $c$ in $[-8,8]^k$ with
$D\mid A(B)$. It **passes** if $|J(c)|\ge9H(c)$. Its spread is
$\max_h B_h-\min_h B_h$. For every $k\ge1$ collisions exist and
their spreads are zero or at least $17$. On $110000101110010$ the
minimum over collisions is exactly $17$.

For $k\ge3$, repeat a binary word $e$ of length $k$ to length
$2k-1$ and flip a nonempty set of bits with last index $d\le k-2$.
Write $\delta_i=w_i-e_{i\bmod k}$, $r=8/9$,
$P_v(X)=\sum_{i<k}v_iX^i$ and
$$
 M_d=8\sum_{i=0}^d(d+1-i)8^i9^{d-i}.
$$

**(a) A test with a second word.** Suppose a binary $k$-word $u$,
an integer $Q$ and positive integers $\ell,N$ satisfy
$$
 Q\equiv P_e(r)P_u(r^{-1})\pmod D,\qquad
 Q\equiv-(1-2u_d)\delta_d\pmod3,\qquad 8^N\mid Q,
$$
$$
 M_d<9^\ell,\qquad \ell+2^\ell\le N\le k-1.
$$
Every collision satisfies
$$
 |J(c)|\ge\frac{8^{k-1}}{9^d|Q|}.                               \tag{1}
$$
An integer $X\ge2$ follows $w$ when $X_0=X$ and
$8X_{i+1}=9X_i-w_i$ give integer states through date $2k-1$.
If $9^d|Q|<8^{k-1}$ then every such start satisfies
$$
 X>\frac{9^\ell}{8\cdot9^{d+1}}\left(\frac{64}{9}\right)^k.     \tag{2}
$$

**(b) All phases.** Take $m\ge5$, $k=2^m-1$, $q=2^{m-2}$.
For any generator $g$ of $\mathbb F_{2^m}^\times$ and nonzero
$\mathbb F_2$-linear form $L$ on the field, set $e_i=L(g^i)$.
Absorbing a power of $g$ into $L$ allows every starting phase.

If only the first bit is flipped, every collision satisfies
$|J(c)|\ge8^{k-1}/q>72k\ge9H(c)$ for either parity of $m$.
Fix $0<\eta<1$. For all sufficiently large **odd** $m$, uniformly
for $d\le(1-\eta)\log_2 m$, part (a) applies with
$$
 u=e,\qquad Q=q,\qquad N=\lfloor(m-2)/3\rfloor,\qquad
 \ell=\lfloor\log_2(N/2)\rfloor.
$$
Then (1) exceeds $72k$ and (2) holds. For fixed $d$ the right
side of (2) has order $m^{\log_2 9}(64/9)^k$.

**(c) Spread.** For these field words and each fixed $C>0$, all
sufficiently large $m$ of either parity and $d\le C\ln m$, every
collision has spread greater than
$$
 \frac{1}{20}\sqrt{\frac{m}{\ln m}}-16(d+1).
$$
For $d=0$ one can subtract just $8$. All bounds are uniform in the
generator, form, phase and earlier flips.

## What it says

Constant shifted sums give a collision in the box since the
weights of $A$ sum to $D$. Even allowing any fixed spread in place
of constancy would miss all collisions in part (b) for large $m$.
The restriction to collisions matters. A coordinate vector alone
always gives spread at most one.

## What it does not give

The multiple-flip evaluation in (b) uses $q\equiv-1\bmod3$.
In even degree this choice of $Q$ fails the test in (a).
Part (c) alone gives no evaluation bound. The family need not
occur on any one infinite orbit.

## What was on file and what is new

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
asks for one passing collision per binary word and checks small
widths. Its universal test at unbounded widths would imply the
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|exclusion in L9960]]
of infinite shortcut words built from $110$ and $101$.
[[theory/models_computation/L9262_normal_index_source_certificate/_index|L9262]]
uses constant digit sums with unrestricted primitive coefficients
at normal indices of one infinite source.
[[theory/g2_divergence/L13776_descent_for_words_with_a_copied_stretch/_index|L13776]]
uses repeated stretches in many consecutive blocks.
Here a congruence recovers a digit just beyond the periodic
comparison for one edited word, and the field construction
bounds the spread of every collision in the fixed box.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for L13773, $9^k-8^k$,
the word $110000101110010$, edited binary words and collisions of
shifted sums. The comparison concerns this corpus only. There was
no outside literature search.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on one flip and on recovery of a further digit. Two Astra
readers separate from the writers and the card author examined the
notes, one deriving the estimates and one testing their hypotheses.
The card author, also Astra, derived the congruences, integer bound,
spread and finite example. These readings share a model family and
give no independent verification standing.

**Dependency roles.** L13773(a) supplies existence and nonvanishing
for its collision box. The proof recalls both short arguments.
The other comparisons describe the scope of the result.

## How to verify

In the [[theory/g2_divergence/L14381_collision_spread_on_edited_words/_proof|proof]],
check the cyclic inverse and the seven difference equations first.
For (1) check the extra digit modulo nine before canceling a
coefficient divisible by three. For (2) use the last edit to fix the
sign. For (c) count how many binary linear forms determine one
rounded recurrence.

## Roadmap

A test for several edits in even degree would need to handle the
other residue of $q$ or use a different auxiliary word. The
universal quantifier in L13773 still requires arbitrary words.
