---
name: research/models_computation/finite_binary_carry_surgery/arithmetic_repairs
desc: "Global factor closure, terminal-word insertion, and rational patch controls isolate the missing integer-selection input."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# research/models_computation/finite_binary_carry_surgery/arithmetic_repairs

These repairs change all labels and recompute their carries, so they
are not restricted to copying the original digit or carry alphabet.
They remain conditional routes in the
[[research/models_computation/finite_binary_carry_surgery/_index|whole-cycle sketch]].

## Closing an actual factor

Keep an arc of a T_(m,s) integer cycle, starting at X and ending at Y
after P steps with k odd letters. Write A=m^k, Q=2^P, D=Q-A.
Its branch map is F(z)=(Az+B)/Q and QY=AX+B. Its closed candidate is

    z=B/D=X+Q(Y-X)/D.

Because gcd(D,Q)=1, z is an integer exactly when D divides Y-X.
The rational candidate has the prescribed parities by the rotated-word
argument in
[[theory/models_computation/L5202_terminal_word_insertion/_proof|L5202's proof]];
if z is integral its whole trajectory is a literal integer cycle.

For 3x+1, if the factor contains an odd letter, D>0, and Y<X,
then z>0 because B>0 and z<X by the displayed formula.
Every kept phase decreases by its positive prefix slope times X-z,
so the maximum strictly decreases. Nonterminality additionally requires
that the factor word not be a repetition of 10 up to cyclic rotation.
No argument forces a factor with all these properties.

There is a genuine correction in the 3x-1 control. Keep
37->55->82->41, of word 110, in the cycle through 17.
Here Q=8, A=9, D=-1, and z=37+8(41-37)/(-1)=5.
The corrected cycle is (5,7,10), with corrections (-32,-48,-72).
The factor starting at 61 and ending at 68 gives the same cycle.
This operation is not diagonal digit reuse, and its D=-1 does not
establish a positive-D unit-offset selection rule.

The checker examines all 234 proper arcs in the terminal 3x+1 cycle,
the four integer controls, and the scaled rational fixtures
(3x+5 through 19) and (3x+7 through 5). Exactly 95 candidates are
positive and 34 are positive integers. The conclusion is confined to
that finite family.

## Terminal-word insertion

[[theory/models_computation/L5202_terminal_word_insertion/_index|L5202]]
appends r copies of 10 at the minimum of a hypothetical nonterminal
integer 3x+1 cycle. It gives a strictly smaller maximum and preserves
nonterminality whenever

    D_r=4^r Q-3^r A divides D(X-1),    D=Q-A.

The divisors D_r are positive and strictly increasing without bound.
Only finitely many can divide the fixed nonzero numerator D(X-1).
This does not show that any one does. For r=1 the condition is
4Q-3A dividing X-1, since that divisor is coprime to D.

The analogous operation for 3x+s has center s. At s=235 it gives
an actual integer descent with longer displayed period:

    source: 893,1457,2303,3572,1786             (word 11100)
    output: 445,785,1295,2060,1030,515,890      (word 1110010).

The maximum decreases from 3572 to 2060. Here D=5 and D_1=47.
Dividing all labels by 235 yields nonintegral unit-offset cycles.
The example proves that increasing period can evade untouched-row
rigidity; it does not transfer an integer descent to offset 1.

For a terminal block H(z)=1+(a/b)(z-1), the same algebra has
D_r=b^r Q-a^r A and numerator a^r D(X-1). The four required controls
exclude every r by a direct size bound:

| Map and minimum | Terminal block | abs(D_1) | abs(D(X-1)) |
| --- | --- | ---: | ---: |
| 3x-1, 5 | 1 | 11 | 4 |
| 3x-1, 17 | 1 | 2465 | 2224 |
| 5x+1, 13 | 11000 | 971 | 36 |
| 5x+1, 17 | 11000 | 971 | 48 |

For 3x-1, a=3>b=2 and A>Q, so |D_r|=a^r A-b^r Q
strictly increases. For 5x+1, b=32>a=25 and Q>A, so D_r>0
strictly increases. In all four cases gcd(D_r,a)=1.
The first bound therefore excludes divisibility for every r>=1.
The checker also verifies the first eight insertions directly.

## Local precision and the real upper boundary

For w_r=(10)^r11100 the positive rational fixed point is

    x_r=1+14*4^r/(32*4^r-27*3^r).

For r>=2, 1<x_r<2: the upper bound is equivalent to
18*4^r>27*3^r, true at r=2 and strengthened by each increment.
The denominator is odd and the numerator of x_r-1 has 2-adic valuation
2r+1. Thus these nonintegral cycles agree with the terminal start
through arbitrarily many low columns. Their branches are literal in
the odd-denominator rationals and every phase is positive.
Their nonzero high tails prevent a finite integer output.

More generally, for a rational q with odd denominator, finite time R,
and depth J, choose a positive integer n congruent to q modulo
2^(J+R+2). At each shortcut step 2-adic agreement loses at most one bit.
Through time R the parities, bits through depth J, and carries through
depth J agree. The carry formula in L5200 depends only on these residues.
If the least nonnegative representative is zero, add that modulus to
make n positive.

The fixtures q=19/5 and 5/7 at J=4,8,16,32 and R=16 give 136 matching
rows; for q=19/5 and J=4 one can start at n=3355447.
Consequently a finite interior forbidden patch cannot exclude these
rational unit data while admitting every positive integer trajectory
patch. This does not refute an invariant using the entire cylinder,
periodic closure, and the zero high boundary simultaneously.
