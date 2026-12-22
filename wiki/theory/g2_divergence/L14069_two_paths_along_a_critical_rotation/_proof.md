---
name: theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_proof
desc: |
  Sum an exact difference identity for the two paths.
  Verify two loops and their exits by affine arithmetic.
tags: []
sources: []
created: 2026-12-17T18:10:06Z
updated: 2026-12-17T18:10:06Z
---

# theory/g2_divergence/L14069_two_paths_along_a_critical_rotation/_proof

***

## The comparison

Let $h_i=3^{1-\{u+i\alpha\}}\in[1,3]$ for the first word. Thus
$h_{i+1}/h_i=3^{b_i}/2$. Put
$$
 W_i=(3^{-j_i}-1)/h_i,\qquad
 Z_i=4D_i/h_i+W_i .
$$
For an input $x$ of parity $b$ one has
$4T(x)+1=3^b(4x+2)/2$. Apply this at both sites and divide
by the respective scales $3^{j_{i+1}}h_{i+1}$ and $h_{i+1}$.
Subtraction gives the exact identity
$$
                     Z_{i+1}-Z_i=W_i.                          \tag{1}
$$

First suppose the second word also comes from a rotation,
at phase $v$. Then
$j_i=j_0+\lfloor v+i\alpha\rfloor-\lfloor u+i\alpha\rfloor$
takes at most two consecutive values. Thus $Z$ is monotone.
Put $M=\max(1,3^{-j_0})$. We have $|W_i|\le3M$. When $j_i\ne0$
we have $|W_i|\ge 2M/27$. For $M\le3$ use $|3^{-j_i}-1|\ge2/3$.
Otherwise $M\ge9$ and $3^{-j_i}\ge M/3$.

Between two dates with $|D|\le C$, monotonicity gives
$|Z|\le (4C+3)M$ throughout. Hence only $O(C)$ intervening
departures have $j\ne0$. If $j=0$ occurs, then $M\le3$ and
at every such date $0<|Y-X|\le 9(4C+3)/4$. A run of $r+1$
zero values forces $r$ identical bits by differencing $j$.
The common affine word makes the initial difference divisible
by $2^r$, since its multiplier has odd numerator. Thus each run
has length $O(\log(2+C))$, proving the first assertion.

For the density consequence partition into blocks of fixed
length $l$. Only $o(N)$ positions belong to blocks failing
the two rotation tests, as their initial dates are exceptional.
Count a bounded number of dates per remaining block, divide
by $N$, and finally let $l$ tend to infinity.

## One rotation

On an interval without both signs, $Z$ is still monotone. Between
its first and last marks the endpoint values are bounded in terms
of $C$ since $j\ge-C$ at each mark. Each nonzero $j$ costs at
least $2/9$ in absolute increments. The same zero-run proof gives
$O_C(1)$ marks. Partition at sign changes after deleting zeros,
assigning intervening zeros to the preceding sign. Linearly many
marks therefore force linearly many sign changes.

For arbitrary $j_i$ one has
$$
              W_i+\tfrac23 j_i\ge0.                             \tag{2}
$$
For $j_i=1$ use $h_i\ge1$, and for $j_i=-1$ use $h_i\le3$.
For $j_i\ge2$ use $W_i\ge-1$. For $j_i=-r\le-2$ use
$3^r-1>2r$. Away from both phase endpoints the left side for
$j_i\ne0$ is bounded below by a strictly positive constant.
Discard phases within $\delta/8$ of either endpoint. Uniform
equidistribution of an irrational rotation gives at most
$(\delta/4+o(1))l$ discarded dates on any interval of length $l$.
Here uniformity in the initial phase follows, for example, by
trigonometric approximation from above and below and the geometric
sum for each nonzero frequency. If at least $\delta l$ departures
have nonzero $j$, summing (2) leaves a positive multiple of $l$.
By (1) the sum of $W_i$ between marks is $O_C(1)$. This proves
the mean bound, using departures from the first mark up to but
excluding the last.

## Two return loops

Write $\Delta=3^{\max(0,-j)}Y-3^{\max(0,j)}X$. Given the
state $(j,\Delta)$ and bit $b$ the other bit is $b+\Delta$
modulo two. Start with $Y=X-3$ and $j=0$. Use
$I=[2\alpha-1,4\alpha-2)$ and $d=1-\alpha$.
The two words in each row are chronological.
$$
\begin{array}{c|c|c|c|c}
 u&X&Y&\text{next phase}&\sum j\\ \hline
 [d,4\alpha-2)&101&011&u+3\alpha-2&-1\\
 [2\alpha-1,d)&01101&11001&u+5\alpha-3&2
\end{array}
$$
Indeed $5/8<\alpha<7/11$ by $3^5<2^8$ and $2^{11}<3^7$.
The successive prefix floors are $1,1,2$ in the first row
and $0,1,2,2,3$ in the second. The shortcut formulas give
the states $(j,\Delta)$ in order
$$
\begin{aligned}
(0,-3)&\to(-1,-5)\to(0,-2)\to(0,-3),\\
(0,-3)&\to(1,-4)\to(1,-7)\to(0,-4)\to(0,-2)\to(0,-3).
\end{aligned}
$$
The two phase images split $I$ at $7\alpha-4$. This is an
irrational rotation by $5\alpha-3$ on a circle of length
$2\alpha-1$. The two domain lengths are $5\alpha-3$ and
$2-3\alpha$. Multiplying by the durations and adding gives one.
Thus the lengths equal loop frequencies per departure, giving
the claimed return frequency and mean. Every finite rotation
word occurs since the phase of the first path visits every open
interval and each such word has a phase interval of positive length.

Any finite first word fixes one initial residue modulo a power
of two. Indeed at each successive position shifting the input
by $2^i$ preserves the first $i$ bits and changes the parity of
the next site. Take arbitrarily large representatives $X$ and
put $Y=X-3$. The states force the indicated second word.
At unequal dates the affine slopes differ by unique factorization.
At equal dates with unequal counts they also differ. At equal dates
with equal counts the states give a nonzero difference. Excluding
finitely many representatives therefore gives disjoint simple paths
through the prescribed length.

## Sharp return frequency

Fix $e=-3$ or $e=-2$. Between two occurrences of $j=0,D=e$
at distance $t>0$, both words have the same count $q$.
Write $B_X,B_Y$ for the affine numerators of the words
(the constant terms after clearing $2^t$). Subtracting gives
$$
                  B_Y=B_X+e(2^t-3^q).
$$
We claim $2q-t\ge1$. Otherwise $\lfloor\alpha t\rfloor\le q\le t/2$.
Since $\alpha>5/8$, the only possible lengths are $1,2,3,4,6$.
The first word is a rotation factor. The complete lists at these
weights and their maximum numerators are
$$
\begin{array}{c|c|c|r}
 t&q&\text{first words}&\max B_X\\ \hline
 1&0&0&0\\
 2&1&01,\ 10&2\\
 3&1&010&2\\
 4&2&0101,\ 1010,\ 0110&14\\
 6&3&010110,\ 011010&58
\end{array}
$$
To enumerate, take the phase at each of the $t+1$ left
endpoints $\{-r\alpha\}$ for $0\le r\le t$ and difference
the prefix floors. The numerator recurrence below gives the
last column. In each row $B_Y\le0$, impossible for $q>0$,
and in the first row $B_Y<0$.

Summing $2q-t\ge1$ over successive returns and using
$|\sum q-\alpha\sum t|<1$
gives at most $(2\alpha-1)L+3$ occurrences on $[0,L]$.
Both states occur once per loop in the construction.
The bounded change in phase over complete loops implies
a bounded error in the frequencies times $L$. If the loop
counts are $a,b$ then $a(3\alpha-2)+b(5\alpha-3)=O(1)$
and $3a+5b=L+O(1)$. This proves sharpness with bounded error.

## Finite exits

Here are continuations for all six states. Each row gives the
two words and their affine numerators $B_X,B_Y$, where a word
of length $l$ and weight $q$ acts by $(3^q x+B)/2^l$.

| $(j,\Delta)$ | First word | Second word | $B_X$ | $B_Y$ |
| --- | --- | --- | --- | --- |
| $(0,-3)$ | 111111111011000001 | 001111111011101100 | 664049 | 2258372 |
| $(-1,-5)$ | 111111111011000001 | 011111111011101100 | 664049 | 3321254 |
| $(0,-2)$ | 111111111010000101 | 100111111010111100 | 756209 | 1819091 |
| $(1,-4)$ | 11111010011100 | 10110001011101 | 28547 | 54791 |
| $(1,-7)$ | 11101110100111100 | 01110001010111101 | 352387 | 765730 |
| $(0,-4)$ | 1111111010101001100 | 1101101001011101101 | 749425 | 2875189 |

For each row start $B=q=0$. At each bit $b$ of index $i$ from
zero replace $B$ by $3^bB+2^i b$ and $q$ by $q+b$. These short
calculations give the table, $3^{q_X}>2^{i+1}$ after every
first-word bit, and at the end
$$
 q_X-q_Y=j,\qquad
 3^{\max(0,-j)}(B_X-B_Y)=3^{q_Y}\Delta .
$$
Thus the first word forces the second. Indeed equality of the
affine numerators including the starting terms gives divisibility
by $2^l$ also on the second path, sufficient for the indicated
word by the unique residue property. Append the first word before
choosing the large representative. The two sites agree at its end.
These extensions need not preserve the rotation condition.
