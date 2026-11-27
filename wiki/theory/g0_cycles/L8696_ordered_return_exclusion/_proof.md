---
name: theory/g0_cycles/L8696_ordered_return_exclusion/_proof
desc: "Repeated-block cancellation and logarithmic separation exclude the full ordered two-block family."
created: 2026-10-28T21:41:38Z
updated: 2026-10-28T21:41:38Z
---

# theory/g0_cycles/L8696_ordered_return_exclusion/_proof

## Cancellation on the same closed source

Let $P(X)=(3^hX+C_P)/2^s$ have fixed point $u=n/d$ in lowest terms,
$d>0$. Let $F(X)=(3^lX+C_F)/2^e$. For the closed word $P^pF$, put

$$
D=2^{sp+e}-3^{hp+l},\qquad K=dC_F-n(2^e-3^l).
$$

Since $P^p(X)=u+(3^h/2^s)^p(X-u)$, the equation $F(P^p(X))=X$
gives exactly

$$
D(dX-n)=2^{sp}K. \tag{1}
$$

An ordinary integer $X$ therefore implies $D\mid K$, since $D$ is odd.
This is a necessary condition only. No coprimality of $d$ and $D$ is
assumed. If $K=0$, $X=u$ is allowed and must not be discarded.
For the actual anchor $y=P^p(X)$, equation (1) also gives

$$
D(dy-n)=3^{hp}K. \tag{2}
$$

## Explicit constants

From the stated padding words,

$$
(l_A,e_A)=(123,195),\quad(l_B,e_B)=(130,206),\quad(l_H,e_H)=(417,661).
$$

Let $C_A,C_B,C_H$ be the constants obtained by the recurrence in
Conventions, and write $C_A/(2^{195}-3^{123})=n/d$ in lowest terms.
This is positive and nonintegral. Set

$$
U=3^{417}\left(\frac{dC_B}{3^{130}-2^{206}}+n\right),\qquad
V=dC_H-n2^{661}-\frac{d3^{417}C_B}{3^{130}-2^{206}}.
$$

For $F=B^jH$, its geometric sum gives

$$
K_j=U3^{130j}+V2^{206j}.
$$

The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/_index|exact finite replay]]
recomputes the constants from the words and checks

$$
V<0<U+V,\quad U<2^{857},\quad
3^{130}>2^{206},\quad3^{383}>2^{607},\quad
3^{677}>2^{1073},\quad3^{663}>2^{857}2081^{14}. \tag{3}
$$

Hence, for every $j\geq0$,

$$0<K_j<2^{857}3^{130j}. \tag{4}$$

Let $a,b,h$ denote the slopes of $A,B,H$. The middle comparisons in
(3) say $b>1$, $ab^2>1$, and $hb^2>1$. If $j\geq2p+2$, then

$$
a^pb^jh=(ab^2)^p b^{j-2p-2}(hb^2)>1,
$$

which cannot have a positive fixed point, because its affine constant
is positive. Every positive case thus has $j\leq2p+1$ and

$$
L=123p+130j+417,\qquad E=195p+206j+661\leq607p+867.
$$

## The uniform strict comparison

The published [[../library/rhin_1987_pade_effective_measures/proposition|Rhin Proposition (1987), p. 160, display (7)]]
states that for integer $u_0,u_1,u_2$ and
$H_0=\max(|u_1|,|u_2|)\geq2$,

$$|u_0+u_1\log2+u_2\log3|\geq H_0^{-133/10}.$$

This published input is used as stated; its proof is not rederived.
Its separate asymptotic exponent $7.616$ with an unspecified threshold
is not used.

For $D=2^E-3^L>0$, $E>L$ and
$\Lambda=E\log2-L\log3>0$. All present heights exceed one. Therefore

$$
D=3^L(\exp\Lambda-1)>3^L\Lambda
 \geq\frac{3^L}{E^{133/10}}>\frac{3^L}{E^{14}}. \tag{5}
$$

The last comparison in (3) is the base $p=2$ of

$$
3^{123p+417}>2^{857}(607p+867)^{14}\qquad(p\geq2).
$$

The induction holds because the linear term grows by a factor less
than two while $3^{123}>2^{14}$. Combining (4) and (5), every positive
case with $p\geq2$ satisfies

$$
D>\frac{3^{123p+130j+417}}{(607p+867)^{14}}
 >2^{857}3^{130j}>K_j>0.
$$

This contradicts the necessary condition $D\mid K_j$ in (1).

For $p=0,1$, positivity leaves six pairs. Exact division gives:

| $p$ | $j$ | $D>0$ | Bits in reduced anchor denominator |
|---|---|---|---|
| 0 | 0 | yes | 652 |
| 0 | 1 | yes | 862 |
| 1 | 0 | yes | 851 |
| 1 | 1 | yes | 1058 |
| 1 | 2 | yes | 1263 |
| 1 | 3 | no | not applicable |

All positive cases are nonintegral, completing the proof.

## Forcing and controls

Equation (1) uses closure of the same source. A transient has a boundary
term. Clearing a rational source by $q$ replaces $n,K_j$ by $qn,qK_j$;
the compatible divisibility is $D\mid qK_j$, and (4) is no longer the
needed bound. Exact cleared examples survive. For every native signed,
multiplier-five, offset-five and offset-59 control, taking its own closed
return for both blocks gives $K=0$, also compatible with the argument.

Only the stated ordered language is excluded. An arbitrary source need
not contain any of these blocks or repetitions.
