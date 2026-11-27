---
name: theory/models_computation/recursive_capture/L5854_guarded_run_interchange/_proof
desc: "Exact argument and scope for L5854."
tags: []
sources: []
created: 2026-10-28T04:44:00Z
updated: 2026-10-28T04:44:00Z
---

# theory/models_computation/recursive_capture/L5854_guarded_run_interchange/_proof

***

## The exact supplier

The literal packet ou sends q8^r-3 to q9^r-3 after r repetitions; every
intermediate guard follows from the displayed integer form. Let f=p o^k B.
Since B,D begin with a non-o letter, their positive zero offsets have exact
denominators 2^{b_B},2^{b_D}; equality forces b_B=b_D. Matching the
constant offset and the coefficient of (3/2)^k then gives
h(-2)=f(-2). If H reverses h, then in index coordinates

\[
 Hf(x)+3=2^{db}3^{-da}(x+3).
\]

At x=q9^r-3 its shifted endpoint is
\(2^{db}3^{2r-da}q\). Here db=b_h-b_f>=0: f(-2) has exact denominator
2^{b_f}, so no head realizing it can have smaller binary count. Also
2r-da>=0 by the assumed reserve bound. Thus the endpoint is an integer.
Integrality of the final inverse endpoint forces all intermediate ternary
guards: after a failure a negative 3-adic valuation cannot disappear under
P,U,V. Starting from a nonnegative integer, every legal inverse letter is
nonnegative. The remaining UV cycles are legal, since x+3 divisible by 9
is exactly their two-division guard. Their shifted multiplier is 8/9.
After r-ell such cycles the final ratio is

\[
 \rho=2^{db-3\ell}3^{2\ell-da}.
\]

This proves the guarded conclusion, including its integer and original-index
requirements. Initial whole ou loops in h do not change rho when their
reserve use is restored. Strict payment rho<1 is equivalent to
2db-3da<0: for even da it is a power of 2, and for odd da the successive
boundary prices are 3/4 and 3/2.

## Explicit unbounded rules

For B=p take h=opu o^(k-1)u. Direct composition gives

\[
 f(-2)=h(-2)=\frac{2^{k+2}-3^k}{2^{k+4}},\qquad
 (a_f,b_f)=(k,k+4),\quad(a_h,b_h)=(k+2,k+6).
\]

Thus da=db=2, ell=1 and rho=1/2. The inverse head is
U V^(k-1) U P V. This works for every r,k>=1 on the literal prefix cylinder,
not merely a finite selection of odd runs. For k>=4 the common companion
is negative, so zero-center absorption cannot account for this supplier.

The following identities give further rules. All words in a row have their
full affine offsets retained.

| B | D | C | d | t | k minimum | Price |
| --- | --- | --- | --- | --- | --- | --- |
| p | u | opu | -1 | 0 | 1 | 1/2 |
| uoppu | uoouop | up | -2 | 0 | 2 | 3/8 |
| uoppu | poouop | opu | -1 | 0 | 1 | 1/2 |
| upppppu | ppooupoop | pou | -3 | 0 | 3 | 1/8 |

All have ell=1 except where the direct count formula determines it; the
evidence checks the counts and the literal realization of the three prices.
For an earlier oouu stem, put R=q8^r and N=(64R-237)/81. The exact guard
R=210 mod243 makes this positive integer stem literal and ends at R-3.
For the half-price endpoint m=R/2-3,
N-m=(47R+12)/162>0. For price 3/8 it is
N-m=(269R+48)/648>0; the smaller 1/8 endpoint also pays N.
The comparison uses N throughout, not the larger packet entry.

## Nested exponents without expanding their integers

For q=1 and r=2^h v with v odd, the exit 9^r-3 takes p and then exactly
k=h+1 odd steps. Write A=(9^r-1)/2^{h+3}. Its oddness and the binomial
expansion give A=v mod4. The peak 3^{h+1}A-1 takes p precisely when
(-1)^h v=1 mod4. The half-price rule applies to this entire unbounded class,
including r=4^j for every j>=0.

For r=2^h put A_h=(9^{2^h}-1)/2^{h+3}. The exact recurrence

\[
 A_{h+1}=A_h+2^{h+2}A_h^2
\]

gives A_h=61 mod512 for h>=7. The literal B=uoppu cylinder is peak=236
mod512. Since 3^{h+1}61-1=236 mod512 for h=43 mod128, the price 3/8 rule
gives m=3*8^{2^h-1}-3 for every h in this class. The calculation is a
compressed integer proof using symbolic packet and run identities and a
finite guard; no materialized trajectory for such an enormous integer is claimed.

More generally A_h stabilizes modulo 2^D by h>=D-2. At D=16 its residue
is 47677 and the period of 3^h is 16384. The retained catalogue supplies
an explicit guarded B, equal-offset D and monomial C for each of 8859
classes, with a common safe lower threshold h>=14. Its complement contains
7525 odd classes. The separate checker verifies every binary guard, affine
identity, reserve threshold, price, and the partition of all 16384 classes.
The catalogue is a finite supplier with an explicit complement, not an
all-depth noncapture claim on that complement.

## A nondecreasing complementary interchange

For f=p o^k u and h=op o^(k+1)p the companion also matches, but the
head multiplier is 4/3 and the prescribed cycle cash-out gives
n_up+3=3(n+3)/2. A compatible return gives exactly the old n. For
r=32,q=1,k=6 the literal values are
n=79228162514264337593543950333 and
n_up=118842243771396506390315925501. The returned endpoint equals n.
This refutes using the smaller packet counter as payment; it does not
refute later forward meetings. The evidence replays this cycle and the
delayed-stem guards on ordinary integers.
