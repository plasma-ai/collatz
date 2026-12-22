---
name: theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_proof
desc: |
  Test the bits immediately after a long run of agreements.
  The two words on this short interval determine the number
  of odd steps in the preceding run.
tags: []
sources: []
created: 2026-12-17T00:08:55Z
updated: 2026-12-17T00:08:55Z
---

# theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_proof

[[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_index|..]]

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_index|overlap bound]].
Put $L=\log n$. For a prefix of $i$ shortcut bits the current
state is $(3^j x+C)/2^i$, where $j$ is the number of ones and
$0\le C\le 3^i-2^i$ by induction. Thus each next bit picks one
of the two extensions of the input residue. Parity words of
length $i$ correspond bijectively to residues modulo $2^i$.
As $a/q$ is odd at two, the map $x\mapsto y(x)$ also permutes
these residues. Both sets of word weights sum to one.

## Many or few disagreements

At a cut after $i$ letters write the two states as $X,Y$.
With odd counts $j,k$ and constants $C,C'$ on the two tracks,
$$
       Y=A_i X+D_i,\qquad
       A_i=(a/q)3^{k-j},\qquad
       D_i=2^{-i}(3^k b/q+C'-A_i C).                            \tag{3}
$$
The offset belongs to $\mathbb Z_2$ since the two states do
and $A_i$ is a unit. The past determines these coefficients.
In particular it determines whether the next letters agree.
The two possible letter pairs are either $00,11$ or $01,10$.

Write $D$ for the number of disagreements. Draw the next left
bit with probability $3/4$ of one on agreement, $1/2$ on
disagreement. The geometric mean of the two letter weights
equals this sampling probability on agreement and $\sqrt3/2$
times it on disagreement. Hence residues with $D>R$ contribute
at most $(\sqrt3/2)^R$ to (1), where $R=\epsilon L^2$ for a
small absolute $\epsilon>0$ chosen below.

For the rest **use the left law alone**. All left letters are
now independent with probability $3/4$ of one. It suffices to
bound the probability of $E$ and $D\le R$ by $\exp(-c_1 L^2)$.
Indeed Cauchy-Schwarz then bounds the geometric mean sum on
this event by its left probability to the power $1/2$.

## Long runs

A run is a maximal string of agreements. Only nonempty strings
are needed, including a possible final one. Call a run long
if it contains at least $G=\lceil n^{2/3}\rceil$ letters.

At a cut with at most $R$ previous disagreements, $|k-j|\le R$.
If $A_i\ne1$, its difference from one has valuation
$$
                v_2(A_i-1)\le\sqrt n+2R+1
$$
by clearing the odd denominator in (3). Agreement for $G$
letters requires $(A_i-1)X+D_i=0\bmod 2^G$ by the parity
bijection. If solvable this fixes at least $G/2$ subsequent
left bits for large $n$. A union over cuts costs at most
$n(3/4)^{G/2}$. This uses the bound after each possible past,
without conditioning on a bound for future disagreements.

If $A_i=1$ and $D_i=0$, identity of the two maps persists.
Thus at any run start on $E$ with $A_i=1$ the offset is
nonzero. The agreement length before truncation at $n$ is
exactly $g=v_2(D_i)$, known at the start. Each common letter
$e$ multiplies the offset by $3^e/2$. From (3),
$$
                        g\le C_0(i+\sqrt n)                    \tag{4}
$$
with an absolute $C_0$, by bounding the nonzero integer
$3^k b+q(C'-C)$ in absolute value.

Outside the excluded event all long runs on $E$ with $D\le R$
start with slope one. If their number is $B$, the disagreements
and short runs together cover at most $R+(R+1)G$ letters.
Each long run multiplies the current date plus $\sqrt n$ by
at most $1+C_0$ by (4). Thus
$$
             n\le(1+C_0)^B(\sqrt n+R+(R+1)G).
$$
For $0<\epsilon\le1$ this gives $B\ge c_2 L$ with an absolute
$c_2>0$ for all sufficiently large $n$.

## The letters just after a long run

Use the following tests on the ordinary left law, without
conditioning on $E$, $D$ or the existence of any future tests.
Set $t=\lceil3L\rceil$. Scan the run starts, recognizable from
the past since the next agreement is known there. At a start
with $A_i=1$, $D_i\ne0$, $g\ge G$ and $i+g+t\le n$, test the
$t$ columns immediately after these $g$ agreements. Resume at
the first run start at or after cut $i+g+t$. All criteria for
selecting a test are known at cut $i$.

Fix the past at such a start. Reveal the $t$ left letters of
the test. The number $K$ of left ones in the preceding $g$
letters still has the binomial law of parameters $g,3/4$.
The revealed letters determine the left state at cut $i+g$
modulo $2^t$. Each candidate right test word fixes the right
state there modulo $2^t$. Their difference, right minus left, is
$$
                         3^K D_i/2^g .
$$
The second factor is an odd unit. Two different counts $K,K'$
would give
$$
                   t\le v_2(3^{|K-K'|}-1)\le 2+\log n,
$$
impossible for large $n$. For the last inequality, odd exponents
give valuation one. Squaring an odd power gives valuation three
for the difference from one, and every further squaring increases
it by one.

Call the test a success if there are at most $t/1024$
disagreements. There are at most $2^{t h_2(1/1024)}$ candidate
right words, where binary entropy satisfies
$h_2(1/1024)\le(10+\log e)/1024<12/1024$ with $e$ here Euler's
number. Each word forces at most one count. The maximum binomial
atom is $O(g^{-1/2})$ by Stirling's bounds at a mode. Thus,
uniformly in the past and in the revealed letters, the probability
of success is at most
$$
            O(2^{12t/1024} n^{-1/3})\le n^{-1/5}
$$
for large $n$. This bound also holds given the past alone.

In the case to be bounded, a selected run skips at most one
further long run, since $t<G$. At most one terminal long run
lacks room for the test. There are therefore at least
$M=\lfloor c_2 L/3\rfloor$ tests for large $n$. Among the first
$M$, at most $1024 R/t$ can fail since the tests are disjoint.
Fix $\epsilon>0$ small enough that this is at most $M/2$.

For any prescribed set of $l$ test indices the probability they
exist and succeed is at most $n^{-l/5}$. Sum over prefixes at
the last prescribed start. Earlier results are known there,
so apply the conditional bound and drop the requirement that
this last test exist. Iterate for the earlier indices. A union
over subsets now bounds the left probability of $E$ and $D\le R$
by
$$
             n(3/4)^{G/2}+2^M n^{-M/10}\le \exp(-c_1 L^2)
$$
for an absolute $c_1>0$. This proves (1).

## An initial word on the right

In (2) the first $s$ right letters are prescribed by $d$ modulo
$2^s$. If they contain $j$ ones, the new right input is
$3^j x+T^s(d)$. For signed integers,
$1+|T^s(d)|\le(3/2)^s(1+|d|)$. Thus
$\log(2+3^j+|T^s(d)|)\le\sqrt n$ for large $n$ under (2).
Apply (1) and multiply by the square root of the prescribed
word weight, which is at most one.
