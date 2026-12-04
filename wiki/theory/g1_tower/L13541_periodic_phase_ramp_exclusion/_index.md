---
name: theory/g1_tower/L13541_periodic_phase_ramp_exclusion
desc: |
  No positive integer follows a ramp with run lengths 4j + 5 + b_j and
  single even steps when the bits b_j have period one, two or three,
  with a bound of order k^2 bits for a start that follows k runs, for
  every phase. The same for a family with free choices: 001 or 011 on
  each triple of indices, with 001 forced on a window at every scale;
  it has exponentially many prefixes and one constant. And for a class
  of bits that are not eventually periodic and have linearly many
  factors: the alternating phase, reversed at one place in every
  scale 4^m. The proof is the determinant of L13539 on the grid
  i + hj, with a larger common power of the variable, used also on a
  window in the middle of a word. At period four the same bound is
  negative.
tags: []
sources: []
id: L13541
statement: |
  T is the shortcut map: T(x) = x/2 for even x and (3x + 1)/2 for odd
  x. alpha = log2 3. For bits b_0 = 0 and b_j in {0, 1}, j >= 1, put
  d_j = 4j + 5 + b_j, p_s = d_1 + ... + d_s, B(s) = b_1 + ... + b_s,
  w_b the parity word 1^(d_0) 0 1^(d_1) 0 1^(d_2) 0 ..., and
  f_b = sum_(a>=0) 2^a (2/3)^(p_a) in Q_2; the 2-adic integer with
  parity word w_b is -32 f_b/243 - 1. For a rational number y in
  lowest terms, H(y) is the larger of the absolute values of its
  numerator and denominator, and b(x) is the bit length of a positive
  integer x. For h >= 1 put
  delta_h = (2/3)(h^2 + 3h + 3 - alpha (h^2 + h + 1)); then
  delta_1 = 1.4967..., delta_2 = 1.2701..., delta_3 = 0.2636..., and
  delta_h < 0 for h >= 4. In (a), (b), (c) let h be 1, 2 or 3 and let
  the bits have period h on the indices j >= 1. (a) f_b is irrational:
  no rational number with odd denominator, and no positive integer,
  has the parity word w_b. (b) Let k >= 6 and let n be the largest
  integer with (h^2 + 3h + 3) n^2 <= k^2. If the parity word of a
  rational number x with odd denominator begins with the first k runs
  of w_b, each followed by its even step, then
  log2 H(-243 (x + 1)/32) >= delta_h n^2 - 13 n; and if x is a
  positive integer, b(x) > delta_h n^2 - 13 n - 3. So the least
  positive integer x_k with the first k runs has
  liminf b(x_k)/k^2 >= delta_h/(h^2 + 3h + 3), which is 0.2138...,
  0.0977... and 0.01255... at h = 1, 2, 3. (c) For n >= 1 put
  W_s(U, X) = U^(p_s) X - sum_(a=0..s) 2^a U^(p_s - p_a) and
  Z_n(U, X) = det[W_(i+hj)(U, X)]_(0<=i,j<n). Then
  v_2(Z_n(3/2, f_b)) = (h + 1) n (n - 1)/2 + R_n with
  R_n = sum_(r=1..n) (r + p_r + 4 (h + 1) (n - r) r + B(n) - B(n - r)
  - B(r)); U^(Q_n) divides Z_n in Z[U, X], with
  Q_n = sum_(j=0..n-1) (4 m_j (n - 1 + (h - 1) j) - 2 (h + 1) m_j^2 +
  (7 - 2h) m_j) and m_j = floor(h j/(h + 1)); and
  P_n(X) = 2^(E_n) 3^(-Q_n) Z_n(3/2, X), with
  E_n = sum_(i=0..n-1) p_((h+1) i), has integer coefficients and
  v_2(P_n(f_b)) - log2 ||P_n||_1 >= delta_h n^3 - 13 n^2, where
  ||P_n||_1 is the sum of the absolute values of its coefficients. (d)
  Let F be the set of bit sequences that are 001 or 011 on each triple
  of indices {3i, 3i + 1, 3i + 2}, i >= 0, and 001 on every triple
  inside [3 * 128^j, 192 * 128^j), j >= 0. For every b in F and every
  k >= 24576: a rational number x with odd denominator whose parity
  word begins with the first k runs of w_b, each followed by its even
  step, has log2 H(x) > k^2/2^21, and a positive integer x with that
  property has more than k^2/2^21 bits. So f_b is irrational for every
  b in F. For k >= 384 the sequences of F have at least 2^(k/768)
  different prefixes b_0, ..., b_(k-1), and no three consecutive bits
  of a sequence of F are equal. (e) For every integer s >= 4096 and
  K = ceil(29 s/10): if the bits of a sequence b alternate on the
  indices s <= j < s + K, then a rational number x with odd
  denominator whose parity word begins with the first s + K runs of
  w_b, each followed by its even step, has log2 H(x) >= s^2/50. In
  particular, let e_m in {0, 1}, m >= 3, be arbitrary, put
  s_m = 4^m + e_m 4^(m-3), and let b_i = i mod 2 for i < s_3 and
  b_i = (i mod 2) xor (m mod 2) for s_m <= i < s_(m+1). Then for every
  k >= 1 a positive integer whose parity word begins with the first k
  runs of w_b, each followed by its even step, has more than k^2/2^29
  bits, and more than k^2/14450 bits if k >= 16640; f_b is irrational;
  b is not eventually periodic; and b has at most 7L + 67 different
  factors of length L, for every L >= 1. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-02T13:20:00Z
updated: 2026-12-04T02:03:09Z
---

# theory/g1_tower/L13541_periodic_phase_ramp_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_proof|_proof]]: A column factor from the period, a unique least term in the tail
expansion of the determinant on the grid i + hj, a common power of
the variable from a product of column operators, a height count with
explicit lower-order terms, the transport of a finite prefix through
arbitrary initial bits, and the same determinant on a window in the
middle of a word.

[[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence/_index|evidence/]]: Exact checks for the ramps with a phase of period at most three: the
phase identity on all 14 phases, the series, the valuation,
integrality and margin of the determinant on the grid i + hj for
sizes up to 5, the explicit bounds for sizes up to 300 and the
threshold for 6 to 600 runs, three finite prefixes, the control at
period four, one pull-back in the family with free choices, the
determinant on a window that starts at run 3 or 6, and the shape of
the class with phase switches.

***

The shortcut map is $T(x)=(3x+1)/2$ at odd $x$ and $T(x)=x/2$ at even
$x$. The words here have odd runs of lengths $4j+5+b_j$, each followed
by one even step, with bits $b_j\in\{0,1\}$ and $b_0=0$. Their first
$k$ runs take about $2k^2$ steps.

**This claim is about named words.** It excludes one word for each
periodic phase of period at most three, and the words of two explicit
families, each with long windows on which the bits are periodic. It
says nothing about a word with no such windows, the Thue–Morse bits
among them.

**Claim.**

- **(a)** If the bits have period 1, 2 or 3, the 2-adic integer with
  the word is irrational: no rational number with odd denominator has
  the word, and no positive integer.
- **(b)** A positive integer that follows the first $k$ runs has more
  than $\delta_hn^2-13n-3$ bits, with $n$ about
  $k/\sqrt{h^2+3h+3}$. In the limit that is at least
  $0.2138\,k^2$, $0.0977\,k^2$ and $0.01255\,k^2$ bits at periods 1, 2
  and 3: a number of bits linear in the number of steps. The bound
  holds for every phase of the period, and for rational starts of
  either sign in the form of a height.
- **(c)** The determinant $Z_n=\det[W_{i+hj}]$ has an exact valuation
  at the bank, a common factor $U^{Q_n}$ with $Q_n$ about
  $\tfrac23hn^3$, and an integer form $P_n$ whose valuation exceeds
  the logarithm of its coefficient norm by at least
  $\delta_hn^3-13n^2$.
- **(d)** A family with free choices. Each triple of indices carries
  $001$ or $011$, and $001$ is forced on the window
  $[3\cdot128^j,192\cdot128^j)$ at every scale. Every positive integer
  that follows $k\ge24576$ runs of any word of the family has more
  than $k^2/2^{21}$ bits, and every word of the family has an
  irrational 2-adic integer. The family has at least $2^{k/768}$
  prefixes of $k$ runs, and its bits have no three equal in a row.
- **(e)** A window anywhere. If the bits alternate on the indices
  from $s$ to $s+\lceil29s/10\rceil$, with $s\ge4096$, then every
  rational start that follows the word through that window has height
  at least $2^{s^2/50}$, whatever the bits before it. So take the
  alternating phase and reverse it at $s_m=4^m+e_m4^{m-3}$ for every
  $m\ge3$, with each $e_m\in\{0,1\}$ free: every positive integer that
  follows $k$ runs has more than $k^2/2^{29}$ bits, the 2-adic integer
  of the word is irrational, and the bits are not eventually periodic
  and have at most $7L+67$ factors of each length $L$.

**The threshold.** With $\alpha=\log_23$,
$\delta_h=\tfrac23[h^2+3h+3-\alpha(h^2+h+1)]$ is positive exactly for
$h\le3$; at $h=3$ this is $3^{13}<2^{21}$. At period 4 and beyond the
bound of clause (c) is negative, and the claim is silent.

The [[theory/g1_tower/L13541_periodic_phase_ramp_exclusion/_proof|proof]]
is complete on its page and uses no other claim and no printed theorem.

## What was on file and what is new

**On file.**

- **Periods one and two on this ramp.**
  [[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539 (tier 0) proves clauses (a), (b) and (c) for the alternating bits, with the constant $(52-31\log_23)/96=0.0298$ in (b) and the common power $\tfrac56n^3$ in (c)]].
  Its card records that the irrationality for one and for two phases
  was known on a printed theorem, through
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|the page on two-phase schedules]].
- **Period three on another ramp.**
  [[theory/g1_tower/L3289_one_sided_three_phase_supplier/_index|L3289 (tier 0)]]
  and
  [[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335 (tier 0) exclude the ramps with run lengths $d+\lceil j/3\rceil$, on the grid $i+3j$, for sizes divisible by 3, with margin at least $n^3/45$]].
  Those run lengths grow by one in three runs; here they grow by four
  in each run and the bits ride on top.
- **A table that shows the threshold.**
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/phase_encoding|The page on phase encodings lists the margin of the full-prefix determinant on the run lengths $3+\lfloor l/p\rfloor$ at sizes 4 to 16: positive and growing at $p=1,2,3$, negative at $p=4$ and size 16]].
  It draws no law from the table.
  [[theory/g1_tower/L12068_phase_block_threshold/_index|L12068 (tier 0) shows that the printed theorem behind two phases does not reach three]].
- **Windows of constant bits.**
  On this same ramp,
  [[theory/g1_tower/L3438_long_constant_run_banks/_index|L3438 (tier 0) proves irrationality when the bits are constant on infinitely many windows $[p,p')$ with $p'/p>2.5698$]],
  and
  [[theory/g1_tower/L3433_sparse_bit_bank_irrationality/_index|L3433 (tier 0)]]
  is the case of zero bits between two ones at ratio $21/8$.

| | L3433 | L3438 | clause (d) | clause (e) |
|---|---|---|---|---|
| bits on the window | zero | constant | $001$ repeated | alternating |
| ratio of the window | $21/8$ | above $2.5698$ | 64 | $3.9$ |
| how many windows | infinitely many | infinitely many | one at every scale $128^j$ | one at every scale $4^m$ |
| elsewhere | any bits | any bits | triples $001$ or $011$ | any bits before the window |
| conclusion | irrational | irrational | more than $k^2/2^{21}$ bits, one constant | height at least $2^{s^2/50}$ at each window |

**New here.**

- Period three on the ramp $4j+5+b_j$, for all eight phases, with a
  bound for finite prefixes.
- One proof for the periods 1, 2 and 3 and every phase, with explicit
  lower-order terms.
- A larger common power of the variable, $\tfrac23hn^3$ in place of
  $\tfrac56n^3$ at $h=2$, from a product of $m_j=\lfloor hj/(h+1)\rfloor$
  column operators in column $j$. It raises the constant of L13539 (b)
  from $0.0298$ to $0.0977$.
- Clause (d): a bound for finite prefixes that is uniform over a
  family with exponentially many prefixes, on windows where the bits
  are periodic and not constant. For windows of constant bits the
  method here would need a longer window than L3438 does, so L3438 is
  not recovered.
- Clause (e): the determinant on a window in the middle of a word.
  The local run lengths have an intercept $4s$, which adds
  $\tfrac43sn^2$ to the common power; and the prefix before the window
  is paid through the state at the window's start, at
  $2(\log_23-1)s^2$ bits. A window of $2.9s$ runs is then enough,
  where section 7 of L13539's proof needs about $48s$. The bound holds
  for every bit sequence with such a window, so it gives a class of
  bits that are not eventually periodic, with linearly many factors,
  each excluded with a cost. L3433 and L3438 do not reach these
  sequences: their longest constant factor has length two.

**The search behind these statements.** Run on 2 December 2026 over
the ledger, the research pages and the library's cards, for the run
lengths by their formulas (`ceil(j/3)`, `floor(l/p)`, `4j + 5`,
`j mod 3`), the words "three-phase", "period three", "period 3",
"four-phase", and the determinant by its grid (`i + 3j`, `i+hj`); and
for clause (e) the words "aperiodic", "nonperiodic", "not eventually
periodic", "2-automatic", "factor complexity", "phase switch",
"alternating window", "window in the middle", "translated window". The
rows of L3289, L3335, L3433, L3438, L12068, L13539 and L3166 were read
in full; the page on phase encodings was read for its table; the first
lines of L1464, L1466, L3000, L3001, L3281 to L3283, L3290, L3330,
L3341 and L3342, which are on the tape of L3335. No ramp of period
four is on file, no claim for every three-phase schedule, and no
determinant on a window that starts in the middle of a word.

## Standing

**Tier 0.** The standing of the proof, by source:

- **Written** on 2 December 2026 in one session of the outside model
  `gpt-6.2-astra`, as limits: $\liminf k^{-2}\log_2H\ge\delta_h/(h+2)^2$,
  with the remark that the choice of size can be improved to
  $\delta_h/(h^2+3h+3)$, and an unnamed constant for the family.
- **Derived again**, every display, by the page's author
  (Claude Fable 5.2). The proof page is that derivation. Its own
  additions are the explicit lower-order terms of clauses (b) and (c),
  the threshold $k\ge6$, and the constants $2^{-21}$ and $24576$ of
  clause (d). No one else has read those.
- **One adversarial reading** of the session's text by another session
  of `gpt-6.2-astra` on 2 December 2026, with its own programs; its
  sections on this statement were read in full for this card. Its
  verdict: the statement stands, for every phase, for rational starts
  of either sign, and with the constant $\delta_h/(h^2+3h+3)$. It
  checked every phase through period six at size 7, and its values of
  $(R_n,Q_n,V_n)$ at sizes 20 and 24 are the ones the formulas here
  give. For the family it found the limit constant
  $5.96\cdot10^{-7}$, above the $2^{-21}$ proved here. The reader is
  independent of the page's author by model family and not of the
  session that wrote the proof. No record of it is filed, so it gives
  no tier.
- **Clause (e)** was written on 2 December 2026 in a later step of
  the same outside work, with the constants $2^{-29}$, $14450$ and
  $s^2/50$. Its local coordinate, the determinant with the intercept,
  every explicit bound, the class and the count of factors were
  derived again by the page's author; section 7 of the proof page is
  that derivation. Read once and not claimed here: that the bits are
  2-automatic when the choices $e_m$ are periodic, and two
  consequences for other objects. One adversarial reading by another
  session of `gpt-6.2-astra` on the same day, with its own programs;
  its verdict and its sections on the word were read for this card.
  Its verdict: stands, with one repair of wording that this card
  follows: the count of factors is for the bits, not for the parity
  word, which has more than $L^2$ factors of length $L$. It reports
  that the printed theorem behind two phases gives, at one fixed
  phase, a bound of the order $k^{4/3}$ for the logarithm of the
  height; that was not checked here. No record is filed, so it gives
  no tier.
- **No claim and no printed theorem is used.**

## What it gives

- Eight more words excluded with a cost, and a family of positive
  entropy excluded with one cost.
- A class of words whose bits are not eventually periodic and have
  linearly many factors, each excluded with a cost.
- A bound that sees only a window: the bits before it are arbitrary.
- The exact period at which this determinant stops paying: three.

## What it does not give

- **Nothing for a word with no period**, the Thue–Morse bits among
  them.
  [[research/g2_divergence/growth_ceiling_l984/surviving_class|The page on the surviving class of the growth ceiling names that word as the first not excluded]].
- **Nothing at period four or more.** The bound is negative there; the
  true margin of $P_n$ after division by its whole content is not
  computed.
- **No floor for all words.** The claim moves no uniform bound.
- **The constants are not best possible.** At every size from 3 to 5
  and every phase, the coefficients of $P_n$ still share a factor 3.

## How to verify

Read the [proof page](_proof.md); sections 1 to 5 are clauses (a) to
(c), section 6 is clause (d) and section 7 is clause (e). Then rerun the evidence from the
repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13541_periodic_phase_ramp_exclusion/evidence/main.py

The [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No gap is known. The claim stands at tier 0 until an independent review
of the proof page is filed. The next word is one with no period.
