---
name: theory/models_computation/L5833_symbolic_odd_run_capture/_proof
desc: "Exact transfer of a zero-head identity through a symbolic odd run, with explicit literal capture families."
tags: []
sources: []
created: 2026-10-27T17:05:00Z
updated: 2026-10-27T17:05:00Z
---

# theory/models_computation/L5833_symbolic_odd_run_capture/_proof

[[theory/models_computation/L5833_symbolic_odd_run_capture/_index|..]]

***

## Coordinates and guards

Let n=q8^r-3, with q=12 or 60. The r literal packets ou send n to
Y=q9^r-3. At each unfinished packet its input is 5 modulo 8, so o
is followed by u. Compare Y with the formal index shadow -3. Their
difference has ternary valuation 2r+1.

Set v=-(z+1). The formal forward and inverse maps become

$$o(v)=3v/2,\quad u(v)=(3v-1)/4,\quad p(v)=(v-1)/4,$$

$$P(v)=4v+1,\quad U(v)=(4v+1)/3,\quad V(v)=2v/3.$$

Here U requires v=2 modulo 3 and V requires v=0 modulo 3. These
residues make sense on dyadic rationals. A dyadic calculation is not
itself an integer capture: the transfer argument below supplies that step.

For either type of word let a count o,u or U,V, and let b count one
per o,V and two per other letter. Forward and inverse multipliers
are respectively $3^a/2^b$ and $2^b/3^a$. Write ch=2b-3a.

## Compiler identity

The shadow -3 has v=2. After op o^t its v coordinate is

$$v_t=\frac{3^t}{2^{t+1}}.$$

Let g be the actual next tail, and apply g also formally to 0. Suppose
a guarded dyadic head H takes g(0) to 0. The difference between g(v_t)
and g(0) has ternary valuation t+a_g. If
$T=t+a_g-a_H\geq0$, every guard of H transfers to g(v_t): before
each division the difference still vanishes modulo 3. The resulting value is

$$H(g(v_t))=2^{b_H-b_g-t-1}3^T.$$

After the next T letters V it is $2^{d-1}$, where

$$d=(b_H-a_H)-(b_g-a_g).$$

Consequently, if J is a guarded head from $2^{d-1}$ to 2, then
G=H V^T J returns the propagated shadow to -3 in index coordinates.
For f=op o^t g one has

$$a_f-a_G=1-a_J,\qquad b_G-b_f=d+b_J-3,$$

and hence

$$\operatorname{ch}(G)-\operatorname{ch}(f)
=2d+\operatorname{ch}(J)-3. \tag{1}$$

These identities include the affine offsets; no inverse letter is
cancelled against a forward letter without its guard.

## Transfer to the original integer

The difference between the actual and shadow states starts with ternary
valuation 2r+1. After f it has valuation 2r+1+a_f. The prefix H V^T
uses t+a_g inverse divisions, leaving exactly 2r+2. Thus a_J<=2r+2
makes every guard of J valid on the actual integer too. After G the
remaining reserve is K=2r+2-a_J. Append k=floor(K/2) copies of UV.
The shadow returns to -3 after each copy, and the K divisions available
justify the whole tail.

Every actual inverse branch preserves nonnegative integers: P always
does, U divides a nonnegative multiple of 3, and V acts on an integer
at least 2. Thus the endpoint m is a real nonnegative integer. Every
edge is an inverse edge of S, so it has the required common future
with the unchanged original n.

Write a_J=2j or 2j+1. The exact ratio is

$$\frac{m+3}{n+3}=
\begin{cases}
2^{d+b_J-3j}/3,&a_J=2j,\\
2^{d+b_J-3j-3},&a_J=2j+1.
\end{cases} \tag{2}$$

If (1) is negative, the first ratio is at most 2/3 and the second at
most 1/2. Therefore m<n. This proves the conditional compiler.

## The first p ending

Take g=p, H=U. Then d=-1, T=t-1, and J=P sends 1/4 to 2.
For t>=1 the inverse head is U V^(t-1) P, the remaining reserve is
2r+2, and (2) gives

$$m=(2q/3)8^r-3.$$

For q=12 write r+1=2^h u with u odd. The first op sends Y to
$(9^{r+1}-3)/2$. The identity

$$v_2(9^s-1)=3+v_2(s)\quad(s\geq1)$$

follows by repeatedly factoring $9^{2s}-1$ and observing
$9^s+1=2\pmod8$; the odd case follows from a geometric sum.
There are therefore exactly t=h+2 subsequent o letters. Put

$$A=\frac{9^{r+1}-1}{2^{h+3}}.$$

The even state at their end is $3^{h+2}A-1$. The same factorization,
or the recurrence below followed by an odd geometric sum, gives A=u
modulo 4. Its next letter is p exactly when $(-1)^h u=3\pmod4$.
The resulting endpoint is $8^{r+1}-3$.

For q=60, op sends Y to $(45\,9^r-3)/2$. Its successor odd run has
length one, since $45\,9^r-1=4\pmod8$. The resulting even state
is $(135\,9^r-7)/4$, which is 2 modulo 4 when r is odd.
Thus f=opop and G=UP give $m=40\,8^r-3$ for every odd r.

## An infinite u-ending repair

Set r=2^h-1 and

$$A_h=\frac{9^{2^h}-1}{2^{h+3}}.$$

It is a positive odd integer, and direct squaring gives

$$A_{h+1}=A_h+2^{h+2}A_h^2. \tag{3}$$

For each B, its residue modulo 2^B is constant for h>=B-2. For B=9
that residue is 61. If h=42 modulo 128, then

$$3^{h+2}A_h-1=236\pmod{512},$$

because $3^{128}=1\pmod{512}$ and the displayed residue holds at
h=42. The next word is g=uoppu, of binary cost 9: on the residue
236 it reads $236\to177\to266\to66\to16\to12$. A prefix of binary
cost 9 is determined by the initial residue modulo 512.

In v coordinates g(0)=-257/512. The head H=PVUVVU is guarded and
takes it to 0:

$$-\frac{257}{512}\to-\frac{129}{128}\to-\frac{43}{64}
\to-\frac9{16}\to-\frac38\to-\frac14\to0.$$

Its counts are a_H=5, b_H=9, whereas a_g=3, b_g=9. Thus d=-2
and T=t-2=h. The finish J=UPV takes $1/8\to1/2\to3\to2$.
It has a_J=2, b_J=5. Formula (2) gives ratio 1/3, and the literal
certificate is

$$G=PVUVVU\,V^h\,UPV,\qquad (UV)^r\text{ afterward},
\qquad m=4\,8^r-3.$$

The weaker head PVUVVP instead gives d=-1 and endpoint $8^{r+1}-3$.
Neither head discards the remaining inverse alternatives.

## Delayed originals

For r=5 modulo 18, $60\,8^r=210\pmod{243}$: after division by 3,
check $20\,8^5=70\pmod{81}$ and $8^{18}=1\pmod{81}$.
Consequently

$$a=\frac{64\cdot60\,8^r-237}{81}$$

is a positive integer congruent to 35 modulo 64 and not divisible by 3, with
$v_2(a+1)=2$ and $v_2(a+3)=1$. The four guarded letters oouu give

$$S^4(a)=\frac{81a+45}{64}=60\,8^r-3.$$

The exponent r is odd, so the q=60 production applies. It pays this
original a, not merely the larger packet state, since

$$81\bigl(a-(40\,8^r-3)\bigr)=600\,8^r+6>0.$$

## Why the finishing head is an actual condition

A larger a_H is not by itself a better compiler choice. For g=p^6u,
one has g(0)=-8191/16384 and (a_g,b_g)=(1,14). Both
H_1=PVVPUVVPP and H_2=PVVPUVVPU are guarded heads to 0, with
counts (5,14) and (6,14). They give d=-4 and d=-5 respectively.

For d=-4 the head J=UVP sends $1/32\to3/8\to1/4\to2$ and
satisfies the strict charge condition. For d=-5 there is no head
from 1/64 to 2. Indeed its first P is forced, giving 17/16; from
there the complete first-integer frontier is {8,22,5,15}. No integer
in that set can reach 2 by inverse letters. To see the last assertion,
each positive integer has a unique predecessor along these inverse
edges: it is 3v/2 for even v, (3v-1)/4 for v=3 modulo 4, and
(v-1)/4 for v=1 modulo 4. Starting at 2 this predecessor map stays
on 2,3. Thus only 2 or 3 can be a first integer of a head ending at 2.

The finite compiler must retain alternative zero heads and test their
finishes, rather than order them by a_H alone.

## Controls and scope

The literal section and coefficients matter. For example the inverse
identity UV(6)=5 gives $S^2(5)=6$ and identifies section representatives
17 and 20 for the plus map. Under the native 3x-1 shortcut these starts
have cycle minima 17 and 5; under 5x+1 they have minima 17 and 13.
Those native maps therefore do not satisfy this same section identity.
Their known cycles, not an assumed terminal basin, supply the control.

The compiler proves an integer certificate when its hypotheses hold.
Equation (3) only gives eventual periodicity at each fixed precision.
It does not prove that every positive h or every original index supplies
a productive tail. An outer rank is not provided by T or by the finite
dyadic query: those quantities govern only a selected local production.
