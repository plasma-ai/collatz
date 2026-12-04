---
name: theory/models_computation/pair_trace/L6073_stopped_source_atlas/_proof
desc: "Shifted completion bounds all eligible sources, and maximal incoming heads can be stopped at their first coefficient contraction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6073_stopped_source_atlas/_proof

## Shifted completion on GE words

Use \(T(n)=n/2\) for even \(n\) and \(T(n)=(3n+1)/2\) for odd
\(n\). Put \(A_t=3^{O_t}/2^t\), \(L_t=x_t/A_t\), and
\(J_t=(x_t+1)/A_t\). At an odd step \(J\) is unchanged; at an even
step it increases by \(1/A_t\). This also proves, for every actual
head of clock \(W\) from \(m\) into \(x\),

\[
W(m+1)\le x+1.
\]

These are the shifted-completion comparisons of
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|L6016]].

The two GE blocks and their integer domains are

\[
M_0=1101110:\quad x\mapsto(243x+287)/128,\quad x\equiv91\pmod{128},
\]
\[
M_1=1110110:\quad x\mapsto(243x+251)/128,\quad x\equiv39\pmod{128}.
\]

Write \(r=128/243\). Summing the block carries gives, for \(k\ge1\),

\[
\frac{251}{115}(1-r^k)\le L_{7k}-n
\le\frac{287}{115}(1-r^k).
\]

Consequently

\[
J_{7k}-n\le\frac{287}{115}(1-r^k)+r^k<\frac{287}{115}.
\]

Monotonicity bounds each earlier \(J_t\) by the endpoint of its
containing block, including time zero. Every nonempty within-block
prefix has clock at least \(9/8\); this follows by directly listing
the seven prefix clocks of either displayed word. In particular the
original coefficient clocks exceed one throughout the GE prefix.

If \(W>A_t\), put \(\Theta=W/A_t>1\). Then

\[
\Theta(m+1)\le J_t<n+287/115.
\]

Deleting all leading even steps of the incoming head lowers its source
and increases its clock. The resulting source is odd. As \(n\) is odd,
the displayed strict inequality bounds that odd source by \(n\).

## Maximum heads and the stopped atlas

At a fixed positive endpoint \(x_t\), heads with \(W\ge A_t\)
have source \(m\le x_t/W\le L_t\), so there are only finitely many
possible positive sources. From any one source, the first visit to
\(x_t\) has the greatest clock among its visits. Indeed, a positive
return cycle satisfies

\[
x_t=A_{\rm cyc}x_t+C_{\rm cyc}/2^M,
\]

where \(C_{\rm cyc}>0\), and hence \(A_{\rm cyc}<1\). An all-even
word cannot be a nonempty cycle at a positive value. Thus the maximum
incoming clock is attained. This proves the required attainment from
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008]]
without assuming that an observed endpoint never returns.

If a maximizing head has a prefix of clock \(a<1\), restarting at
that prefix's endpoint increases the remaining clock from \(W\) to
\(W/a\), a contradiction. It cannot start with an even bit for the
same reason. Therefore a maximizing head from \(m\) has length
\(h<S(m)\), where \(S(m)\) is the first coefficient contraction.

When \(W>A_t\), the preceding source bound puts the odd maximizing
source at most \(n\). Source \(n\) cannot improve on the original head:
the original prefix is nonrepeating, so its visit to \(x_t\) is its
first; later returns decrease the clock. The source is therefore odd
and strictly below \(n\). This proves necessity of an atlas hit. Every
atlas entry is itself an actual head, so the converse is immediate.

The atlas may be infinite. Its definition retains every state and clock
at \(0\le h<S(m)\), for every odd \(m<n\), without bounding either
length or odd count. Duplicate endpoints may retain their greatest
clock. Every row with word \(v\), length \(M\), count \(P\) and carry
\(C_v\) satisfies the complete integer equation

\[
2^M x-C_v=3^P m>0.
\]

If a prefix of length \(h\), count \(Q\), carry \(C_a\) is prepended,
the full numerator becomes

\[
2^{h+M}x-2^h C_v-3^P C_a,
\]

and the divisor is the entire \(3^{P+Q}\). None of its high ternary
digits may be discarded.

## Conditional deadline

Suppose all the lower odd sources have finite \(S(m)\). The atlas is
then finite, with maximum state \(H(n)\). Each GE block increases its
entrance value by more than \(\lambda=243/128\), and each nonempty
within-block prefix increases it further relative to that entrance.
For

\[
K(n)=\min\{j\ge0:n\lambda^j>H(n)\},
\]

every state at or beyond time \(7K(n)\), while GE continues, exceeds
the entire atlas. There can be no strict gain there. A gain at an
earlier time propagates by appending the original tail; therefore a GE
prefix reaching this threshold could not have had an earlier gain either.
This restriction proves neither a gain nor a forced exit.

The hypothesis that all lower sources contract is not known at a
general minimum-completion representative. A least ordinary
counterexample has convergent smaller sources, but is not thereby a GE
source. Likewise a minimum representative of an eventually-GE joining
class need not start with a GE block. These distinctions prevent an
unjustified induction using the conditional deadline.

## Exact calibrations and scope

The local evidence constructs the following complete pre-contraction
atlases. A finite guard raises an error if any required source has not
contracted; it never deletes that source as though contraction were proved.

| Original | Odd lower sources | Distinct atlas states | \(H(n)\) | Maximum \(S(m)\) | \(K(n)\) | Result |
|---:|---:|---:|---:|---:|---:|---|
| 39 | 19 | 92 | 4616 | 59 | 8 | No strict gain through \(M_1\) |
| 91 | 45 | 147 | 4616 | 59 | 7 | Gain at time zero from 27 |
| 4699 | 2349 | 6276 | 4076810 | 81 | 11 | Gain at time zero from 4399 |
| 27 | 13 | 29 | 80 | 7 | — | First strict gain at time 59 from 15 |

The \(K(n)\) values are conditional continuation thresholds, not claimed
lengths of the actual GE prefixes. The 4699 witness is

\[
4399\mathrel{\xrightarrow{11110101010}}4699,\quad
2^{11}4699-2939=3^7 4399,
\]

with clock \(2187/2048>1\). Appending two \(M_0\) blocks gives length
25 and count 17 into endpoint 16942. Thus a search allowing at most six
additional odds at original count 10 misses this actual witness.

Source 27 requires a separate bound because it is not a GE source.
Exact replay gives \(L_t(27)<30\) for \(0\le t\le59\); hence an
attaining improvement has source at most 29 and is odd. Source 29
cannot attain: the actual head \(19\mapsto29\), of clock \(3/2\),
would increase its whole incoming clock. Source 27 cannot improve on
its own first visit. The thirteen odd lower sources are therefore
complete for these endpoints. They give their first gain at \(t=59\),
with \(x_t=23\), incoming word 1 from 15, full guard
\(2\cdot23-1=3\cdot15\), and relative clock \(2^{58}/3^{36}\).
The verification does not assume original descent to locate the gain.

The 39-symbol original word at 1065252552699 and its 34-symbol
incoming word from 33289142271 retain relative clock 32; every prefix
of the incoming word has clock greater than one, so this pruning does
not remove that witness. The full words and carry 850533952163 are
retained in the executable check.

The source-39 result refutes only the stronger local assertion that a
fully processed eligible source pool must already give a gain into the
current GE prefix. It is not an infinite positive GE counterexample.
The load-bearing shifted inequality is specific to \(3x+1\): under
\(3x-1\), \(5\mapsto7\) gives \((3/2)(5+1)=9>8\); under \(5x+1\),
\(1\mapsto3\) gives \((5/2)(1+1)=5>4\). It cannot be transferred
unchanged to either control.
