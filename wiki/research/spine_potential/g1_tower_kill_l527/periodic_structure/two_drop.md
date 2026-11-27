---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/two_drop
desc: |
  Exact two-drop power congruence and its bounded-depth obstruction, with finite native and control fixtures.
tags: []
sources: []
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T23:23:54Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/two_drop

***

Fix $Q=q^d$ for $q=3$ or $5$, toll $\sigma\in\{-1,1\}$ in the
native or control domains, and floor $h\ge1$. Set $A=2^h$ and
$P_j=(Q^j-A^j)/(Q-A)$. Choose $r,s\ge1$, $t=r+s$, total excess
$E\ge2$, and $1\le e<E$. The word is

$$w=(h^{r-1},h+e,h^{s-1},h+E-e),$$

where $h^{r-1}$ denotes a string of $r-1$ letters, not exponentiation.
Every letter is at least $h$. Unlike the independently selectable prefix
strips, this word can accumulate discrepancy proportional to $dt$ through
long low-letter runs.

## Held closure reduction

The exact composition formula of
[[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762]] gives

$$S_w=U+V2^e,\quad U=Q^sP_r,\quad V=A^rP_s,\quad
\Delta=A^t2^E-Q^t.$$

First require $\sigma\Delta>0$ and put $D=|\Delta|$,
$g=\gcd(V,D)$. There is no integer closure unless $g\mid U$. When
that holds, put $D'=D/g$. Since $V/g$ is invertible modulo $D'$,
closure is equivalent to

$$2^e\equiv-(U/g)(V/g)^{-1}\pmod{D'},\qquad1\le e\le E-1. \tag{1}$$

When $D'=1$ the congruence is vacuous. A successful word recovers one
positive integer cycle with all exact valuations and natural-unit banks;
there is no additional rational-to-integer step hidden after (1).

The run sums have strong divisibility:

$$\gcd(P_r,P_s)=P_{\gcd(r,s)}.$$

Indeed, for $m\ge n$,
$P_m-Q^{m-n}P_n=A^nP_{m-n}$ and $\gcd(P_n,A)=1$. Euclid's algorithm
reduces the gcd of two run sums to the run sum at the gcd of the indices.
Because $D$ is coprime to $AQ$, if $\gcd(r,s)=1$ then any $g>1$ is a
conclusive rejection: $g\mid U,V$ would force $g\mid P_r,P_s$.

## Uniform obstruction and replacement

For native $(q,\sigma)=(3,1)$, this class cannot supply unbounded depth
at any fixed floor. The run-coordinate theorem
[[theory/g1_tower/L10772_bounded_drop_depth_obstruction/_index|L10772]]
bounds depth whenever the number of above-floor letters is bounded, even
when their lengths and excesses vary freely. At floor one it excludes all
two-drop words for every $d\ge213$.

Thus (1) remains an exact arithmetic reduction, but a solution at unbounded
depth is a false requirement in this subclass. Factoring its run sums or
finding a discrete logarithm outside the required exponent interval cannot
repair that failure. The replacement
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|fresh
complement construction]] permits an unrestricted number of drops in its
partner. Its small-inverse and full-decoding selection is open; no conclusion
for the unrestricted target follows from excluding two drops.

## Exact finite first test

The evidence retains the exact selected nearest-clock product windows for
$(q,\sigma)=(3,1),(3,-1),(5,1)$, $1\le d\le12$, and adds the
negative-three seven-bank control at $(N,t)=(11,7)$. It checks all run
splits and every allowed excess split for $t\le128$ and
$h\in\{1,2,4\}$. This comprises 161 clock/floor cases and 2,714,969
tested two-drop words after conclusive gcd rejections; 46 larger clocks
are explicitly outside that test. It verifies the congruence against
direct numerator divisibility, the run-sum gcd, and every successful edge.

The twelve one/two-drop hits, with rotations and repeated floor choices
counted as tested, are the known native depth-one fixed point and known
controls. In particular the controls include

$$Q=3,\ \sigma=-1:\quad
17\xrightarrow{(1,1,1,2,1,1,4)}17,$$

and

$$Q=5,\ \sigma=1:\quad
13\xrightarrow{(1,1,5)}13,\qquad
17\xrightarrow{(1,3,3)}17.$$

These are finite checks of the exact congruence, not an existence theorem at
unbounded native depth and not an absence theorem outside the listed
inputs. The full deterministic rerun and its explicit skip records are
described on the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|evidence
page]].
