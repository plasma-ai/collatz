# Ostrowski numeration systems, addition and finite automata

Philipp Hieronymi and Alonza Terry Jr

## Abstract.

We present an elementary three pass algorithm for computing addition in Ostrowski numerations systems. When $a$ is quadratic, addition in the Ostrowski numeration system based on $a$ is recognizable by a finite automaton. We deduce that a subset of $X\subseteq\mathbb{N}^{n}$ is definable in $(\mathbb{N},+,V_{a})$, where $V_{a}$ is the function that maps a natural number $x$ to the smallest denominator of a convergent of $a$ that appears in the Ostrowski representation based on $a$ of $x$ with a non-zero coefficient, if and only if the set of Ostrowski representations of elements of $X$ is recognizable by a finite automaton. The decidability of the theory of $(\mathbb{N},+,V_{a})$ follows.

## 1. Introduction

A continued fraction expansion $[a_{0};a_{1},\dots,a_{k},\dots]$ is an expression of the form

$$a_{0}+\frac{1}{a_{1}+\frac{1}{a_{2}+\frac{1}{a_{3}+\frac{1}{\ddots}}}}$$

For a real number $a$, we say $[a_{0};a_{1},\dots,a_{k},\dots]$ is the continued fraction expansion of $a$ if $a=[a_{0};a_{1},\dots,a_{k},\cdots]$ and $a_{0}\in\mathbb{Z}$, $a_{i}\in\mathbb{N}_{>0}$ for $i>0$. Let $a$ be a real number with continued fraction expansion $[a_{0};a_{1},\dots,a_{k},\dots]$. In this note we study a numeration system due to Ostrowski [13] based on the continued fraction expansion of $a$. Set $q_{-1}:=0$ and $q_{0}:=1$, and for $k\geq 0$,

$$q_{k+1}:=a_{k+1}\cdot q_{k}+q_{k-1}. \tag{1.1}$$

Then every natural number $N$ can be written uniquely as

$$N=\sum_{k=0}^{n}b_{k+1}q_{k},$$

where $b_{k}\in\mathbb{N}$ such that $b_{1}<a_{1}$, $b_{k}\leq a_{k}$ and, if $b_{k}=a_{k}$, $b_{k-1}=0$. We say the word $b_{n}\dots b_{1}$ is the Ostrowski representation of $N$ based on $a$, and we write $\rho_{a}(N)$ for this word. For more details on Ostrowski representations, see for example Allouche and Shallit [2, p.106] or Rockett and Szüsz [14, Chapter II.4]. When $a$ is the golden ratio $\phi:=\frac{1+\sqrt{5}}{2}$, the continued fraction expansion of $a$ is $[1;1,\dots]$. In this special case the sequence $(q_{k})_{k\in\mathbb{N}}$ is the sequence of Fibonacci numbers. Thus the Ostrowski representation based on the golden ratio is precisely the better known Zeckendorf representation [17].\

In this paper, we will study the following question: given the continued fraction expansion of $a$ and the Ostrowski representation of two natural numbers based on $a$, is there an easy way to compute the Ostrowski representation of their sum? Ahlbach, Usatine, Frougny and Pippenger [1] give an elegant algorithm to calculate the sum of two natural numbers in Zeckendorf representations. In this paper we generalize their work and present an elementary three pass algorithm for computing the sum of two natural numbers given in Ostrowski representation. To be precise, we show that given the continued fraction expansion of $a$, addition of two $n$-digit numbers in Ostrowski representation based on $a$ can be computed by three linear passes over the input sequence and hence in time $O(n)$. If $a$ is a quadratic number[^1], we establish that the graph of addition in the Ostrowski numeration system based on $a$ can be recognized by a finite automaton (see Theorem B for a precise statement). When $a$ is the golden ratio, this result is due to Frougny [8][^2].\

Ostrowski representations arose in number theory and have strong connections to the combinatorics of words (see for example Berthé [3]). However, our main motivation for studying Ostrowski representations is their application to decidability and definability questions in mathematical logic. The results in this paper (in particular Theorem B below) play a crucial role in the work of the first author [9] on expansions of the real additive group. Here we will present the following application of our work on addition in the Ostrowski numeration system to the study of expansions of Presburger Arithmetic (see Theorem A).\

Let $a$ be quadratic. Since the continued fraction expansion of $a$ is periodic, there is a natural number $c:=\max_{k\in\mathbb{N}}a_{k}$. Let $\Sigma_{a}=\{0,\dots,c\}$. So $\rho_{a}(N)$ is a $\Sigma_{a}$-word. Let $V_{a}:\mathbb{N}\to\mathbb{N}$ be the function that maps $x\geq 1$ with Ostrowski representation $b_{n}\dots b_{1}$ to the least $q_{k}$ with $b_{k+1}\neq 0$, and $0$ to $1$.

**Theorem A.** Let $a$ be quadratic. A set $X\subseteq\mathbb{N}^{n}$ is definable in $(\mathbb{N},+,V_{a})$ if and only if $X$ is $a$-recognizable. Hence the theory of $(\mathbb{N},+,V_{a})$ is decidable.

We say a set $X\subseteq\mathbb{N}$ is $a$-recognizable if $0^{*}\rho_{a}(X)$ is recognizable by a finite automaton, where $0^{*}\rho_{a}(X)$ is the set of all $\Sigma_{a}$-words of the form $0\dots 0\rho_{a}(N)$ for some $N\in X$. The definition of $a$-recognizability for subsets of $\mathbb{N}^{n}$ is slightly more technical and we postpone it to Section 3. The decidability of the theory of $(\mathbb{N},+,V_{a})$ follows immediately from the first part of the statement of Theorem A and Kleene’s theorem (see Khoussainov and Nerode [11, Theorem 2.7.2]) that the emptiness problem for finite automata is decidable. Bruyère and Hansel [4, Theorem 16] establish Theorem A when $a$ is the golden ratio. In fact, they show that Theorem A holds for linear numeration systems whose characteristic polynomial is the minimal polynomial of a Pisot number. A similar result for numeration systems based on $(p^{n})_{n\in\mathbb{N}}$, where $p>1$ is an integer, is due to Büchi [6] (for a full proof see Bruyère, Hansel, Michaux and and Villemaire [5]). It is known by Shallit [15] and Loraud [12, Theorem 7] that the set $\mathbb{N}$ is $a$-recognizable if and only if $a$ is quadratic. So in general the conclusion of Theorem A fails when $a$ is not quadratic.\

A few remarks about the proof of Theorem A are in order. The proof that every definable set is $a$-recognizable, is rather straightforward, and we follow a similar argument from Villemaire [16]. For the other direction, by Hodgson [10] it is enough to prove that $\mathbb{N}$, the graph of $V_{a}$ and the graph of $+$ are $a$-recognizable. While it is easy to check the $a$-recognizability of the graph of $V_{a}$, we have to use our algorithm for addition in Ostrowski numeration systems to show that the graph of $+$ is $a$-recognizable. Thus most of the work towards proving Theorem A goes into showing the following result.

**Theorem B.** Let $a$ is a quadratic. Then $\{(x,y,z)\in\mathbb{N}^{3}\ :\ x+y=z\}$ is $a$-recognizable.

We end this introduction with a brief comment about possible applications of Theorem B to the theory of Sturmian words[^3]. Let $a$ be a real number in $[0,1]$. We define

$$f_{a}(n):=\lfloor(n+1)a\rfloor-\lfloor na\rfloor,$$

and we denote the infinite $\{0,1\}$-word $f_{a}(1)f_{a}(2)\dots$ by $\boldsymbol{f}_{a}$. This word is called the Sturmian characteristic word with slope $a$. If $a$ is a quadratic irrational, the set $\{n\in\mathbb{N}\ :f_{a}(n)=1\}$ is $a$-recognizable (see [2, Theorem 9.1.15]). Du, Mousavi, Schaeffer and Shallit [7] use this connection and Theorem B in the case of the golden ratio $\phi$ to prove results about the Fibonacci word (that is the Sturmian characteristic word with slope $\phi-1$). Because of Theorem B the techniques in [7] can be applied to any characteristic Sturmian word whose slope is a quadratic irrational.

### Notation

We denote the set of natural numbers by $\{0,1,2,\dots\}$ by $\mathbb{N}$. Definable will always mean definable without parameters. If $\Sigma$ is a finite set, we denote the set of $\Sigma$-words by $\Sigma^{*}$. If $a\in\Sigma$ and $X\subseteq\Sigma^{*}$, we denote the set $\{a\dots aw\ :\ w\in X\}$ of $\Sigma$-words by $a^{*}X$. If $x\in X^{m}$ for some set $X$, we write $x_{i}$ for the $i$-th coordinate of $x$.

## 2. Ostrowski addition

Fix a real number $a$ with continued fraction expansion $[a_{0};a_{1},\dots,a_{k},\dots]$. In this section we present an algorithm to compute the Ostrowski representations based on $a$ of the sum of two natural numbers given in Ostrowski representation based on $a$. Since we will only consider Ostrowski representation based on $a$, we will omit the reference to $a$. In the special case that $a$ is the golden ratio, our algorithm is exactly the one presented in [1]. Although it is not strictly necessary, the reader might find it useful to read [1, Section 2] first.\

Let $M,N\in\mathbb{N}$ and let $x_{n}\dots x_{1},y_{n}\dots y_{1}$ be the Ostrowski representations of $M$ and $N$. We will describe an algorithm that given the continued fraction expansion of $a$ calculates the Ostrowski representation of $M+N$. Let $s$ be the word $s_{n+1}s_{n}\dots s_{1}$ given by

$$s_{i}:=x_{i}+y_{i},$$

for $i=1,\dots,n$ and $s_{n+1}:=0$. For ease of notation, we set $m:=n+1$.\

The algorithm consists of three linear passes over $s$: one left-to-right, one right-to-left and one left-to-right. These three passes will change the word $s$ into a word that is the Ostrowski representation of $M+N$. The first pass converts $s$ into a word whose digit at position $k$ is smaller or equal to $a_{k}$. The idea how to achieve this, is as follows. We will argue (see Lemma 2.4) that whenever the digit at position $k$ is larger or equal to $a_{k}$, then the preceding digit has to be less than $a_{k+1}$. Using (2.1) we can then decrease the digit at position $k$ by $a_{k}$, without increasing the one at position $k+1$ above $a_{k+1}$, and without changing the value the word represents. The resulting word might not yet be an Ostrowski representation of $M+N$, because the digit at position $k$ may be $a_{k}$ and not followed by $0$. With the second and third pass we eliminate all such occurrences.\

The first step is an algorithm that makes a left-to-right pass over the sequence $s_{m}\dots s_{1}$ starting at $m$. That means that it starts with the most significant digit, in this case $s_{m}$, and works its way down to the least significant digit $s_{1}$. The algorithm can best be described in terms of a moving window of width four. At each step, we only consider the entries in this window. After any possible changes are performed, the window moves one position to the right. When the window reaches the last four digits, the changes are carried out as usual. Afterwards, one final operation is performed on the last three digits. The precise algorithm is as follows. Given $s=s_{m}\dots s_{1}$, we will recursively define for every $k\in\mathbb{N}$ with $3\leq k\leq m+1$, a word

$$z_{k}:=z_{k,m}z_{k,m-1}\dots z_{k,2}z_{k,1}.$$

**Algorithm 1.** Let $k=m+1$. Then set

$$z_{m+1}:=s_{m}\dots s_{1}.$$

Let $k\in\mathbb{N}$ with $4\leq k<m+1$. We now define $z_{k}=z_{k,m}z_{k,m-1}\dots z_{k,2}z_{k_{1}}$:

- for $i\notin\{k,k-1,k-2,k-3\}$, we set $z_{k,i}=z_{k+1,i}$,

- the subword $z_{k,k}z_{k,k-1}z_{k,k-2}z_{k,k-3}$ is determined as follows:\

  1.  if $z_{k+1,k}<a_{k},z_{k+1,k-1}>a_{k-1}$ and $z_{k+1,k-2}=0$,

      $$z_{k,k}z_{k,k-1}z_{k,k-2}z_{k,k-3}=(z_{k+1,k}+1)(z_{k+1,k-1}-(a_{k-1}+1))(a_{k-2}-1)(z_{k+1,k-3}+1)$$

  2.  if $z_{k+1,k}<a_{k},a_{k-1}\leq z_{k+1,k-1}\leq 2a_{k-1}$ and $z_{k+1,k-2}>0$,

      $$z_{k,k}z_{k,k-1}z_{k,k-2}z_{k,k-3}=(z_{k+1,k}+1)(z_{k+1,k-1}-a_{k-1})(z_{k+1,k-2}-1)(z_{k+1,k-3})$$

  3.  otherwise,

      $$z_{k,k}z_{k,k-1}z_{k,k-2}z_{k,k-3}=z_{k+1,k}z_{k+1,k-1}z_{k+1,k-2}z_{k+1,k-3}.$$

Let $k=3$. We now define $z_{3}=z_{3,m}\dots z_{3,1}$:

- for $i\notin\{1,2,3\}$, we set $z_{3,l}=z_{4,l}$,

- the subword $z_{3,3}z_{3,2}z_{3,1}$ is determined as follows:\

  1.  if $z_{4,3}<a_{3}$, $z_{4,2}>a_{2}$ and $z_{4,1}=0$,

      $$z_{3,3}z_{3,2}z_{3,1}=(z_{4,3}+1)(z_{4,2}-(a_{2}+1))(a_{1}-1),$$

  2.  if $z_{4,3}<a_{3}$, $z_{4,2}\geq a_{2}$ and $a_{1}\geq z_{4,1}>0$,

      $$z_{3,3}z_{3,2}z_{3,1}=(z_{4,3}+1)(z_{4,2}-a_{2})(z_{4,1}-1),$$

  3.  if $z_{4,3}<a_{3}$, $z_{4,2}\geq a_{2}$ and $z_{4,1}>a_{1}$,

      $$z_{3,3}z_{3,2}z_{3,1}=(z_{4,3}+1)(z_{4,2}-a_{2}+1)(z_{4,1}-a_{1}-1),$$

  4.  if $z_{4,2}<a_{2}$ and $z_{4,1}\geq a_{1}$,

      $$z_{3,3}z_{3,2}z_{3,1}=z_{4,3}(z_{4,2}+1)(z_{4,1}-a_{1}).$$

  5.  otherwise,

      $$z_{3,3}z_{3,2}z_{3,1}=z_{4,3}z_{4,2}z_{4,1}.$$

When we speak of the entry at position $l$ after step $k$, we mean $z_{k,l}$. When $z_{k+1,l}\neq z_{k,l}$, we say that at step $k$ the entry in position $l$ was changed. It follows immediately from the algorithm that the only entries changed at step $k$, are in position $k,k-1,k-2$ or $k-3$.\

The goal of Algorithm 1 is to produce a word whose entry at position $k$ is smaller or equal to $a_{k}$, and which represents the same value as $s$. The following two Propositions make this statement precise.

**Proposition 2.1.** Algorithm 1 leaves the value represented unchanged. That is, for every $k\in\mathbb{N}$ with $3\leq k\leq m+1$

$$\sum_{i=0}^{m}z_{k,i+1}q_{i}=\sum_{i=0}^{m}s_{i+1}q_{i}.$$

*Proof.* It follows immediately from the recursive definition of the $q_{i}$’s (see (1.1)) that each rule of Algorithm 1 leaves the value represented unchanged. Induction on $k$ gives the statement of the Proposition. ∎

**Proposition 2.2.** For $k>1$, $z_{3,k}\leq a_{k}$ and $z_{3,1}\leq a_{1}-1$.

We will prove the following two lemmas first.

**Lemma 2.3.** Let $k\in\mathbb{N}$ and $k\geq 3$. Then

- If $z_{k+1,k-1}=2a_{k-1}+1$, then $z_{k+1,k-2}=0$.

- If $z_{k+1,k-1}=2a_{k-1}$, then $z_{k+1,k-2}\leq a_{k-2}$.

*Proof.* For (i), let $z_{k+1,k-1}=2a_{k-1}+1$. It follows immediately from the rules of the algorithm that $z_{k+2,k-1}=2a_{k-1}+1$ and $z_{m+1,k-1}=2a_{k-1}$. So $x_{k-1}$ and $y_{k-1}$ are both equal to $a_{k-1}$. Hence $x_{k-2}=0,y_{k-2}=0$ and $z_{m+1,k-2}=0$. The first time that the entry in position $k-2$ can be changed, is at step $k+1$, when rule (A1) is applied. However, since $z_{k+2,k-1}=2a_{k-1}+1$, rule (A1) was not applied at step $k+1$. Thus $z_{k+1,k-2}=z_{m+1,k-2}=0$.\

For (ii), let $z_{k+1,k-1}=2a_{k-1}$. If $x_{k-1}=y_{k-1}=a_{k-1}$, we argue as before to get $z_{k+1,k-2}=0$. Suppose that either $x_{k-1}\neq a_{k-1}$ or $y_{k-1}\neq a_{k-1}$. Because $z_{k+1,k-1}=2a_{k-1}$, we get that $x_{k-1}+y_{k-1}=2a_{k-1}-1$, and that the entry in position $k-1$ had to be increased by $1$ at step $k+2$. Hence either $x_{k-1}=a_{k-1}$ or $y_{k-1}=a_{k-1}$. By the definition of Ostrowski representations, $x_{k-2}+y_{k-2}\leq a_{k-2}$. Thus $z_{k+2,k-2}\leq a_{k-2}$. Since the entry in position $k-1$ was increased by $1$ at step $k+2$, $z_{k+2,k}=a_{k}-1$. Thus no change is made at step $k+1$. It follows that $z_{k+1,k-2}=x_{k-2}+y_{k-2}\leq a_{k-2}$. ∎

**Lemma 2.4.** Let $k\in\mathbb{N}$ and $3\leq k\leq m$.

- If $z_{k+1,k-1}>a_{k-1}$, then $z_{k+1,k}<a_{k}$.

- If $z_{k+1,k-1}=a_{k-1}$ and $z_{k+1,k-2}>0$, then $z_{k+1,k}<a_{k}$.

*Proof.* We prove the statements by induction on $k$. For $k=m$, both (i$)_{m}$ and (ii$)_{m}$ hold, because $z_{m+1,m}=0$. For the induction step, suppose that (i$)_{k+1}$ and (ii$)_{k+1}$ hold. We need to establish (i$)_{k}$ and (ii$)_{k}$.\

We first show (i$)_{k}$. Suppose $z_{k+1,k-1}>a_{k-1}$. Towards a contradiction, assume that $z_{k+1,k}\geq a_{k}$. Since $z_{k+1,k-1}>a_{k-1}$ and the algorithm does not increase the entry in position $k-1$ above $a_{k-1}$ at step $k+1$, we have $z_{k+2,k-1}>a_{k-1}$. Because $z_{k+1,k}\geq a_{k}$ and the algorithm either leaves the entry in position $k$ at step $k+1$ untouched or decreases it by $a_{k}$ or $a_{k}+1$, we get that either $z_{k+2,k}=z_{k+1,k}$ or $z_{k+2,k}\in\{2a_{k},2a_{k}+1\}$. We handle these cases separately.\

Suppose $z_{k+2,k}\in\{2a_{k},2a_{k}+1\}$. By (i$)_{k+1}$, $z_{k+2,k+1}<a_{k+1}$. It follows from Lemma 2.3 that, if $z_{k+2,k}=2a_{k}$, then $z_{k+2,k-1}\leq a_{k-1}$, and if $z_{k+2,k}=2a_{k}+1$, then $z_{k+2,k-1}=0$. Since one of the first two rules is applied at step $k+1$, we have that $z_{k+1,k-1}<a_{k-1}$. This contradicts our assumption that $z_{k+1,k-1}>a_{k-1}$.\

Now, we suppose that $z_{k+2,k}=z_{k+1,k}$ and $z_{k+2,k}=a_{k}$. Because $z_{k+2,k-1}>a_{k-1}$, we get $z_{k+2,k+1}<a_{k+1}$ by (ii$)_{k+1}$. Hence $z_{k+1,k}=z_{k+2,k}-a_{k}$ by rule (A2). This contradicts $z_{k+1,k}=z_{k+2,k}$.\

Finally, assume that $z_{k+2,k}=z_{k+1,k}$ and $z_{k+2,k}>a_{k}$. By (i$)_{k+1}$, $z_{k+2,k+1}<a_{k+1}$. Since $z_{k+2,k-1}>a_{k-1}$, we have $z_{k+2,k+1}<2a_{k+1}$ by Lemma 2.3. Applying rule (A2) gives $z_{k+1,k}=z_{k+2,k}-a_{k}$. As before, this is a contradiction.\

We now prove (ii$)_{k}$. Let $z_{k+1,k-1}=a_{k-1}$ and $z_{k+1,k-2}>0$. Suppose towards a contradiction that $z_{k+1,k}\geq a_{k}$. Then $z_{k+2,k}\geq a_{k}$, because the algorithm never increases the entry at position $k$ at step $k+1$. Since $z_{k+1,k-1}=a_{k-1}$, either $z_{k+2,k-1}=a_{k-1}+1$ (in this case rule (A2) was applied) or $z_{k+2,k-1}=a_{k-1}$ (in this case rule (A3) was applied). In both cases, $z_{k+2,k+1}<a_{k+1}$ by (i$)_{k+1}$ and (ii$)_{k+1}$. Since $z_{k+2,k-1}>0$, $z_{k+2,k}\leq 2a_{k}$ by Lemma 2.3(i). Hence rule (A2) was applied at step $k+1$, and $z_{k+2,k-1}=a_{k-1}+1$. By Lemma 2.3(ii), $z_{k+2,k}<2a_{k}$. Thus $z_{k+1,k}=z_{k+2,k}-a_{k}<a_{k}$, a contradiction. ∎

*Proof of Proposition 2.2.* Suppose $k\geq 3$. Because the entry at position $k$ is not changed after step $k$, it is enough to show that $z_{k,k}\leq a_{k}$. We have to consider four different cases depending on the value of $z_{k+2,k}$.\

First, consider the case that $z_{k+2,k}<a_{k}$. Since the algorithm does not increase the entry in position $k$ at step $k+1$, $z_{k+1,k}<a_{k}$. Thus $z_{k,k}\leq z_{k+1,k}+1\leq a_{k}$.\

Suppose $z_{k+2,k}=a_{k}$ and $z_{k+2,k-1}>0$. By Lemma 2.4(ii), $z_{k+2,k+1}<a_{k+1}$. By rule (A2), $z_{k+1,k}=0$. Hence $z_{k,k}\leq 1\leq a_{k}$.\

Suppose $z_{k+2,k}=a_{k}$ and $z_{k+2,k-1}=0$. Then no change is made at step $k+1$. Thus $z_{k+1,k}=a_{k}$ and $z_{k+1,k-1}=0$. Since no change is made at step $k$ as well, $z_{k,k}=a_{k}$.\

Finally, consider $z_{k+2,k}>a_{k}$. By Lemma 2.4(i), $z_{k+2,k+1}<a_{k+1}$ . Hence either rule (A1) or rule (A2) is applied. We get that $z_{k+1,k}\leq a_{k}$. If $z_{k+1,k}=a_{k}$, then $z_{k,k}=a_{k}$. If $z_{k+1,k}<a_{k}$, then $z_{k,k}\leq z_{k+1,k}+1\leq a_{k}$.\

Now suppose that $k<3$. We have to show that $z_{3,k}\leq a_{k}$. We do so by considering several different cases depending on the values of $z_{4,2}$ and $z_{4,1}$. By Lemma 2.4, if $z_{4,2}>a_{2}$, or, if $z_{4,2}=a_{2}$ and $z_{4,1}>0$, then $z_{4,3}<a_{3}$. If $z_{4,2}=a_{2}$ and $z_{4,1}=0$, then no changes was made.\

Suppose that $z_{4,2}=2a_{2}+1$. By Lemma 2.3, $z_{4,1}=0$ . By rule (B1), $z_{3,2}=a_{2}$, $z_{3,1}=a_{1}-1$ and $z_{3,3}=z_{4,3}+1\leq a_{3}$.\

Now suppose that $z_{4,2}=2a_{2}$. We get $z_{4,1}\leq a_{1}$ from Lemma 2.3. Then either rule (B1) or rule (B2) was applied. In both cases we get that $z_{3,2}=a_{2}$, $z_{3,1}=z_{4,1}-1\leq a_{1}-1$ and $z_{3,3}=z_{4,3}+1\leq a_{3}$.\

Consider that $a_{2}\leq z_{4,2}<2a_{2}$ and $z_{4,1}>0$. Here either rule (B2) or rule (B3) was used. Then $z_{3,2}\leq a_{2}$, $z_{3,1}\leq a_{1}-1$ and $z_{3,3}=z_{4,3}+1\leq a_{3}$.\

The last case we have to consider is $z_{4,2}<a_{2}$. Depending on whether $z_{4,1}\geq a_{1}$, we applied either rule (B4) or rule (B5). Since $z_{4,1}\leq 2a_{1}-1$, we get $z_{3,1}\leq a_{1}-1$ and $z_{3,2}\leq z_{3,2}+1\leq a_{2}$ in both cases. ∎

We will now describe the second step towards determining the Ostrowski representation of $M+N$. This second algorithm will be a right-to-left pass over $z_{3}$. Given the word $z_{3,m}z_{3,m-1}\dots z_{3,2}z_{3,1}$, we will recursively generate a word

$$w_{k}=w_{k,m+1}w_{k,m}\dots w_{k,2}w_{k,1}$$

for each $k\in N$ with $k\in\mathbb{N}$ with $2\leq k\leq m+1$. At each step only elements in a moving window of length $3$ are changed. Because the algorithm moves right to left, we will start by defining $w_{2}$, and then recursively define $w_{k}$ for $k\geq 2$.

**Algorithm 2.** Let $k=2$. Then set

$$w_{2}:=0z_{3,m}z_{3,m-1}\dots z_{3,2}z_{3,1}.$$

Let $k\in\mathbb{N}$ with $2<k\leq m+1$. We now define $w_{k}=w_{k,m+1}\dots w_{k,1}$:

- for $i\notin\{k,k-1,k-2\}$, we set $w_{k,i}:=w_{k-1,i}$.

- if $w_{k-1,k}<a_{k}$, $w_{k-1,k-1}=a_{k-1}$ and $w_{k-1,k-2}>0$, set

  $$w_{k,k}w_{k,k-1}w_{k,k-2}:=(w_{k-1,k}+1)0(w_{k-1,k-2}-1),$$

  otherwise

  $$w_{k,k}w_{k,k-1}w_{k,k-2}:=w_{k-1,k}w_{k-1,k-1}w_{k-1,k-2}.$$

Again it follows immediately from Equation (1.1) that this algorithm leaves the value represented unchanged:

$$\sum_{k=0}^{m}w_{m+1,k+1}q_{k}=\sum_{k=0}^{m}z_{3,k+1}q_{k}.$$

By Proposition 2.2 and the rules of Algorithm 2, $w_{k,i}\leq a_{k}$ for every $k=2,\dots,m+1$ and $i=1,\dots,m+2$.

**Lemma 2.5.** There is no $k\in\mathbb{N}$ such that

- $w_{m+1,k}=a_{k}$

- $w_{m+1,k-1}<a_{k-1}$,

- $w_{m+1,k-2}=a_{k-2}$, and

- $w_{m+1,k-3}>0$.

*Proof.* Towards a contradiction, suppose that there is such an $k$. We will first show that $w_{k-2,k-3}>0,w_{k-2,k-2}=a_{k-2}$ and $w_{k-2,k-1}=a_{k-1}$.\

Suppose that $w_{k-2,k-3}=0$. Then the algorithm would not have made any changes at step $k-2$. Thus $w_{k-1,k-3}=0$. Because the entry will not be changed later than step $k-1$, $w_{m+1,k-3}=0$. However, this contradicts $w_{m+1,k-3}>0$. Thus $w_{k-2,k-3}>0$.\

Suppose that $w_{k-2,k-2}<a_{k-2}$. Then $w_{k-1,k-2}=w_{k-2,k-2}$. This implies that $w_{k,k-2}<a_{k-2}$ and $w_{m+1,k-2}<a_{k}$. This a contradiction against our assumption $w_{m+1,k-2}=a_{k-2}$. Hence $w_{k-2,k-2}=a_{k-2}$.\

Now suppose that $w_{k-2,k-1}<a_{k-1}$. Since $w_{k-2,k-2}=a_{k-2}$ and $w_{k-2,k-3}>0$, $w_{k-1,k-2}=0$. Thus $w_{m+1,k-2}=0$, contradicting $w_{m+1,k-2}=a_{k-2}$. So $w_{k-2,k-1}=a_{k-1}$.\

It follows that $w_{k-1,k-1}=w_{k-2,k-1}=a_{k-1}$ and $w_{k-1,k-2}=w_{k-1,k-2}=a_{k-2}$. We will now argue that $w_{k-1,k}<a_{k}$.\

Suppose towards a contradiction that $w_{k-1,k}=a_{k}$. Then $w_{k,k}=a_{k}$ and $w_{k,k-1}=a_{k-1}$. Since $w_{m+1,k-1}<a_{k-1}$, we have $w_{k,k+1}<a_{k+1}$. Thus $w_{k+1,k}=0$. Hence $w_{m+1,k}=0$, a contradiction. So $w_{k-1,k}<a_{k}$.\

We conclude that the entry at position $k-2$ is changed at step $k$. Therefore, $w_{k,k-2}=w_{k-1,k-2}-1=a_{k-2}-1$. So $w_{m+1,k-2}=a_{k-2}-1$. This contradicts our original assumption $w_{m+1,k-2}=a_{k-2}$. ∎

The third and final step of our algorithm is a left-to-right pass over $w_{m+1}$. The moving window is again of length $3$ and we use the same rule as in step 2. Given the word $w_{m+1,m+1}\dots w_{m+1,1}$, we will recursively generate a word

$$v_{k}:=v_{k,m+2}\dots v_{k,1}$$

for each $k\in N$ with $k\in\mathbb{N}$ with $3\leq k\leq m+3$. Because the algorithm moves left to right, we will start by defining $w_{m+3}$ and then recursively define $w_{k}$ for $k\leq m+3$.

**Algorithm 3.** Let $k=m+3$. Then set

$$v_{m+3}:=0w_{m+1,m+1}\dots w_{m+1,1}.$$

Let $k\in\mathbb{N}$ with $3\leq k\leq m+2$. We now define $v_{k}=v_{k,m+2}\dots v_{k,1}$:

- for $i\notin\{k,k-1,k-2\}$, we set $v_{k,i}:=v_{k+1,i}$,

- if $v_{k+1,k}<a_{k}$, $v_{k+1,k-1}=a_{k-1}$ and $v_{k+1,k-2}>0$, set

  $$v_{k,k}v_{k,k-1}v_{k,k-2}:=(v_{k+1,k}+1)0(v_{k+1,k-2}-1),$$

  otherwise

  $$v_{k,k}v_{k,k-1}v_{k,k-2}:=v_{k+1,k}v_{k+1,k-1}v_{k+1,k-2}.$$

As before Equation (1.1) implies that this algorithm leaves the value represented unchanged:

$$\sum_{k=0}^{m}w_{m+1,k+1}q_{k}=\sum_{k=0}^{m}v_{3,k+1}q_{k}.$$

Moveover, we have $v_{k,i}\leq a_{k}$ for every $k=3,...,m+3$ and $i=1,\dots,m+2$. We will now show $v_{3}$ is indeed the Ostrowski representation of $M+N$. It is enough to prove the following Proposition.

**Proposition 2.6.** Let $l\geq 3$. Then there is no $k\geq l-1$ such that $v_{l,k}=a_{k}$ and $v_{l,k-1}>0$.

Before we give the proof of Proposition 2.6, we need one more Lemma.

**Lemma 2.7.** Let $l\in\{3,\dots,m+3\}$. Then there is no $k\in\mathbb{N}$ such that

- $v_{l,k}=a_{k}$

- $v_{l,k-1}<a_{k-1}$,

- $v_{l,k-2}=a_{k-2}$, and

- $v_{l,k-3}>0$.

*Proof.* We prove the Lemma by induction on $l$. By Lemma 2.5, there is no such $k$ for $m+3$. Suppose that the statement holds for $l+1$. We want to show the statement for $l$. Towards a contradiction, suppose that there is a $k$ such that

$$v_{l,k}=a_{k},v_{l,k-1}<a_{k-1},v_{l,k-2}=a_{k-2}\hbox{ and }v_{l,k-3}>0. \tag{2.1}$$

By the induction hypothesis, it is enough to check that no change was made at step $l$; that is $v_{l,i}=v_{l+1,i}$ for $i\in\{k,...,k-3\}$. Since the algorithm only modifies the entries at position $l,l+1$ or $l+2$, we can assume that $k\in\{l-2,\dots,l+3\}$. We consider each case separately.\

First, suppose $k=l-2$. We get that $v_{l,i}=v_{l+1,i}$ for $i\in\{k-1,k-2,k-3\}$, because they are not in the moving window at step $l$. The only possible change is at position $k$. Since $v_{l,l-2}<v_{l+1,l-2}$ by induction hypothesis, and $v_{l,l-2}=a_{l-2}$, we get $v_{l,k}=v_{l+1,k}$. So no change is made.\

Suppose that $k=l-1$. If a change is made at step $l$, then $v_{l,k}=0$. But this contradicts (2.1). Hence no change is made in this case.\

Suppose that $k=l$. If a change is made at step $l$, then $v_{l,k-2}=v_{l+1,k-2}-1<a_{k-2}$. As before, this contradicts (2.1). Thus no change is made.\

Suppose $k=l+1$. If a change is made at step $l$, then $v_{l,k-2}=0$ contradicting (2.1). So no change is made in this case either.\

Suppose $k=l+2$. If a change is made at step $l$, then $v_{l,k-3}=0$. This again contradicts (2.1), and hence no change is made.\

Finally suppose $k=l+3$. By induction hypothesis, $v_{l+1,k-3}=0$. Since $v_{l,k-3}>0$, we have $v_{l+1,k-4}=a_{k-4}$ and $v_{l+1,k-5}>0$. Then

$$v_{l+1,k-2}=a_{k-2},v_{l+1,k-3}=0,v_{l+1,k-4}=a_{k-4}\hbox{ and }v_{l+1,k-5}>0.$$

This contradicts the induction hypothesis. ∎

*Proof of Propositon 2.6.* We prove this statement by induction on $l$. For $l=m+3$ the statement holds trivially, because $v_{m+3,m+2}=0$. Now suppose that the statement holds for $l+1$, but fails for $l$. Hence there is $k\geq l-1$ such that $v_{l,k}=a_{k}$ and $v_{l,k-1}>0$. Since $v_{l+1,i}=v_{l,i}$ for $i>l$, we have $k\leq l+1$. We now consider the three remaining cases $k=l+1$, $k=l$ and $k=l-1$ individually.\

If $k=l+1$, then $v_{l+1,k}=a_{l+1,k}$. By the induction hypothesis, $v_{l+1,k-1}=0$. But in order for $v_{l,k-1}>0$ to hold, we must have $v_{l+1,k-2}=a_{k-2}$ and $v_{l+1,k-3}>0$. This contradicts Lemma 2.7.\

If $k=l$, then either $v_{l+1,k}=a_{k}$ or $v_{l+1,k}=a_{k}-1$. Suppose that $v_{l+1,k}=a_{k}-1$. Then $v_{l+1,k-1}=a_{k}$ and $v_{l+1,k-2}>0$. This implies $v_{l,k-1}=0$, which contradicts $v_{l,k-1}>0$. Suppose that $v_{l+1,k}=a_{k}$. By induction hypothesis, $v_{l+1,k-1}=0$. But then no change is made at step $l$, and hence $v_{l,k-1}=0$. A contradiction against $v_{l,k-1}>0$.\

If $k=l-1$, then no change is made at step $l$, since $v_{l,l-1}=a_{l-1}$. Hence $v_{l+1,l-1}=v_{l,l-1}=a_{l-1}$ and $v_{l+1,l-2}=v_{l,l-2}>0$. Since no change was made at step $l$, we get that $v_{l+1,l}=a_{l}$. This contradicts the induction hypothesis. ∎

**Corollary 2.8.** The word $v_{3,m+2}\dots v_{3,1}$ is the Ostrowski representation of $M+N$.

## 3. Proof of Theorem A

In this section we will prove Theorem A. Let $a$ be a quadratic irrational number. Let $[a_{0};a_{1},\dots,a_{n},\dots]$ be its continued fraction expansion. Since the continued fraction expansion of $a$ is periodic, it is of the form

$$[a_{0};a_{1},\dots,a_{\xi-1},\overline{a_{\xi},\dots,a_{\nu}}],$$

where $\nu-\xi$ is the length of the repeating block and the repeating block starts at $\xi$. We can choose $\xi$ and $\nu$ such that $\xi>4$ and $\nu-\xi\geq 3$.[^4] Set $\mu:=\max_{i}a_{i}$. Set $m:=2\mu+1$. Set $\Sigma_{a}:=\{0,\dots,m\}.$\

We first remind the reader of the definitions of finite automata and recognizability. For more details, we refer the reader to [11]. Let $\Sigma$ be a finite set. We denote by $\Sigma^{*}$ the set of words of finite length on $\Sigma$.

**Definition 3.1.** A nondeterministic finite automaton $\mathcal{A}$ over $\Sigma$ is a quadruple $(S,I,T,F)$, where $S$ is a finite non-empty set, called the set of states of $\mathcal{A}$, $I$ is a subset of $S$, called the set of initial states, $T\subseteq S\times\Sigma\times S$ is a non-empty set, called the transition table of $\mathcal{A}$ and $F$ is a subset of $S$, called the set of final states of $\mathcal{A}$. An automaton $\mathcal{A}=(S,I,T,F)$ is deterministic if $I$ contains exactly one element, and for every $s\in S$ and $w\in\Sigma^{*}$ there is exactly one $s^{\prime}\in S$ such that $(s,w,s^{\prime})\in T$. We say that an automaton $\mathcal{A}$ on $\Sigma$ accepts a word $w=w_{n}\dots w_{1}\in\Sigma^{*}$ if there is a sequence $s_{n},\dots,s_{1},s_{0}\in S$ such that $s_{n}\in I$, $s_{0}\in F$ and for $i=1,\dots,n$, $(s_{i},w_{i},s_{i-1})\in T$. A subset $L\subseteq\Sigma^{*}$ is recognized by $\mathcal{A}$ if $L$ is the set of $\Sigma$-words that are accepted by $\mathcal{A}$. We say that $L\subseteq\Sigma^{*}$ is recognizable if $L$ is recognized by some deterministic finite automaton.

It is well known (see [11, Theorem 2.3.3]) that a set is recognizable if it is recognized by some *nondeterministic* finite automaton.\

Let $\Sigma$ be a set containing $0$. Let $z=(z_{1},\dots,z_{n})\in(\Sigma^{*})^{n}$ and let $m$ be the maximal length of $z_{1},\dots,z_{n}$. We add to each $z_{i}$ the necessary number of $0$’s to get a word $z_{i}^{\prime}$ of length $m$. The convolution[^5] of $z$ is defined as the word $z_{1}*\dots*z_{n}\in(\Sigma^{n})^{*}$ whose $i$-th letter is the element of $\Sigma^{n}$ consisting of the $i$-th letters of $z_{1}^{\prime},\dots,z_{n}^{\prime}$.

**Definition 3.2.** A subset $X\subset(\Sigma^{*})^{n}$ is $\Sigma$-recognizable if the set

$$\{z_{1}*\dots*z_{n}\ :\ (z_{1},\dots,z_{n})\in X\}$$

is $\Sigma^{n}$-recognizable.

We remind the reader that every natural number $N$ can be written as $N=\sum_{k=0}^{n}b_{k+1}q_{k}$, where $b_{k}\in\mathbb{N}$ such that $b_{1}<a_{1}$, $b_{k}\leq a_{k}$ and, if $b_{k}=a_{k}$, $b_{k-1}=0$, and that we denoted the $\Sigma_{a}$-word $b_{n}\dots b_{1}$ by $\rho_{a}(N)$.

**Definition 3.3.** Let $X\subseteq\mathbb{N}^{n}$. We say that $X$ is $a$-recognizable if the set

$$\{(0^{l_{1}}\rho_{a}(N_{1}),\dots,0^{l_{n}}\rho_{a}(N_{n}))\ :\ (N_{1},\dots,N_{n})\in X,l_{1},\dots,l_{n}\in\mathbb{N}\}$$

is $\Sigma_{a}$-recognizable.

In this section we will prove that a subset $X\subseteq\mathbb{N}^{n}$ is $a$-recognizable if and only if $X$ is definable in $(\mathbb{N},+,V_{a})$.

### Recognizability implies definability

We will first show that whenever a set $X\subseteq\mathbb{N}^{n}$ is $a$-recognizable, then $X$ is definable in $(\mathbb{N},+,V_{a})$. The proof here is an adjusted version of the proofs in Villemaire [16] and [4].\

First note that $<$ is definable in $(\mathbb{N},+,V_{a})$ and so is $V_{a}(\mathbb{N})=\{q_{k}\ :\ k\in\mathbb{N}\}$. For convenience, we write $I$ for $V_{a}(\mathbb{N})$. We denote the successor function on $I$ by $s_{I}$.

**Definition 3.4.** For $j\in\{1,\dots,m\}$, let $\epsilon_{j}\subseteq I\times\mathbb{N}$ be the set of $(x,y)\in I\times\mathbb{N}$ with

$$\begin{aligned}\exists z&\in\mathbb{N}\exists t\in\mathbb{N}(z<x\wedge z+jx<s_{I}(x)\wedge V_{a}(t)>x\wedge V_{a}(x+t)=x\wedge y=z+jx+t)\\ &\vee\exists z\in\mathbb{N}(z<x\wedge y<s_{I}(x)\wedge y=z+jx).\end{aligned}$$

Let $\epsilon_{0}\subseteq I\times\mathbb{N}$ be the set of $(x,y)\in I\times\mathbb{N}$ with $\bigwedge_{j=1}^{m}\neg\epsilon_{j}(x,y)$.

This definition is inspired by [16, Lemma 2.3]. Obviously, $\epsilon_{j}$ is definable in $(\mathbb{N},+,V_{a})$. Because of the greediness of the Ostrowski representation, $\epsilon_{j}(x,y)$ holds iff $x=q_{k}$ for some $k\in\mathbb{N}$ and the coefficient of $q_{k}$ in the Ostrowski representation of $y$ is $j$. We directly get the following Lemma.

**Lemma 3.5.** Let $l,n\in\mathbb{N}$ and let $\sum_{k}b_{k+1}q_{k}$ be the Ostrowski representation of $n$. Then $b_{l+1}=j$ iff $\epsilon_{j}(q_{l},n)$.

**Definition 3.6.** Let $I_{e}$ be the set of all $y\in I$ with

$$\exists z\in\mathbb{N}\ \epsilon_{1}(1,z)\wedge\epsilon_{1}(y,z)\wedge\forall x\in I\big(\epsilon_{1}(x,z)\leftrightarrow\neg\epsilon_{1}(s_{I}(x),z)\big),$$

and let $I_{o}$ be the set of all $y\in I$ with

$$\exists z\in\mathbb{N}\ (\neg\epsilon_{1}(1,z))\wedge\epsilon_{1}(y,z)\wedge\forall x\in I\big(\epsilon_{1}(x,z)\leftrightarrow\neg\epsilon_{1}(s_{I}(x),z)\big).$$

Obviously both $I_{e}$ and $I_{o}$ are definable in $(\mathbb{N},+,V_{a})$, $I=I_{e}\cup I_{o}$, and since $q_{0}=1$,

$$I_{e}=\{q_{k}\ :\ k\hbox{ even }\}\hbox{ and }I_{o}=\{q_{k}\ :\ k\hbox{ odd }\}.$$

**Definition 3.7.** Let $U_{e}\subseteq\mathbb{N}$ be the set of all $y\in\mathbb{N}$ with

$$\forall z\in I_{o}\ \epsilon_{0}(z,y)\wedge\forall z\in I_{e}\ (\epsilon_{0}(z,y)\vee\epsilon_{1}(z,y)),$$

and $U_{o}\subseteq\mathbb{N}$ be the set of all $y\in\mathbb{N}$ with

$$\forall z\in I_{e}\ \epsilon_{0}(z,y)\wedge\forall z\in I_{o}\ (\epsilon_{0}(z,y)\vee\epsilon_{1}(z,y)).$$

Again it is easy to see that $U_{e}$ and $U_{o}$ are definable in $(\mathbb{N},+,V_{a})$. We get the following Lemma from Lemma 3.5.

**Lemma 3.8.** Let $n\in\mathbb{N}$ and let $\sum_{k}b_{k+1}q_{k}$ be the Ostrowski representation of $n$. Then

- $n\in U_{e}$ if and only if for all even $k$ $b_{k+1}\leq 1$, and for all odd $k$ $b_{k+1}=0$,

- $n\in U_{o}$ if and only if for all odd $k$ $b_{k+1}\leq 1$, and for all even $k$ $b_{k+1}=0$.

**Definition 3.9.** Let $\epsilon\subseteq I\times(U_{e}\times U_{o})$ be the set of all $(x,(y_{1},y_{2}))$ with

$$(x\in I_{e}\rightarrow\epsilon_{1}(x,y_{1}))\wedge(x\in I_{o}\rightarrow\epsilon_{1}(x,y_{2})).$$

**Theorem 3.10.** Let $X\subseteq\mathbb{N}^{n}$ be $a$-recognizable. Then $X$ is definable in $(\mathbb{N},+,V_{a})$.

*Proof.* Let $X\subseteq\mathbb{N}^{n}$ be $a$-recognizable by a finite automaton $\mathcal{A}=(S,I,T,F)$. Without loss generality we can assume that the set of states $S$ is $\{1,\dots,t\}$ for some $t\in\mathbb{N}$, and $I=\{1\}$. Let $\varphi$ be the formula defining the following subset $Z$ of $U^{t}$:

$$\{(u_{1},\dots,u_{t})\in U^{t}\ :\forall q\in I\ \bigwedge_{i=1}^{t}\big(\epsilon(q,u_{i})\rightarrow\bigwedge_{j=1,j\neq i}^{t}\neg\epsilon(q,u_{j})\big)\}.$$

So $Z$ is the set of tuples $(u_{1},\dots,u_{t})\in U^{t}$ such that for $q\in I$ there is at most one $i\in\{1,\dots,t\}$ such that $\epsilon(q,u_{i})$. Note that $x\in X$ if there is a run $s_{1}\dots s_{m}$ of $\mathcal{A}$ on the word given by the Ostrowski representation of the coordinates of $x$ such that $s_{1}=1$ and $s_{m}\in F$. The idea now is to code such a run as an element of $Z$. To be precise, a tuple $(u_{1},\dots,u_{t})\in Z$ will code a run $s_{1}\dots s_{m}$ if for each $q_{i}\in I$, $s_{i}$ is the unique element $k$ of $\{1,\dots,t\}$ such that $\epsilon(q_{i},u_{k})$. Thus $x=(x_{1},\dots,x_{n})\in X$ if and only if $x$ satisfies the following formula in $(\mathbb{N},+,V_{a})$:

$$\begin{aligned}\exists u_{1},\dots,u_{t}\in U\ \exists q\in I\ \varphi(u_{1},\dots,u_{t})\wedge\epsilon(1,u_{1})\wedge\bigvee_{l\in F}\epsilon(q,u_{l})\\ \wedge\bigwedge_{(l,(\rho_{1},\dots,\rho_{n}),k)\in T}\forall z\in I\Big((z>q)\rightarrow\bigwedge_{i=1}^{n}\bigwedge_{j=1}^{m}\neg\epsilon_{j}(z,x_{i})\Big)\\ \wedge\Big[\big(z\leq q\wedge\epsilon(z,u_{l})\wedge\bigwedge_{i=1}^{n}\epsilon_{\rho_{i}}(z,x_{i})\big)\rightarrow\epsilon(s_{I}(z),u_{k})\Big].\end{aligned}$$

∎

### Definability implies recognizability

We will prove that if a subset $X\subseteq\mathbb{N}^{n}$ is definable in $(\mathbb{N},+,V_{a})$, then it is $a$-recognizable. By [10] it is suffices to show that the set $\mathbb{N}$ and the relations $\{(x,y)\in\mathbb{N}^{2}\ :\ x=y\}$, $\{(x,y,z)\in\mathbb{N}^{3}\ :\ x+y=z\}$ and $\{(x,y)\in\mathbb{N}^{2}\ :\ V_{a}(x)=y\}$ are all $a$-recognizable. It is well known that $\mathbb{N}$ is $a$-recognizable (see for example [15, Theorem 8]), and using that knowledge it is easy to check that $\{(x,y)\in\mathbb{N}^{2}\ :\ x=y\}$ and $\{(x,y)\in\mathbb{N}^{2}\ :\ V_{a}(x)=y\}$ are $a$-recognizable. We are now going to show that $\{(x,y,z)\in\mathbb{N}^{3}\ :\ x+y=z\}$ is $a$-recognizable.\

By the work in the previous section, we have an algorithm to compute addition in Ostrowski representation based on $a$. This algorithm consists of four steps, and we will now show that each of the four steps can be recognized by a finite automaton. Given two words $z=z_{n}\dots z_{1},z^{\prime}=z_{n}^{\prime}\dots z_{1}^{\prime}\in\rho_{a}(\mathbb{N})$, the first step is to compute the $\Sigma_{a}$-word $(z_{n}+z_{n}^{\prime})\dots(z_{1}+z_{1}^{\prime})$, which we will denote by $z+z^{\prime}$. It is straightforward to verify that the set $\{z*z^{\prime}*(z+z^{\prime})\ :\ z,z^{\prime}\in\rho_{a}(\mathbb{N})\}$ is recognizable by a finite automaton. For $z,z^{\prime}\in\Sigma_{a}^{*}$, we will write $z\rightsquigarrow_{i}z^{\prime}$ if Algorithm $i$ produces $z^{\prime}$ on input $z$. In the following, we will prove that the set $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{i}z^{\prime}\}$ is recognizable by a finite automaton for $i=1,2,3$. From these results it is immediate that

$$\begin{aligned}\{z*z^{\prime}*z^{\prime\prime}*u_{0}*u_{1}*u_{2}\ &:\ z,z^{\prime},z^{\prime\prime}\in\rho_{a}(\mathbb{N}),u_{0},u_{1},u_{2}\in\Sigma_{a}^{*},\\ &\ u_{0}=z+z^{\prime},u_{0}\rightsquigarrow_{1}u_{1}\rightsquigarrow_{2}u_{2}\rightsquigarrow_{3}z^{\prime\prime}\}\end{aligned}$$

is recognizable by a finite automaton. Since recognizability is preserved under projections (see [11, Theorem 2.3.9]), $\{(x,y,z)\in\mathbb{N}^{3}\ :\ x+y=z\}$ is $a$-recognizable by Corollary 2.8. Thus every set $X\subseteq\mathbb{N}^{n}$ definable in $(\mathbb{N},+,V_{a})$ is $a$-recognizable.

### An automaton for Algorithm 1

We will now construct a non-deterministic automaton $\mathcal{A}_{1}$ that recognizes the set $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{1}z^{\prime}\}$. Before giving the definition of $\mathcal{A}_{1}$, we need to introduce some notation. Let $A\subseteq\mathbb{N}_{\leq m}^{4}\times\mathbb{N}_{\leq m}^{4}\times\mathbb{N}_{\leq m}^{4}$ be the set of tuples $(u,v,w)$ with

$$w=\left\{\begin{array}[]{ll}(v_{1}+1,v_{2}-(u_{2}+1),u_{3}-1,v_{4}+1),&\hbox{ if $v_{1}<u_{1},v_{2}>u_{2}$ and $v_{3}=0$,}\\
(v_{1}+1,v_{2}-u_{2},v_{3}-1,v_{4},&\hbox{ if $v_{1}<u_{1},u_{2}\leq v_{2}\leq 2u_{2}$ and $v_{3}>0$,}\\
(v_{1},v_{2},v_{3},v_{4}),&\hbox{otherwise.}\end{array}\right.$$

Let $B\subseteq\mathbb{N}_{\leq m}^{3}\times\mathbb{N}_{\leq m}^{3}\times\mathbb{N}_{\leq m}^{3}$ be the set of tuples $(u,v,w)$ with

$$w=\left\{\begin{array}[]{ll}(v_{1}+1,v_{2}-(u_{2}+1),u_{3}-1),&\hbox{$v_{1}<u_{1}$, $v_{2}>u_{2}$ and $v_{3}=0$;}\\
(v_{1}+1,v_{2}-u_{2},v_{3}-1),&\hbox{$v_{1}<u_{1}$, $v_{2}\geq u_{2}$ and $u_{1}\geq v_{1}>0$,;}\\
(v_{1}+1,v_{2}-u_{2}+1,v_{1}-u_{1}-1),&\hbox{$v_{1}<u_{1}$, $v_{2}\geq u_{2}$ and $v_{1}>u_{1}$;}\\
(v_{1},v_{2}+1,v_{1}-u_{1}),&\hbox{if $v_{2}<u_{2}$ and $v_{1}\geq u_{1}$;}\\
(v_{1},v_{2},v_{3}),&\hbox{otherwise.}\end{array}\right.$$

Note that $A$ corresponds to the rules (A1),(A2) and (A3) of Algorithm 1, while $B$ corresponds to the rules (B1)-(B5) of Algorithm 1. The values of the variable $u$ represent the relevant part of the continued fraction, the values of the variable $v$ are used to code the entries in the moving window before any changes are carried out, and the values of the variable $w$ correspond to the entries in the moving window after the changes are carried out. For $i\in\{4,\dots,\nu\}$ and $l\in\{0,1\}$,

$$P(i,l):=\left\{\begin{array}[]{ll}(a_{i},a_{i-1},a_{i-2},a_{\nu}),&\hbox{$i=\xi+2$ and $l=1$;}\\
(a_{i},a_{i-1},a_{\nu},a_{\nu-1}),&\hbox{$i=\xi+1$ and $l=1$;}\\
(a_{i},a_{\nu},a_{\nu-1},a_{\nu-2}),&\hbox{$i=\xi$ and $l=1$;}\\
(a_{i},a_{i-1},a_{i-2},a_{i-3}),&\hbox{otherwise.}\\
\end{array}\right.$$

We first explain informally the construction of $\mathcal{A}_{1}$. Suppose we take $z=z_{l}\dots z_{1}\in\Sigma_{a}^{*}$. Now perform Algorithm 1 on $z$, and let the word $z^{\prime}=z_{l}^{\prime}\dots z_{1}^{\prime}$ be the output. In order to carry out the operations at step $k$ in Algorithm 1, we needed to know the values of $a_{k},a_{k-1},a_{k-2},a_{k-3}$. Because of the periodicity of the continued fraction expansion of $a$, there is $i\leq\nu$ such $a_{k}=a_{i}$. Let $l$ be $1$ if $k>\nu$ and $0$ otherwise. Then $P(i,l)=(a_{k},a_{k-1},a_{k-2},a_{k-3})$. Hence in order to reconstruct $(a_{k},a_{k-1},a_{k-2},a_{k-3}),$ it is enough to save $i$ and whether or not $k\leq\nu$. Moreover, to perform the operations at step $k$ in Algorithm 1, we also used the values of the last three entries in the moving window after the changes in the previous step are carried out, but before the window moves to the right. Let us denote the triple consisting of these entries by $v=(v_{1},v_{2},v_{3})\in\Sigma_{a}^{3}$. So before the operations at step $k$ are performed, the values in the moving window are $(v_{1},v_{2},v_{3},z_{k-3})$. Note that at step $k$ in the algorithm, we are reading in $z_{k-3}$, and not $z_{k}$. However, the value of $z_{k}^{\prime}$ is determined at the same step. Indeed, at step $k$ with $k\geq 4$, the entries in the moving window are changed as follows:

$$(v_{1},v_{2},v_{3},z_{k-3})\mapsto(z_{k}^{\prime},v_{1}^{\prime},v_{2}^{\prime},v_{3}^{\prime}),$$

for a certain triple $(v_{1}^{\prime},v_{2}^{\prime},v_{3}^{\prime})\in\Sigma_{a}^{3}$ with $A(P(i,l),v_{1},v_{2},v_{3},z_{k-3},z_{k}^{\prime},v_{1}^{\prime},v_{2}^{\prime},v_{3}^{\prime})$. The values in the moving window for step $k-1$ will be $(v^{\prime}_{1},v_{2}^{\prime},v_{3}^{\prime},z_{k-4})$. Because the value of $z_{k}^{\prime}$ is only determined at step $k$, and thus at the same time $z_{k-3}^{\prime}$ is being read, we are required to store the value of $z_{k}^{\prime}$ for three steps. In order to save this information when moving from state to state, we introduce another triple $(w_{1},w_{2},w_{3})\in\Sigma_{a}^{3}$. This triple will always contain the last three digits of $z^{\prime}$. That means that before step $k$, $(w_{1},w_{2},w_{3})=(z^{\prime}_{k},z^{\prime}_{k-1},z^{\prime}_{k-2})$. We now define the set of states of $\mathcal{A}_{1}$ as the set of quadruples $(i,l,v,w)$, where $i\leq\nu$, $l\in\{0,1\}$, $v,w\in\Sigma_{a}^{3}$. The idea is that in each state of the automaton the pair $(i,l)$ codes the relevant part of the continued fraction expansion, $v$ contains the entries of the moving window, and $w\in\Sigma_{a}^{3}$ the values of $z_{k}^{\prime}$ that we needed to save. The automaton moves from one of these states to another according to the rules described in Algorithm 1.\

Here is the definition of the automaton $\mathcal{A}_{1}=(S_{1},I_{1},T_{1},F_{1})$.

- The set $S_{1}$ of states of $\mathcal{A}_{1}$ is

  $$\begin{aligned}\{(i,1,v,w)\ :\ \xi\leq i&\leq\nu,v,w\in\Sigma_{a}^{3}\}\\ &\cup\{(i,0,v,w)\ :\ 3\leq i\leq\nu,v,w\in\Sigma_{a}^{3}\},\end{aligned}$$

- the set $I_{1}$ of initial states is

  $$\{(i,l,(0,0,0),(0,0,0))\in S\ :\ i\geq 4\},$$

- the transition table $T_{1}$ contains the tuples $(s,(x,y),t)\in S_{1}\times\Sigma_{a}^{2}\times S_{1}$ that satisfy $w^{\prime}=(w_{2},w_{3},y)$ and one of the following conditions:

  - $i\neq\xi,(j,l^{\prime})=(i-1,l),A(P(i,l),v,x,w_{1},v^{\prime}),$

  - $i=\xi,l=1,(j,l^{\prime})=(\nu,l),A(P(i,l),v,x,w_{1},v^{\prime})$,

  - $i=\xi,l=0,(j,l^{\prime})=(i-1,l),A(P(i,l),v,x,w_{1},v^{\prime})$

  - $i=4,j=3$, $A(P(4,l),v,x,w_{1},v^{\prime}),B(a_{3},a_{2},a_{1},v^{\prime},w_{2},w_{3},y)$,

  where $s=(i,l,v,w)$, $w=(w_{1},w_{2},w_{3})$ and $t=(j,k,v^{\prime},w^{\prime})$,

- the set $F_{1}$ of final states is $\{(i,l,w,y)\in S_{1}\ :\ i=3\}$.

We leave it to the reader to check the details that $\mathcal{A}$ indeed recognizes the set $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{1}z^{\prime}\}$. The automata we constructed is non-deterministic, but as mentioned above there is deterministic finite automaton that recognizes the same set.

### Automata for Algorithm 2 and 3

We now describe the non-deterministic automata $\mathcal{A}_{2}$ and $\mathcal{A}_{3}$ recognizing the sets $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{2}z^{\prime}\}$ and $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{3}z^{\prime}\}$. Again, we have to fix some notation first. Let $C\subseteq\mathbb{N}_{\leq m}^{3}\times\mathbb{N}_{\leq m}^{3}\times\mathbb{N}_{\leq m}^{3}$ be the set of triples $(u,v,w)\in C$ such that

$$w=\left\{\begin{array}[]{ll}(v_{1}+1,0,v_{3}-1),&\hbox{if $v_{1}<u_{1}$, $v_{2}=u_{2}$ and $v_{3}>0$;}\\
(v_{1},v_{2},v_{3}),&\hbox{otherwise.}\end{array}\right.$$

The relation $C$ represents the operation performed in both Algorithm 2 and 3. As for $A$ and $B$ above, the values of the variable $u$ correspond to the relevant part of the continued fraction, while the values of the variables $v$ and $w$ represent the entries in the moving window, before and after any changes are carried out. For $i\in\{3,\dots,\nu\}$ and $l\in\{0,1\}$,

$$Q(i,l):=\left\{\begin{array}[]{ll}(a_{i},a_{i-1},a_{\nu}),&\hbox{$i=\xi+1$ and $l=1$;}\\
(a_{i},a_{\nu},a_{\nu-1}),&\hbox{$i=\xi$ and $l=1$;}\\
(a_{i},a_{i-1},a_{i-2}),&\hbox{otherwise.}\\
\end{array}\right.$$

We start with an informal description of the automaton $\mathcal{A}_{2}$. Let $z=z_{l}\dots z_{1}\in\Sigma_{a}^{*}$ and suppose that $z^{\prime}=z_{l}^{\prime}\dots z_{1}^{\prime}$ is the output of Algorithm 2 on input $z$. To perform the operations at step $k$ in Algorithm 2, we again need to know a certain part of the continued fraction expansion of $a$; in this case $(a_{k},a_{k-1},a_{k-2})$. As before it is enough to know the natural numbers $i\leq\nu$ with $a_{k}=a_{i}$, and whether $k<\nu$. Set $l$ to be $1$ if $k>\nu$ and $0$ otherwise. Then $Q(i,l)=(a_{k},a_{k-1},a_{k-2})$. When constructing $\mathcal{A}_{2}$, we have to be careful: the Algorithm 2 runs from the right to the left, but the automaton reads the input from the left to the right. Let $(v_{1}^{\prime},v_{2}^{\prime})\in\Sigma_{a}^{2}$ be such that $(z_{k},v_{1}^{\prime},v_{2}^{\prime})$ are the entries in the moving window before the changes at step $k$ are made. Then at step $k$, the entries change as follows:

$$(z_{k},v_{1}^{\prime},v_{2}^{\prime})\mapsto(v_{1},v_{2},z_{k-2}^{\prime}),$$

for some pair $(v_{1},v_{2})\in\Sigma_{a}^{2}$ with $C(Q(i,l),z_{k},v_{1}^{\prime},v_{2}^{\prime},v_{1},v_{2},z_{k-2}^{\prime})$. So when the automaton reads in $(z_{k-2},z_{k-2}^{\prime})$, the value of $z_{k}$ is used to determine $z_{k-2}^{\prime}$. Hence in contrast to $\mathcal{A}_{1}$, the automaton $\mathcal{A}_{2}$ has to remember the value of $z_{k}$, and not the value of $z_{k}^{\prime}$. We define the states of $\mathcal{A}_{2}$ to be tuples $(i,l,v,w)\in\{0,\dots,m\}\times\{0,1\}\times\Sigma_{a}^{2}\times\Sigma_{a}^{2}$. The pair $v$ is again used to save the entries of the moving window, and $w$ is needed to remember the previously read entries of $z$. The automaton moves from one of these states to another according to the rules described in Algorithm 2. However, since the automaton reads the input backwards, the automaton will go from a state $(i,l,v,w)$ to a state $(i^{\prime},l^{\prime},v^{\prime},w^{\prime})$ if $Q(i,l)$ and $Q(i^{\prime},l^{\prime})$ are the correct parts of the continued fraction expansion of $a$ and the algorithm transforms $(z_{k},v_{1}^{\prime},v_{2}^{\prime})$ to $(v_{1},v_{2},z_{k-2}^{\prime})$.\

Here is the definition of the automaton $\mathcal{A}_{2}=(S_{2},I_{2},T_{2},F_{2})$.

- The set $S_{2}$ of states of $\mathcal{A}_{2}$ is

  $$\begin{aligned}\{(i,1,v,w)\ :\ \xi\leq i&\leq\nu,v,w\in\Sigma_{a}^{2}\}\\ &\cup\{(i,0,v,w)\ :\ 2\leq i\leq\xi,v,w\in\Sigma_{a}^{2}\},\end{aligned}$$

- the set $I_{2}$ of initial states is

  $$\{(i,l,(0,0,0),(0,0,0))\in S\ :\ i\geq 3\},$$

- the transition table $T_{2}$ contains the tuples $(s,(x,y),t)\in S_{2}\times\Sigma_{a}^{2}\times S_{2}$ that satisfy $w^{\prime}=(w_{2},x)$ and one of the following conditions:

  - $i\neq\xi,(j,l^{\prime})=(i-1,l),C(Q(i,l),w_{1},v^{\prime},v,y),$

  - $i=\xi,l=1,(j,l^{\prime})=(\nu,l),C(Q(i,l),w_{1},v^{\prime},v,y)$,

  - $i=\xi,l=0,(j,l^{\prime})=(i-1,l),C(Q(i,l),w_{1},v^{\prime},v,y)$

  - $i=3,j=2$, $C(Q(i,0),w,x,v,y)$,

  where $s=(i,l,v,w)$, $w=(w_{1},w_{2})$ and $t=(j,k,v^{\prime},w^{\prime})$,

- the set $F_{2}$ of final states is $\{(i,l,w,y)\in S_{2}\ :\ i=3\}$.

As in the case of Algorithm 1, we leave it to the reader to verify that $\mathcal{A}_{2}$ recognizes the set $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{2}z^{\prime}\}$. As before, while $\mathcal{A}_{2}$ is non-deterministic, there is a deterministic automata recognizing the same set as $\mathcal{A}_{2}$.\

It is left to construct the automaton for Algorithm 3. The only difference between Algorithm 2 and 3 is the direction in which the algorithm runs over the input. Hence the only adjustment we need to make to $\mathcal{A}_{2}$, is to address the change in direction. Let $\mathcal{A}_{3}=(S_{2},I_{2},T_{3},F_{2})$ be the automaton that has the same states as $\mathcal{A}_{2}$, but whose transition table $T_{3}$ contains the tuples $(s,(x,y),t)\in S_{2}\times\Sigma_{a}^{2}\times S_{2}$ that satisfy $w^{\prime}=(w_{2},y)$ and one of the following conditions:

- $i\neq\xi,(j,l^{\prime})=(i-1,l),C(Q(i,l),v,x,w_{1},v^{\prime}),$

- $i=\xi,l=1,(j,l^{\prime})=(\nu,l),C(Q(i,l),v,x,w_{1},v^{\prime})$,

- $i=\xi,l=0,(j,l^{\prime})=(i-1,l),C(Q(i,l),v,x,w_{1},v^{\prime})$

- $i=3,j=2$, $C(Q(i,0),v,x,w,y)$,

where $s=(i,l,v,w)$, $w=(w_{1},w_{2})$ and $t=(j,k,v^{\prime},w^{\prime})$.\

The set $\{z*z^{\prime}\ :\ z,z^{\prime}\in\Sigma_{a}^{*},z\rightsquigarrow_{3}z^{\prime}\}$ is recognized by $\mathcal{A}_{3}$. So there is also a deterministic automaton recognizes this set. This completes the proof of Theorem A.

## References

- [1] Connor Ahlbach, Jeremy Usatine, Christiane Frougny, and Nicholas Pippenger. Efficient algorithms for Zeckendorf arithmetic. Fibonacci Quart., 51(3):249–255, 2013.
- [2] Jean-Paul Allouche and Jeffrey Shallit. Automatic sequences. Cambridge University Press, Cambridge, 2003. Theory, applications, generalizations.
- [3] Valérie Berthé. Autour du système de numération d’Ostrowski. Bull. Belg. Math. Soc. Simon Stevin, 8(2):209–239, 2001. Journées Montoises d’Informatique Théorique (Marne-la-Vallée, 2000).
- [4] Véronique Bruyère and Georges Hansel. Bertrand numeration systems and recognizability. Theoret. Comput. Sci., 181(1):17–43, 1997. Latin American Theoretical INformatics (Valparaíso, 1995).
- [5] Véronique Bruyère, Georges Hansel, Christian Michaux, and Roger Villemaire. Logic and $p$-recognizable sets of integers. Bull. Belg. Math. Soc. Simon Stevin, 1(2):191–238, 1994. Journées Montoises (Mons, 1992).
- [6] J. Richard Büchi. Weak second-order arithmetic and finite automata.  Z. Math. Logik Grundlagen Math., 6:66–92, 1960.
- [7] C. F. Du, H. Mousavi, L. Schaeffer, and J. Shallit. Decision algorithms for fibonacci-automatic words, with applications to pattern avoidance. ArXiv 1406.0670, 2014.
- [8] Christiane Frougny. Representations of numbers and finite automata. Math. Systems Theory, 25(1):37–60, 1992.
- [9] Philipp Hieronymi. Expansions of the ordered additive group of real numbers by two discrete subgroups.  J. Symbolic Logic, to appear, arXiv:1407.7002, 2015.
- [10] Bernard R. Hodgson. Décidabilité par automate fini. Ann. Sci. Math. Québec, 7(1):39–57, 1983.
- [11] Bakhadyr Khoussainov and Anil Nerode. Automata theory and its applications, volume 21 of Progress in Computer Science and Applied Logic. Birkhäuser Boston, Inc., Boston, MA, 2001.
- [12] Nathalie Loraud. $\beta$-shift, systèmes de numération et automates.  J. Théor. Nombres Bordeaux, 7(2):473–498, 1995.
- [13] Alexander Ostrowski. Bemerkungen zur Theorie der Diophantischen Approximationen. Abh. Math. Sem. Univ. Hamburg, 1(1):77–98, 1922.
- [14] Andrew M. Rockett and Peter Szüsz. Continued fractions. World Scientific Publishing Co., Inc., River Edge, NJ, 1992.
- [15] Jeffrey Shallit. Numeration systems, linear recurrences, and regular sets. Inform. and Comput., 113(2):331–347, 1994.
- [16] Roger Villemaire. The theory of $\langle{\bf N},+,V_{k},V_{l}\rangle$ is undecidable. Theoret. Comput. Sci., 106(2):337–349, 1992.
- [17] E. Zeckendorf. Représentation des nombres naturels par une somme de nombres de Fibonacci ou de nombres de Lucas. Bull. Soc. Roy. Sci. Liège, 41:179–182, 1972.

[^1]: A real number $a$ is quadratic if it is a solution to a quadratic equation with rational coefficients

[^2]: In private communication Frougny proved that whenever the continued fraction expansion of a has period 1, the stronger statement that addition in the Ostrowski numeration system associated with $a$ can be obtained by three linear passes, one left-to-right, one right-to-left and one left-to-right, where each of the passes defines a finite sequential transducer.

[^3]: When preparing this paper, the authors were completely unaware of the connection between Sturmian words and Ostrowski representations. We would like to thank the anonymous referee to point out this connection.

[^4]: It might be the case that neither $\xi$ nor $\nu$ are minimal, but this will be irrelevant here.

[^5]: Here we followed the presentation in \[16\]. For a general definition of convolution see \[11\].
