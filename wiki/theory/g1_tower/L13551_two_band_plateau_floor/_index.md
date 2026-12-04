---
name: theory/g1_tower/L13551_two_band_plateau_floor
desc: |
  A floor for the integer that enters a plateau whose odd and even run
  lengths vary: if the excess of the odd runs over d and of the even
  runs over 1 each stay within a band about a line, and the two widths
  are small against d, then every positive integer whose orbit begins
  with the M blocks is at least 2^(dM/25), for d >= 600 and
  64 <= M <= 2^(d/2). The proof weighs the coefficients of the block
  identity at the places infinity, 2 and 3, forces a convergent of low
  degree, and bounds the orbit at its full contact. It covers two
  binary tapes of spread at most one, and every pair of binary tapes
  when M <= d/100.
tags: []
sources: []
id: L13551
statement: |
  T is the shortcut map: T(x) = x/2 for even x and T(x) = (3x + 1)/2
  for odd x, and alpha = log2 3. Let d >= 600 and M be integers with
  64 <= M <= 2^(d/2), and let o_0, ..., o_(M-1) and l_0, ..., l_(M-1)
  be positive integers. Put s_i = sum_(j<i) (l_j - 1) and
  t_i = sum_(j<i) (o_j - d) for 0 <= i <= M. Suppose that for some
  rho and sigma in [0, 1] the numbers s_i - rho i, 0 <= i <= M, have
  maximum minus minimum at most Delta_b, the numbers t_i - sigma i,
  0 <= i <= M, have maximum minus minimum at most Delta_t, and
  W = Delta_b + alpha (Delta_t + 2) <= d/100. (a) Every positive
  integer whose T-orbit begins with the parity word
  1^(o_0) 0^(l_0) ... 1^(o_(M-1)) 0^(l_(M-1)) is at least 2^(dM/25).
  (b) In particular the hypothesis holds, and so does the conclusion,
  when every o_i is d or d + 1, every l_i is 1 or 2, and Delta_b <= 1
  and Delta_t <= 1 for some rho and sigma in [0, 1]; and for every
  choice of the o_i in {d, d + 1} and of the l_i in {1, 2} when
  64 <= M <= d/100. The bound is for the integer that enters the M
  blocks; nothing is asserted for W above d/100 or for M above
  2^(d/2). [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13486
created: 2026-12-03T03:31:00Z
updated: 2026-12-04T04:00:22Z
---

# theory/g1_tower/L13551_two_band_plateau_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13551_two_band_plateau_floor/_proof|_proof]]: Proof of the floor for the integer entering a plateau whose odd and
even run lengths stay in two bands: the shifted block identity, the
heights of its coefficients at the places infinity, 2 and 3, the
minors of a convergent, the integer whose size and divisibility
force a row, the comparison that finds a forced row of low degree,
the orbit at the full contact of that row, and the constants on two
ranges of M.

[[theory/g1_tower/L13551_two_band_plateau_floor/evidence/_index|evidence/]]: Checks for the floor on the integer entering a plateau whose run
lengths stay in two bands: the block identity, the heights of its
coefficients at three places, the minors, and the size and
divisibility of the integer that forces a row, on windows of real
orbits with varying run lengths; the constants of the two ranges;
the comparison lemma's algebra; the spread of binary tapes; and the
conclusion on six words at the least depth of the claim. No forced
row occurs in the runs, so the conclusion of the theorem is not
tested where it has content.

***

**The claim prices the integer that enters the blocks, when both run
lengths stay in bands that are narrow against $d$.** It says nothing
about a word whose run lengths wander further, and nothing about an
orbit that reaches the plateau from elsewhere.

## Statement

**The setting.** $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd
$x$; $\alpha=\log_23$. Let $d\ge600$ and $M$ be integers with
$64\le M\le2^{d/2}$, and let $o_0,\dots,o_{M-1}$ and
$\ell_0,\dots,\ell_{M-1}$ be positive integers. Block $i$ is the word
$1^{o_i}0^{\ell_i}$: $o_i$ odd letters, then $\ell_i$ even letters. Put

$$
s_i=\sum_{j<i}(\ell_j-1),\qquad t_i=\sum_{j<i}(o_j-d)\qquad(0\le i\le M).
$$

**The two bands.** Suppose that for some $\rho$ and $\sigma$ in
$[0,1]$,

$$
\max_i(s_i-\rho i)-\min_i(s_i-\rho i)\le\Delta_b,\qquad
\max_i(t_i-\sigma i)-\min_i(t_i-\sigma i)\le\Delta_t,
$$

over $0\le i\le M$, and that

$$
W=\Delta_b+\alpha(\Delta_t+2)\le\frac d{100}.
$$

**Claim.**

- **(a)** Every positive integer whose orbit begins with
  $1^{o_0}0^{\ell_0}\cdots1^{o_{M-1}}0^{\ell_{M-1}}$ is at least
  $2^{dM/25}$.
- **(b)** In particular this holds when every $o_i$ is $d$ or $d+1$,
  every $\ell_i$ is 1 or 2, and both sequences have spread at most
  one, $\Delta_b\le1$ and $\Delta_t\le1$, for some slopes in $[0,1]$.
  And it holds for every choice of the $o_i$ in $\{d,d+1\}$ and of the
  $\ell_i$ in $\{1,2\}$ when $64\le M\le d/100$.

## What it says

**The same price as for one tape, with a second tape and with wider
bands.**
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|L13546 (tier 0), clause (c), has the floor $2^{dM/25}$ for blocks $1^d0^{1+b_i}$ with one binary tape of spread at most one]],
for every $d\ge12$. Here the odd runs vary too, the run lengths need
not be binary, and the two spreads may grow with $d$, up to
$W\le d/100$. The price is the range of $d$: the constants of the
proof need $d\ge600$.

**A single run may jump.** The hypothesis is on the two bands only. A
run of $d+5$ odd letters, or of 4 even ones, is allowed when the
prefix sums stay within the bands; the slopes are at most one, so
such runs are isolated.

**How the second tape enters.** With $z=y+1$ the blocks give
$z_0+u\sum_{i<N}h_iq^i=A_Nq^Nz_N$, where $u=(2/3)^d$, $q=2u$, and the
coefficients $h_i=2^{s_i}(2/3)^{t_{i+1}}(2^{\ell_i}-1)$ now carry
powers of 3 in their denominators. The proof weighs them at three
places: their size, their valuation at 2 and their valuation at 3,
each along a line with a spread. The three slopes satisfy
$h+\alpha\sigma=r$, and this identity removes every term in the
square of the degree from the comparison of size and divisibility.
The rest is the argument of L13546: a convergent of low degree is
forced, and the orbit at its full contact is too small for the growth
of about $0.58\,d$ bits per block.

**All orderings, for short plateaus.** A binary tape has spread at
most $M/4$ about its own mean slope. So when $M\le d/100$ no
condition on the order of the letters is needed.

## What it does not give

- **Only the entering integer.** An orbit that arrives at the plateau
  after other letters is not bounded at its own start.
- **$d\ge600$ and $W\le d/100$.** Below that depth, and for bands of
  width comparable to $d$, the proof gives nothing. For two binary
  tapes of spread at most one, L13546 (c) covers $d\ge12$ only when
  the odd runs are all equal.
- **$M\le2^{d/2}$**, as in L13546.
  [[theory/g1_tower/L13568_bounded_bend_block_tape_floor/_index|L13568 (tier 0) has a floor of $3N/5$ bits for a tape of the four blocks $1^{d+e}0^{1+g}$ at every depth $d\ge4$ and every length $N\ge N_0(h)$, when the kind of block changes at most $h$ times in each window $[s,4s)$; the threshold $N_0(h)$ is not effective]].
- **No statement on the constant.** $1/25$ is what the two ranges of
  the proof allow, and the second has little room. On six words with
  $d=600$ and $M=64$ the least positive follower has more than 38000
  bits, against $dM/25=1536$.
- **Nothing for a sparse word in general.** The claim is for words
  that are plateaus in this sense. It is not a floor for every word
  with few even letters.
- **No two independent rows at every cut, for free tapes.** A report,
  in its own notation: when both tapes are $0^k1^m$ and the word is
  cut between the two runs, every row of bidegree $(n,s)$ with both
  contacts and $n+s\le k$ is a multiple of $(1-U)Z+U$. So two rows of
  degree 1 are proportional at the point, and the descent of L772 has
  no pair to start from. These words are a barrier for that method
  and no counterexample to a floor for every pair of tapes.
  [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|A page of reports has this in its section on block words with two free tapes, judged by a second reader and not derived there, with a bound on the pasts of least followers that is equivalent to the floor for every pair of tapes]].

## What was on file and what is new

- L13546 (c), above, for one tape.
  [[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1) and]]
  [[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 (tier 1) concern blocks $1^d0^{G+b_i}$ with equal odd runs]],
  at the largest gap $G$.
- [[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (tier 0) bounds the followers of plateaus with equal odd runs]],
  and its clause (c) has a spread condition on short factors for
  $d\ge10^6$.

**The search behind "new".** Run on 3 December 2026 over the ledger,
the research pages, the theory pages and the library, by fixed
strings: `two lengths`, `two-length`, `second tape`, `two bands`,
`two tapes`, `both tapes`, `varying run`, `dM/25`, `d/100`,
`plateau`, and the block word `1^(o_`. `dM/25` is on one ledger row,
L13546; `plateau` is on seventeen, of which L13487, L13507, L13513 and
L13546 concern blocks of this kind, all with equal odd runs. The
strings `two lengths` and `second tape` occur on the card of L13546,
in its roadmap. No row or page states a floor for a plateau with two
lengths of odd runs or with run lengths in two bands.

## Standing

**Tier 0, author-recorded.** No review record is filed.

- **The source.** A session of `gpt-6.2-astra` wrote the proof on
  2 December 2026, first for two binary tapes and then, as an
  extension, for arbitrary run lengths in the two bands.
- **One reading.** Another session of `gpt-6.2-astra` read it and
  found it correct. It is not independent of the writer; it is
  independent of this page's author by model family.
- **Derived again.** This page's author (Claude Fable 5.2) derived
  every step of the proof page, in the general form from the start:
  the block identity, the three heights and the four bounds of
  Lemma 2.2, the minors, the integer of Lemma 4.1 with its valuation
  and its size, the comparison of Lemma 5.1, the bound at full
  contact, the table of section 7 and claim (b). Section 3 of the
  proof page of L13486 was read again in full for the property of the
  coefficients that it uses.
- **Read once, not derived.** The source's bound $2^{dM/256}$ for two
  binary tapes of spread at most one at every $d\ge9$, with its finite
  certificate for $12\le d\le23$; and its remarks on three irregular
  schedules.

**Dependency roles.**
[[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 (tier 1) is used through the proof of its clause (i), the formal facts on convergents]]:
that clause is stated for coefficients that are powers of 2, and its
proof uses only that they are rational with constant term 1, which
holds here after division by $h_0$. The tier of L13486 covers its
statement; it does not cover this use. Its clauses (ii) to (iv) are
not used: the bounds on the minors and the forcing are proved on the
proof page at three places.

## How to verify

Read the proof page, with section 3 of the proof page of L13486 beside
it. Then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13551_two_band_plateau_floor/evidence/main.py

## Roadmap

- [ ] Review of claims (a) and (b) under the verification contract.
- [ ] Two binary tapes of spread at most one at every depth: a bound
  $2^{dM/256}$ for $d\ge9$ is written and read once; it is not filed.
- [ ] Bands of width comparable to $d$, and plateaus longer than
  $2^{d/2}$.
