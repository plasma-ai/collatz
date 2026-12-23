---
name: theory/g1_tower/L14386_equal_odd_parts_between_single_halvings/_proof
desc: |
  The correction at each even step is controlled by its output.
  Three rational approximations bound the odd count and, after
  cutting at the smallest output and applying L328, the number
  of transitions.
tags: []
sources: []
created: 2026-12-23T00:44:04Z
updated: 2026-12-23T00:44:04Z
---

# theory/g1_tower/L14386_equal_odd_parts_between_single_halvings/_proof

[[theory/g1_tower/L14386_equal_odd_parts_between_single_halvings/_index|..]]

***

For [L14386](_index.md) put $\alpha=\log_2 3$ and $W=2^{41}$.
Only Section 4 uses L328. Assume $c_0=c_k$ and $z>W$.

## 1. The correction at a single even step

An odd departure multiplies the shifted value $x+1$ by $3/2$.
Thus from $y_i=2^{d_i}c_i$ the first $d_i$ departures are odd
and lead to the even input $3^{d_i}c_i-1$. For $i<k$ the next
step leads to $x_{i+1}$ since two successive even inputs would
end the list. Hence
$$
 2y_{i+1}=3^{d_i}c_i+1,\qquad
 \frac{y_{i+1}}{y_i}
 =\frac{3^{d_i}}{2^{d_i+1}}
   \left(1+\frac1{2y_{i+1}-1}\right).
$$
The ratio of the endpoints is $2^{d_k-d_0}$. Multiplication
and natural logarithms therefore give, for $M=J+k+d_k-d_0$,
$$
 0<L=M\ln2-J\ln3
 =\sum_{i=0}^{k-1}\ln\left(1+\frac1{2y_{i+1}-1}\right)
 <\frac{k}{2z-1}.                                             \tag{1}
$$
Only the shifted outputs $y_1,\ldots,y_k$ enter the correction.

## 2. Three rational comparisons

Let $p,q$ be coprime positive integers and $e=p-q\alpha>0$.
Then
$$
 \frac{qL}{\ln2}=(Mq-Jp)+Je.                                 \tag{2}
$$
If $Je<1$, positivity forces $Mq-Jp\ge0$. In particular
$L\ge Je\ln2/q$. If the integer is positive, $L\ge\ln2/q$.
If it is zero, $q\mid J$ and $L\ge e\ln2$.

Here are the bounds used below. The last two columns give strict
bounds on $10^r e$.

| $p$ | $q$ | $r$ | Lower | Upper |
| ---: | ---: | ---: | ---: | ---: |
| 301994 | 190537 | 9 | 93 | 94 |
| 217976794617 | 137528045312 | 13 | 12 | 13 |
| 10439860591 | 6586818670 | 13 | 146 | 147 |

For an exact check, the Euclidean algorithm gives greatest common
divisor one in each row. For $d=3,5$ write
$$
 U_d=2\sum_{j=0}^{31}\frac{1}{(2j+1)d^{2j+1}},\qquad
 V_d=U_d+\frac{2}{65d^{63}(d^2-1)}.
$$
Expanding $\ln((d+1)/(d-1))$ in odd powers of $1/d$ and bounding
the omitted denominators below by 65 places it strictly between
$U_d$ and $V_d$. The two logarithms are $\ln2$ and $\ln(3/2)$.

The integer bounds $A_d<10^{30}U_d<10^{30}V_d<A_d+1$ hold with
$$
 A_3=693147180559945309417232121458,\qquad
 A_5=405465108108164381978013115464.
$$
To check both endpoints by multiplication use
$D_d=63!\,d^{63}$ and
$$
 D_dU_d=2\sum_{j=0}^{31}\frac{63!}{2j+1}d^{62-2j},
 \qquad
 65(d^2-1)D_d(V_d-U_d)=2\cdot63!.
$$
In particular $\ln2>69/100$. With
$A=15849625007211561814537389439$, cross multiplication gives
$$
 A<10^{28}\left(1+\frac{A_5}{A_3+1}\right)
 <10^{28}\alpha
 <10^{28}\left(1+\frac{A_5+1}{A_3}\right)<A+1.
$$
Thus $3/2<\alpha<317/200$. Substitution between
$p-q(A+1)/10^{28}$ and $p-qA/10^{28}$ gives the table.

## 3. More than ten million odd departures

Suppose $J\le10^7$. The first row gives $Je<94/100$ and
$$
 \frac{e\ln2}{q}>
 \frac{93\cdot69}{10^9\cdot100\cdot190537}>
 \frac1{2^{42}-1}.
$$
As $J\ge k$, equation (2) implies
$L>J/(2W-1)\ge k/(2W-1)$, contradicting (1).

## 4. At least 45 run transitions

Suppose $k\le44$, with no upper bound on $J$. Choose
$1\le h\le k$ with $y_h=z$ and put $s=\log_2 z$. Up to that
cut the inequality $y_{i+1}>(3/2)^{d_i}y_i/2$ gives
$$
 (\alpha-1)\sum_{i<h}d_i<s-\log_2 y_0+h\le s+h.
$$
Thus the sum is below $2(s+h)$. Starting at the cut use
$$
 y_{i+1}\le3^{d_i}c_i\le y_i^\alpha,\qquad
 d_{h+j}\le\log_2 y_{h+j}\le\alpha^j s\quad(0\le j<k-h).
$$
There are at most 43 terms here and none if $h=k$. Consequently
$$
 J<2(s+44)+s\sum_{j=0}^{42}(317/200)^j
 <683000000s+88=:B(s).
$$
The coefficient comparison is
$2+(317^{43}-200^{43})/(117\cdot200^{42})<683000000$.

Apply the measure of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
at numerator $M$ and denominator $J\ge1$. It gives
$$
 L=J\ln2\,|\alpha-M/J|
 >\frac{\ln2}{360J^{133/10}}
 >\frac1{720J^{14}}.
$$
By (1), $2^s=z\le2z-1<720\cdot44 B(s)^{14}$.
At $s=1024$ this fails since $B(1024)<710000000000<2^{40}$
and $720\cdot44<2^{15}$. For $s\ge1024$ the logarithmic
derivative of $2^s/B(s)^{14}$ is greater than
$\ln2-14/s>0$. Hence $s<1024$ and $J<710000000000$.

Use the second and third rows of Section 2 in order, with
$(C,b)=(710000000000,45)$ and $(31000000000,41)$ respectively.
If $J<C$, the upper endpoint in each row gives $Je<1$. Writing
$u$ for the lower endpoint in that row, we have
$$
 L\ge\ln2\min(1/q,e)>
 \frac{69}{100}\frac{u}{10^{13}}>
 \frac{44}{2^{b+1}-1}.
$$
Indeed $qu<10^{13}$ in each row, and the last comparison reduces
to $69u(2^{b+1}-1)>4400\cdot10^{13}$ for $(u,b)=(12,45)$
and $(146,41)$. By (1) this forces $s<b$. The second row thus
gives $s<45$, so $J<B(45)=30735000088<31000000000$.
The third row gives $s<41$, contrary to $z>2^{41}$.
