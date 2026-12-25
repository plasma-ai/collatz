---
name: theory/g0_cycles/L587_single_seam_shell_all_magnitudes
desc: |
  At each convergent level satisfying L372's master condition,
  one signed change fails the divisibility test up to an explicit
  magnitude. Of the three remaining levels j >= 3, only level
  three has a formal exception at magnitude two. Proved, tier 0.
tags: []
sources: []
id: L587
statement: |
  Let alpha = log_2 3 with continued-fraction convergents p_j/q_j,
  D_j = 2^{p_j} - 3^{q_j}, and s_j the standard word at (q_j, p_j)
  (s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2}), with prefix
  heights E_0 = 0, E_s = e_0 + ... + e_{s-1}, E_{q_j} = p_j;
  rho(w) = SUM_{m<|w|} 3^{|w|-1-m} 2^{E_m}, read in Z[1/2] (D_j is
  odd; on the cut just after a global minimum of the cyclic height
  walk, and on every letter-valid word, this is ordinary integer
  divisibility, and it is rotation-invariant). The single-seam move
  of magnitude mu >= 1 at absolute cyclic seam s in {1..q_j}
  (s = q_j the wrap) sends (e_{s-1}, e_s) to
  (e_{s-1} + delta, e_s - delta), |delta| = mu, subscripts cyclic.
  CLAIM: write Q_j = log_3 q_{j+1}; at every convergent level j at
  which L372's master condition Cond+(j):
  q_j - q_{j-1} >= 3.2 Q_j + 12 holds (by L372 that is j = 5 and
  every j >= 7), for every rotation of s_j, every absolute seam s,
  both signs of delta, and every magnitude
  mu <= mu_max(j) := (q_j - q_{j-1} - 2 Q_j - 7)/(2 log_3 2), the
  moved formal word w satisfies D_j does not divide rho(w).
  Additionally, at the Cond+-failing levels j in {3, 4, 6} and
  mu = 2 only: the conclusion holds at j = 4 and j = 6 by
  exhaustive exact scan, and at j = 3 the formal statement is FALSE
  (exactly one canonical formal hit, letter-invalid), so only the
  letter-valid clause holds there, vacuously; mu >= 3 is not
  claimed at those three levels. Consequently no integer cycle of
  x -> (3x + c)/2^e, c = +-1, on either sign of the integers has a
  parity word in the single-seam shell at any such magnitude —
  vacuously for mu >= 2, where every moved word is letter-invalid
  (the letters of s_j are 1 and 2, so a +-mu move with mu >= 2
  drives a letter to <= 0); the mu = 1 case is L372 clause (i),
  reproved here without its Regime W. The sharp magnitude constant
  is not claimed. [map: exact (3x+c)/2^e steps]
status: proved
tier: 0
depends_on: [L328, L372, L13576, L15014]
created: 2026-07-29T19:48:53Z
updated: 2026-12-24T11:57:56Z
---

# theory/g0_cycles/L587_single_seam_shell_all_magnitudes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_proof|_proof]]: Proof dossier for L587, the single-seam shell at every magnitude (candidate proof awaiting adversarial audit) -- consumes L372's (4)/(S)/(V)/theta facts and L328 at their ledger strength, takes no L576 input, and assigns itself no tier.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/_index|evidence/]]: Machine evidence for L587, multi-probe shape: an aggregating
main.py over cover/ (the all-magnitudes two-shift cover at
j = 5, 7, 8, plus the L372 imports and the two-step identity
from L372 alone) and mag2_census/ (the exhaustive magnitude-2
census at j = 3..8 with direct raw controls, the j = 3 formal
counterexample, and the twin/loophole fixtures). Exact integer
arithmetic, standard library only; exit 0 = both probes green.

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/verification_record|verification_record]]: Non-author adversarial disposition for the repaired L587 dossier
(batch subject 2, frozen on 2026-07-31) — refuted-as-stated narrowly on
two dossier surfaces, with the divisibility exclusion and both
repairs the earlier batch licensed surviving by name; the repair shapes are
recorded and NOT executed here. No tier is asserted.

***

**A single change at a convergent is excluded up to an explicit
size.** A change of size two or more always leaves a nonpositive
gap. For these sizes the assertion concerns divisibility alone.

## Statement

Let $p_j/q_j$ be the convergents of $\log_2 3$ starting with
$1/1,2/1$. Put $k=q_j$, $\ell=p_j$, $k_-=q_{j-1}$,
$k_+=q_{j+1}$, $Q=\log_3 k_+$ and $D=2^\ell-3^k$. Use the
standard words $s_0=(1)$, $s_1=(2)$ and
$s_j=s_{j-1}^{a_j}s_{j-2}$, with $a_j$ the partial quotients.

In a rotation of $s_j$, add $\delta$ to one gap and subtract
$\delta$ from the next, cyclically. Write $H_t$ for the sum
of the first $t$ changed gaps and set
$\rho=\sum_{0\le t<k}3^{k-1-t}2^{H_t}$. Suppose that

$$
                    k-k_-\ge 3.2Q+12.
$$

For every integer $\delta$ with

$$
  1\le\mu=|\delta|\le
               \frac{k-k_- -2Q-7}{2\log_3 2},
$$

we have $D\nmid\rho$ in $\mathbb Z[1/2]$.
Among $j\ge3$ the condition holds at $j=5$ and every $j\ge7$.
At $j=4,6$ the same exclusion holds for $\mu=2$. At $j=3$,
exactly one choice for $\mu=2$ passes the test up to rotation,
and it has a zero gap.

## Proof

The level condition and its range are those of
[[theory/g0_cycles/L372_area1_shell/_index|L372, section 5 of the proof]]. At all levels in
question $k\ge5$, $k<\ell<2k$ and $\gcd(k,\ell)=1$.
By [[theory/g0_cycles/L13576_christoffel_letter_valid_unit_seam_closure/_index|L13576 (1)]], the word is a rotation of the
successive differences of $\lfloor t\ell/k\rfloor$. If the
initial gap is $e_0$, the numerator $\rho'$ after rotating
one place left satisfies $2^{e_0}\rho'=3\rho+D$. Thus the
test is unchanged under rotation, since $D$ is prime to six.
The operation becomes a change of one of the floors by $\delta$,
repeated with period $k$, with the initial height subtracted
from all heights.

The size bound gives

$$
 16\cdot2^\mu k_+
 \le \frac{16}{3^{7/2}}\,3^{(k-k_-)/2}
 < 3^{(k-k_-)/2}.
$$

By [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014 (i)]], the odd part of the reduced
denominator of $\rho/D$ exceeds one. This proves the exclusion.

For $\mu=2$ use L15014 (iii) at the remaining pairs
$(5,8),(12,19),(53,84)$. A direct check takes just the
$2k$ choices at each pair. For each $0\le s<k$ and
$\delta=\pm2$, form

$$
 F_t=\lfloor t\ell/k\rfloor+\delta[t=s],\qquad
 \sum_{0\le t<k}3^{k-1-t}2^{F_t-F_0}\pmod{|D|}.
$$

Use the inverse of two for negative exponents. Of the
$10,24,106$ choices respectively, only $s=1$, $\delta=2$
at $(5,8)$ gives zero. Indeed the gaps in this case are
$(3,0,1,2,2)$ and $\rho=481=37\cdot13$.

## What it says

An integer cycle here consists of exact odd returns. For
$c=\pm1$ all gaps $e_t=\nu_2(3x_t+c)$ are positive. Iterating
$2^{e_t}x_{t+1}=3x_t+c$ gives $Dx_0=c\rho$. This excludes a
cycle in the stated
range for either sign of $x_0$. For $\mu\ge2$ one of the
two affected gaps, originally one or two, becomes nonpositive.

## What it does not give

The upper bound on $\mu$ need not be optimal. The argument
for $\mu>2$ makes no assertion here at $j=3,4,6$.

## What was on file and what is new

L372 gives the case $\mu=1$ at all levels $j\ge3$.
[[theory/g0_cycles/L576_uniform_area2_exclusion/_index|L576]] treats two changes at distinct places. The
single-position estimate in L15014 gives the full range
above without the separate case analysis of the
[two-shift argument](_proof.md).

## Standing

Proved, tier 0. The proof on this page uses L372 for the list
of levels, L13576 for the rotation and L15014 for both
denominator tests. L372 uses the effective irrationality measure
of [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] for the tail of the level condition.
The [verification record](verification_record.md) concerns
the two-shift argument and its evidence. Its verdict of
refuted-as-stated concerns the scope of the retained checks
and the assertion at level 22. No step here uses those checks
or that assertion. This proof is separate from the examined
text and leaves the statement, the earlier proof, code,
inputs and verdict intact.

The retained cover driver checks selected magnitudes at levels
five, seven and eight. It does not establish the verification
through level 22 asserted on the frozen claim card. The
independent verifier examined the frozen dossier.

The H-low upper estimate in section 5 of the two-shift argument
subtracts $0.81$, since $-0.83<-0.9+1/12=-49/60<-0.81$.
There is a separate restriction on its formula for $X_0$.
If $s<c-1$, Lemma 4 gives $\nu=\min(0,c-1-s)=0$.
For example, at $j=7$, $s=1$ and $\delta=54$, one has
$V=2$, $p'=84$ and $c=v_3(2^{54}-1)=4$. Thus $X_0=2^{80}$,
whereas the displayed formula gives $2^{80}/9$. In the
H-low case put $b=\min(c,s+1)$. Lemma 4 then gives
\[
 X_0=2^{p'-2-V}3^{s+1-b},\qquad
 X_1=N'|D'|3^{c-b}.
\]
The final bound $q'+K+1.2$ on $\log_3 X_0$ still follows
with $-b$ in place of $-c$. The bound on $X_1$ uses
$N'3^{c-b}\le 2^\mu-1$.

## How to verify

Check the factor $16/3^{7/2}$ before rounding $\mu$ to an
integer. Repeat the finite test displayed above and compare
the results with the
[[theory/g0_cycles/L15014_two_units_of_displacement/evidence/_index|independent classification at total displacement two]].

## Roadmap

- [x] Deduce the exclusion throughout the prescribed range.
- [x] Check the remaining levels for $\mu=2$.
- [ ] Determine the largest initial interval of magnitudes
  excluded at each level.
