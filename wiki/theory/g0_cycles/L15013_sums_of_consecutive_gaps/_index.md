---
name: theory/g0_cycles/L15013_sums_of_consecutive_gaps
desc: |
  In a primitive cyclic list of positive odd-return gaps, the
  number of sums of h gaps different from the floor of their
  mean controls the reduced denominator. At coprime counts an
  integer return requires at least sqrt(k log_2 3) - O(log k)
  exceptions for the inverse of the period modulo the odd count k.
  The denominator identity also holds for formal lists.
tags: []
sources:
  - "G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), p. 160, Proposition, (7)"
id: L15013
statement: |
  Let 2 <= k < l < 2k, take a k-periodic list of integers e_t
  with sum l over a period and put D = 2^l - 3^k, U=max(2^l,3^k),
  E_t=floor(t l/k), a_t=E_(t+1)-E_t. Write e_t=a_t+d_(t+1)-d_t
  with d_t k-periodic integers, R=max d_t - min d_t. Let x_t be the
  unique k-periodic rational solution of 2^e_t x_(t+1)=3x_t+1
  and q the common odd part of the reduced denominators.
  For 1<=h<k put b=floor(h l/k), nu=h l-k b, chi_t=1 if t l mod k
  is less than nu and 0 otherwise. J_h counts the times t mod k
  with sum_(t-h<=i<t) e_i != b. For any power c of 2 such that
  B_t=c(2^d_t - 2^(d_(t-h)-chi_t)) are integers, put
  W=sum_(0<=t<k) max(B_t,0). Mark every t mod k with B_t != 0
  and any further times. For any cyclic intermark distance G ending
  at s (G=k for a singleton) put m=k-G and
  M=sum_(0<=i<=m) B_(s+i) 3^(m-i) 2^(E_(s+i)-E_s).
  (i) |D|/gcd(|D|,M)=q/gcd(q,2^b-3^h)=Q, say, with Q=q when nu=1.
  If M!=0 then Q > 3^G |D|/(2 W U).
  (ii) If e is positive and primitive then M!=0, J_h>=1,
  log_2 q > k(log_2 3)/J_h - R - log_2 J_h - 13.3 log_2(2k) -3,
  and R+1 <= J_h + (nu if nu>0, gcd(h,k)-1 otherwise).
  For positive primitive e and q=1 this gives
  J_h >= sqrt(k log_2 3)-O(log k) at nu=1,
  and J_h >> k/log k for all h if R=O(log k). The logarithmic
  bounds use Rhin's published inequality. [map: shortcut T on
  rationals with odd denominator, at the odd sites for positive gaps]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15013_sums_of_consecutive_gaps

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_proof|_proof]]: Compare two odd sites h positions apart after rescaling
by their displacements. The difference satisfies a recurrence
whose added terms vanish exactly at the specified window sums.

***

**In an integer cycle with coprime counts, a block length at
which the balanced pattern has just one exceptional sum must
give at least order $\sqrt{k}$ exceptional sums.**

## Statement

Write $e_t$ for the number of shortcut steps between successive
odd sites, including the initial odd step. There are $k$ such
gaps in a period of length $\ell$, where $k<\ell<2k$. A list is
primitive if it is not a repetition of a shorter list. For any
integer $h$ with $1\le h<k$ let

$$
 b=\lfloor h\ell/k\rfloor,\qquad \nu=h\ell-kb,\qquad
 J_h=\#\{0\le t<k:\sum_{i=t-h}^{t-1}e_i\ne b\}.
$$

Read indices cyclically. Write
$E_t=\lfloor t\ell/k\rfloor$ and choose $k$-periodic integers $d_t$
with $e_t=E_{t+1}-E_t+d_{t+1}-d_t$. Put
$R=\max d_t-\min d_t$. Then for a positive primitive list the
reduced denominator $q$ of the rational return satisfies

$$
  \log_2 q>
      \frac{k\log_2 3}{J_h}-R-\log_2 J_h-13.3\log_2(2k)-3.
$$

Here $J_h\ge1$. The range obeys $R+1\le J_h+\nu$ if $\nu>0$
and $R+1\le J_h+\gcd(h,k)-1$ otherwise. The proof gives an
exact identity for the denominator of a difference of two
states, also for formal integer lists with nonpositive entries.

## What it says

For the balanced list $d_t=0$ we have $J_h=\nu$. Now suppose
the gaps are positive and primitive and the return is integral.
If $k,\ell$ are coprime and $h\ell\equiv1\pmod k$, then
$J_h\ge\sqrt{k\log_2 3}-O(\log k)$. With or without coprimality,
$R=O(\log k)$ gives $J_h\gg k/\log k$ at every length.

## What it does not give

No bound on $R$ independent of the list is assumed. The result
does not exclude a cycle whose sums differ sufficiently often.
For formal lists the denominator identity still holds, but the
difference in the proof may vanish.

## What was on file and what is new

[[theory/g0_cycles/L13575_repeat_discrepancy_denominator_floor/_index|L13575 compares the separation of rotations with the discrepancy in the positions of the ones]].
For the inverse length the asymptotic conclusion also follows
by finding long repeated gaps. The calculation here gives
the exact denominator of the difference at every length.
At the inverse length its coefficients are the differences in
the phase ordering used in
[[theory/models_computation/ordered_phase_cover/L10998_twisted_jump_restrictions/_index|L10998 for small numbers of changes]].
The calculation also explains why the estimate for positive
lists requires a separate nonvanishing argument on formal ones.

## Standing

Author-recorded proof, tier 0. The effective bound uses
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's printed Proposition, p. 160, (7)]]
as published, with height $\ell$. The statement was checked
against the print. The proof of that external result is not
verified here. The algebraic statements use no logarithm estimate.

## How to verify

Iterate the two scaled equations for a complete period, then
compare their denominators modulo the dyadic rationals. For
the range estimate count pieces on the cycles of addition by
$h$. No finite search enters the proof.

## Roadmap

- [x] Count the exceptions to the lower rounding at every length.
- [x] Apply the identity to small displacements in
  [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]], including formal lists.
