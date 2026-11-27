---
name: theory/g0_cycles/L2534_grouped_heavy_run_descent/_proof
desc: "Uniform grouped-unit identities, positive peak envelopes, full ordinary closure and descent against the original primitive rank."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2534_grouped_heavy_run_descent/_proof

***

For a word $w=(a_0,\ldots,a_{k-1})$ with sum $a$, write
$F_w(x)=(3^kx+\rho_w)/2^a$, where
$\rho_w=\sum_i3^{k-1-i}2^{a_0+\cdots+a_{i-1}}$.
Concatenation acts from left to right. Put $f=F_{V_1}$, so
$f(x)=(27x+19)/32$. Every source unit has length $2r+1+3j$
and sum $3r+2+5j$; the displayed target has exactly these totals.

## All-parameter literal identity

Fix $r\ge3$, $j\ge0$, an entry $x\ge3$, and put

$$
q=(9/8)^{r-3},\qquad
S=q(729x+2673)/256-7,\qquad z=(3S+1)/8.
$$

The last source phase before the final exponent three in $V_r$ is
$S$, and $F_{V_r}(x)=z$. After the target prefix $(1,1,2)$,
starting at $h(x)$, the phase is $(897x-295)/512$.
Each following $(2,1)$ sends $u$ to $(9/8)(u+7)-7$.
Consequently the phase after all $r-3$ such pairs is

$$
p=q(897x+3289)/512-7
  =\frac{299}{486}(S+7)-7.
$$

When $j=0$, the remaining target word is $(1,2,2,2)$, whose map is
$(81p+101)/128$. Substitution gives

$$
F_{(1,2,2,2)}(p)=(299S-703)/768=h(z).
$$

For $j\ge1$, the next target prefix is $(1,2,2,1,2)$. It reaches

$$
w=(243p+367)/256=(299S-575)/512.
$$

Let $B=(1,2,2)$, $C=(1,3)$, and $g(x)=(299x-391)/162$.
Direct substitution proves all three identities

$$
F_C\circ g=h,\qquad F_B\circ g=g\circ f,\qquad w=g(f(z)).
$$

Thus the remaining word $B^{j-1}C$ ends at $h(f^j(z))$.
Together with the case $j=0$, this proves
$F_{T_{r,j}}\circ h=h\circ F_{U_{r,j}}$ for every $r,j$ in the
statement, as an identity of affine functions. It supplies every unit
boundary and the full closing boundary in any cyclic concatenation.

## Source peak and target envelopes

The initial two source exponents one increase the phase. Each subsequent
$(2,1)$ pair increases its endpoint, while its intermediate phase is
smaller. Hence $S$ is the peak of $V_r$. Also

$$
S\ge767/64,\qquad z\ge2365/512>19/5.
$$

Iteration of $f$ decreases values above its fixed point $19/5$.
The peak within a $V_1$ entered at $u$ is $(9u+5)/4$, and

$$
S-(9z+5)/4=(5z-19)/12>0.
$$

Therefore $S$ is the peak of the entire source unit, independently of
the number $j$ of trailing $V_1$ blocks.

On the target, $h(x)\ge149/72>1$ and all branches preserve positivity.
The phase before the middle pairs is at least $599/128>23/5$;
their endpoints increase and their intermediate phases are smaller.
The initial two-one peak is $(897x-423)/384$. Already at $r=3$,
the subsequent tail peak exceeds it by $(897x+2265)/3072>0$;
increasing $r$ only increases that tail peak.

For $j=0$, the tail $(1,2,2,2)$ has peak

$$
T_0(S)=(3p+1)/2=(299S-1147)/324.
$$

For $j\ge1$, the prefix $(1,2,2,1,2)$ has the same peak:
comparison with its last included phase gives $(15p-69)/64>0$,
and the other phases are smaller. Moreover $w>23/5$.
The map $F_B(u)=(27u+23)/32$ decreases entries above $23/5$.
Each $B$ has peak $(3u+1)/2$, as does the final $C$.
Their largest peak is therefore

$$
T_1(S)=(3w+1)/2=(897S-1213)/1024.
$$

For $j=1$ it occurs in $C$; for $j\ge2$ it occurs in the first $B$.
Thus the target unit peak is $T_0(S)$ for $j=0$ and
$\max(T_0(S),T_1(S))$ for $j\ge1$. Both functions are increasing, and

$$
S-T_0(S)=(25S+1147)/324>0,\qquad
S-T_1(S)=(127S+1213)/1024>0.
$$

Taking maxima over all units proves the asserted strict global bound.

## Ordinary integrality, nontriviality and primitive rank

Each source boundary is an actual positive odd integer. Its image under
$h$ belongs to $\mathbb Z[1/6]$, as does every intermediate target
phase. The complete target word closes by the identities above. Its
fixed-point formula, and the formula for every cyclic rotation, give
denominators dividing $D=2^A-3^K$, which is prime to six. The intersection
$\mathbb Z[1/6]\cap D^{-1}\mathbb Z$ is $\mathbb Z$.
Thus every target phase is an integer.

Every rotated carry and $D$ are odd. Hence these integers are odd, and
the constructed equation $2^{a_i}y_{i+1}=3y_i+1$ has exactly the
specified valuation. This proves literalness at every edge, not merely
an affine return. Positivity was proved above. Each target boundary is
an integer strictly above one because $h(x)\ge149/72$, so the target
is nontrivial.

The target primitive odd period divides its presented length $K$,
which is the original primitive source length. A smaller period lowers
the first rank coordinate; equality lowers the maximum coordinate.
No repeated source presentation is used. No parity or gcd hypothesis
on $(K,A)$ occurs.

## Scope

For a rational source of conductor $q_0$ with all phases at least three,
the same construction gives conductor dividing $q_0$. In fact it is
$q_0/\gcd(q_0,299)$: reduce $(299u-301q_0)/(288q_0)$ at a source
boundary $u/q_0$, and use complete closure to remove the factors two
and three. This rational statement tests the transfer without supplying
an ordinary source.

Every cyclic word using only $V_1$ and $V_r$ with $r\ge3$, and at
least one latter block, factors into the stated units. The grammar
omits mixed $V_2$ words and reset insertions. None of the named ordinary
minus, multiplier-five, negative or offset-59 control cycles has this
grammar. The evidence also applies the numerical boundary law to every
phase of those controls and checks actual literal returns. The
identities and the positive unit-forcing estimates are not assertions
about arbitrary multipliers or forcing signs.
