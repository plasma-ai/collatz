---
name: theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_proof
desc: |
  Proof that no finite maximum of signed edge sums of one automaton
  that reads the binary digits from the top satisfies the two step
  inequalities of a rank: the rate of the maximum on fair words and
  its stability under adding one, the orbit segments with one even
  step from L5348, the comparison of their two ends, and the rise at
  the even step.
tags: []
sources: []
created: 2026-12-03T06:29:02Z
updated: 2026-12-03T06:29:02Z
---

# theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
L5348 and L5983 as their statements read. Every other step is proved
here.

## 1. Conventions and the two claims used

$T$ is the shortcut map. For an integer $v\ge1$, $w(v)$ is the word of
its binary digits below the leading one, from the highest to the
lowest, and $L(v)=|w(v)|=\lfloor\log_2v\rfloor$.

**The reader.** A complete deterministic finite automaton with initial
state $q_0$ reads the binary numeral of $v$ from the leading one. Its
edges are the pairs $(p,a)$ of a state and a digit. For
$i=1,\dots,m$, $c_i$ is a real weighting of the edges, $f_i(v)$ is the
sum of $c_i$ along the run on $v$, and
$G(v)=\max(0,f_1(v),\dots,f_m(v))$. Put $c_0=0$, so that
$G=\max_{0\le i\le m}f_i$, and $M=\max_{i,p,a}|c_i(p,a)|$. Let $A$ be
the same automaton started at the state that $q_0$ reaches on the
digit 1; then the run on $v$ is the edge $(q_0,1)$ followed by the run
of $A$ on $w(v)$, and $A(w(v))$ is its last state.

**Fair words.** A sequence of binary words is *fair* if their lengths
tend to infinity and, for every fixed $h\ge1$ and $\eta>0$, the
frequency of each block of $h$ digits on every interval of at least
$\eta$ times the length of the word tends to $2^{-h}$, uniformly over
the intervals; all fitting windows are counted.

**From [[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_index|L5983 (tier 0)]].**
On a fair sequence of words of length $N$, the run of a fixed
deterministic automaton is in transient states only on an initial
interval of length $o(N)$; and in a bottom component $C$ the joint
frequency of a state $p$ and the next digit $a$ tends to
$\pi_C(p)/2$, where $\pi_C$ is the stationary law on $C$ of the
transitions under independent fair digits.

**From [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348 (tier 0)]].**
Let $H\ge1$ and $\delta,\eta,\varepsilon>0$ with $\eta\le1$. There is
a nonempty set $S$ of states of $A$ such that for each $s\in S$ there
are arbitrarily large odd positive integers $x,z$ with: $z$ is reached
from $x$ by some odd steps of $T$, one even step and some odd steps,
all values above 1; $A(w(x))=s$ and $A(w(z))\in S$; on every interval
of at least $\eta$ times its length, each of $w(x)$ and $w(z)$ has
every block of length at most $H$ at a frequency within relative
error $\delta$ of its fair value; and $L(z)\ge(q_0'-\varepsilon)L(x)$
with $q_0'=2\log_23/(1+\log_23)$.

## 2. The rate of the maximum on fair words

For a bottom component $C$ of $A$ put

$$
\mu_{i,C}=\sum_{p\in C}\frac{\pi_C(p)}2\bigl(c_i(p,0)+c_i(p,1)\bigr),
\qquad\rho(C)=\max_{0\le i\le m}\mu_{i,C}\ \ge0 ,
$$

and for a state $s$ of a bottom component $C$ put $\rho(s)=\rho(C)$;
put $\rho(s)=0$ at a transient state.

**Lemma 2.1.** *Let $v$ run through integers whose words $w(v)$ are a
fair sequence. Then, with $L=L(v)$,*

$$
G(v)=\rho(A(w(v)))\,L+o(L)\qquad\text{and}\qquad
G(v+1)=\rho(A(w(v)))\,L+o(L).
$$

*Proof.* By L5983 the run of $A$ on $w(v)$ leaves the transient
states after $o(L)$ digits and then stays in one bottom component
$C$, which contains its last state; so $\rho(A(w(v)))=\rho(C)$ for
large $L$. There are finitely many components; treat the $v$ of each
separately. The edge $(q_0,1)$ and the transient edges contribute at
most $M(1+o(L))$ to each $f_i$. In $C$ the number of uses of the edge
$(p,a)$ is $\tfrac12\pi_C(p)L+o(L)$, so
$f_i(v)=\mu_{i,C}L+o(L)$ for each of the finitely many $i$, and the
maximum over $i$ gives the first formula.

Let $r$ be the number of final ones of the numeral of $v$. If
$r\ge\eta L$ along a subsequence, the last interval of length
$\eta L$ of $w(v)$ has no digit 0, against fairness; so $r=o(L)$, and
for large $L$ the word $w(v)$ contains a 0. Then $v+1$ has the same
number of digits as $v$, and its numeral differs from that of $v$ only
in the last $r+1$ digits. The automaton is deterministic and reads
from the top, so the two runs agree before those digits. Each $f_i$
changes by at most $2M(r+1)$, and so does their maximum.
$\qquad\blacksquare$

## 3. Segments with one even step

For each integer $j\ge2$ apply L5348 with $H=j$, $\delta=\eta=1/j$ and
$\varepsilon=1/10$, and let $S_j$ be its set. Choose $s_j\in S_j$ with
$\rho(s_j)$ least, and a pair $x_j,z_j$ for the state $s_j$ with
$L(x_j)\ge j^2$. Then

$$
\rho(A(w(z_j)))\ge\rho(s_j)=\rho(A(w(x_j))),\tag{1}
$$

because $A(w(z_j))\in S_j$. The words $w(x_j)$ are a fair sequence,
and so are the words $w(z_j)$: for fixed $h$ and $\eta'$, once
$j\ge h$ and $1/j\le\eta'$ the relative error is at most $1/j$.

Since $3^2>2^3$, $\log_23>\tfrac32$ and $q_0'>\tfrac65$, so
$L(z_j)\ge\tfrac{11}{10}L(x_j)$. With $D_j=L(x_j)+L(z_j)$, which tends
to infinity,

$$
L(z_j)-L(x_j)\ge\frac{D_j}{21},\tag{2}
$$

because $(\lambda-1)/(\lambda+1)$ increases with $\lambda$ and is
$\tfrac1{21}$ at $\lambda=\tfrac{11}{10}$.

By Lemma 2.1 at $x_j$ and at $z_j$, and by (1) with $\rho\ge0$,

$$
G(z_j+1)-G(x_j+1)\ge\rho(s_j)\,\bigl(L(z_j)-L(x_j)\bigr)-o(D_j)
\ge-o(D_j).\tag{3}
$$

## 4. The even step

Let $o_j$ be the number of odd steps of the segment from $x_j$ to
$z_j$. At an odd $n$, $T(n)=(3n+1)/2\le2n$, so $L$ rises by at most 1;
at an even $n$, $L$ falls by exactly 1. The segment has one even
step, so

$$
o_j\ge1+L(z_j)-L(x_j)\ge1+\frac{D_j}{21}.\tag{4}
$$

Now write $y=n+1$. An odd step takes $y=2u$ to $3u$, and the even
step takes $y=2u_j-1$ to $u_j$; the values of the segment are above
1, so $u_j\ge2$. Assume $G(2u)\ge1+G(3u)$ for every $u\ge1$. Then $G$
falls by at least 1 at each odd step, and adding the changes of $G$
along the segment gives

$$
G(u_j)-G(2u_j-1)\ge o_j+G(z_j+1)-G(x_j+1)\ge\frac{D_j}{21}-o(D_j)
$$

by (3) and (4). The right side tends to infinity. So
$G(u)-G(2u-1)$ is unbounded above on the integers $u\ge2$.
$\qquad\blacksquare$

## 5. What the proof uses, and where it stops

- **Reading from the top** is used in Lemma 2.1, for the step from $v$
  to $v+1$: adding one changes the lowest digits, which a reader from
  the top meets last. For a reader that starts at the lowest digit
  the two runs differ from their first edges, and the lemma fails:
  with three states, let the lowest digit choose between a state that
  charges 1 for every later digit and a state that charges nothing;
  then $G(v+1)$ and $G(v)$ differ by $L(v)$.
- **One automaton for all the sums.** The maximum is taken over sums
  along one run. A maximum over the runs of a nondeterministic
  automaton is not covered.
- **Fairness** enters through the two claims. The segments have one
  even step among more than $D_j/21$ steps, so they say nothing of
  orbits with a positive share of even steps.
- No upper bound on $G$ is used, and no lower bound beyond $G\ge0$,
  which gives $\rho\ge0$.
