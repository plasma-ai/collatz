---
name: theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_proof
desc: |
  Reindex the odd harmonic sum at a finite cutoff. The shift
  of cutoff has a fixed cost. A disjoint family of ternary
  cylinders places small weights on many small representatives.
tags: []
sources: []
created: 2026-12-24T21:53:40Z
updated: 2026-12-24T21:53:40Z
---

# theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_proof

***

For [[theory/models_computation/tao_power_rate/L15049_harmonic_sampling_and_reflection/_index|L15049]], write $P=3^j$.

## Centering

For a nonnegative level-$j$ density $f$ of mean one, the
positive odd representatives below $2P$ have total weight
$P$. On block $2kP<x<2(k+1)P$, $k\ge1$, the centered
sum has absolute value at most
$P(1/(2kP)-1/(2(k+1)P))$. The omitted partial block at infinity
tends to zero. Hence
$$
 G(f)=\sum_{0<x<2P,\ x\ {\rm odd}}\frac{f(x)-1}{x}+E,
 \qquad |E|\le1/2.
$$
The portion from $P<x<2P$ costs at most two in absolute value,
so the cutoff at $P$ differs from $G$ by a bounded amount.

## Exact change of cutoff

Fix $d$ and put $R=R_j^{(d)}$. For positive odd $y$ the next
density is the sum of $3\cdot2^{-g}R(x)$ over $g\ge1$ with
$x=(2^g y-d)/3$ integral. This follows by conditioning on
the first gap. Every such $x$ is odd. Divide by $y$ and sum
to $X$. The resulting weight is $3R(x)/(3x+d)$, with
$3x+d>0$, $g=v_2(3x+d)$ and $x\le(2^g X-d)/3$.
The only negative $x$ that can occur is $-1$ for $d=5$, giving $3R(-1)/2$.

On positive sites subtract $R(x)/x$ at the changed cutoff.
The remaining weight is $-dR(x)/(x(3x+d))$, absolutely summable
at fixed $j$. To compare the two cutoffs for $R(x)/x$, the
sites of valuation $g$ form one residue modulo $2^{g+1}$,
coprime as a modulus to $P$. The mean weight $R$ on this
progression is one. The oriented harmonic sum from $X$ to
$(2^g X-d)/3$ thus tends to
$2^{-g-1}\ln(2^g/3)$. Uniformly for $X\ge10$ its absolute
value is $O_j((g+1)2^{-g})$: the spacing is $2^{g+1}$,
the smallest positive term index is at least $(2^g-d)/3$
and the larger endpoint divided by the smaller is $O(2^g)$.
For the bounded small gaps use spacing and $x\ge1$.
Summing the limits gives $\ln(4/3)/2$, proving the identity.

## Reflection and successive differences

Since $d$ is a unit, $R_j^{(d)}(y)=R_j^{(1)}(y/d)$.
Write $R_j=R_j^{(1)}$. The gap-one term gives
$R_j(-1)\ge(3/2)R_{j-1}(-1)$, with $R_1(-1)=2$.
The first block bound therefore gives
$G(R_j^{(-1)})\ge(4/3)(3/2)^j-O(j+1)$ for $j\ge1$.
Conversely L13779 bounds $\max R_j$ by $O((3/2)^j)$.
Apply this to the absolutely summable weight in the increment
for $d=-1$ and sum the geometric series.

For $W_j=R_j-R_{j-1}$ one has
$W_j(-1)\ge(3/2)^{j-1}/2$. The differences have zero sum
over the three lifts of each class modulo $3^{j-1}$, so
$\|W_j\|_1\ge2\cdot3^{-j}W_j(-1)\ge(2/3)2^{-j}$.
In particular an exponential upper estimate requires base
at least $1/2$.

## A continuous counterexample to a Fourier-only bound

For integers $s\ge2$ put $y_s=6s+1$ and
$C_s=y_s+3^s\mathbb Z_3$. Retain $s$ if $y_s$ is outside all
previously retained cylinders. The retained cylinders are disjoint.
A retained $t$ excludes exactly the subsequent $s$ with
$3^{t-1}\mid s-t$. Thus the count retained through $N$ is
$$
 N-1-\sum_{t\le N\ {\rm retained}}
 \left\lfloor\frac{N-t}{3^{t-1}}\right\rfloor
 =\alpha N+O(\ln N),\qquad
 \alpha=1-\sum_{t\ {\rm retained}}3^{1-t}\ge1/2 .
$$
Indeed only $t\le1+\log_3 N$ can contribute to the floors,
and the omitted geometric tail costs $O(1)$ after multiplying
by $N$.

Normalize $f=A\sum_{s\ {\rm retained}}\mathbf1_{C_s}/\ln s$
to have integral one. The tails vanish uniformly by disjointness,
so $f$ is continuous and its cylinder averages converge uniformly.
A character of conductor $3^j$ integrates to zero on each
$C_s$ with $s<j$. The remaining absolute contributions sum
to at most $A\sum_{s\ge j}3^{-s}/\ln s$.

At depth $j$ each normalized cylinder density
$3^s\mathbf1_{C_s}$ averages to the normalized cylinder at
depth $l=\min(j,s)$ containing $y_s$. Its centered harmonic
sum is $3^l/u+O(l+1)$ by the first block,
where $u$ is the odd representative below $2\cdot3^l$.
For $s\le j$ this representative is $y_s$, since
$6s+1<2\cdot3^s$ for $s\ge2$. Combine the densities with
weights $A3^{-s}/\ln s$ summing to one. At each fixed $j$ this
is a continuous affine calculation on finitely many coordinates.
The terms with $s>j$ cost $O(1)$ by $u\ge1$, and the weighted
logarithmic errors are summable. Partial summation now gives
$$
 G(f_j)=A\sum_{s\le j\ {\rm retained}}\frac1{(6s+1)\ln s}
 +O(1)=\frac{A\alpha}{6}\ln\ln j+O(1).
$$
