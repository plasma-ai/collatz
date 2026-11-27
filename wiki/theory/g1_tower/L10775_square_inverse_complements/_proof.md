---
name: theory/g1_tower/L10775_square_inverse_complements/_proof
desc: |
  Polynomial cofactor height, a fully specified three-adic logarithm
  bound, its dependent case, and an exact monotone tail.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10775_square_inverse_complements/_proof

***

All logarithms here are natural. Write $X=A^uH$, $Y=3^k$, $k=du$.
First take the positive sign and suppose $Yz=a^2$. The integer cofactor
and exact valuation in
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]] give
an odd integer $a>1$ with

$$v_2(a^2-1)=E,\qquad v_3(a)\ge k/2.$$

In particular $E\ge3$. One of $a-1,a+1$ has valuation one and the other
has valuation $E-1$. Hence, for a unique sign $\epsilon$,

$$a=2^{E-1}r+\epsilon,\qquad r>0\text{ odd},\quad \epsilon\in\{-1,1\}. \tag{1}$$

## Height supplied by the integer clock

Put $\delta=(X-Y)/Y>0$.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|The published
Rhin bound through L328]] yields

$$N-k\log_2 3>\frac1{360k^{133/10}},\qquad
\delta>\frac{\log2}{360k^{133/10}}>\frac1{540k^{14}}.$$

The weaker numerator bound in L10773's proof therefore gives, at every
positive depth,

$$\frac zH<\frac1{QA^{u-1}\delta}
 <\frac{540k^{14}}{QA^{u-1}}. \tag{2}$$

Since $X=A^uH>Y$ and $A<Q$,

$$\frac{a^2}{H^2}=\frac YH\frac zH
 <540\frac AQ k^{14}<540k^{14}.$$

Equation (1) implies $a\ge Hr/4$, so

$$r^2<8640k^{14},\qquad \log r<5+7\log k. \tag{3}$$

Multiplying the edges of the one integer cycle gives
$2^N\le(Q+1)^u\le4^k$. Thus $e=E-1<2k$.
The positive integer banks supply this clock inequality; a rational
periodic point does not provide the same premise.

## Published two-logarithm specialization

For $r>1$, use
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud--Laurent
Theorem 3]] with

$$p=3,\quad \alpha_1=2,\quad \alpha_2=-\epsilon/r,
\quad b_1=e,\quad b_2=1.$$

Both numbers are rational three-adic units: $3\nmid r$ because
$3\mid2^e r+\epsilon$. They are multiplicatively independent, since an
odd prime factor of $r$ forces the second exponent in any multiplicative
relation to vanish, and then the first vanishes. This argument also covers
negative $\alpha_2$.

The field and residue degrees give $D=f=1$; the least exponent placing
both units in the principal units is $g=2$, since two has order two modulo
three. Choose

$$\log A_1=\log3,\qquad \log A_2=L=\max(\log r,\log3).$$

These meet both logarithmic-height requirements. The nonzero form is
$\Lambda=2^e+\epsilon/r=a/r$, with $v_3(\Lambda)=v_3(a)$, normalized
by $v_3(3)=1$. Also

$$b'=e/L+1/\log3\le3k.$$

Using $1<\log3<6/5$ and (3), the theorem's maximum is less than
$\log k+12$, and its coefficient after absorbing $\log A_1$ is
$72/(\log3)^3<72$. Therefore

$$\frac k2\le v_3(a)
 <72(5+7\log k)(\log k+12)^2. \tag{4}$$

If $r=1$, independence fails, and this theorem is not used. Elementary
lifting gives $v_3(2^e+\epsilon)=1+v_3(e)$ in the cases divisible by
three, hence $v_3(a)<2+\log k$. This also implies (4).

## Complete cutoff and signed control

The ratio

$$\frac{k}{(5+7\log k)(\log k+12)^2}$$

is increasing for $\log k\ge16$, since its logarithmic derivative with
respect to $\log k$ is
$1-7/(5+7\log k)-2/(\log k+12)>0$. At $k=2^{24}$,
$\log k<17$ using $\log2<7/10$, and

$$144\cdot124\cdot29^2=15016896<16777216=2^{24}.$$

Thus (4) forces $k<2^{24}$. If $d\ge256$, L10773 gives $u>d^2$,
so $k>d^3\ge2^{24}$, a contradiction.

For the negative sign a square numerator gives $a^2+1=Hw$ with $w$ odd.
An odd square is one modulo eight, so $E=1$. At $d\ge256$, L10773
instead gives $z/H<1/Q$ with positive integer $z$, hence $H>Q$.
This contradicts $H=2$.

The small negative-three controls $U=V=(1,2)$ at $Q=3,h=1$ and
$U=V=(3)$ at $Q=9,h=2$ have $a=3,z=1,H=2$ and are preserved.
Natural-five controls $U=V=(1,4)$ and $(1,1,5)$ at $h=1$ have
$(a,z,H)=(5,1,8)$ and $(25,5,16)$. They satisfy the square interface.
No quantitative five-map separation or five-map depth cutoff is asserted.

## Verification record

Author-recorded proof, importing the published Rhin premise through L328
and Bugeaud--Laurent's 1996 Theorem 3. The latter's statement and height
parameters were checked on page 4 of the primary author copy, its valuation
normalization on page 2, and its field setting in the section 2 transcription.
The source's proof is not rederived. Exact parameter checks, integer tail
anchors and control words are retained in the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/_index|shared
evidence]]. They do not constitute an independent examination.
