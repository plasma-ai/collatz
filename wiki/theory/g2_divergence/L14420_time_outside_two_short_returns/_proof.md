---
name: theory/g2_divergence/L14420_time_outside_two_short_returns/_proof
desc: |
  A potential on parity suffixes counts two kinds of first
  return. Complete the last return to estimate the uncovered
  time and lift periodic words to test both comparison factors.
tags: []
sources: []
created: 2026-12-23T03:04:31Z
updated: 2026-12-23T03:04:31Z
---

***

For [[theory/g2_divergence/L14420_time_outside_two_short_returns/_index|L14420]]
we use elementary parity lifting and the finite checks in
[[theory/g2_divergence/L14420_time_outside_two_short_returns/evidence/_index|the return and suffix tables]].

Use $T(2v)=v$, $T(2v+1)=3v+2$. Write $x_i=T^i x_0$,
$w_i=x_i\bmod 2$, and $J=\sum_{i<N}w_i$. The counts $A,B,Q$
on $[0,N)$ test the residues $-7\bmod 2304$, $39737\bmod 73728$
and $7\bmod 8$, respectively. They are disjoint. Each occurrence
counts, even when a state repeats.

## 1. First returns

Mark the sites $x=288n-7$, $n\ge1$. For every first return to a
mark within eight steps the following table gives the departure
word and landing parameter $n'$.

| Condition on $n$ | Word | $n'$ |
| --- | --- | --- |
| $0\bmod 8$ | 101 | $9n/8$ |
| $45\bmod 64$ | 101100 | $(27n+1)/64$ |
| $138\bmod 256$ | 10110101 | $(243n+2)/256$ |
| $139\bmod 256$ | 10110001 | $(81n+5)/256$ |

Indeed check $1\le n\le256$ by iterating up to the first
positive $h\le8$ with $288\mid T^h x+7$, or recording no
return. The four rows give $32,4,1,1$ classes respectively.
Increasing $n$ by $256$ adds $288\cdot2^{8-i}3^{J_i}$ to
$x_i$ for $0\le i\le8$, where $J_i$ counts the preceding ones.
This follows by induction because the difference is even before
step eight. It preserves the marks and gives precisely the slopes
in the table.

Call the first and third rows regular. Their starting sites
are exactly those counted by $A$ and $B$. Draw intervals $[i,i+3)$
and $[i,i+8)$ from their respective starts $i<N$. Their interiors
contain no mark, so the intervals are disjoint. The final
interval may extend $b$ steps beyond $N$, with $0\le b\le7$.
Take $b=0$ when none extends. The number $E$ of uncovered dates
in $[0,N)$ satisfies
$$
 E=N-3A-8B+b.                                                   \tag{1}
$$

If the landing starts another regular interval, it has even
parameter. This requires $n=0\bmod16$ in the first row and
$n=394\bmod512$ in the third. Thus in $v=n/2$ two adjoining
regular intervals have the intervening update $v'=9v/8$ for
$8\mid v$ or $v'=(243v+1)/256$ for $v=197\bmod256$.
Evenness alone need not give the next regular return.

## 2. A potential for three residues

Every word of length $l$ fixes one starting class modulo $2^l$.
Indeed a lift by $2^l$ preserves all $l$ bits and changes the
landing by the odd integer $3^{J_l}$. The two lifts modulo
$2^{l+1}$ therefore give the two choices for the next bit,
starting from the empty word. In particular every finite word
has positive realizations.

Use three patterns with the indicated payments.

| Pattern | Payment | Date charged relative to the start |
| --- | --- | --- |
| 111 | 55 | 0 |
| 10110110110 | 10 | 3 |
| 1011011010110110 | 5 | 3 |

The first pattern is equivalent to $Q$ at its start. The other
two have starting representatives $2041$ and $35321$ by direct
iteration. After $101$ the state is $(9x+7)/8$, hence respectively
$2297$ and $39737$ for these representatives. A lift by $2^l$
changes this state by $9\cdot2^{l-3}$, exactly the modulus in
the corresponding test. These payments therefore charge $A$
and $B$. No two copies of the same type charge the same date.

Let the state be the longest suffix read so far that is a
proper prefix of some pattern, allowing the empty word.
A new match or new nonempty state, with its last bit removed,
was such a suffix and so is a suffix of the old state. Thus
appending the next bit to the old state suffices to compute
both matches and the new state.

On prefixes of the longest pattern in increasing lengths
$0,\ldots,15$, take the potential $V$ to be
$$
\begin{gathered}
 0,-25,-10,-35,-60,-20,-45,-70,\\
 -30,-55,-15,-40,-65,-25,-50,-75 .
\end{gathered}
$$
On the two further states $11$ and $1011011011$ take $-50$
and $-80$ respectively. For a state $s$ and bit $w$ let
$P(s,w)$ sum the payments of patterns ending at the last bit
of $sw$, and $t$ be the new state. Direct substitution on the
$18\cdot2$ edges gives
$$
 40-65w+P(s,w)\ge V(t)-V(s).
$$
The finite check finds the longest suffix of $sw$ in the
state list and sums the three pattern payments that apply.

Sum through the $N$ departures. If the final potential is below
$-70$, read the next bit only to detect a payment. No step cost
for that bit enters the sum.

| Final suffix | $V$ | Payment on 0 | Payment on 1 |
| --- | --- | --- | --- |
| 1011011011 | $-80$ | 10 | 55 |
| 101101101011011 | $-75$ | 5 | 55 |

The additional payment charges $N-7$ for $A$, $N-12$ for $B$
or $N-2$ for $Q$. The date is inside the segment and has not
been charged before. As the initial potential is zero, this proves
$$
 10A+5B+55Q\ge65J-40N-70.                                     \tag{2}
$$
The eight departures $507,761,1142,571,857,1286,643,965$ have
$J=6$ and $A=B=Q=0$. This gives equality.

## 3. Time outside regular returns

Put $D=A+7Q-8J+5N$. Multiply (2) by $8/5$ and rearrange to get
$$
 N-3A-8B\le13D-3Q+112.
$$
By (1), $E\le13D-3Q+119$.

For the other direction complete the last interval by adding
its $b$ remaining departures. There are no new regular starts.
Neither regular word contains $111$, and each ends in $01$
and lands at a mark beginning $10$. Thus no triple of ones
starts anywhere in a covered interval, even across its right
end. All $Q$ dates are among the $J_*$ uncovered odd dates.
The regular intervals contribute $8\cdot2-5\cdot3=1$ and
$8\cdot5-5\cdot8=0$ to $8J-5N$. The extended value of $D$ is
therefore
$$
 \overline D=7Q-8J_*+5E\le5E.
$$
Every deleted departure contributes at least $-3$ to
$\overline D$. Hence $D\le5E+3b\le5E+21$. These bounds give
$E=o(N)$ exactly when $D=o(N)$ along any family with $N\to\infty$.

Consider also the maximal nonempty uncovered intervals between
successive regular ones. Both ends of such a gap of length $h$
are marks. For a bit $w=x\bmod2$,
$$
 2(Tx+7)=3^w(x+7)+7-13w .
$$
Iterating with $j$ odd departures gives
$2^h n'=3^j n+c$ on the mark parameters. In particular $c$ is
integral. The absolute contribution to $288c$ from bit $i$ is
at most $7\cdot2^i3^{h-1-i}$. Summing gives
$$
 288|c|\le7(3^h-2^h).
$$
Thus $1+|c|\le3^h$. These gaps have total length at most $E$,
so $\sum\log_2(1+|c|)\le E\log_2 3$.

## 4. The comparison using just two residues

Append a virtual zero to the $N$ bits and record the lengths
of the runs of ones before each zero, allowing empty runs.
There are $r=N-J+1$ lengths. Let $Z$ count the empty runs,
$t$ the runs of length two and $q$ the triples of ones wholly
inside the original word. Since $k-1\le2(k-2)$ for $k\ge3$,
$$
 t=J-r+Z-\sum_{k\ge3}(k-1)\ge J-r+Z-2q
$$
with one summand per such run. Among the consecutive groups of
four lengths, at least $r-3-Z-3(r-t)$ begin with a positive
length followed by three twos. Indeed a bad first position
costs at most $Z$ groups, and each of the last three positions
costs at most $r-t$. This lower bound remains valid for $r<4$.

Each good group ends in $10110110110$. It charges a distinct
$A$ date unless its last zero is virtual and the true next
bit is one. In that one possible exception the last two real
ones begin a triple counted by $Q$ and missed by $q$. Thus
$$
 A+6Q\ge3t-2r-Z-3+6q\ge8J-5N+2Z-8.
$$
The eight departures from $507$ also attain the error $8$ with
$Z=0$.

## 5. Sharp factors and the role of triples

Take any number of whole periods in the middle of repetitions of
either word below. Include two more periods at each end before
lifting to a positive starting integer, then count only the middle.
The entries are per retained period.

| Word | $J$ | $A$ | $B$ | $Q$ | $D$ | $E$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1101101011010 | 8 | 0 | 0 | 0 | 1 | 13 |
| 1110110110 | 7 | 0 | 0 | 1 | 1 | 10 |

To see the zeros in both regular columns, each mark is $2\bmod9$.
Immediately preceding bits $10$ would give $1\bmod3$ and $11$
would give $8\bmod9$. There is no $00$, so the preceding three
bits must be $101$. The fourth state of that prefix determines
the source modulo $2^l$ from its residue modulo $9\cdot2^{l-3}$
by the formula in Section 2. Thus $A$ or $B$ would force the
corresponding complete pattern there. The cyclic run lengths
are $(2,2,1,2,1)$ and $(3,2,2)$. Neither contains consecutive
lengths $2,2,2$ or $2,2,1,2,2$, as the patterns would require.

The first word forces the factor $13$ in the upper bound for $E$.
All-zero segments from $2^N$ give $D=5E=5N$, forcing the lower
factor $1/5$. Both examples work for arbitrarily large $N$
along multiples of their periods. In the second row
$A+6Q-8J+5N=0$ while $E=N$. Small slack in the two-residue
inequality alone cannot imply small uncovered time.

## 6. Long paths

On a single nonrepeating positive path,
$$
 \log_2(x_N/x_0)=J\log_2 3-N+
       \sum_{i<N,\ w_i=1}\log_2(1+1/(3x_i)).
$$
Distinct positive integers have reciprocal sum $O(\log(2N))$
over $N$ dates. Since $x_N\ge1$, the lower limit of $J/N$
is at least $\log_3 2$. Divide (2) by $10N$ to obtain the
claimed rate. For a cycle, apply (2) over arbitrarily many
laps and divide by the lap count to remove the error.
