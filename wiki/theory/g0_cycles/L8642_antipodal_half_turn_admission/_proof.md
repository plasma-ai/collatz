---
name: theory/g0_cycles/L8642_antipodal_half_turn_admission/_proof
desc: "Scaled half-turn closure and the exact ordinary admission condition for balanced half-cycle fixed points."
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# theory/g0_cycles/L8642_antipodal_half_turn_admission/_proof

***

## Exact half-turn closure

For a word $w$ let $\rho(w)=\sum_i3^{|w|-1-i}2^{a_0+\cdots+a_{i-1}}$.
The two actual half-word equations are

$$2^{a-d}Y=3^kX+r_1,\qquad2^{a+d}X=3^kY+r_2.$$

With $u=2^a,v=3^k$, add and subtract after matching the powers of two:

$$Z=2^dX+Y=\frac{2^dr_1+r_2}{u-v},\qquad
M=2^dX-Y=\frac{r_2-2^dr_1}{u+v}.$$

At the opposite cut, the endpoints exchange and the debt is $-d$.
Hence $Z$ becomes $2^{-d}Z$ and $M$ becomes $-2^{-d}M$.
The unscaled sum returns only when $d=0$. Both denominator factors
come from the same original source; satisfying one does not admit the other.

For the paired grammar put $C=(0,1,2,1)$ on $(B,O_1,O_2,T)$.
Each legal row of exponent $a$ satisfies
$a\ge3/2+(C_p-C_{p'})/2$. A length-$k$ fragment therefore has
division sum at least $3k/2-1$ and at most $2k$. The halves differ
by $2d$, so $2d\le k/2+1$, or $k\ge4d-2$.

## Balanced half-cycle admission and rank

At $d=0$, positivity of the source gives $u>v$. If $X<Y$ and
$g=Y-X$, the two half maps have fixed points

$$p_\alpha=X+\frac{ug}{u-v},\qquad
p_\beta=Y-\frac{ug}{u-v}.$$

Since $u$ is coprime to $u-v$, their common reduced denominator is
$(u-v)/\gcd(u-v,g)$. Thus both are ordinary exactly when
$(u-v)\mid g$. Their numerators $\rho(\alpha),\rho(\beta)$ are
positive, so the fixed points are positive even when the second displayed
expression alone does not make this apparent. Their denominator is odd;
an integral cyclic fixed point is odd and all cyclic divisions are native.

A nontrivial paired source is not all twos. Since the two halves have the
same division count, neither half is all twos. Thus their cycles are
nontrivial. Primitive reduction can only lower their excess, which is at
most $a-k<2(a-k)$, the original source excess. This gives strict original
lexicographic rank descent if the divisibility supplier holds. The theorem
does not provide that supplier.

## Why a shorter reversing excursion is insufficient

For block labels01212 the positive rational cycle has exponent word
2212211221221122, counts $(K,A)=(16,26)$ and initial value
$45429289/3437449$. It is primitive. At cut 4 its initially ordered
antipodes are $32588497/3437449<32796799/3437449$. The words211 and 112
have common counts $(3,4)$ and reverse that order to
$61223465/3437449>59426569/3437449$. Their denominator is
$16-27=-11$ and fixed points are $-29/11,-19/11$.
Thus reversing a proper equal-count excursion does not imply contraction,
even in this positive rational paired cycle with six ones. This is not an
ordinary countercycle.

The exact replay also checks every cut of rational 011211. Scaling that
cycle by 7493 gives an ordinary cycle with forcing 7493. At one balanced
cut $X=42341,Y=47575$, $g=5234$, $u-v=13085$, and the half fixed points
are $277241/5,172339/5$. The other balanced cuts have denominator13085.
This changed-forcing control shows why linear closure algebra alone does
not supply ordinary half-cycle admission for unit forcing.
