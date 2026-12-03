---
name: theory/g2_divergence/L13556_three_state_usage_record_pair/_proof
desc: |
  The proof of L13556: the two integers and their binary numerals,
  which differ by moving a block of six ones across a word of
  25,641,332 digits; the orbit of 84 steps between them and why it is
  a strict record; and the lemma that moving six ones between two
  states on one cycle of the digit-1 map changes no edge count of an
  automaton with at most three states. The finite facts are checked
  by the evidence on the integers themselves.
tags: []
sources: []
created: 2026-12-03T08:23:17Z
updated: 2026-12-03T08:23:17Z
---

# theory/g2_divergence/L13556_three_state_usage_record_pair/_proof

[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|..]]

This page proves
[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|L13556]].
It is author-recorded. The claim is about two explicit integers, and
three facts about them are finite computations, done by the
[[theory/g2_divergence/L13556_three_state_usage_record_pair/evidence/_index|evidence]]
on the integers themselves: the values of section 1, the orbit of
section 2, and the states of section 3. The page uses no other claim.

$T$ is the shortcut map, $T(x)=x/2$ at even $x$ and $(3x+1)/2$ at odd
$x$. For an integer $c\ge0$, $[c]$ is its binary numeral, highest
digit first, and $[c]_w$ is the same with zeros in front to the
length $w$.

## 1. The two integers

Put

$$
P=203,\qquad n=25\,641\,332,\qquad h=1257,\qquad
A=3^{53},\qquad B=2^{84},\qquad D=A-B>0 ,
$$

$$
L=64A-B,\qquad J=63B-64PD,\qquad
m=\Bigl\lfloor\frac{J\,2^n}L\Bigr\rfloor,\qquad
u=64\,(P\,2^n+m)+63,\qquad v=(64P+63)\,2^n+m ,
$$

$$
R=Bv-Au,\qquad S=\Bigl\lfloor\frac{R\,2^h}D\Bigr\rfloor-67279,\qquad
x=u\,2^h+S-1,\qquad x'=v\,2^h+S-1 .
$$

**Checked by program:** $0<J<L$, so $0\le m<2^n$;
$R=23232923391543494210867$ and $0<R<D$; $0<S<2^h$; and

$$
C=R\,2^h-DS=2720281884103957365219556071 .
$$

Expanding, $R=J\,2^n-Lm-63A$, which is how $m$ was chosen: $R$ is
small against $2^n$.

**The numerals.** Write $M=[m]_n$. Since $64P+63$ has the numeral
$[P]\,111111$ and $0<S<2^h$, the integers $Y=x+1=u\,2^h+S$ and
$Y'=x'+1=v\,2^h+S$ have the numerals

$$
[Y]=[P]\;M\;111111\;[S]_h,\qquad[Y']=[P]\;111111\;M\;[S]_h ,            \tag{1.1}
$$

each of $8+n+6+h=25\,642\,603$ digits, with $[P]=11001011$. The two
numerals differ only by the place of the block of six ones.

**The scale identity.**
$BY'-AY=(Bv-Au)\,2^h-(A-B)\,S=R\,2^h-DS=C$. As $C$ and $D$ are odd
and $h>0$, $S$ is odd. So $Y$ and $Y'$ are odd:
$v_2(x+1)=v_2(x'+1)=0$.

## 2. The orbit and the record

**Checked by program:** 84 steps of $T$ on the integer $x$ end at
$x'$; 53 of the 84 terms $x,T(x),\dots,T^{83}(x)$ are odd; and $x'$
is greater than each of them. So $(x,x')$ is a strict record:

$$
x'=T^{84}(x)>\max_{0\le i<84}T^i(x).                                    \tag{2.1}
$$

The reason behind the construction is the usual one. The first 84
parities of $x$ depend on $x$ modulo $2^{84}$ only, and with 53 odd
terms among them $2^{84}(T^{84}(x)+1)=3^{53}(x+1)+C_w$ for an integer
$C_w$ that depends on the parity word only. The integers were built
so that $C_w=C$, which is the scale identity of section 1. The record
holds because every final part of the word, of length $j$ with $k_j$
odd terms, has $3^{k_j}\ge2^j$: then $T^{84}(x)+1$ is at least
$T^{84-j}(x)+1$ times $3^{k_j}/2^j$, and the least of these ratios is
$A/B>1$, at $j=84$. The program does not use this paragraph; it
compares the integers.

The 84 steps hold 31 even terms, and $31/84<1-\log_32$ because
$3^{53}>2^{84}$.

## 3. Automata with at most three states

An **automaton** here is a set $Q$ of states, a first state, and a
next state $\delta(p,a)\in Q$ for every state $p$ and digit
$a\in\{0,1\}$. It reads a numeral from the highest digit. Its
**usage** on a numeral is the number of times the run takes each edge
$(p,a)$, together with the last state.

**Lemma 3.1.** Let an automaton with at most three states reach the
state $q$ after $[P]$ and the state $z$ after $[P]\,M$. Suppose that
$q$ and $z$ lie on one cycle of the map $p\mapsto\delta(p,1)$. Then
the automaton has the same usage on $[Y]$ and on $[Y']$.

*Proof.* The cycle has length $c\in\{1,2,3\}$, which divides 6. So
six ones read from a state of the cycle come back to that state, and
take each of the $c$ edges $(p,1)$ of the cycle exactly $6/c$ times.
On $[Y]$ the run reads $[P]$ and comes to $q$, reads $M$ and comes to
$z$, reads the six ones and is at $z$ again, then reads $[S]_h$ from
$z$. On $[Y']$ it reads $[P]$ and comes to $q$, reads the six ones
and is at $q$ again, reads $M$ from $q$ and comes to $z$, then reads
$[S]_h$ from $z$. The three common pieces are read from the same
states in both runs, and the six ones take the same edges the same
number of times. $\square$

**Checked by program:** for each of the $3^6=729$ tables $\delta$ on
the states $\{0,1,2\}$, with first state 0, the states $q$ and $z$
lie on one cycle of the digit-1 map. The cycle has length 1 for 465
tables, 2 for 210 and 3 for 54.

**Every automaton with at most three states is covered.** Rename the
states so that the first state is 0, and if there are fewer than
three add states that no edge enters. This gives one of the 729
tables with the same run on every numeral; the edges of the added
states are used on no numeral. So, by Lemma 3.1 and the check:

**Proposition 3.2.** Every automaton with at most three states has
the same usage on $[x+1]$ and on $[x'+1]$.

The evidence also counts the edges on the two complete numerals for
each of the 729 tables, without (1.1) and without Lemma 3.1, and
finds the same.

## 4. What the pair excludes

Let $g$ be any function, with values in any ordered set, of the
usages of finitely or infinitely many automata with at most three
states. By Proposition 3.2, $g$ takes the same value at $x+1$ and at
$x'+1$; and $v_2(x'+1)=v_2(x+1)$. So in a family of relations

$$
\{(a,a'):v_2(a'+1)<v_2(a+1)\},\qquad\{(a,a'):g_k(a'+1)<g_k(a+1)\},
$$

with every $g_k$ of that kind, no relation holds the record pair
$(x,x')$ of (2.1). Such a family does not cover the record pairs.

## 5. Where the facts enter

- **Positive integers.** The numerals (1.1) are those of positive
  integers, and the comparison of (2.1) is the order of the integers.
  A 2-adic integer that is not a positive integer has no numeral with
  a highest digit.
- **Three states.** Lemma 3.1 needs the cycle length to divide the
  number of ones that are moved, and the check is for 729 tables. For
  four states the lengths go up to 4 and the tables number $4^8$;
  nothing is claimed.
- **Reading from the top.** The first state is fixed and the numeral
  is read from its highest digit. Nothing is claimed for automata
  that read from the lowest digit.
