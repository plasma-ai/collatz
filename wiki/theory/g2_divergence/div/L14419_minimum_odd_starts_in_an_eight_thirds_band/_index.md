---
name: theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band
desc: |
  For an odd start x above one whose first n odd returns
  stay in [x,8x/3), the square of x exceeds 3^n through
  n=136. At any length a failure must still span more than
  a factor of two after any five sites are trimmed from
  the ends. This leaves the general square bound open.
tags: []
sources: []
id: L14419
statement: |
  For positive odd y let S(y)=(3y+1)/2^v2(3y+1), where v2
  counts factors of two. For integer n>=1 let M(n) be the
  least odd x>1 with x<=S^j(x)<8x/3 for all 0<=j<=n.
  M(n) exists for every n. M(92)=321637874265795117872759933291431
  and M(n)^2>3^n for 1<=n<=136. At any length n, if an
  odd x>1 satisfies the same band conditions and x^2<=3^n,
  then n>=137 and every consecutive segment of at least n-4
  of the n+1 sites has maximum strictly greater than twice
  its minimum. [map: odd Syracuse]
status: proved
tier: 0
depends_on:
  - L348
created: 2026-12-23T03:05:22Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/_proof|_proof]]: Enumerate exact residue classes by two lists of subset sums.
After shortening a putative failure, a repeated halving word
in one octave would force both a large power of three in the
endpoint difference and a smaller upper bound on that difference.

[[theory/g2_divergence/div/L14419_minimum_odd_starts_in_an_eight_thirds_band/evidence/_index|evidence/]]: Check twelve minima by exact iteration and modular subset
sums. Verify the overlapping ranges through 136 and the
largest circular gap ratio for the first 53 phases.

***

**An odd start $x>1$ whose first $n$ odd returns stay in
$[x,8x/3)$ must exceed $3^{n/2}$ through $n=136$. Any failure
at a later date must span more than a factor of two even
after trimming five sites from the ends.**

## Statement

For a positive odd integer $y$, let
$S(y)=(3y+1)/2^{v_2(3y+1)}$, where $v_2$ counts factors of
two. Write $x_j=S^j(x)$ and, for each integer $n\ge1$, put
$$
 M(n)=\min\{x>1\text{ odd}: x\le x_j<8x/3
                         \text{ for all }0\le j\le n\}.
$$
The minimum exists for every $n$. We have
$$
 M(92)=321637874265795117872759933291431,\qquad
 M(n)^2>3^n\quad(1\le n\le136).
$$
For any $n$, suppose an odd $x>1$ passes the band test and
$x^2\le3^n$. Then $n\ge137$ and for all integers $a,b\ge0$
with $a+b\le5$,
$$
 \max_{a\le j\le n-b}x_j>2\min_{a\le j\le n-b}x_j.
$$

## What it says

Twelve exact minima suffice for the finite bound. The last one
excludes every length from $92$ through $136$ by monotonicity.
For longer tests the spread condition applies to all blocks of
at least $n-4$ consecutive sites. Only the odd sites count.
The initial site is included, and the argument allows repeats
in the band.

## What it does not give

The argument gives no length bound when all the tested
segments span a factor greater than two. It leaves
$M(n)^2>3^n$ at general lengths open. A departure from the
band can be a rise through its upper edge.

## What was on file and what is new

L13056 gives a sharp bound at ratio $5/2$ for a restricted
language of halving counts and constructs arbitrarily large
starts at ratio $8/3$. The minimum here ranges over all
halving words. L13872 concerns threefold confinement at
every shortcut step. In the present band a departure from
$y>2x$ can pass through $(3y+1)/2>3x$ before the next odd
site. L14033 gives an asymptotic power bound on the length
of an odd stay, including this ratio, under a linear form
estimate. Here the cutoff and the restriction after trimming
are effective and use no such estimate.

**The search behind "new".** A search on 2026-12-23 of
the ledger, theory and research pages and library cards
covered odd residence, threefold residence, odd stays,
paired dwell, one-octave cycles, minimum starts, $8x/3$ and
the values of $M(65)$ and $M(92)$. This compares results
within the corpus. No literature search was made.

## Standing

Proved at tier 0. The minimum problem and the trimming
statement come from working notes on odd returns. Two
separate Astra readers checked the argument in those notes,
including the reduction to exact residues. Each
recomputed the seven larger minima through $M(92)$.
These readings were separate from this writeup. No
independence from the writers of the notes is assumed.
The card author derived the cutoff, minimization and
trimming argument and wrote and ran the finite checks.

**Dependency roles.** The tier 0
[[theory/g2_divergence/div/L348_run_count_law_kernel/_index|L348(a,c)]]
gives the ordered branches in a single octave and the bound
of $\ell+1$ distinct halving words of length $\ell$ in it.
The branch order excludes a cycle there by the gap calculation
in the proof. The word count forces two equal occurrences.

## How to verify

In the [proof](_proof.md), check the upper edge at index
$j+1$, the last odd bit in the residue test and wraparound
in the sorted list. The [exact checks](evidence/_index.md)
recompute the minima, verify the power ranges and bound
the circular gaps of the first $53$ phases. For the
all-length restriction, check the return of the ordered
pair around a cycle and compare the two bounds on the
difference of the endpoints of equal words.

## Roadmap

The next question is whether a path satisfying the spread
condition can pass the band test with $x^2\le3^n$.
