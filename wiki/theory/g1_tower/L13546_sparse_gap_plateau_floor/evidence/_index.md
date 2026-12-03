---
name: theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence
desc: |
  Checks for the floor on the integer entering a plateau with one even
  step per block: the steps of the forcing criterion at every allowed
  block length, on integers that follow real windows; the identity and
  the two bounds behind the estimate at full contact; the constants;
  the fifteen polynomials and a grid for the two inequalities of the
  proof; three small plateaus; and, in certified arithmetic, the
  failure of the older numerical test at one set of parameters. No
  forced convergent occurs in the runs, so the conclusion of the
  theorem is not tested where it has content.
tags: []
sources: []
created: 2026-12-02T23:48:00Z
updated: 2026-12-02T23:48:00Z
---

# theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence

[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_index|..]]

[[theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13546_sparse_gap_plateau_floor/evidence/main.py

Exit status 0 means every check passed. The full run has 9 checks and
takes a few seconds; `--quick` uses the depths 7 and 9 and windows of
8 and 12 blocks, and has the same 9 checks.

Integers and rationals are exact. Comparisons with powers of 2 that
have rational exponents are made after raising both sides to a common
power. The last check uses certified balls at 200 bits and stops if a
comparison is undecided.

**What the run checks.** Section numbers are those of the
[[theory/g1_tower/L13546_sparse_gap_plateau_floor/_proof|proof page]].

1. **Lemma 1.1, its steps.** For $d=7,8,9,12$ and every block length
   $d+1\le a\le\lfloor d\log_23\rfloor-2$, twelve pairs in all, and
   180 windows of 8, 12 and 16 blocks: the least follower above $2^8$
   replays its word under the map; the block recursion and
   $y_{i+1}>2y_i$; the window identity with $1-u\le\eta_N<2$; and at
   1609 pairs of a convergent and a contact index, $I$ is an integer,
   $v_2(I)\ge aN+\mu_N(Q)$ and $\lvert I\rvert<D^{m+1}(y+2)\lvert Q\rvert_q$.
2. **Lemma 3.1, its identity and its two bounds,** at 2759 pairs of a
   convergent of degree $m\ge1$ and an index $N$ with $m<N$ up to the
   contact, with $\rho$ the mean slope of the window.
3. **The constants** $2^{1584}<3^{1000}<2^{1585}$, and in the four
   ranges with a fixed $H$: $(M-1)/2<4^H$ at the largest $M$ and
   $k>0$ at the least $d$.
4. **The fifteen polynomials** of section 4, expanded in $t=d-D_0$
   and $z=M-M_0$ by exact rationals: the constant terms are those of
   the table and no coefficient is negative.
5. **A grid.** $\Omega\ge0$ and $\Psi\ge0$ at $B=dM/25+1$ on 77015
   points $(d,M,r)$ with $12\le d<80$ and
   $r\in\{0,\tfrac14,\tfrac12,\tfrac34,1\}$.
6. **Three plateaus** with $d=12$, $M=64$ and the tapes $0^{64}$,
   $1^{64}$, $(01)^{32}$: the least positive follower has 832 bits or
   more.
7. **The older test.** For $d=48$, $M=2^{24}$, $\rho=0$, $\Delta=1$,
   $B=\lfloor dM/25\rfloor=32212254$ and $a=d+1$: the threshold of
   window 0 is 3182757, the last admissible window is 1489063, and
   the condition (F) of
   [[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487, the numerical hypothesis of its exclusion]],
   fails, its two sides differing by between $-220$ and $-219$
   millionths of $dM$. The margin of the threshold inequality is
   checked to increase with the degree, which makes the two searches
   valid.

**What the run does not check.** Lemma 2.1 is a case analysis and is
not run. No window in the runs has a forced convergent (the run
counts them), since the followers found are large; so Lemma 3.1 is
checked through its
identity and its two bounds, not through its conclusion, and clause
(c) is checked only on three plateaus where it is far from sharp.
