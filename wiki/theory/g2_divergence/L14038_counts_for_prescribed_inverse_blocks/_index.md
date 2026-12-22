---
name: theory/g2_divergence/L14038_counts_for_prescribed_inverse_blocks
desc: |
  Count odd ancestors in each ternary class at a common time.
  The matrix of word counts has an explicit rank, even past
  the end of exact uniformity.
tags: []
sources: []
id: L14038
statement: |
  Let B>=3, N,q>=1 be integers. Put L=2*3^(B-1), H=q+2N.
  For e=0 or 3 set A=L+1+2e and K=NA. Apply N independent
  maps F_a(z)=(9z+2^a+3)/2^A with a uniform in [1+e,L+e].
  Index rows by units z mod 3^q and columns by units mod 3^H.
  Put b=min(q,B-2) and u_j=2*3^(j-1). The transition matrix
  has rank 1+u_q-u_b. A probability mixture of rows is uniform
  iff its input weights are constant within each class mod 3^b.
  Each row is uniform iff q<=B-2.
  At B=327502, N=240000 and q<=3638128 the absolute error
  per entry from 3/(2*3^H) is less than 3^(-6420000).
  For q<=3561250 the error is below 3^(-6640000).
  Also, uniformly for q>=N as N tends to infinity, one can
  choose B with log_3 K ~ q/log_2 N and error below 3^(-2H).
  Both error bounds hold even at nonunit inputs. In either
  error range, with the indicated B, for each positive integer
  x prime to three and each class mod 3^q, more than L^N/3^H
  distinct positive odd starts in that class reach x after K
  shortcut steps with 2N odd departures. For e=3 these starts
  can be chosen with all preceding states strictly above x.
  For the finite parameters put n=100000, or n=80000 when
  q<=3561250. For the growing choice put n=ceil(N/log_2 N).
  Each legal prefix of N-n inverse blocks from x ending at a
  unit leaves more than L^n/3^(q+2n) such starts per input class.
  [map: shortcut T, ordinary C and Syracuse S]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T07:37:19Z
updated: 2026-12-19T22:09:17Z
---

# theory/g2_divergence/L14038_counts_for_prescribed_inverse_blocks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14038_counts_for_prescribed_inverse_blocks/_proof|_proof]]: Compute the surviving characters, bound the scalar sums by
repeated differencing and reverse each accepted word.

***

Choose $N$ successive pairs of shortcut lengths $(a,A-a)$ independently.
The last length may stop at an even target before the odd return.
All words have the same total. There are two ways to choose
the alphabet. Taking $e=0$ gives the blocks of
[[theory/g2_divergence/L13549_common_total_modular_bridge/_index|L13549]].
Taking $e=3$ gives gaps of at least four and forces first arrival
in the inverse construction.

## Statement

For integers $B\ge3$, $N,q\ge1$ and $e\in\{0,3\}$ set
$$
 L=2\cdot3^{B-1},\quad A=L+1+2e,\quad H=q+2N,\quad K=NA .
$$
Choose each label $a$ uniformly from $1+e,\ldots,L+e$.
From an input $z\bmod3^q$ apply the maps
$F_a(z)=(9z+2^a+3)/2^A$ in order to obtain $Y\bmod3^H$.
The output is a unit and is independent of the lift of $z$.
Write $P(z,r)=\Pr(Y=r)$ and $u_j=2\cdot3^{j-1}$.

1. On unit rows and unit columns the rank of $P$ is $1+u_q-u_b$,
   where $b=\min(q,B-2)$. A probability distribution on unit inputs
   produces uniform output exactly when its weights are constant
   within each class modulo $3^b$. The minimum possible support
   for this is $3^{q-b}$. For a fixed input, exact uniformity holds
   precisely when $q\le B-2$.
2. For $B=327502$, $N=240000$ and $1\le q\le3638128$,
   $$|P(z,r)-1/u_H|<3^{-6420000}.$$
   For $q\le3561250$ the bound improves to $3^{-6640000}$.
   The cutoff for exact uniformity is $q=327500$.
3. For all sufficiently large $N$ and every $q\ge N$, one can choose
   $B$ with $\log_3 K\sim q/\log_2 N$ uniformly and
   $$|P(z,r)-1/u_H|<3^{-2H}.$$

The pointwise estimates hold for every input class $z$ and every
unit $r$. In either range, choose a positive integer $x$ prime
to three. In each class $z\bmod3^q$ there are more than
$L^N3^{-H}$ distinct odd positive integers reaching $x$ after
$K$ shortcut steps with $2N$ odd departures. For $e=3$ the starts can be
chosen with all preceding states strictly above $x$.

In item 2 take $n=100000$, or $n=80000$ when $q\le3561250$.
For the same choice of $B$ as in item 3 take $n=\lceil N/\log_2 N\rceil$.
In each case prescribe the first $N-n$ inverse blocks from $x$,
requiring integral steps and a final value prime to three. Each pair is undone by
$I_{A-a}$ followed by $I_a$, where $I_s(v)=(2^sv-1)/3$.
For each such prescription, more than $L^n3^{-(q+2n)}$ of the starts
in each class realize that same inverse prefix.

## Roadmap

The finite count gives the multiplicity needed in
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|Section 14.4, (84)]]
at $q=3561250$. It uses no imported exponential sum estimate.
For an even root the last odd return continues to its odd part.
No first arrival is asserted for $e=0$. This count does not force an ancestor
smaller than a prescribed start in the component.
