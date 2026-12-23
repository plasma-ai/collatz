---
name: theory/models_computation/tao_power_rate/L14312_early_meetings_near_a_translation
desc: |
  A bijection between consecutive intervals of length 3^m
  preserves prescribed residues and stays close to translation
  on most inputs. Each matched pair outside the exceptional set
  meets within m steps on each clock. The estimate does not
  apply directly to exact translation.
tags: []
sources: []
id: L14312
statement: |
  Assume L13897 (1) for A=4, c=1/10. Use T(2u)=u, T(2u+1)=3u+2
  on positive integers and binary logs. Write o(z)=z/2^v_2(z).
  For every sufficiently small fixed eta>0 and all large
  convergent denominators q of log 3 let N=ceil(q^2 log q).
  For integers N<=m<=2N, 0<=k<=log m, set D=3^m and
  M=2^k 3^floor(eta m). There is a bijection x to y from
  the integers in [D,2D) to those in [2D,3D) with
  y=x+D mod M, v_2(y)=v_2(x+D), o(y)=o(x+D) mod M.
  Except for a fraction O_eta(sqrt(1+k)/(q sqrt m)+(1+k)/m)
  of inputs, |y-x-D|<=C_eta D/q and T^i x=T^j y for some
  integers 0<=i,j<=m, allowed to depend on the pair.
  If k=k(m)=o(log m) the sum of the exceptional fractions
  over N<=m<=2N is o(log N). [map: shortcut T]
status: proved
tier: 0
depends_on: [L13897]
created: 2026-12-23T00:47:25Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14312_early_meetings_near_a_translation

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14312_early_meetings_near_a_translation/_proof|_proof]]: Match two fair walks at a common height. Cancellation between
the ends of the intervals leaves a first difference of binomial
masses. Compare integer endpoints after a delay, keeping the
input bins and all required residues.

***

**Permuting the upper interval within prescribed residue classes
allows early meetings for almost all pairs. The two paths may
take different numbers of steps.**

## Statement

Assume (1) of L13897 at $A=4$, $c=1/10$. On positive integers
use $T(2u)=u$, $T(2u+1)=3u+2$, and let $o(z)=z/2^{v_2(z)}$
be the odd part. Write $\log=\log_2$, $\theta=\log 3$.
Fix any sufficiently small $\eta>0$. For each sufficiently large
denominator $q$ of a continued fraction convergent to $\theta$ set
$$
 N=\lceil q^2\log q\rceil,\qquad N\le m\le 2N,\qquad
 0\le k\le\log m,\qquad D=3^m,\quad M=2^k3^{\lfloor\eta m\rfloor}
$$
with $m,k$ integral. There exists a bijection $x\mapsto y$ from
the integers in $[D,2D)$ onto those in $[2D,3D)$ with
$$
 y\equiv x+D\pmod M,\qquad v_2(y)=v_2(x+D),\qquad
 o(y)\equiv o(x+D)\pmod M                                  \tag{1}
$$
for every input. Except for a fraction
$$
 O_\eta\left(\frac{\sqrt{1+k}}{q\sqrt m}+\frac{1+k}{m}\right) \tag{2}
$$
of the inputs, the same bijection satisfies
$$
 |y-x-D|\le C_\eta D/q,\qquad
 T^i x=T^j y\quad\text{for some }0\le i,j\le m.              \tag{3}
$$
The constants are uniform in $q,m,k$. The nonnegative integer
dates $i,j$ can depend on the pair. For $k=k(m)=o(\log m)$ the
sum of the exceptional fractions over $N\le m\le2N$ is
$o(\log N)$ as $q$ tends to infinity through these denominators.

## What it says

If $f$ is any label with $f(Tx)=f(x)$, take $x$ uniform in the
lower interval and use this bijection. Then
$$
 \left|\Pr(f(x)\ne f(x+D))-\Pr(f(y)\ne f(x+D))\right|
 \ll_\eta \frac{\sqrt{1+k}}{q\sqrt m}+\frac{1+k}{m}.
$$
Indeed $f(x)=f(y)$ on every meeting. In particular the error
in replacing the first disagreement by the second sums to
$o(\log N)$ for the sublogarithmic choices of $k$.

## What it does not give

The estimate does not bound the disagreement between $y$ and
$x+D$, even for the label of eventual arrival at one. The
meeting in (3) does not require equal odd counts. The
[proof](_proof.md) ends with a finite example for a modified
map showing the distinction between the two partners.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_index|L13904]]
treats synchronization of lists and a separate test with a
prescribed relation between time, odd count and ratio.
[[theory/models_computation/tao_power_rate/L14129_orbit_restart_below_a_moving_height/_index|L14129]]
couples a single uniform start to a restart below a moving
height. Here the two interval laws are matched at a common
height. Cancellation between their boundary terms gives (2)
while matching in spatial order gives the displacement in (3).

**The search behind this comparison.** A search on 2026-12-23
covered the ledger, theory, research and library pages for
“near translation”, “early meeting”, “matching two intervals”,
“restart below a moving height”, $q^2\log q$, L13897 and L13904.
The comparison concerns the corpus. There was no literature
search.

## Standing

Proved, tier 0, subject to the stated residue estimate. The
argument comes from working texts on matching two intervals
and comparing their integer outputs at a common later date.
Two Astra readers independent of each other and of the card
author reconstructed and challenged these arguments. The
[proof](_proof.md) derives the density cancellation, the
spatial matching and the transfer to a bijection. No
independent verification record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
at tier 0 supplies the comparison of endpoint laws on a single
odd residue class and on the full interval. Section 5 uses it
first after the prescribed binary digits, then on the odd
image at each step. Its proof is taken as given.

## How to verify

Check the two shifts of the binomial coefficients before
estimating the density difference. Check the Gaussian decay at
frequencies through $q/2$ with the specified $N$. In the integer
comparison retain the input bin and the output at one fixed
date. Check both marginals before passing to a permutation.

## Roadmap

For an invariant label the remaining comparison concerns two
sites in the upper interval. Their residue agreement alone
does not estimate the frequency of unequal labels.
