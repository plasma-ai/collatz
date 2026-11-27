---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/source_selection
title: "Original payment and finite signed-edit banks"
desc: "Exact prefix locks, paid bank extinctions and finite phase repairs; global minimum-conditioned selection is unknown."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Original payment and finite signed-edit banks

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/_index|descent sketch]] needs one ordinary source paid at time
zero. Later smaller endpoints and changing finite lifts do not pay that price.

## Binary source lock

Two sources with the same H literal parity bits are congruent modulo 2^H.
If 2^H>=n, a prefix has at most one representative in 1,...,n-1. Once it
identifies m, a changed later bit excludes m and every other paid source.
Even a later compensating deletion cannot change this fact. This permits
arbitrary future look-ahead BEFORE selecting m.

On the retained 319-bit first-filter input, add a zero after each square-numbered
odd event in the phase B output. The formal word passes C=1,V=3, but by
output length322 its least positive lift is
5080591967868582676851800615563532038929327733882226440496013715913341137436364156669148894174873,
larger than the original source. Its first paid-prefix bank is empty there.
Flipping the phase source's bit319 gives least lift b+2^319>n, and a
balanced zero relocation there also has no paid lift.

A repair chooses the altered source before locking and thereafter follows
its actual orbit. Moving one zero within the first327 actual phase bits
gives30,644 proposals and45 distinct paid sources, including the phase
source. Every candidate fails C=1,V=3 by input clock315; the best reach
odd index225 and incur drawdown2. This refutes that finite repair, not a
source-dependent bound or an arbitrary divergent-minimum supplier.

## Pure insertion price and original banks

Write 2^t x_t=3^O_t n+C_t. On an actual length-L input, zeros inserted at
ordered positions t_1,...,t_k give output residue

    2^k n + sum_(j=1)^k 2^(j-1) C_(t_j) 3^(-O_(t_j)) modulo 2^(L+k).

The inverses are odd units modulo that power of two. The least positive
residue below n is a paid finite prefix, not an entire realizer. The
unreduced entire-tail expression is larger than n. [[theory/g2_divergence/L8788_paid_pure_insertion_deadline/_index|L8788 also forces continuing integer edit activity]].

Exact fixed-source banks with at most two insertions have sizes180,2501,4460
at horizons56,224,448; they shrink to2,9,17 eight steps later and are empty
at72,240,464. The original n is unchanged as each horizon grows.
For n=55833555778763943 the bank is empty at72, but clock74 has state
171879215445110979127, depth3, complete D=9 and no past state below n.
The other inputs have certified shallow pd cuts at242 (D=9) and464 (D=6).
Exact original sources and all bank members are retained in `zero_bank.json`.

Single-insertion banks on those inputs have15,68,49 sources and all later
reject; their longest matches are77,233,460 input steps. These are ordinary
fixed-source countertests to finite closure, not divergent global minima.

## Changing the output clock

The bounded-coefficient zero-sum polynomials of L4505 can have degree
D>=ceil(K/7) and leading value115/2^K. Evaluate one at the actual paired
endpoint chain and add a bounded integer offset. Group five literal output
odd steps and their following even gap. If every block has length at least6
and sigma_t-7t<=12+floor(t/2), odd depths are at most10 and
P_y(sigma_t)>=2^(-12)(243/2^(15/2))^t tends to infinity. This is a valid
conditional consumer outside fixed-length stabilization.

For K=7,...,18, D=ceil(K/7)+{0,4,8} and offsets-64,...,64, the exact banks
contain768 paid odd sources each. On the first-filter, de Bruijn order8 and
256-digit Thue--Morse input words their longest survivors last15,19,12 blocks.
All fail the even-gap or clock-charge condition. The known phase B calibration
passes44,255,255 blocks. The data in `variable_clock.json` record exact
ordinary sources, choices and failures; this is not a finite census claimed
to cover all operators.

## Source-dependent repair obligation

The exact positive edit charge in L8785 has a finite total negative refund,
at most R-n. Infinitely many deletions cannot cancel an infinite positive
charge. Local shallow cuts do not even give a factor-two height companion
on the entire paid bank, by L8789. One fixed original source with finite
charge and complete-depth guards remains the missing input. No finite
experiment here has the hypothesis of a divergent global minimum.

All named assets live in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/evidence/_index|shared evidence]] and
are reconstructed there. Required inputs are never read from private scratch.
