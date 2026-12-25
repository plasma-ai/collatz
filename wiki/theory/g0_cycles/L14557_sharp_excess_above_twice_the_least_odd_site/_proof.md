---
name: theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site/_proof
desc: |
  Compare odd sites at shifts of one reduced period. Pack
  all their normalized values in an interval. Move one odd
  departure in each repeated block to attain the bound in
  the limit, preserving a common divisor across many words.
tags: []
sources: []
created: 2026-12-24T08:54:40Z
updated: 2026-12-24T08:54:40Z
---

# theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site/_proof

***

For [[theory/g0_cycles/L14557_sharp_excess_above_twice_the_least_odd_site/_index|L14557]]
A shortcut step halves an even rational and sends an odd $x$
to $(3x+1)/2$. The parity of a rational of odd denominator
means the parity of its reduced numerator. The proof uses
the shifts and moving odd departure of
[[theory/g0_cycles/L14542_crossings_force_long_odd_gaps/_proof|L14542]].
We give the full argument.

## Pack all the shifts

List the successive odd sites $y_i$, indices modulo $k$, and
the gaps $e_i$ in shortcut steps. Then
$2^{e_i}y_{i+1}=3y_i+1$, $\sum e_i=n$, and

$$
     R=3^k/2^n=\prod_i f_i,\qquad
                   f_i=\frac{3y_i}{3y_i+1}<1.
$$

Write $\Delta=M-2m$, $A=n/g$ and $P=k/g$. For each $1\le j<g$
put

$$
 h_i(j)=jA-\sum_{a=0}^{jP-1}e_{i+a},\qquad
         1+z_i=\frac{y_{i+jP}}{2^{h_i(j)}y_i}.
$$

Write $h_i=h_i(j)$. The two sites are distinct since $n$ is
the least period. Their ratio has odd numerator and denominator,
so $z_i\ne0$. Every gap occurs $jP$ times in the sum over $i$.
Thus $\sum_i h_i=0$ and $\prod_i(1+z_i)=1$. Both signs occur.
The odd return equations and $h_{i+1}-h_i=e_i-e_{i+jP}$ give

$$
       z_{i+1}=\frac{3y_i z_i+2^{-h_i}-1}{3y_i+1}.
$$

At the final index $b$ of a positive run, $h_b\ge1$. Hence
$M\ge y_{b+jP}>2y_b$, so $\Delta>0$ and $z_b\le\Delta/(2y_b)$.
It suffices to treat $\Delta<1/3$. At the preceding change
from negative to positive, say from index $a-1$ to $a$,
we have $h_{a-1}\le-1$, $y_{a-1}z_{a-1}\ge2m-M$ and
$z_a\ge(1-3\Delta)/(3M+1)$.

Within a positive run, $i$ followed by $i+1$ must have
$h_i\le0$. Otherwise

$$
 (3y_i+1)2^{h_i}z_{i+1}
 =3(y_{i+jP}-2^{h_i}y_i)+1-2^{h_i}\le 3\Delta-1<0 .
$$

Thus $z_{i+1}\ge f_i z_i$ for each internal step. For $i$
in the run $a,\ldots,b$, the product from $a$ through $i-1$
is at least $R$ and the one from $i$ through $b-1$ is at
least $R/f_b$ since it omits $f_b$. Consequently

$$
 \frac{R(1-3\Delta)}{3M+1}\le z_i\le
 \frac{f_b\Delta}{2y_b R}\le\frac{3\Delta}{(6m+2)R}.
$$

At fixed $i$ consider all $g$ values $2^{-h_i(j)}y_{i+jP}$
including $j=0$ with $h_i(0)=0$. The shifts add on consecutive
arcs and $h_i(g)=0$. Taking the larger over the smaller of
any two of these values gives $1+z$ from one of the comparisons
with $z>0$. All values are distinct by oddness and least period.
The ratio of the extremes is the product of the $g-1$ successive
ratios in increasing order. Thus

$$
       \frac{3\Delta}{(6m+2)R}
            \ge(g-1)\frac{R(1-3\Delta)}{3M+1}.
$$

Since $3M+1<6m+2$, this proves
$3\Delta>(g-1)R^2(1-3\Delta)$. At critical weight $R>1/3$.
As $R\to1$, use $1+(g-1)R^2\le g$ for the other lower bound.

## Move one departure

Write $\theta=\log_2 3$, irrational by unique factorization.
Use reduced upper continued fraction convergents $A/P$ to
$\theta$ with $P\to\infty$. Then $0<\delta=A-P\theta<1/P$.
Indeed the recurrence sending a pair of consecutive columns
to the second and the first plus a positive integer multiple
of the second alternates the determinant between $1$ and $-1$.
The continued fraction tail is positive, so consecutive
convergents bracket $\theta$. Their distance is the reciprocal
of the product of their denominators, which eventually increase
strictly. Take $g\ge2$
fixed or growing with $g=o(P)$, and set

$$
      n=gA,\qquad k=gP,\qquad L=2^A,\qquad H=3^P,\qquad
      r=H/L=2^{-\delta}.
$$

Then $n-k\theta=g\delta\to0$ and $k=\lfloor n/\theta\rfloor$
for large $P$.

In each block of length $A$ put ones at $\lfloor iA/P\rfloor$
for $0\le i<P$. There is a unique $j$ with
$\{jA/P\}=1-1/P$. For large $P$ it lies strictly between $0$
and $P-1$, since $A/P\to\theta\in(1,2)$. The two gaps at
this one, in order, are one and two by the floor formula.
Take a binary sequence $(b_l)$ of least period $g$.
In block $l$ move the indicated one to the right by $1-b_l$,
exchanging the two gaps if it moves. The resulting word $w$
is primitive. Indeed, a period $p$ dividing $n$ must have
integral weight $pP/A$, so $A\mid p$ and the period of $(b_l)$
gives $p=n$. For a word $w$ let $N(w)$ be the sum in the statement and
$D(w)=2^n-3^k$. The ratio $N(w)/D(w)$ is positive with odd
denominator. Its numerator has parity the first bit $a$.
For the rotation $w'$ moving this bit to the end,
$2N(w')=3^a N(w)+aD(w)$. Thus the prescribed steps are
actual steps and the word gives a positive rational cycle of
least period $n$. As $D(w)$ is prime to six, the reduced
denominator $q(w)$ is invariant under rotation.

## The two extreme sites

Let $y_l$ be the odd site at the indicated one, after the move,
and put $v_l=2^{-b_l}y_l$. The next indicated departure comes
after $P$ odd steps and $A+b_l-b_{l+1}$ shortcut steps. The
first odd gap is $1+b_l$. Every intermediate odd departure
occurs at a fixed distance plus $b_l$ from the indicated one.
In the affine equation for this segment divide by $2^{A+b_l}$.
Only the first additive term depends on the bit. It equals
$(r/3)2^{-b_l}$. Thus for some constant $c_0$,

$$
                 v_{l+1}=r v_l+c_0-(r/6)b_l .
$$

Since both bits occur, all $v_l$ lie strictly between the
fixed points of the two affine maps. A zero gives a strict
increase and a one a strict decrease. Hence a minimum occurs
at a zero and a maximum at a one.

Take any intermediate odd site $z$, say $h$ odd steps after
$y_l$, and let $f=\{(j+h)A/P\}$. Then $0\le f\le1-2/P$.
The elapsed time is $hA/P+b_l-1/P-f$. From the odd-step
equations on this arc and the remaining arc, respectively,

$$
 \log_2(z/v_l)\ge f+1/P-\delta>0,\qquad
 \log_2(z/v_{l+1})\le f+1/P+\delta<1 .
$$

Indeed each odd step adds a positive logarithmic correction
to $\theta$ minus its gap, and $A/P=\theta+\delta/P$.
Thus $m=\min v_l$ and $M=2\max v_l$.

## The oscillation

For a periodic sequence write $\operatorname{osc}$ for its
maximum minus its minimum. Let $p$ be the mean bit and take
a periodic sequence $S_l$ with $S_{l+1}-S_l=b_l-p$.
Summing the affine recursion backwards gives

$$
 M-2m=\frac r3\operatorname{osc}(S_l-B_l),\qquad
 B_l=(1-r)\sum_{h\ge1}r^{h-1}S_{l-h}.
$$

Since $B_{l+1}-B_l=(1-r)(S_l-B_l)$, we have
$\operatorname{osc} B_l\le g(1-r)\operatorname{osc} S_l$.
Here $g(1-r)\to0$. For fixed $g$, take one bit equal to one
and the other $g-1$ bits zero. Then $\operatorname{osc} S_l=1-1/g$,
so $M-2m\to(g-1)/(3g)$.

## Many words at one length

Take $t=\lceil\ln P\rceil$, $u=t\lfloor P/t^3\rfloor+1$ and
$g=4tu$. Then $\gcd(t,u)=1$ and $g\sim4P/\ln P$. Use

$$
       (b_{4i},b_{4i+1},b_{4i+2},b_{4i+3})
              =(a_i,1-a_i,d_i,1-d_i),
$$

where $a_i=\mathbf{1}_{\{t\mid i\}}$ and $(d_i)$ is any binary sequence
of least period $u$. An odd period would make every adjacent pair
complementary, which precludes odd periods. A period congruent to
two modulo four would equate shifts of sequences of distinct
least periods $t,u$. Thus the least period is $4tu$. We can
take $S_{2i}=0$ and $S_{2i+1}=b_{2i}-1/2$. Its oscillation is one.
The bound on $\operatorname{osc} B_l$ now gives $M-2m\to1/3$
uniformly in all the choices.

At least $2^u-u2^{u/2}$ of the length-$u$ words have least
period $u$, by excluding proper divisors. The resulting words
are distinct. Divide the count by at most $n$ for rotations
and use $u\asymp P/(\ln P)^2$ and $n\asymp P^2/\ln P$.

## The common divisor

Let $z_l$ be the site at the start of block $l$. Then

$$
             L z_{l+1}=H z_l+N_l,
$$

where the block numerator $N_l$ is an integer constant plus
an integer multiple of $b_l$. It is the sum of two integer
sequences of periods $4t$ and $4u$, by splitting the positions
in each group of four. A forcing term of period $s\mid g$
has a unique periodic solution with denominator dividing
$F_s=L^s-H^s$, by iteration. The solution is also the unique
$g$-periodic one since $r<1$. Adding the two solutions gives

$$
 q(w)\mid B=\operatorname{lcm}(F_{4t},F_{4u}),\qquad
 B\mid F_g=D(w).
$$

Consequently $C=F_g/B$ divides $N(w)$ for every word, also
after rotation since the reduced denominator is unchanged.
Now $F_g\ge L^{g-1}$ and $\log_2 B\le4A(t+u)=O(n/\ln n)$.

## The example with ten odd sites

The gaps $1,2,1,2,1,2,2,1,2,2$ give $D=6487$. Starting at
$148813/D$, the recurrence $b'=(3b+D)/2^e$ at gap $e$ gives
successive numerators

$$
 \begin{gathered}
  148813,\ 226463,\ 171469,\ 260447,\ 196957,\\
  298679,\ 225631,\ 170845,\ 259511,\ 196255
 \end{gathered}
$$

and the first again. They are distinct and odd. The excess is
$(298679-2\cdot148813)/6487=1053/6487<1/6$.
