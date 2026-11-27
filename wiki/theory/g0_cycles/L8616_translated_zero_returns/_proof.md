---
name: theory/g0_cycles/L8616_translated_zero_returns/_proof
desc: "An actual Z1 source divisor supports all-length mixed returns to Q and a translated stationary Z hub."
tags: []
sources: []
created: 2026-10-28T03:49:12Z
updated: 2026-10-28T03:49:12Z
---

# theory/g0_cycles/L8616_translated_zero_returns/_proof

***

## A native-word criterion

Let an affine word with positive exponents start and end at odd integers.
Its intermediate values, computed forwards, have only power-of-two
denominators. Multiplication by the subsequent odd factors three shows
that any such denominator would persist to the last value. Thus all
intermediate values are integers. Working backwards from the final odd
value, $3y_i=2^{e_i}y_{i+1}-1$ shows they are all odd. Every prescribed
exponent is consequently the native valuation. Positive forward forcing
preserves positivity. This criterion is applied to one actual ordinary
source segment throughout.

## Z1 to Q

Put $w=9t$ initially and let $u$ be the source coordinate after11.
Direct composition gives

$$
u=\frac{6561t+59}{1024},\qquad
F_{(5,1,1,1,5)}(17t)=\frac{17u+56}{216}.
$$

The first two zero blocks with target421 reach $17w/324+1$.
Each further interior zero has target22 and preserves that chart.
The last zero before the displayed two has target3, reaching
$(17z+243)/486$, where $z$ is the source coordinate before that two.
Source2 with target32 then reaches

$$
Q(w')=\frac{17w'+1058}{2187},\qquad
w'=\frac{81z+5}{64}.
$$

These are identities of both affine coefficients. Their concatenation
is precisely $V_d$, including the empty middle string when $d=3$.
The source zero run gives $9^d\mid z$. Since

$$
17w'+1058=\frac{1377z+67797}{64},\qquad
67797=31\cdot3^7,
$$

the actual numerator is divisible by $3^7$. A following nonzero
source label makes $w'$ odd, so $Q(w')$ is odd. The initial value is
odd by hypothesis. The native-word criterion proves the full word.

If a zero follows, $16\mid w'$ from that same next source row.
Then $17w'+1058$ has valuation one, so $Q/2$ is odd and changing
the last two to three is exactly native. Its dyadic phase is smaller
by one; this endpoint must not be identified with Q.

## The translated stationary return

Put $p=17/2187$, $b_Q=1058/2187$, $b_B=10710/2187$.
Direct composition gives

$$
Q\xrightarrow{(20)^2/\alpha}B,
\qquad B\xrightarrow{20/\beta}B,
$$

with $\alpha,\beta$ as in the statement. Their counts are $(12,20)$
and $(6,10)$, exactly those of the respective source words. To check
both coefficients for any source row $(K,A,D)$ and target $(k,a,v)$,
use

$$
\frac{3^kp}{2^a}=\frac{p'3^K}{2^A},\qquad
\frac{3^kb+\rho(v)}{2^a}=b'+\frac{p'D}{2^A}.
$$

The source20 map is $w'=(729w+45)/1024$. For two such blocks the
linear coefficient in the cleared numerator is $3^{12}$, their
offset is $45(729+1024)=78885$, and
$78885+630\cdot1024^2$ is divisible by $2187$.
Thus any actual integral endpoint after this entry has
$3^7\mid w'+630$. A following nonzero label makes $w'$ odd, so
$17(w'+630)/2187$ is an odd integer. The native-word criterion proves
the complete entry. For the subsequent20 loop, the formal identity and
odd endpoint again prove native output. Alternatively its source update
preserves $w+630=0\pmod{2187}$.

Concatenation proves every $m\ge2$. Relative to Z1, the odd-count
difference remains minus five, while the division count matches.
The new offset is $10710/2187$, so stationary20 loops do not repay
the missing global return.
