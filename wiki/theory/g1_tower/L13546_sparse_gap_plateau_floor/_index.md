---
name: theory/g1_tower/L13546_sparse_gap_plateau_floor
desc: |
  A linear floor for the integer that enters a plateau with one even
  step per block: for 64 <= M <= 2^(d/2) and a binary tape of spread
  at most one, every positive integer whose orbit begins with the M
  blocks 1^d 0^(1 + b_i) is at least 2^(dM/25). The forcing criterion
  of L13486 is shown to hold for every gap from one even step up, a
  forced convergent bounds the orbit at its full contact, and the
  numerical condition of L13487 is not used: it fails at these
  parameters. The bound is for the entering integer only. An
  author-recorded proof on two claims.
tags: []
sources: []
id: L13546
statement: |
  T is the shortcut map: T(x) = x/2 for even x and T(x) = (3x + 1)/2
  for odd x, and alpha = log2 3. Fix integers d >= 7 and a with
  d + 1 <= a <= floor(d alpha) - 2, and put G = a - d, D = 3^d,
  q = 2^a/D and u = 2^d/D. Windows b_0, ..., b_(n-1), s_i,
  c_i = 2^(s_i), H(z) = sum_(i<=n) c_i z^i, the block values y_i of an
  integer y that follows the window (its T-orbit begins with
  1^d 0^(G+b_0) ... 1^d 0^(G+b_(n-1))), convergents, their degrees
  and contacts, rho in [0, 1], e_i = s_i - rho i, Delta at least the
  spread of e_0, ..., e_n, and ht(m) = 1 + (m/2) log2 m + (m+1) Delta
  are those of L13486, which takes a = floor(d alpha) - 2. (a) Clauses
  (iii) and (iv) of L13486 hold for every such a: if y >= 2^8 follows
  the window, (Q, P) is a convergent of degree m >= 0 with contact at
  least N, 2m+1 <= N <= n, and
  d alpha (N - m - 1) > log2(y_N) + ht(m) + 1/100, then
  y Q(q) + (1 - u) P(q) = 0; and two consecutive convergents of
  degrees m < m' with 2m'+1 <= n do not both satisfy that inequality,
  each at some such N. (b) If y > 0 follows the window and (Q, P) is a
  convergent of degree m >= 1 with y Q(q) + (1 - u) P(q) = 0 and
  contact at least N, m < N <= n, then
  log2 y_N < d alpha m + (m/2) log2 m + (m+1) Delta + log2(2m).
  (c) Let a = d + 1 and let M be an integer with 64 <= M <= 2^(d/2).
  Let b_0, ..., b_(M-1) in {0, 1} be such that, for some rho in
  [0, 1], the numbers s_i - rho i, 0 <= i <= M, have maximum minus
  minimum at most 1. Then every positive integer whose T-orbit begins
  with the parity word 1^d 0^(1+b_0) ... 1^d 0^(1+b_(M-1)) is at least
  2^(dM/25). The bound is for the integer that enters the M blocks;
  nothing is asserted about tapes of larger spread or about M above
  2^(d/2). [map: shortcut T]
status: proved
tier: 0
depends_on: ["L13486", "L13487"]
created: 2026-12-02T23:48:00Z
updated: 2026-12-04T03:27:45Z
---

# theory/g1_tower/L13546_sparse_gap_plateau_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_proof|_proof]]: The proof of L13546. Where the block length enters the proofs of
L13486 and of Lemma D of L13487, and why each step holds for every
gap from one even step up; a bound for the orbit at the full
contact of a forced convergent; and the two inequalities, checked
on five ranges, that turn the forced shadow of the first window
into a contradiction for every entering value below 2^(dM/25).

[[theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence/_index|evidence/]]: Checks for the floor on the integer entering a plateau with one even
step per block: the steps of the forcing criterion at every allowed
block length, on integers that follow real windows; the identity and
the two bounds behind the estimate at full contact; the constants;
the fifteen polynomials and a grid for the two inequalities of the
proof; three small plateaus; and, in certified arithmetic, the
failure of the older numerical test at one set of parameters. No
forced convergent occurs in the runs, so the conclusion of the
theorem is not tested where it has content.

***

**The claim prices the integer that enters the blocks, on tapes of
spread at most one.** It says nothing about a word whose count of
long even runs wanders from a line, and nothing about an orbit that
reaches the plateau from elsewhere.

## Statement

**The setting.** $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd
$x$; $\alpha=\log_23$. Fix integers $d\ge7$ and $a$ with

$$
d+1\le a\le\lfloor d\alpha\rfloor-2,
$$

and put $G=a-d$, $D=3^d$, $q=2^a/D$ and $u=2^d/D$. A window is a word
$b_0,\dots,b_{n-1}$ in $\{0,1\}$; an integer $y$ follows it when its
orbit begins with $1^d0^{G+b_0}\cdots1^d0^{G+b_{n-1}}$, and $y_i$ is
its value after $i$ blocks. The series $H$, the convergents, their
degrees and contacts, the slope $\rho$, the spread bound $\Delta$ and
$\operatorname{ht}(m)=1+\tfrac m2\log_2m+(m+1)\Delta$ are those of
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486, which states them for the one block length $a=\lfloor d\alpha\rfloor-2$]].

**Claim.**

- **(a), every gap.** Clauses (iii) and (iv) of L13486 hold for every
  such $a$. If $y\ge2^8$ follows the window, $(Q,P)$ is a convergent of
  degree $m\ge0$ with contact at least $N$, $2m+1\le N\le n$, and
  $d\alpha(N-m-1)>\log_2y_N+\operatorname{ht}(m)+\tfrac1{100}$, then
  $yQ(q)+(1-u)P(q)=0$. Two consecutive convergents of degrees $m<m'$
  with $2m'+1\le n$ do not both satisfy that inequality.
- **(b), the orbit at full contact.** If $y>0$ follows the window and
  $(Q,P)$ is a convergent of degree $m\ge1$ with
  $yQ(q)+(1-u)P(q)=0$ and contact at least $N$, $m<N\le n$, then
  $\log_2y_N<d\alpha m+\tfrac m2\log_2m+(m+1)\Delta+\log_2(2m)$.
- **(c), the plateau with one even step.** Let $a=d+1$ and
  $64\le M\le2^{d/2}$. Let $b_0,\dots,b_{M-1}\in\{0,1\}$ be such that
  for some $\rho\in[0,1]$ the numbers $s_i-\rho i$, $0\le i\le M$,
  have maximum minus minimum at most 1. Then every positive integer
  whose orbit begins with $1^d0^{1+b_0}\cdots1^d0^{1+b_{M-1}}$ is at
  least $2^{dM/25}$.

## What it says

**A price that is linear in the length of the plateau.** The $M$
blocks have about $(d+1+\rho)M$ letters. The claim says that the
integer that enters them has more than $dM/25$ bits, for every depth
$d\ge12$ and every tape of spread at most one, whatever its slope.

**Why one window is enough.** If the entering integer had at most
$dM/25+1$ bits, the criterion of (a) would force a convergent of low
degree in the first window, with contact about $M/2$ beyond its
degree. By (b) the orbit at that contact would be small, of the order
of $2^{d\alpha m}$; the blocks make it grow by about $0.58\,d$ bits
each. The two cannot both hold.

**The older test is not used, and fails here.**
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 excludes a height B when a numerical condition (F) on the thresholds of all the windows holds]].
Read at the gap of this claim, (F) fails at $d=48$, $M=2^{24}$,
$\rho=0$, $B=\lfloor dM/25\rfloor$: the threshold of window 0 is
3182757, the last admissible window is 1489063, and the two sides of
(F) differ by about 220 millionths of $dM$ the wrong way. Clause (c)
holds there all the same, because (b) bounds the orbit at the full
contact $N$ where Lemma G of L13487 stops at $N-m$. Nothing in
L13487 is wrong: its statement has $M=2^{d-6}$ and takes (F) as a
hypothesis.

## What it does not give

- **Only the entering integer.** An orbit that arrives at the plateau
  after other letters is not bounded by (c) at its own start.
- **Spread at most one.** For larger spread the proof gives a bound
  only while $\Delta$ is small against $d$;
  [[theory/g1_tower/L13551_two_band_plateau_floor/_index|L13551 (tier 0) states one, for $d\ge600$ and spread up to about $d/100$]].
  The word
  $1^{M/2}0^{M/2}$ has spread at least $M/4$ at every slope, and the
  method loses its estimate of the minors there.
- **$M\le2^{d/2}$.** The proof uses
  $\tfrac12\log_2M<d/4$. It gives nothing for longer plateaus at the
  same depth.
  [[theory/g1_tower/L13558_balanced_plateau_floor_every_length/_index|L13558 (tier 0) has the balanced plateaus at every length, for $d\ge4$ and for rational followers, by a repetition in the word of gap choices]];
  a word of spread exactly one need not be balanced, and those stay
  with this claim.
  [[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568 (tier 0) has a floor of $3N/5$ bits for a tape of the blocks $1^{d+e}0^{1+g}$ at every depth $d\ge4$ and every length $N\ge N_0(h)$, when the kind of block changes at most $h$ times in each window $[s,4s)$; the threshold $N_0(h)$ is not effective]].
- **No statement on the constant.** $1/25$ is what the five ranges of
  the proof allow. On three plateaus with $d=12$ and $M=64$ the least
  positive follower has 832 bits or more, against $dM/25<31$.

## What was on file and what is new

- [[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1) is the criterion]],
  for $a=\lfloor d\alpha\rfloor-2$. Clause (a) extends its clauses
  (iii) and (iv) to every $a$ from $d+1$ up to that value.
- [[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1) excludes single heights B under (F)]],
  for $M=2^{d-6}$ at that same $a$.
- [[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0) bounds the followers of plateaus at the block length of L13486]]:
  its clause (d) gives $\log_2X>4(M_d-1-d)$ for words of width below 1
  and $d\ge512$, and its clause (c) a bound for $d\ge10^6$ under a
  spread condition on short factors.
- [[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507 (tier 0) bounds followers through a lattice of rows]],
  again at that block length.
- [[theory/g1_tower/L758_small_model_literal_exit/_index|L758 (tier 0) has blocks $1^d0^{g+b_i}$ with any gap $g\ge1$]],
  and proves a non-vanishing under a comparison hypothesis, not a
  floor.

**The search behind "new".** Run on 2 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed strings
and patterns: `plateau`, `dM/25`, `full contact`, `sparse gap`,
`bounded spread`, `forced convergent`, `forced shadow`, the block
words `1^d 0^(1 +` and `1^d 0^(G`, `a = d + 1`, and
`floor(d log2 3) - 2`. The block word with a general gap is on three
ledger rows, L758, L13486 and L13487; `plateau` is on sixteen, of
which L13487, L13507 and L13513 concern these blocks. No row or page
states a floor for the plateau with one even step per block, the
criterion of L13486 at another block length, or a bound at the full
contact of a forced convergent.

## Standing

**Tier 0, author-recorded.** No review record is filed.

- **The source.** The statement of (c) was proposed by a session of
  Claude Opus, as a consequence of L13486 and L13487 through (F). A
  session of `gpt-6.2-astra` proved it on 2 December 2026 by another
  route, clause (b), and found that (F) fails.
- **One reading.** Another session of `gpt-6.2-astra` read that proof
  on the same day and found it correct, with its own expansion of the
  fifteen polynomials and its own recomputation of the failure of
  (F). It is not independent of the prover; it is independent of this
  page's author by model family.
- **Derived again.** This page's author (Claude Fable 5.2) read the
  proof pages of L13486 and L13487 in full, listed where the block
  length enters, derived (b), section 4 of the proof and both tables,
  and proved Lemma D of L13487 again on the proof page for the present
  setting. The evidence expands the polynomials and recomputes the
  failure of (F) independently of the two sessions.
- **Read once, not derived.** The source's remarks on larger spread
  and its tables of least followers.

**Dependency roles.**
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1) is used by the statements of its clauses (i) and (ii), and through the proofs of its clauses (iii) and (iv), which are read again with another block length]].
The tier of L13486 covers its statement at
$a=\lfloor d\alpha\rfloor-2$; it does not cover clause (a) here.
[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1) is used through its proof: Lemma D and the lower bound for $\lvert Q(q)\rvert$ in Lemma G are proved again on the proof page]].
Its statement is not used.

## How to verify

Read the proof page with the proof page of L13486 beside it. Then run
the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence/main.py

## Roadmap

- [x] The same floor for blocks with two lengths of odd runs, and for
  spread growing with $d$:
  [[theory/g1_tower/L13551_two_band_plateau_floor/_index|L13551 (tier 0) proves it for $d\ge600$, with both run lengths in bands whose widths are small against $d$]].
- [ ] The second tape for $12\le d<600$, and what replaces the
  estimate of the minors when the spread is of the order of $M$.
- [ ] Review of clauses (a) to (c) under the verification contract.
