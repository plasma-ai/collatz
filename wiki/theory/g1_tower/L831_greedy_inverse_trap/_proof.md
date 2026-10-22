---
name: theory/g1_tower/L831_greedy_inverse_trap/_proof
desc: |
  Actual inverse branches give the smaller seed; complete closure below
  the required peak and a finite forward census certify the two failures.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# theory/g1_tower/L831_greedy_inverse_trap/_proof

The
[[theory/g1_tower/L831_greedy_inverse_trap/_index|claim fixes the precise policy and its finite control]].
The retained word in `evidence/assets/control.json` takes \(5871\)
to \(1\) in 54 shortcut steps. Every letter is checked against the
state's actual parity. The subsequent word is \((10)^\infty\).

## The initial hypotheses and complete future

The initial word is \(1^4\,0\,1^4\), so the depth is four and
the first even gap is one. Also \(5871\equiv0\pmod3\).
For the finite trajectory, the checker forms the exact scores
\(3d(T^p n)-2p\). At time 54 the state is 1; the scores on the
later cycle are \(3-2\cdot54-4r\) and
\(-2\cdot54-4r-2\), for \(r\ge0\).
Their maximum is attained at time 54. Thus finite suffix maxima through
that time are the actual whole-future pd inventory. In particular time
zero is pd.

The first three steps at \(E=23485\) are
\[
23485,\quad35228,\quad17614,\quad8807=T(n).
\]
Appending the retained tail of \(n\) proves that \(E\) reaches 1
in 56 steps. Literal replay gives a maximum of \(75248\);
the later two-cycle adds no larger value.

## An actual smaller inverse

The backward exponents in the claim produce the odd states
\[
\begin{split}
23485,\ 31313,\ 83501,\ 55667,\ 37111,\ 49481,\ 32987,\\
21991,\ 29321,\ 19547,\ 13031,\ 8687,\ 5791.
\end{split}
\]
Each edge satisfies \(3z+1=2^k y\), with \(y,z\) positive odd
ternary units. Its forward word is exactly \(1\,0^{k-1}\).
Reversing the block order therefore gives an actual 17-step word
from \(5791<5871\) to \(E\).

The ordered carry recurrence gives \(a=12\), \(H=17\),
\(C=651089\), and
\[
5791=\frac{2^{17}\cdot23485-651089}{3^{12}}.
\]
The maximum along an edge is \(2^{k-1}y\), including its even
intermediate states. The largest is \(4\cdot31313=125252\),
on the second backward edge.

## No smaller predecessor can use a lower peak

Any positive even predecessor below \(n\) can have its leading
even steps deleted, giving a smaller odd predecessor with no larger
peak. A path with no odd step has initial value \(2^h E\ge E>n\).
It therefore suffices to inspect odd predecessors.

Compress every such path into its odd-to-odd blocks. If \(y\) is
an odd endpoint, every previous odd state is
\((2^ky-1)/3\), for \(k\ge1\), and the block's maximum is
\(2^{k-1}y\). A multiple of three has no preceding odd block.
Under the peak ceiling \(125251\), the complete closure from \(E\)
is the following table. Outputs divisible by three are included as
terminal leaves.

| Endpoint | Admissible \(k\) under the ceiling | Previous odd states |
| --- | --- | --- |
| 23485 | 2 | 31313 |
| 31313 | 1 | 20875 |
| 20875 | 2 | 27833 |
| 27833 | 1, 3 | 18555, 74221 |
| 18555 | none | none |
| 74221 | none | none |

For each row, the allowed parity of \(k\) comes from integrality
modulo three, and the inequality \(2^{k-1}y\le125251\) bounds
all remaining exponents. Thus this is a complete finite height
closure, with no restriction on inverse word length. Every listed
state exceeds \(n\). The ceiling excludes every smaller predecessor,
and the preceding witness attains \(125252\), proving exact minimality.

## The greedy branch cannot recover later

The first two greedy steps are
\[
23485\xmapsto{k=2}31313\xmapsto{k=1}20875.
\]
Every subsequent greedy state is a positive predecessor of \(20875\).
The evidence checks every integer \(1\le m<5871\): its actual
orbit reaches 1 without visiting \(20875\).
Once at 1, its future is the cycle \(\{1,2\}\), which also
avoids that value. Hence no such \(m\) can be a predecessor of
\(20875\), regardless of inverse depth or height.

This census is a finite complete test of every possible smaller seed.
It checks termination rather than assuming it, and fails closed if
any trajectory is unfinished. It is not a finite inverse search.
It proves that the greedy sequence can never fall below \(n\).
The alternative second edge \(k=3\) is therefore essential to the
displayed successful path.

The example refutes pointwise dominance of the smaller admissible
child and the proposed forward-envelope cap. Its terminating tail
does not refute whole-H1 availability.
