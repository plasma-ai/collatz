---
name: theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence
desc: |
  Exact checks for the comparison of path cost with the digits in base
  -3/2: the division and its uniqueness, the roundoff and the time a
  carry lives, the two counts of digits left by carries, the two-sided
  inequality for every integer up to 200000 with the least cost found
  by a search over all paths, the bound for products, the two bounds
  for the columns of consecutive squares, the scalar steps, and one
  shell of a census. No hypothesis is tested, and no floor.
tags: []
sources: []
created: 2026-12-02T23:16:00Z
updated: 2026-12-02T23:16:00Z
---

# theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|..]]

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13545_path_cost_negative_base_weight/evidence/main.py

Exit status 0 means every check passed. The full run has 14 checks
and takes a few seconds. `--quick` searches the paths up to 20000
instead of 200000 and leaves out the census shell; it has 13 checks.

Integers and rationals are exact. Floating point enters in two upper
bounds through $\log_{3/2}$, those of Lemma 2.2 and Theorem 5.1, each
compared with a margin of $10^{-9}$. The largest ratio of a count to
its bound is $0.806$ in the first and $0.166$ in the second.

**What the run checks.** Section numbers are those of the
[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_proof|proof page]].

1. **Section 1.** The expansion $2v=\sum_j\delta(G^jv)(-3/2)^j$ for
   $\lvert v\rvert\le3000$; uniqueness on the 126 digit strings of
   length at most 9 whose value is twice an integer; the roundoff of
   Lemma 1.2 for $\lvert e\rvert\le400$ and $j\le25$; and the two
   bounds of Lemma 1.3 for $\lvert e\rvert\le20000$.
2. **Section 2.** On 3000 random polynomials of height 2 the carries
   stay in $[-2,2]$ and at most $5s$ digits are non-zero. On 600
   random families, of heights up to $10^6$, the carries keep the
   value and the occupied places are at most the sum of Lemma 2.2.
3. **Theorem 3.1.** The least cost $d(m)$ for every $m\le200000$ comes
   from a search over all paths, which is complete because a path
   never decreases. Then $d(m)+1\le w(m)\le5(d(m)+1)$ for every such
   $m$; the largest ratio $w(m)/(d(m)+1)$ is 2, at $m=3$. On 6001
   integers the digits read upward are a path of cost $w(m)-1$, a
   least path written as the polynomial $K$ carries to the digits of
   $m$, and (3.2) holds.
4. **Theorem 4.1** on a grid of pairs up to 447, and the polynomial
   $-(1+Z)KK'$ on five pairs.
5. **Theorem 5.1** on a grid of roots up to 447 with
   $H\in\{1,2,3,8,30,100\}$, and the family $-(1+Z)(K+2h)^2$ on five
   roots.
6. **Theorem 5.2** on nine roots, among them $3^{40}$, $3^{64}$,
   $6^{25}$ and $2^{50}$, with $H\in\{3,9,30,100\}$: at each of the
   819 pairs of neighbouring empty places the row is affine with
   values and slope divisible by 9 and $q^jl^2<2$; and the count from
   below holds.
7. **The scalar steps** of sections 4 to 6: $e^{2/5}<3/2$,
   $(3/2)^2>11/5$, and the three inequalities in the proof of
   Theorem 6.3, on ranges of integers.
8. **Section 7.** In base $3/2$ with digits $-1,0,1$ the polynomial
   $-1+2Z$ has carries $0,0,1,1,\dots$ and digits all $-1$, and the
   first $L$ digits of $3^L+1$ are all $-1$, for $2\le L\le40$.
9. **One shell of a census** (full run only). Over the 19-bit roots
   the least $U(m,19)$ is 49, first at 276691; over those divisible
   by $6^5$ it is 54, first at 279936. These are the two entries for
   $b=19$ of the table that the claim's page reports.

**What the run does not check.** No hypothesis: not (T), not
P($\beta$), not S($\eta$). The second half of Theorem 6.3 concerns
paths with very few paid edges, which may not exist; only its scalar
inequalities are checked. The other rows of the reported census and
the reported constructions of long empty intervals are not rerun.
