---
name: theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_proof
desc: "The explicit Matveev substitution, exact coefficient reduction and finite congruence contradiction."
tags: []
sources: []
created: 2026-10-29T03:49:08Z
updated: 2026-10-29T03:49:08Z
---

# theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_proof

***

This proves the conditional implication in
[[theory/g0_cycles/L11482_conditional_long_mixed_word_exclusion/_index|L11482]]
at author standing. All hypotheses in that statement are retained. Write
N=3^r-2^F, n=r+j and R=(2^e-1)/(2^f-1).

## 1. A small positive logarithm

The stated exponent bounds give f < r <= F and N > 0. Also
j <= log_3(9fd) < log_3(36r^2) < r for r >= 201, so n < 2r.
The last inequality follows from 3^201 > 36*201^2 and increasing
3^r/r^2. Expansion of the assumed equation gives

    E = 3^n R/2^d - 1
      = [2^F 3^j(2^e-1) - (2^f-1)] / [2^d(2^f-1)].

The numerator is positive because F > f. The denominator is
N3^j(2^e-1)+(2^f-1). Hence, with Lambda=log(1+E),

    0 < Lambda < E <= 2^F/N
      <= 1/[2^(0.08496r-3)-1].                              (1)

The last bound uses F <= 3r/2+3 and log_2(3) > 1.58496.
For r >= 201, the exponent 0.08496r-3 exceeds 14, so replacing
2^x-1 by 2^(x-1) shows

    log Lambda < 3 - 0.058r.                               (2)

The rational log intervals in the evidence certify
0.08496 log 2 > 0.058 and 4 log 2 < 3, as well as the bound on log_2(3).

## 2. The conditional global cutoff

Apply (MF) to the real additive form

    Lambda = n log 3 - d log 2 + log R.

For R != 1, choose A_1=log 3, A_2=log 2 and
A_3=(3+log_2 r)log 2. Reduction of R cannot increase its rational
height, so h(R) <= max(e,f)log 2 < A_3. The same envelope exceeds
|log R| and 0.16. All source hypotheses are thus satisfied, with
B=max(n,d,1) < 4r and nonvanishing supplied by (1).

For R=1, omit the zero logarithm and use k=2. Its smaller constant
and the fact A_3>1 allow the same weakened bound as for k=3. Since
log 3 < 1.1, log 2 < 0.7 and
2^38 * 1.1 * 0.7^2 < 1.5*10^11, both cases give

    log Lambda > -1.5*10^11 (1+log(4r))(3+log_2 r).          (3)

At r=10^20, the absolute value of the right side is less than
1.5*10^11*50*72=5.4*10^14, whereas 0.058r-3 > 5.7*10^18.
The estimates use log(10^20)<47 and log 2>0.69; the same interval
construction verifies these elementary bounds.
To check the whole tail, set t=log r. The logarithmic derivative of
(1+log 4+t)(3+t/log 2)/exp(t) is

    1/(1+log 4+t) + 1/(3log 2+t) - 1 < 0

for t >= log(10^20). The ratio of the right side of (3) in absolute
value to r decreases, while 0.058-3/r increases. Equations (2) and
(3) therefore contradict one another for all r >= 10^20.

Consequently r < 10^20 and n=r+j < M=2*10^20. The coefficient n,
not only r, must be covered in the next step. The primitive exponents
satisfy max(e,f)<70, so the larger finite set

    1 <= e,f <= 80, min(e,f) <= 2

covers every remaining case. It contains 316 distinct ordered pairs.

## 3. Exact coefficient reduction

Set theta=log 3/log 2 and mu=log R/log 2. For integers p,q with q>0,
subtracting the integer np-dq gives

    |n theta-d+mu| >= [||q mu||-M|q theta-p|]/q,             (4)

whenever the bracket is positive; here ||x|| is distance to an integer.
Indeed ||q mu|| <= |q(n theta-d+mu)|+n|q theta-p|.

For every pair with R outside {1,3,1/3}, the certificate finds a
continued-fraction convergent p/q with a positive bracket and certifies
that the right side of (4) exceeds 10^-26. For R in {1,3,1/3}, absorb
mu=0,1,-1 into n. The shifted coefficient n' is positive and at most
M+1. Choose consecutive convergents with q_k <= M+1 < q_(k+1).
The best-approximation property gives
|n' theta-d| >= ||q_k theta||; the certificate bounds this distance
strictly above 10^-26 as well.

Thus in every case

    Lambda > log 2 * 10^-26 > 6*10^-27.                    (5)

If r >= 1200, then 0.08496r-3 > 98 and
1/(2^98-1) < 6*10^-27. This contradicts (1), so r < 1200.

The finite computation is exact. Its logarithm intervals have integer
endpoints scaled by 10^100. For b <= a <= 2b put t=(a-b)/(a+b) in
[0,1/3] and use

    log(a/b) = 2 sum_(k=0)^(159) t^(2k+1)/(2k+1) + tail,
    0 <= tail <= 9/[4*321*3^321].

Every product, quotient and sum rounds outward; the tail follows by
bounding the rest by a geometric series. Range reduction gives logs
of all required positive integers, including 2^80-1. Division by the
positive log 2 interval is outward-rounded too. Continued-fraction
generation retains rational intervals and verifies that both endpoints
have the same integer part at each step. For an interval [a,b] in one
unit cell, min(a-floor(a),ceil(b)-b) is a valid lower bound for distance
to an integer, with zero used if it meets an integer. These operations
certify every lower bound consumed in (4) and (5).

## 4. The remaining congruence box

For 201 <= r < 1200 the hypotheses imply e,f <= 13, d < 4800 and
j < 13. The evidence checks the larger box

    201 <= r <= 1200, 0 <= j <= 16,
    1 <= e,f <= 14, min(e,f) <= 2.                         (6)

From (1)'s exponent bound, N > 2^F(2^14-1). The defining equation
gives 2^(d+f) > N, whence d+f >= F+14 and d >= F for f <= 14.
Reduction modulo 2^F therefore forces

    v2(3^(r+j)(2^e-1) + 2^f-1) >= F >= r.                 (7)

All 884000 tuples in (6) violate (7). The maximum valuation anywhere
in the box is 20, and the maximum margin v2-r is -189. The checker
tests the inequality at every tuple and propagates any failure, including
under optimized Python. This contradicts the existence of the original
parameters and completes the conditional proof.

## Scope

The computation verifies the finite interval and congruence obligations,
not (MF) or the symbolic deductions above. Those are a stated external
premise and an author argument, respectively. The
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/long_words|actual mixed-word application]]
also needs its separate exponent reduction, actual units and divisors,
and source and separation hypotheses. None of these arithmetic bounds
supplies the complete integral full-return certificate.
