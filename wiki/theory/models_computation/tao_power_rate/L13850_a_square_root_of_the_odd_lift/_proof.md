---
name: theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_proof
desc: |
  Remove the initial lifts by reducing the first
  gap. The position of the first larger gap
  then distinguishes the two parts of each list.
  The changes lie at most at three dates.
tags: []
sources: []
created: 2026-12-13T18:44:23Z
updated: 2026-12-13T18:44:23Z
---

# theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_proof

[[theory/models_computation/tao_power_rate/L13850_a_square_root_of_the_odd_lift/_index|..]]

***

Use the notation of the statement.

## 1. Unique reduction

For any positive odd $r=2^k u-1$ with $u$ odd,
the first $k-1$ gaps are one. At each of these
steps $Sx+1=3(x+1)/2$. The next gap is
$$
                   1+v_2(3^k u-1).
$$
Thus the retained $r$ are exactly those at which
the first gap exceeding one equals two.

The lift $A$ adds two to the first gap and gives
the same next odd site, since $3A(x)+1=4(3x+1)$.
It maps the positive odds bijectively onto the
class $5\bmod8$, precisely the sites with first
gap at least three. Undo this map until the first
gap is at most two. These reductions decrease the
site strictly. If the resulting site $y=2^h v-1$
with $v$ odd is not retained, then $h\ge2$ and
$3^h v\equiv1\bmod4$. Thus $y=2r+1$ with
$r=2^{h-1}v-1$ retained. Conversely every $2r+1$
from a retained $r$ has these properties.

These choices are forced, proving the partition.
Both alternatives give $V^2=A$. Also $Vx>x$ since
$r<2r+1<A(r)$ and $A$ is strictly increasing.

## 2. The first meeting

Compare $r$ and $2r+1$. Their first $k-1$ gaps
agree and the two sites remain distinct through
those returns. At the next return the gaps are
two and one respectively. Their images are
$$
              y=(3^k u-1)/2,\qquad 2\cdot3^k u-1=A(y).
$$
They agree after one further return, with the gap
from $A(y)$ two larger. Thus the excess from
$2r+1$ is one at and after the first meeting.
The two lists of gaps can differ only at ending
dates $k,k+1$.

For any members at indices of opposite parity
the sites after the first step are the same as for
this basic pair, in one order or the other. Lifting
by $A$ changes only the first gap. All members are
distinct at date zero, and at any $n\ge k+1$ the
duration at $U_i(r)$ is $G_n(r)+i$. This proves
(2), including $k=1$. At most three gaps differ.

## 3. Keeping trits

Remove $A^{\lfloor i/2\rfloor}$ from both inputs
in (2). Since $A$ commutes with $V$ and multiplies
differences by four, the trit precision is unchanged.
The reduced pair is $w,V^\ell w$ with $w=r$ or
$2r+1$. Both logs are $O(N)$ by (1) in the statement,
since $A^b w=4^b(w+1/3)-1/3$. The meeting date $k+1$
is $O(N)$. Apply [[theory/models_computation/tao_power_rate/L13849_gap_differences_at_a_first_meeting/_index|L13849 (2)]]
through that first meeting. It gives
$$
 k+1+\theta v_3(V^\ell w-w)
        \le\log(w+1)+o(N)\le1+\log(r+1)+o(N).
$$
This proves (3). In the equality example $3^{k+p}$
is three modulo four. Hence $r$ is retained and
$Vr-r=r+1=2^k3^p$.

For $x=S^j z$ we have
$r+1\le x+1\le(3/2)^j(z+1)$. On any subsequence
with odd $\ell=O(j)$, (3) with $N=j$ implies
$v_3(V^\ell x-x)\le j\log_3(3/2)+o(j)$.
For $\ell=2b>0$,
$$
       V^{2b}x-x=(4^b-1)(3x+1)/3,\qquad
       v_3(V^{2b}x-x)=v_3(b).
$$
Indeed an exponent prime to three gives valuation
one in $4^b-1$ by the binomial formula, and cubing
adds exactly one each time. This proves the asserted
growth even with both parities of $\ell$ allowed.

Finally at precision $j$, two odd outputs congruent
modulo $3^j$ admit the same $j$ inverse gaps whenever
one does. At each step the inverse is $(2^g y-1)/3$.
Integrality passes to the other output and the
precision decreases by one. The result stays odd
and positive. Conversely a common initial list
forces that congruence by the forward equation.
