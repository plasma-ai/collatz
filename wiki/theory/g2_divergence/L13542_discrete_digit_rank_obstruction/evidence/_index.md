---
name: theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence
desc: |
  Exact checks for the obstruction to a digit reader as a rank for the
  even-step floor: the two steps in y = n + 1, three readers that have
  all the hypotheses but one, the reader of n + 1 on the digits of n,
  every step of the passage to a finite automaton on a function with
  four states, the family of orbit segments for every marker of at
  most five digits, the count of windows over a period, and the
  lengths of the two ends.
tags: []
sources: []
created: 2026-12-02T20:55:00Z
updated: 2026-12-02T20:55:00Z
---

# theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence

[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|..]]

[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13542_discrete_digit_rank_obstruction/evidence/main.py

Exit status 0 means every check passed. Everything is exact: integers
and rational numbers. The run takes a few seconds and has no quick
mode of its own; `--quick` runs the same checks.

**What the run checks.** Section numbers are those of the
[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_proof|proof page]].

1. **The steps** (section 0), for $1\le n\le4000$: an odd step is
   $2u\to3u$ and an even step is $2u-1\to u$ in $y=n+1$.
2. **Three readers that have all but one hypothesis** (section 6).
   $v_2(y)$ as a reader with three states from the lowest digit, with
   $v_2(2u)=1+v_2(3u)$ and a rise of $r$ at the even step from
   $2^{r+1}-1$. $-(2b(y)+s(y))$ as a reader with four states from the
   highest digit, with (ii) and with (iii) at $K=3$ for $u<2^{15}$,
   and negative values.
3. **The carry** (section 1). For 24 readers with integer entries in
   $[-2,2]$, of sizes 1, 2 and 3 and both reading orders, the
   representation of twice the size gives $G([1w]_2+1)$ on every word
   $w$ of length at most 9.
4. **The passage to an automaton** (section 2), on a function with
   four states: the letter 1 turns three states with the charges
   $2,-1,0$ and the letter 0 returns to the first. With $p=6$: the
   power formula (2) on the words of length at most 6; $D_PYD_Q=0$ on
   the words of length at most 3; the ideal, of dimension 1, with
   $\mathcal I^2=0$; the quotient $\Phi$, with 12 elements, which
   holds the class of every word of length at most 11; the identity
   (3) on the 1023 words of length at most 9; one accepting run on
   each, with charges that sum to the value; an automaton of 144
   states with 72 negative charges and no cycle of negative charge;
   and nonnegative integer charges after the shift, with the same
   values. The representative of a class is the last word of length at
   most 6 in it, which gives charges of both signs.
5. **The family** (section 3). For the 62 markers of at most five
   digits, $d\in\{1,2,4\}$ and $m\in\{3,10,29\}$: Lemma 3.1, Lemma 3.2
   on four values of $t$, the common low digits of the two ends, and
   Lemma 3.3 (a), (b), (c) at every position.
6. **The windows** (Lemma 3.3 (d), (e)). The order of 2 modulo $3^k$
   for $k\le8$; the count of each window over the units for $k\le7$
   and $J\le6$; and the frequencies of the windows of 3 digits on one
   member with period 54.
7. **The lengths** (section 5.5), on three members with the marker 5
   modulo 64, which has five even steps: the end is longer than the
   start by more than $N/2$ digits, both have at most $4N$, and
   $-q+\kappa e_0<-2N/3$ for $\kappa\le5$.

**What the run does not check.** The passage from a real
representation to integer matrices (section 2.1), which is linear
algebra; the printed theorem of section 2.4, of which the run sees one
finite quotient; and the two bounds of section 4, which are statements
about all long words. The run checks the arithmetic that section 5
feeds to them.
