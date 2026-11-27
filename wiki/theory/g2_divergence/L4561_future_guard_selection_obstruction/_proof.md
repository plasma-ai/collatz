---
name: theory/g2_divergence/L4561_future_guard_selection_obstruction/_proof
title: "The complete future guard and the three-gap comparison"
desc: "Ordinary all-parameter guard obstruction with exact reset cost."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# The complete future guard and the three-gap comparison

***

## Ordinary realizers with the changed guard

Use $A=17/32$. L4605 constructs a closed pair of words of length $L$,
beginning with input $1(111100)^r$ and output $0\,1^{6r}$.
The input ends in $01$ and the output in $0$. With five terminal
input ones the entrance envelope is $15$. A common-odd ramp of
length $R$ pays the minimum input prefix multiplier.

Set $g=\lfloor2L/3\rfloor$ and $c=3g-2L+5\in\{3,4,5\}$.
For $w=1^R U_r1^g$ write its length, odd count and ordinary carry
as $\ell,O,C$, so $2^\ell T^\ell(n)=3^On+C$.
The last bit is one, hence $3\nmid C$. Since $2$ is a primitive
root modulo $3^O$, choose arbitrarily large $J\ge1$ with
$2^{\ell+J}\equiv C\pmod{3^O}$ and put

$$
n=\frac{2^{\ell+J}-C}{3^O}.
$$

For large $J$ this is positive. Its parity residue is the unique residue
for $w$, and its endpoint is $2^J$. The terminal guard includes the
five initial ones needed by the paired pole congruence, so L4605's
backward residue argument gives the literal companion
$m=A(n+1)-1$, an ordinary integer with $0<m<n$, and paired
prefix $1^R(U_r,Z_r)$. Enlarging $J$ preserves all fixed prefix
inequalities. These are varying convergent input realizers.

Measure offsets after the ramp. Only the run beginning at $L-1$
is enlarged. Its length becomes $g+1$ and its entrance score is

$$
3(g+1)-2(L-1)=c\le5.
\tag{1}
$$

All other run scores were at most $15$. The power-of-two tail
then has only even steps before the small cycle. The entrance retains
its complete envelope $15$ and depth five.

## Every shallow pd cut in the excursion is obstructed

At $t=L$ the depth is $g>5$. For $t<L$ the final run gives
$D_x(t)\ge c+2t$. If $t$ is pd of depth at most five, then
$15\ge D_x(t)\ge c+2t$, so $t\le6$.
At $t=3,4,5,6$ the input depths are respectively $2,1,0,0$,
whereas the future lower bound exceeds their pd scores. Thus $t\le2$.

At $t=0$ the first output burst gives $D_y(0)\ge18r-2$.
At $t=1,2$ its depth is $6r-t+1$. Therefore every eligible cut
has $D_y(t)\ge18r-3$. The entrance is eligible, so this is a
nonempty universal obstruction within the closed excursion.

At the previously useful cut $q=6r+1$ the input still has depth
four, but $D_x(q)\ge c+2q\ge12r+5$. It is no longer pd.
The pole return has output depth $g-5$, whence

$$
D_y(q)\ge3(g-5)-2(L-q)=c+2q-20\ge12r-15.
\tag{2}
$$

This does not obstruct a selector waiting beyond the excursion on
one divergent integer pair. The source varies with the word and lift.

## Original budget and all reset slopes

At $q$ the carry formula of L4605 is

$$
Y=A3^dX+D,\qquad D=3^{d+1}/2,\qquad
\frac{P_m(R+q)}{P_n(R+q)}=3^d,\qquad d=2r-1,
\tag{3}
$$

where $X=x_q+1$, $Y=y_q+1$. The least slope with nonpositive
initial gap is $Y/X$, of normalized original cost

$$
C_{\min}=A+\frac3{2X}<\frac9{10}
\quad\text{when }X>\frac{240}{59}.
\tag{4}
$$

Thus an affordable original source does not repair (2). A different
inverse predecessor of the same $y_q$ cannot change its future envelope.

Write an arbitrary initial nonpositive gap as $-u$, $u\ge0$.
Its normalized coefficient is
$C=A+(D+u)/(3^dX)$. The first post-burst pair is odd input,
even output, so the exact gap update is $(\delta+1)/2$.
At the closed return the normalized multiplier ratio is one.
Writing $\lambda=(x_L+1)/(3^dX)$, the three gaps are

$$
-u,\qquad(1-u)/2,\qquad-\lambda(D+u).
\tag{5}
$$

The last never vanishes and the first two cannot vanish together.
Their nonzero-gap ratio is at least

$$
\frac{\max(u,|1-u|/2)}{\lambda(D+u)}
\ge\frac1{\lambda(3D+1)}.
\tag{6}
$$

On $[0,1/3]$ the first fraction decreases; on $[1/3,\infty)$
it increases. At $u=1/3$ the first two magnitudes are $1/3$.
When the right side of (6) is at least one, the third is no larger
than $1/3$, giving equality in the actual three-gap ratio. This
includes the isolated-zero cases $u=0,1$ in the lower bound.

Every larger window containing these states inherits (6). For the
fourteen retained fixtures, $Y\ge2^{L-q}$, so any L4557 horizon
with $Y^3(27/32)^H\le1$ extends past the return.
The finite lower bounds can therefore be costly even when the actual
full output envelope is zero. No unbounded-in-$r$ asymptotic for (6)
is proved. The exact fixtures and a direct-envelope repair are retained
in the linked research page.

The unchanged $P$-to-$P$ identity fails for the signed and quinary
paired-word controls. Ordinary positive realization is proved above;
no infinite integer realizer is inferred from the word family.
