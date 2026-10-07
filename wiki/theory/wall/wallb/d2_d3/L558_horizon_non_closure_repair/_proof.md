---
name: theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_proof
title: Proof of L558 (qualified horizon non-closure)
desc: |
  Direct derivation of every horizon-family response, the two
  2-adic exponent formulas and the exact JUMP_X1 parameter fibers;
  qualified slope extraction forces alpha = 0 and leaves a
  nonempty conditional cone. L198 and L199 are then consumed
  only for the scoped failure of the registered fixed-template
  class-family closure; both are live at tier 0, and the
  class-unrealizability cited from L199 is open there.
tags: []
sources: []
created: 2026-07-27T13:05:08Z
updated: 2026-10-07T22:12:09Z
---

# Proof of L558 (qualified horizon non-closure)

[[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|..]]

***

Throughout,
\[
T(x)=
\begin{cases}
(3x+1)/2,&x\ \text{odd},\\
x/2,&x\ \text{even},
\end{cases}
\qquad
U_{\rm PRIMARY}=(x,x+1,x-1,x+3,3x+1).
\]
Only windows whose two endpoints avoid every zero of these five forms are used
as response rows. This matters for the plain DESC family and nowhere else
below.

## Two exact preliminary formulas

First, the logarithmic enclosure is equivalent to integer comparisons:
\[
\frac{84}{53}<\log_2 3
\iff 2^{84}<3^{53},\qquad
\log_2 3<\frac{485}{306}
\iff 3^{306}<2^{485}.
\]
The two displayed integer inequalities are direct finite computations. In
particular \(L3=\log_2 3>1\).

Second, for every \(j\ge1\),
\[
L_-(j):=\nu_2(3^j-1)=
\begin{cases}
1,&j\ \text{odd},\\
2+\nu_2(j),&j\ \text{even},
\end{cases}
\quad
L_+(j):=\nu_2(3^j+1)=
\begin{cases}
2,&j\ \text{odd},\\
1,&j\ \text{even}.
\end{cases}
\]
Here is a self-contained derivation. If \(j\) is odd, then
\(3^j\equiv3\pmod 8\), so the two valuations are respectively \(1\) and \(2\).
If \(j\) is even, then \(3^j\equiv1\pmod8\), hence
\(\nu_2(3^j+1)=1\). Write \(j=2^v r\) with \(r\) odd and \(v\ge1\), and put
\(a=3^r\). The factorization
\[
a^{2^v}-1=(a-1)(a+1)\prod_{i=1}^{v-1}(a^{2^i}+1)
\]
has valuations \(1,2,1,\ldots,1\): the first two follow from
\(a\equiv3\pmod8\), while \(a^{2^i}\equiv1\pmod8\) for \(i\ge1\). Their sum is
\(1+2+(v-1)=v+2=2+\nu_2(j)\), as required.

We use the notation \(Lm=L_-\), \(Lp=L_+\) from the statement.

## Part (i): exact family responses

### ANCHOR

Let \(x_0=2^t-1\), \(t\ge2\). For \(0\le j\le t-1\), induction gives
\[
T^j(x_0)=3^j2^{t-j}-1.
\]
Indeed, the displayed value is odd while \(j<t\), and applying the odd branch
replaces it by
\[
\frac{3(3^j2^{t-j}-1)+1}{2}=3^{j+1}2^{t-j-1}-1.
\]
Thus \(k(x_0)=t-1\), the word is \(1^{t-1}\), and
\[
e=T^{t-1}(x_0)=2\cdot3^{t-1}-1.
\]
Reading the five forms at the two endpoints gives
\[
\begin{aligned}
D_x&=0,\\
D_{x+1}&=\nu_2(2\cdot3^{t-1})-\nu_2(2^t)=1-t,\\
D_{x-1}&=\nu_2\!\left(2(3^{t-1}-1)\right)
          -\nu_2\!\left(2(2^{t-1}-1)\right)=Lm(t-1),\\
D_{x+3}&=\nu_2\!\left(2(3^{t-1}+1)\right)
          -\nu_2\!\left(2(2^{t-1}+1)\right)=Lp(t-1),\\
D_{3x+1}&=\nu_2\!\left(2(3^t-1)\right)
          -\nu_2\!\left(2(3\cdot2^{t-1}-1)\right)=Lm(t).
\end{aligned}
\]
Every parenthesized power-of-two neighbor in a subtracted term is odd, which
justifies each cancellation. If \(t=1+2^s\), \(s\ge1\), then
\(Lm(t-1)=Lm(2^s)=2+s\). If \(t=2^s\), \(s\ge1\), then
\(Lm(t)=2+s\). These are the two anchor ladders.

### JUMP_X1 and its exact constancy fibers

Let \(x_0=2(2^t-1)\), \(t\ge2\). Its bit length is \(t+1\), so \(k_0=t\).
The first step halves to \(2^t-1\); the anchor induction supplies the remaining
\(t-1\) odd steps. Hence the word and endpoint are
\[
0\,1^{t-1},\qquad e=2\cdot3^{t-1}-1.
\]
Direct endpoint reading now gives
\[
D(t)=(-1,\ 1,\ 1+Lm(t-1),\ 1+Lp(t-1),\ 1+Lm(t)).
\]
For example, the first two coordinates follow from
\(\nu_2(x_0)=1,\nu_2(e)=0\) and
\(\nu_2(x_0+1)=0,\nu_2(e+1)=1\). For the remaining three, the endpoint
neighbors are
\[
e-1=2(3^{t-1}-1),\quad
e+3=2(3^{t-1}+1),\quad
3e+1=2(3^t-1),
\]
whereas the corresponding start forms are odd. This also identifies the
sign-site: the \(+1\) in the odd branch creates precisely these
\(3^j\mathbin{\pm}1\) neighbors.

The preliminary formulas split the vector by parity. If \(t\) is odd, set
\(v=\nu_2(t-1)\ge1\); then
\[
D(t)=(-1,1,3+v,2,2).
\]
If \(t\) is even, set \(v=\nu_2(t)\ge1\); then
\[
D(t)=(-1,1,2,3,3+v).
\]
It remains to prove that the displayed classes are exactly the fibers. For any
\(t\in\mathbb Z\setminus\{0,1\}\), let
\(\epsilon\in\{0,1\}\) be its parity and let
\(v=\nu_2(t-\epsilon)\). The integer \(t-\epsilon\) is nonzero and even, so
\(v\ge1\), and division by \(2^v\) leaves an odd integer. Equivalently,
\[
t\equiv\epsilon+2^v\pmod{2^{v+1}},
\]
which puts \(t\) in \(C(\epsilon,v)\). Both \(\epsilon\) and \(v\) are unique.
Conversely, the congruence defining \(C(\epsilon,v)\) forces exactly that
parity and valuation. Thus the classes partition
\(\mathbb Z\setminus\{0,1\}\), and hence their intersections with \(t\ge2\)
partition the whole JUMP_X1 parameter domain.

Within one parity, the coordinate \(3+v\) recovers \(v\); across parities the
third and fourth coordinates distinguish the vectors. Therefore no two
admissible class intersections carry the same vector, and each is a maximal
constancy set on \(t\ge2\). Each full congruence class is one residue class
modulo \(2^{v+1}\), so its natural density is
\(2^{-(v+1)}\). Also \(v=\nu_2(t(t-1))\), since exactly one of \(t,t-1\) is
even. This proves the equivalent two-invariant description. Finally,
\(C(1,1)\) is \(t\equiv3\pmod4\), and substituting \(v=1\) gives
\((-1,1,4,2,2)\).

### JUMP_X

Let \(t\ge3\) be odd,
\[
z=\frac{2^{t+1}-1}{3},\qquad x_0=2z.
\]
The quotient is an integer because \(t+1\) is even, and it is odd because both
its numerator and divisor are odd. Moreover
\(2^t<x_0<2^{t+1}\), so \(k(x_0)=t\). The first step is \(2z\mapsto z\);
the second is
\[
z\mapsto\frac{3z+1}{2}=2^t;
\]
the remaining \(t-2\) steps halve to \(4\). Thus the word is
\(01\,0^{t-2}\), the endpoint is \(4\), and direct inspection gives
\[
D=(1,0,0,0,0).
\]
The lower bound \(t\ge3\) is necessary: at \(t=1\), the start \(2\) reaches
\(1\), not \(4\), and the endpoint \(x-1\) read vanishes.

### DESC and DESC_CLIMB

For \(x_0=2^t\), \(t\ge1\), the horizon has length \(t\) and ends at \(1\).
There \(x-1=0\), so \(\nu_2(x-1)\) is undefined. The plain DESC family
therefore contributes no response row.

For the defined replacement, take \(t,g\ge1\) and
\[
x_0=2^t(2^{g+1}-1).
\]
Its bit length is \(t+g+1\), hence \(k_0=t+g\). The first \(t\) steps halve
to \(2^{g+1}-1\); the anchor induction then supplies \(g\) odd steps and
endpoint \(e=2\cdot3^g-1\). Thus the word is \(0^t1^g\). Direct endpoint
reading, exactly as above, yields
\[
D=(-t,\ 1,\ 1+Lm(g),\ 1+Lp(g),\ 1+Lm(g+1)).
\]
This completes all formulas in part (i).

## Part (ii): qualified slope extraction

For every defined family above,
\[
\Delta R
=\alpha(\log_2 e-\log_2 x_0)
 +\sum_u\beta_uD_u+\Delta\gamma.
\]
The finite table \(\gamma\) has bounded oscillation. Consequently, if a family
has arbitrarily large members and its response is
\(\sigma t+o(t)\), the certificate inequality forces \(\sigma\le0\).

Fix one class \(C(\epsilon,v)\). Along its positive parameters tending to
infinity, every JUMP_X1 read is constant. Moreover
\[
\begin{aligned}
\log_2(2\cdot3^{t-1}-1)
  &=1+(t-1)L3+o(1),\\
\log_2(2^{t+1}-2)&=t+1+o(1).
\end{aligned}
\]
Thus its response has slope \(\alpha(L3-1)\), and only on this fixed class do
we call the row pure alpha:
\[
\alpha(L3-1)\le0.
\]
In particular the extraction is valid on \(t\equiv3\pmod4\), the class used
elsewhere in the proof. For JUMP_X,
\[
\log_2 4-\log_2\!\left(\frac{2(2^{t+1}-1)}3\right)=-t+O(1),
\]
and every read is constant, giving \(-\alpha\le0\). Since \(L3>1\), the two
rows imply
\[
\alpha=0.
\]

On anchor parameters \(t\equiv3\pmod4\), its three LTE reads are
\((3,1,1)\), while \(D_{x+1}=1-t\). With \(\alpha=0\), its response is
\(-B1\,t+O(1)\), so \(B1\ge0\). For DESC_CLIMB with \(g\) fixed,
\[
\log_2 e-\log_2 x_0=-t+O(1),\qquad D_x=-t,
\]
and all other reads are fixed; after \(\alpha=0\), its slope is \(-B0\), so
\(B0\ge0\).

Now suppose \(B1=0\). On \(t=1+2^s\), the anchor response after
\(\alpha=0\) is
\[
\beta_{x-1}(2+s)+O(1),
\]
because its other reads and the gamma term are bounded. Letting \(s\to\infty\)
forces \(\beta_{x-1}\le0\). Likewise, on \(t=2^s\) it is
\[
\beta_{3x+1}(2+s)+O(1),
\]
forcing \(\beta_{3x+1}\le0\). If instead \(B1>0\), the same responses contain
\(B1(1-t)=-B1\,2^s\), whereas all LTE terms are \(O(s)\). The negative
exponential term dominates regardless of the two beta signs. Hence these
ladders impose the two signs only under the stated condition \(B1=0\).

The conditions are consistent. The relative-interior witness
\[
\alpha=0,\qquad B0=B1=1,\qquad
\beta_{x-1}=\beta_{3x+1}=0
\]
satisfies every unconditional inequality: the two alpha rows hold at the
equality that \(\alpha=0\) forces on them — no point of the cone can satisfy
either strictly — while \(B1\ge0\) and \(B0\ge0\) hold strictly. Because
\(B1>0\), the conditional pair is inactive. It is therefore a relative-interior
point of the cone, which lies inside the hyperplane \(\alpha=0\). (The unlisted
beta and every gamma entry are irrelevant to these slope rows.) The
necessary-conditions cone is therefore nonempty.

## Part (iii): what fails to close

We now use exactly two imported propositions.

1. [[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199]] proves that
   prescribing a length-\(k\) parity word and \(d\) bits of endpoint
   congruence costs exactly \(k+d\) start bits. At dyadic scale \(n\), the
   horizon already has \(k=n-1\), leaving zero endpoint-depth budget for
   every-class families. The step used here, that the two growing jump
   directions used by the registered fixed-template class-family closure are
   not class-realizable at the horizon, is open on L199: a single class past
   the budget boundary does force growing endpoint depth, and whether such
   families meet the closure's realization requirements is not settled there.
2. [[theory/wall/wallb/d2_d3/L198_coupled_perk_sweep/_index|L198]] proves, under its
   coupled reading, that the \(c=1\) anchor sequence meets each traversed
   \(K\) only at the shallow edge and that these coupled restrictions remain
   satisfiable inside the forced \(\alpha=0\) cone.

Both rows are live at tier 0, and the step of item 1 is open on L199.
Thus this use and the conclusion built on it remain provisional through both
rows, and open through item 1.
Both rows are cited, not re-proved.

The registered fixed-template closure mechanism needs its class-realized
growing jump rows; L199 removes that realization at \(c=1\) for
every-class families only, and for single-class families it is open there.
The remaining coupled anchor restrictions do not replace the missing
contradiction, by L198. Independently, part (ii) shows how the horizon pays the
positive climb coefficient: it forces \(\alpha=0\), removing the
Archimedean atom. What remains from the registered rows is the nonempty
necessary cone exhibited above. Therefore that particular class-family row
mechanism does not transport to, and does not close at, the horizon.

This conclusion is deliberately narrow. It does not assert that every possible
class-family mechanism fails. It does not decide whether sporadic deep-ending
horizon windows occur at unbounded scales; L199 now proves that horizon
deep-enders of every depth exist, and nothing here uses them. It does not exhibit or validate a certificate over all large starts. The
separate validity direction is recorded on L247, at its recorded standing; no
result from that row is used here. These are scope boundaries of the
proposition, not afterthoughts.
