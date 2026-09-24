# The number system in rational base $3/2$ and the $3x+1$ problem

Shalom Eliahou and Jean-Louis Verger-Gaugry

## Abstract

The representation of numbers in rational base $p/q$ was introduced in 2008 by Akiyama, Frougny and Sakarovitch, with a special focus on the case $p/q=3/2$. Unnoticed since then, natural questions related to representations in that specific base turn out to intimately involve the Collatz $3x+1$ function. Our purpose in this note is to expose these links and motivate further research into them.

## Introduction

The representation of numbers in rational base $p/q$ with $p,q$ coprime positive integers was introduced in 2008 in [1], with a focus on the case $p/q=3/2$ to study Mahler’s $Z$-number problem and the Josephus problem.

Given $n \in \mathbb N$, its representation in rational base $3/2$ is the unique expression of the form $$n = \sum_{i=0}^k \frac{a_i}2\left(\frac32\right)^i$$ with digits $a_i \in \{0,1,2\}$ for all $i \ge 0$ and $a_k \neq 0$ if $n \ge 1$. We then denote the corresponding word in $\{0,1,2\}^*$ by $$\langle n \rangle=a_ka_{k-1}\cdots a_0.$$ We set $\langle 0 \rangle=\epsilon$, the empty word, and we identify any word $0w \in \{0,1,2\}^*$ with $w$.

Denoting $\mathcal{L}=\{\langle n \rangle \mid n \in \mathbb N\} \subset \{0,1,2\}^*$, here are two natural questions about $\mathcal{L}$:

- If $w \in \mathcal{L}$, which extensions among $w0,w1,w2$ still belong to $\mathcal{L}$?

- Given $k \ge 1$, what is the lexicographically largest word of length $k$ in $\mathcal{L}$? Equivalently, what is the largest $n \in \mathbb N$ such that $\langle n \rangle$ is of length $k$?

Apparently unnoticed so far, answers to these questions turn out to intimately involve the Collatz $3x+1$ function, namely $T : \mathbb N\to \mathbb N$ defined by $$\begin{equation}
\label{eq T}
T(n) = 
\begin{cases} 
n/2 & \textrm{ if } n \equiv 0 \bmod 2, \\
(3n+1)/2 & \textrm{ if } n \equiv 1 \bmod 2.
\end{cases}
\end{equation}$$ The purpose of this note is to expose these links and motivate further research into them. Its contents are as follows. In Section 2, we recall basic properties of the numeration system in rational base $3/2$, in particular the recursive construction of the word $\langle n \rangle$ in Section 2.1 and the odometer allowing to construct $\langle n+1 \rangle$ from $\langle n \rangle$ in Section 2.2. We also propose a variant of the Collatz conjecture in Section 2.3. In Sections 3.1 and 3.2, we address the above questions (1) and (2), respectively. Section 4 concludes the note with two questions and two conjectures closely related to the Collatz conjecture and possibly of the same order of difficulty.

## Basics

Following [1], every $n\in \mathbb N$ has a unique expression of the form $$n=\frac12\big(a_k(3/2)^k+a_{k-1}(3/2)^{k-1}+\dots+a_0\big)$$ with $a_i \in \{0,1,2\}$ for all $i$ and $a_k \neq 0$ if $n \ge 1$. Accordingly, we associate to $n$ the word $$\langle n \rangle=a_ka_{k-1}\cdots a_0 \in \{0,1,2\}^*,$$ called the *representation of $n$ in rational base $3/2$*. We set $\langle 0 \rangle=\epsilon$, the empty word, and we identify any word $0w \in \{0,1,2\}^*$ with $w$.

By Lemma 4.1 in [5], the length of the word $\langle n \rangle$ is given by $|\langle n \rangle|=\log_{3/2}(n) + O(1)$.

**Definition 1**. *We say that a word $w \in \{0,1,2\}^*$ is *admissible* if $w=\langle n \rangle$ for some $n \in \mathbb N$. We denote by $\mathcal{L}\subset \{0,1,2\}^*$ the language of admissible words, i.e. $$\mathcal{L}=\{\langle n \rangle \mid n \in \mathbb N\}.$$*

As observed in [1], *the language $\mathcal{L}$ is prefix-closed*, i.e. stable under taking prefixes. That is, every prefix $w'$ of an admissible word $w=w'w''$ is itself admissible.

Conversely, given an admissible word $w \in \mathcal{L}$, which extensions among $w0,w1,w2$ remain admissible? The answer involves the Collatz $3x+1$ function. See Proposition 7.

### Construction of $\langle n \rangle$

Given $n \in \mathbb N$, a recursive construction of $\langle n \rangle \in \{0,1,2\}^*$ may be described as follows. Set $\langle 0 \rangle=\epsilon$, the empty word.

**Proposition 2**. *Let $n_0 \in \mathbb N\setminus \{0\}$. Denote $\langle n_0 \rangle=a_k\cdots a_0$ with $a_i \in \{0,1,2\}$ for all $i$. Then $$\begin{cases}
\ a_0 \equiv 2n_0 \bmod 3, \\
\ \langle n_0 \rangle = \langle n_1 \rangle a_0 \textrm{ where } n_1= (2n_0-a_0)/3.
\end{cases}$$ Moreover, we have $a_0=2n_0-3n_1$ and $a_0 \equiv n_1 \bmod 2$.*

*Proof.* As $\langle n_0 \rangle=a_k\cdots a_0$ , we have $$\begin{aligned}
n_0 &= \frac12\big(a_k(3/2)^k+\dots+a_1(3/2)+a_0\big) \\
&= \left(\frac12\big(a_k(3/2)^{k-1}+\dots+a_1\big)\right)\frac32+\frac{a_0}2. \\
\end{aligned}$$ Hence $a_0\equiv 2n_0 \bmod 3$, and setting $n_1=(2n_0-a_0)/3$, we have $\langle n_1 \rangle=a_k\cdots a_1$. The claims follow. ◻

### The odometer

The *odometer* constructs the word $\langle n+1 \rangle$ from the word $\langle n \rangle$. It is described as a finite automaton in [1]. Here is an equivalent description.

Let $\sigma=(2 \ 1 \ 0)$ be the cyclic permutation $2 \mapsto 1 \mapsto 0 \mapsto 2$. For a word $u \in \{0,1,2\}^*$, let $u^\sigma \in \{0,1,2\}^*$ denote the word obtained by applying $\sigma$ to each letter of $u$. For instance, $12012^\sigma=01201$, then identified to $1201$.

**Proposition 3**. *Let $n \in \mathbb N$. If $\langle n \rangle=u0v \in \{0,1,2\}^*$ with $v \in \{1,2\}^*$, then $\langle n+1 \rangle=u2v^\sigma$.*

*Proof.* See [1, Section 3.2.3, pp. 66-67]. ◻

The rule applies even if $u$ or $v$ is the empty word. In particular, if $\langle n \rangle = v \in \{1,2\}^*$, then identifying $v$ with $0v$, we get $\langle n+1 \rangle=2v^\sigma$. Table [tab words] below, listing $\langle n \rangle$ for $1 \le n \le 27$, was constructed by hand using this description of the odometer. The interested reader will effortlessly extend it much farther.

$$\begin{array}{ccccc}
\begin{array}{|r||r|}
\hline
n & \langle n \rangle\\
\hline
1 & 2 \\
2 & 21 \\
3 & 210 \\
4 & 212 \\
5 & 2101 \\
6 & 2120 \\
7 & 2122 \\
8 & 21011 \\
9 & 21200 \\
\hline
\end{array} & & 
\begin{array}{|r||r|}
\hline
n & \langle n \rangle \\
\hline
10 & 21202 \\
11 & 21221 \\
12 & 210110 \\
13 & 210112 \\
14 & 212001 \\
15 & 212020 \\
16 & 212022 \\
17 & 212211 \\
18 & 2101100 \\
\hline
\end{array} & &
\begin{array}{|r||r|}
\hline
n & \langle n \rangle\\
\hline
19 & 2101102 \\
20 & 2101121 \\
21 & 2120010 \\
22 & 2120012 \\
23 & 2120201 \\
24 & 2120220 \\
25 & 2120222 \\
26 & 2122111 \\
27 & 21011000 \\
\hline
\end{array}
\end{array}$$

### The Collatz conjecture

Dating back to the 1930’s, this conjecture deals with iterates $T^{(k)}$ of the Collatz function $T:\mathbb N\to \mathbb N$ defined in (eq T).

**Conjecture 4**. *Let $n_0 \in \mathbb N$, $n_0 \ge 1$. Then there exists $k \ge 1$ such that $T^{(k)}(n_0)=1$.*

Here is an equivalent version, as shown below.

**Conjecture 5**. *Let $n_0 \in \mathbb N$, $n_0 \ge 1$. Then the proportion of even numbers in the sequence of iterates $T^{(k)}(n_0)$ tends to $1/2$ as $k$ tends to infinity.*

**Proposition 6**. *Conjectures 4 and 5 are equivalent.*

We thank the anonymous referee for insisting to formally state Proposition 6 and carefully prove it, as opposed to just a remark with informal arguments as in the original version of this article.

*Proof.* If Conjecture 4 holds, then at some point the sequence of iterates $T^{(k)}(n_0)$ collapses to $1,2,1,2,1,2,\dots$, whence Conjecture 5.

Conversely, assume Conjecture 5 holds. Given an integer $n \ge 1$, let $\Omega(n)=(n,T(n),T^{(2)}(n),\dots)$ denote the trajectory of $n$ under iteration of $T$. Moreover, given $k \ge 1$, let $$\Omega_k(n)=(n,T(n),T^{(2)}(n),\dots,T^{(k-1)}(n)),$$ and let $k_1$ denote the number of odd integers in $\Omega_k(n)$. Assume for a contradiction that Conjecture 4 fails. Then there is an integer $m \ge 10$ such that $\min \Omega(m)=m$. (Note that $\min \Omega(n)=1$ for $n \le 9$.) We claim that for all $k \ge 1$, we have $$\begin{equation}
\label{eq upper}
T^{(k)}(m) \le \frac{(3.1)^{k_1}}{2^k} m.
\end{equation}$$ The proof is straightforward, by induction on $k$. Indeed, (eq upper) holds for $k=1$, since $m$ is odd by minimality in $\Omega(m)$ and $T(m)=(3m+1)/2=(3+1/m)m/2 \le (3.1)m/2$ since $m \ge 10$. Let now $k \ge 1$ and assume that $T^{(k)}(m) \le (3.1)^{k_1}/2^k m$. Denote $n=T^{(k)}(m)$. If $n$ is even, then $T^{(k+1)}(m)= T(n) =n/2 \le (3.1)^{k_1}/2^{k+1} m$, as desired. If $n$ is odd, then $$T^{(k+1)}(m) = T(n) = (3+1/n)n/2 \le (3+1/m)n/2 \le (3.1)n/2$$ since $n \ge m \ge 10$. Hence $T^{(k+1)}(m) \le (3.1)^{k_1+1}/2^{k+1}m$, as desired. The claim is proved.

Now $(3.1)^{k_1}/2^{k} \ge 1$ if and only if $k_1/k \ge \ln(2)/\ln(3.1)$, and $\ln(2)/\ln(3.1) > 0.6$. By Conjecture 5, for $k$ large enough, the proportion $k_1/k$ will fall below $0.6$. Hence $T^{(k)}(m) \le (3.1)^{k_1}/2^k m < m$, contradicting the minimality of $m$. This completes the proof of the proposition. ◻

At the time of writing, Conjecture 4 has been verified up to $n_0 \le 2^{68}$. See [2]. With this bound, the results of [3] and its Table 2 on page 54 imply that, besides the trivial cycle $\{1,2\}$ under $T$, no other cycle, if any, can have length less than $114,208,327,604$. See [4] for a general reference on the conjecture, and [6] for recent strong results about it.

## Links with the Collatz function

We now address the two questions about $\mathcal{L}=\{\langle n \rangle \mid n \in \mathbb N\}$ asked in the Introduction, and show that in both cases, the answer naturally involves the Collatz function $T$.

### Extending admissible words

Here is the first question. Given $w \in \mathcal{L}$, which extensions among $w0,w1,w2$ still belong to $\mathcal{L}$?

**Proposition 7**. *Let $w \in \mathcal{L}$, say $w = \langle n \rangle$ for some $n \in \mathbb N$. Then $$\begin{cases}
\ w1 \in \mathcal{L}\iff n \equiv 1 \bmod 2, \textrm{ and then } w1=\langle (3n+1)/2 \rangle =\langle T(n) \rangle. \\
\ w0 \in \mathcal{L}\iff n \equiv 0 \bmod 2 \iff w2 \in \mathcal{L}, \textrm{ and then } w0=\langle 3n/2 \rangle \textrm{ and }\; w2=\langle (3n+2)/2 \rangle.
\end{cases}$$*

*Proof.* If $\langle n \rangle 1\in \mathcal{L}$, Proposition 2 implies $1 \equiv n \bmod 2$ and $w1=\langle (3n+1)/2 \rangle$. Similarly, if $\langle n \rangle 0 \in \mathcal{L}$ then $0 \equiv n \bmod 2$ and $w0=\langle 3n/2 \rangle$. Finally, if $\langle n \rangle 2  \in \mathcal{L}$ then $2 \equiv n \bmod 2$ and $w2=\langle (3n+2)/2 \rangle$. The stated equivalences follow. ◻

**Corollary 8**. *Let $n \in \mathbb N$ be odd. Then $\langle T(n) \rangle=\langle n \rangle1$.*

*Proof.* Immediate from the above Proposition. ◻

**Remark 9**. *The map $n \mapsto n/2$ for $n$ even is straightforward in the base $2$ representation of $n$: just remove the last digit, $0$. Symmetrically, Corollary 8 shows that the map $n \mapsto (3n+1)/2$ for $n$ odd is straightforward in the base $3/2$ representation of $n$: just add $1$ as rightmost digit. By any chance, could it happen that considering the map $n \mapsto T(n)$ simultaneously in base $2$ and in rational base $3/2$ may lead to new insights on the Collatz conjecture?*

### Saturated words

Given a number system $\mathcal{B}$ over a finite set of digits, we say that a positive integer $n \ge 1$ is *saturated* if its representation $\langle n \rangle_\mathcal{B}$ in base $\mathcal{B}$ is of length strictly less than that of $\langle m \rangle_\mathcal{B}$ for all $m \ge n+1$. Accordingly, we say that $\langle n \rangle_\mathcal{B}$ is a *saturated word*. For instance in base $10$, the saturated integers and corresponding words are the $n=10^\ell-1=9\cdots9$.

The digits $1,2$ of the saturated words in rational base $3/2$ turn out to be unpredictable in some sense and closely related to the $3x+1$ problem. Recall that $|w|$ denotes the length of the finite word $w$.

**Notation 10**. *Given $k \ge 1$, we denote by $\mathop{\mathrm{sat}}(k)$ the largest positive integer whose representation in base $3/2$ is of length $k$. That is, $$\mathop{\mathrm{sat}}(k) = \max \{n \in \mathbb N, |\langle n \rangle| = k\}.$$*

**Proposition 11**. *For all $k \ge 1$, $\langle \mathop{\mathrm{sat}}(k) \rangle$ is the unique admissible word of length $k$ with digits in $\{1,2\}$.*

*Proof.* By the odometer as described in Proposition 3, if $\langle n \rangle$ is of length $k$ and contains a $0$ digit, then $\langle n+1 \rangle$ is of the same length $k$. This shows that the inequality $|\langle n+1 \rangle| > |\langle n \rangle|$ happens exactly when $\langle n \rangle$ contains no $0$ digit except possibly as an irrelevant prefix. ◻

For instance, a look at $\langle n \rangle$ for $1 \le n \le 27$ in Table [tab words] yields $\mathop{\mathrm{sat}}(k)$ and the corresponding word for $k \le 7$ in Table [tab sat] below.

$$\begin{array}{|r||c|l|}
\hline
k & \mathop{\mathrm{sat}}(k) & \langle \mathop{\mathrm{sat}}(k) \rangle \\
\hline
1 & 1 & 2 \\
2 & 2 & 21 \\
3 & 4 & 212 \\
4 & 7 & 2122 \\
5 & 11 & 21221 \\
6 & 17 & 212211 \\
7 & 26 & 2122111 \\
\hline
\end{array}$$

Observe in Table [tab sat] that $\langle \mathop{\mathrm{sat}}(k-1) \rangle$ is a prefix of $\langle \mathop{\mathrm{sat}}(k) \rangle$. Indeed, this is true for all $k \ge 1$.

**Proposition 12**. *For all $k \ge 2$, we have $\langle \mathop{\mathrm{sat}}(k) \rangle=\langle \mathop{\mathrm{sat}}(k-1) \rangle a_0$ where $a_0 \in \{1,2\}$ and $a_0 \equiv \mathop{\mathrm{sat}}(k-1) \bmod 2$.*

*Proof.* Since $\mathcal{L}$ is prefix-closed, it follows from Proposition 11 that the length $k-1$ prefix of $\langle \mathop{\mathrm{sat}}(k) \rangle$ equals $\langle \mathop{\mathrm{sat}}(k-1) \rangle$. Thus $\langle \mathop{\mathrm{sat}}(k) \rangle=\langle \mathop{\mathrm{sat}}(k-1) \rangle a_0$ where $a_0 \in \{1,2\}$, and $a_0 \equiv \mathop{\mathrm{sat}}(k-1) \bmod 2$ by Proposition 2. ◻

### The function $U$

It turns out that the sequence $(\mathop{\mathrm{sat}}(k))_{k \ge 1}$ coincides with the sequence of iterates $U^{(k)}(0)$ of a certain function $U$ closely related to the Collatz function $T$. See Proposition 16 below.

**Notation 13**. *Let $U:\mathbb N\to \mathbb N$ be defined as $$U(n) = 
\begin{cases}
\ (3n+2)/2=T(n)+n+1 &\textrm{ if } n \equiv 0 \bmod 2,\\
\ (3n+1)/2=T(n) &\textrm{ if } n \equiv 1 \bmod 2.
 \end{cases}$$*

**Remark 14**. *We have $U(n) \equiv T(n)+n+1 \bmod 2$ for all $n \in \mathbb N$.*

Starting from any $n_0 \in \mathbb N$, let us consider the sequence of iterates $U^{(k)}(n_0)$ for $k \ge 1$. The following proposition shows that, for the sequence of corresponding words $\langle U^{(k)}(n_0) \rangle$ in rational base $3/2$, *each term is a prefix of the next one and the added digit is either $1$ or $2$.*

**Proposition 15**. *Let $n \in \mathbb N$. Then $$\langle U(n) \rangle=
\begin{cases}
\langle n \rangle 1 &\textrm{ if } n \equiv 1 \bmod 2, \\
\langle n \rangle 2 &\textrm{ if } n \equiv 0 \bmod 2.
\end{cases}$$*

*Proof.* Straightforward from Proposition 7. ◻

A particularly interesting sequence of iterates $U^{(k)}(n_0)$ is for $n_0=0$.

**Proposition 16**. *For all $k \ge 1$, we have $\mathop{\mathrm{sat}}(k)=U^{(k)}(0)$.*

*Proof.* For $k=1$, we have $\mathop{\mathrm{sat}}(1)=2$ and $U(1)=T(1)=2$. For $k \ge 2$, we only need show $\mathop{\mathrm{sat}}(k)=U(\mathop{\mathrm{sat}}(k-1))$. Indeed, it follows from Proposition 12 that $$\mathop{\mathrm{sat}}(k)= \frac{3\mathop{\mathrm{sat}}(k-1)+a_0}2$$ where $a_0 \in \{1,2\}$ and $a_0 \equiv \mathop{\mathrm{sat}}(k-1) \bmod 2$. Hence $\mathop{\mathrm{sat}}(k)=U(\mathop{\mathrm{sat}}(k-1))$ by definition of $U$, as desired. ◻

Consequently, the growth factor of the sequence $\mathop{\mathrm{sat}}(k)$ tends to $3/2$.

## Open questions

We conclude this note with two questions and two conjectures.

**Question 17**. *Is the Collatz conjecture equivalent to some behavior of the iteration of the function $U$? For instance, starting with any $n_0 \in \mathbb N$, is it true that the proportion of $1$’s in $\langle U^{(k)}(n_0) \rangle$ tends to $1/2$ as $k$ goes to infinity, as supported by numerical evidence? Note that by Proposition 15, the number of digits “0” remains constant along the trajectory of $n_0$.*

**Table 1:** The word $\langle \mathop{\mathrm{sat}}(200) \rangle=\langle U^{200}(0) \rangle$

|     |                                                                     |
|:----|:--------------------------------------------------------------------|
|     | 2122111221211221212112212112121111122121111111212222211221212212121 |
|     | 1211222212212222221211111221221212211211222211122111222122221211212 |
|     | 122122212122212121211111111212122222111112211121212222122111112112  |

More specifically, for $n_0=0$, we have $U^{(k)}(0)=\mathop{\mathrm{sat}}(k)$ for all $k \ge 1$ by Proposition 16. Having computed $\mathop{\mathrm{sat}}(k)$ up to $k = 2^{20}=1\hspace{0.7mm}048\hspace{0.7mm}576$, we find that the word $w=\langle \mathop{\mathrm{sat}}(2^{20}) \rangle$, of length $k=2^{20}$, counts exactly $525\hspace{0.7mm}067$ digits “1” and $523\hspace{0.7mm}509$ digits “2”. Moreover, for all $1 \le \ell < 17$, the word $w$ contains all $2^\ell$ words in $\{1,2\}^\ell$ as subwords, showing a great degree of randomness of its digits. See Table 1 for the word $\langle \mathop{\mathrm{sat}}(200) \rangle$, with exactly 100 digits “1”. This numerical evidence leads us to the following conjecture.

**Conjecture 18**. *The proportion of digits “1” in the word $\langle \mathop{\mathrm{sat}}(k) \rangle$ tends to $1/2$ as $k$ tends to infinity.*

Is Conjecture 18 equivalent to the Collatz conjecture? The question arises from the close relationship between the functions $T$ and $U$, Remark 14 and the analogy with Conjecture 5. At any rate, even if not equivalent to Conjecture 5, Conjecture 18 might well be of the same order of difficulty.

In fact, the numerical evidence below Table 1 leads to an even stronger conjecture. Since $\langle \mathop{\mathrm{sat}}(k-1) \rangle$ is a prefix of $\langle \mathop{\mathrm{sat}}(k) \rangle$ for all $k \ge 2$, we may define the limit $$\langle \mathop{\mathrm{sat}}(\infty) \rangle = \lim_{k \to \infty} \langle \mathop{\mathrm{sat}}(k) \rangle,$$ an infinite word over $\{1,2\}$. Informally, recall that an infinite word $w$ over a finite alphabet $\mathcal{B}$ of cardinality $|\mathcal{B}|=b$ is said to be *normal* if for all $\ell \ge 1$, all $b^\ell$ words in $\mathcal{B}^\ell$ occur as subwords in $w[n]$, the length $n$ prefix of $w$, with frequency tending to $1/b^\ell$ as $n \to \infty$. Our stronger conjecture runs as follows.

**Conjecture 19**. *The word $\langle \mathop{\mathrm{sat}}(\infty) \rangle$ is normal.*

Our second question is about fully understanding the Collatz map $T$ in rational base $3/2$.

**Question 20**. *For $n$ odd, we have seen that $\langle T(n) \rangle=\langle n \rangle 1$. For $n$ even, how does one determine $\langle T(n) \rangle$ from $\langle n \rangle$? Is any answer susceptible to lead to new insights on the Collatz conjecture?*

Note that determining the parity of $n \in \mathbb N$ from the digits $a_i$ of the word $\langle n \rangle=a_k\cdots a_0 \in \mathcal{L}$ is more cumbersome than in base $2$ or $10$. Indeed, the following criterion is straightforward but not quite practical for calculations by hand.

**Proposition 21**. *Let $n \in \mathbb N\setminus \{0\}$ and $\langle n \rangle=a_k\cdots a_0 \in \mathcal{L}$. Then $$n \equiv 0 \bmod 2 \ \iff \ \sum_{i=0}^k 2^{k-i}3^ia_i \equiv 0 \bmod 2^{k+2}.$$*

*Proof.* We have $n=\frac12 (\sum_{i=0}^k (3/2)^ia_i)=2^{-(k+1)}(\sum_{i=0}^k 2^{k-i}3^ia_i)$. Hence $n \equiv 0 \bmod 2 \iff 2^{k+1}n \equiv 0 \bmod 2^{k+2} \iff \sum_{i=0}^k 2^{k-i}3^ia_i \equiv 0 \bmod 2^{k+2}$. ◻

**Acknowledgment.** We thank the anonymous referee for his/her careful reading and constructive comments.

## References

**[1]** Shigeki Akiyama, Christiane Frougny, and Jacques Sakarovitch. Powers of rationals modulo 1 and rational base number systems. *Israel J. Math.*, 168:53–91, 2008.

**[2]** David Barina. Convergence verification of the Collatz problem. *J. Supercomputing*, 77:2681–2688, 2021.

**[3]** Shalom Eliahou. The $3x+1$ problem: new lower bounds on nontrivial cycle lengths. *Discrete Math.*, 118(1-3):45–56, 1993.

**[4]** Jeffrey C. Lagarias. *The ultimate challenge: the $3x+1$ problem*. Amer. Math. Soc., Providence, RI, 2010.

**[5]** Johannes F. Morgenbesser, Wolfgang Steiner, and Jörg M. Thuswaldner. Patterns in rational base number systems. *J. Fourier Anal. Appl.*, 19(2):225–250, 2013.

**[6]** Terence Tao. Almost all orbits of the Collatz map attain almost bounded values. *Forum Math. Pi*, 10:Paper No. E12, 56, 2022.

**Authors addresses**

$\bullet$ Shalom Eliahou<sup>a,b</sup>,

<sup>a</sup>Univ. Littoral Côte d’Opale, UR 2597 - LMPA - Laboratoire de Mathématiques Pures et Appliquées Joseph Liouville, F-62100 Calais, France\
<sup>b</sup>CNRS, FR2037, France\

$\bullet$ Jean-Louis Verger-Gaugry,

Université-Grenoble-Alpes, Université Savoie Mont Blanc, F-73000 Chambéry, France\
