Comptes Rendus
Mathématique

Shalom Eliahou and Jean-Louis Verger-Gaugry

The number system in rational base 3/2 and the $3x + 1$ problem

Volume 363 (2025), p. 329-336

Online since: 20 May 2025

https://doi.org/10.5802/crmath.662

This article is licensed under the Creative Commons Attribution 4.0 International License.

http://creativecommons.org/licenses/by/4.0/

The Comptes Rendus. Mathématique are a member of the Mersenne Center for open scientific publishing
www.centre-mersenne.org — e-ISSN : 1778-3569

The number system in rational base 3/2 and the $3x + 1$ problem

Le système de numération en base rationnelle 3/2 et le problème $3x + 1$

Shalom Eliahou $\textcircled{a}, a, b$ and Jean-Louis Verger-Gaugry $\textcircled{c}$

$^a$ Univ. Littoral Côte d’Opale, UR 2597 – LMPA – Laboratoire de Mathématiques Pures et Appliquées Joseph Liouville, F-62100 Calais, France
$^b$ CNRS FR 2037, France
$^c$ Université-Grenoble-Alpes, Université Savoie Mont Blanc, F-73000 Chambéry, France
E-mails: eliahou@univ-littoral.fr, verger-gaugry.jean-louis@unsechat-math.fr

Abstract. The representation of numbers in rational base $p/q$ was introduced in 2008 by Akiyama, Frougny & Sakarovitch, with a special focus on the case $p/q = 3/2$. Unnoticed since then, natural questions related to representations in that specific base turn out to intimately involve the Collatz $3x + 1$ function. Our purpose in this note is to expose these links and motivate further research into them.

Résumé. La représentation des nombres dans la base rationnelle $p/q$ a été introduite en 2008 par Akiyama, Frougny & Sakarovitch, avec un accent particulier sur le cas $p/q = 3/2$. Des questions naturelles liées aux représentations dans cette base spécifique, passées inaperçues jusqu’ici, s’avèrent impliquer intimement la fonction de Collatz $3x + 1$. Le but de cette note est d’exposer ces liens et de motiver des recherches plus approfondies sur ceux-ci.

Keywords. Collatz conjecture, iteration, numeration, odometer.

Mots-clés. Conjecture de Collatz, itération, numération, odomètre.

2020 Mathematics Subject Classification. 11B83, 68R15.

Manuscript received 24 April 2024, revised 22 May 2024 and 21 June 2024, accepted 29 June 2024.

1. Introduction

The representation of numbers in rational base $p/q$ with $p > q$ coprime positive integers was introduced in 2008 in [2], with a focus on the case $p/q = 3/2$ to study Mahler’s $Z$-number problem and the Josephus problem.

Given $n \in \mathbb{N}$, its representation in rational base 3/2 is the unique expression of the form

$$n = \sum_{i=0}^{k} \frac{a_i}{2} \left( \frac{3}{2} \right)^i$$

with digits $a_i \in \{0,1,2\}$ for all $i \geq 0$ and $a_k \neq 0$ if $n \geq 1$. We then denote the corresponding word in $\{0,1,2\}^*$ by

$$\langle n \rangle = a_k a_{k-1} \cdots a_0.$$

We set $\langle 0 \rangle = \epsilon$, the empty word, and we identify any word $0 w \in \{0,1,2\}^*$ with $w$.

Denoting $\mathcal{L} = \{\langle n \rangle | n \in \mathbb{N}\} \subset \{0,1,2\}^*$, here are two natural questions about $\mathcal{L}$:

(1) If $w \in \mathcal{L}$, which extensions among $w0, w1, w2$ still belong to $\mathcal{L}$?

(2) Given $k \geq 1$, what is the lexicographically largest word of length $k$ in $\mathcal{L}$? Equivalently, what is the largest $n \in \mathbb{N}$ such that $\langle n \rangle$ is of length $k$?

Apparently unnoticed so far, answers to these questions turn out to intimately involve the Collatz $3x+1$ function, namely $T: \mathbb{N} \rightarrow \mathbb{N}$ defined by

$$T(n) = \begin{cases} 
n/2 & \text{if } n \equiv 0 \pmod{2}, \\
(3n+1)/2 & \text{if } n \equiv 1 \pmod{2}. 
\end{cases}$$

The purpose of this note is to expose these links and motivate further research into them. Its contents are as follows. In Section 2, we recall basic properties of the numeration system in rational base $3/2$, in particular the recursive construction of the word $\langle n \rangle$ in Section 2.1 and the odometer allowing to construct $\langle n+1 \rangle$ from $\langle n \rangle$ in Section 2.2. We also propose a variant of the Collatz conjecture in Section 2.3. In Sections 3.1 and 3.2, we address the above questions (1) and (2), respectively. Section 4 concludes the note with two questions and two conjectures closely related to the Collatz conjecture and possibly of the same order of difficulty.

2. Basics

Following [2], every $n \in \mathbb{N}$ has a unique expression of the form

$$n = \frac{1}{2} \left( a_k(3/2)^k + a_{k-1}(3/2)^{k-1} + \cdots + a_0 \right)$$

with $a_i \in \{0,1,2\}$ for all $i$ and $a_k \neq 0$ if $n \geq 1$. Accordingly, we associate to $n$ the word

$$\langle n \rangle = a_k a_{k-1} \cdots a_0 \in \{0,1,2\}^*,

$$called the representation of $n$ in rational base $3/2$. We set $\langle 0 \rangle = \epsilon$, the empty word, and we identify any word $0 w \in \{0,1,2\}^*$ with $w$.

By [5, Lemma 4.1], the length of the word $\langle n \rangle$ is given by $|\langle n \rangle| = \log_3(2(n)) + O(1)$.

Definition 1. We say that a word $w \in \{0,1,2\}^*$ is admissible if $w = \langle n \rangle$ for some $n \in \mathbb{N}$. We denote by $\mathcal{L} \subset \{0,1,2\}^*$ the language of admissible words, i.e.

$$\mathcal{L} = \{\langle n \rangle | n \in \mathbb{N}\}.$$

As observed in [2], the language $\mathcal{L}$ is prefix-closed, i.e. stable under taking prefixes. That is, every prefix $w'$ of an admissible word $w = w' w''$ is itself admissible.

Conversely, given an admissible word $w \in \mathcal{L}$, which extensions among $w0, w1, w2$ remain admissible? The answer involves the Collatz $3x+1$ function. See Proposition 7.

2.1. Construction of $\langle n \rangle$

Given $n \in \mathbb{N}$, a recursive construction of $\langle n \rangle \in \{0,1,2\}^*$ may be described as follows. Set $\langle 0 \rangle = \epsilon$, the empty word.

Proposition 2. Let $n_0 \in \mathbb{N} \setminus \{0\}$. Denote $\langle n_0 \rangle = a_k \cdots a_0$ with $a_i \in \{0,1,2\}$ for all $i$. Then:

$$\begin{cases}
a_0 \equiv 2n_0 \pmod{3}; \\
\langle n_0 \rangle = \langle n_1 \rangle a_0, \text{ where } n_1 = (2n_0 - a_0)/3.
\end{cases}$$

Moreover, we have $a_0 = 2n_0 - 3n_1$ and $a_0 \equiv n_1 \pmod{2}$.

Proof. As $\langle n_0 \rangle = a_k \cdots a_0$, we have

$$n_0 = \frac{1}{2}\left(a_k(3/2)^k + \cdots + a_1(3/2) + a_0\right)$$

$$= \left(\frac{1}{2}\left(a_k(3/2)^{k-1} + \cdots + a_1\right)\right)\frac{3}{2} + \frac{a_0}{2}.$$

Hence $a_0 \equiv 2n_0 \pmod{3}$, and setting $n_1 = (2n_0 - a_0)/3$, we have $\langle n_1 \rangle = a_k \cdots a_1$. The claims follow.

2.2. The odometer

The odometer constructs the word $\langle n+1 \rangle$ from the word $\langle n \rangle$. It is described as a finite automaton in [2]. Here is an equivalent description.

Let $\sigma = (2 1 0)$ be the cyclic permutation $2 \mapsto 1 \mapsto 0 \mapsto 2$. For a word $u \in \{0,1,2\}^*$, let $u^\sigma \in \{0,1,2\}^*$ denote the word obtained by applying $\sigma$ to each letter of $u$. For instance, $12012^\sigma = 01201$, then identified to 1201.

Proposition 3. Let $n \in \mathbb{N}$. If $\langle n \rangle = u0v \in \{0,1,2\}^*$ with $v \in \{1,2\}^*$, then $\langle n+1 \rangle = u2v^\sigma$.

Proof. See [2, Section 3.2.3, pp. 66–67].

The rule applies even if $u$ or $v$ is the empty word. In particular, if $\langle n \rangle = v \in \{1,2\}^*$, then identifying $v$ with $0v$, we get $\langle n+1 \rangle = 2v^\sigma$. Table 1, listing $\langle n \rangle$ for $1 \leq n \leq 27$, was constructed by hand using this description of the odometer. The interested reader will effortlessly extend it much farther.

Table 1. The words $\langle n \rangle$ for $1 \leq n \leq 27$.

| $n$ | $\langle n \rangle$ | $n$ | $\langle n \rangle$ | $n$ | $\langle n \rangle$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | 2 | 10 | 21202 | 19 | 2101102 |
| 2 | 21 | 11 | 21221 | 20 | 2101121 |
| 3 | 210 | 12 | 210110 | 21 | 2120010 |
| 4 | 212 | 13 | 210112 | 22 | 2120012 |
| 5 | 2101 | 14 | 212001 | 23 | 2120201 |
| 6 | 2120 | 15 | 212020 | 24 | 2120220 |
| 7 | 2122 | 16 | 212022 | 25 | 2120222 |
| 8 | 21011 | 17 | 212211 | 26 | 2122111 |
| 9 | 21200 | 18 | 2101100 | 27 | 2101100 |

2.3. The Collatz conjecture

Dating back to the 1930's, this conjecture deals with iterates $T^{(k)}$ of the Collatz function $T: \mathbb{N} \to \mathbb{N}$ defined in (1).

Conjecture 4. Let $n_0 \in \mathbb{N}, n_0 \geq 1$. Then there exists $k \geq 1$ such that $T^{(k)}(n_0) = 1$.

Here is an equivalent version, as shown below.

**Conjecture 5.** Let $n_0 \in \mathbb{N}$, $n_0 \geq 1$. Then the proportion of even numbers in the sequence of iterates $T^{(k)}(n_0)$ tends to $1/2$ as $k$ tends to infinity.

**Proposition 6.** Conjectures 4 and 5 are equivalent.

**Proof.** If Conjecture 4 holds, then at some point the sequence of iterates $T^{(k)}(n_0)$ collapses to $1, 2, 1, 2, 1, 2, \ldots$, whence Conjecture 5.

Conversely, assume Conjecture 5 holds. Given an integer $n \geq 1$, let $\Omega(n) = \left( n, T(n), T^{(2)}(n), \ldots \right)$ denote the trajectory of $n$ under iteration of $T$. Moreover, given $k \geq 1$, let

$$\Omega_k(n) = \left( n, T(n), T^{(2)}(n), \ldots, T^{(k-1)}(n) \right),$$

and let $k_1$ denote the number of odd integers in $\Omega_k(n)$. Assume for a contradiction that Conjecture 4 fails. Then there is an integer $m \geq 10$ such that $\min \Omega(m) = m$. (Note that $\min \Omega(n) = 1$ for $n \leq 9$.) We claim that for all $k \geq 1$, we have

$$T^{(k)}(m) \leq \frac{(3.1)^{k_1}}{2^k} m.$$  

(2)

The proof is straightforward, by induction on $k$. Indeed, (2) holds for $k = 1$, since $m$ is odd by minimality in $\Omega(m)$ and $T(m) = (3m+1)/2 = (3+1/m)m/2 \leq (3.1)m/2$ since $m \geq 10$. Let now $k \geq 1$ and assume that $T^{(k)}(m) \leq (3.1)^{k_1}/2^k m$. Denote $n = T^{(k)}(m)$. If $n$ is even, then $T^{(k+1)}(m) = T(n) = n/2 \leq (3.1)^{k_1}/2^{k+1} m$, as desired. If $n$ is odd, then

$$T^{(k+1)}(m) = T(n) = (3+1/n)n/2 \leq (3+1/m)n/2 \leq (3.1)n/2$$

since $n \geq m \geq 10$. Hence $T^{(k+1)}(m) \leq (3.1)^{k_1+1}/2^{k+1} m$, as desired. The claim is proved.

Now $(3.1)^{k_1}/2^k \geq 1$ if and only if $k_1/k \geq \ln(2)/\ln(3.1)$, and $\ln(2)/\ln(3.1) > 0.6$. By Conjecture 5, for $k$ large enough, the proportion $k_1/k$ will fall below 0.6. Hence $T^{(k)}(m) \leq (3.1)^{k_1}/2^k m < m$, contradicting the minimality of $m$. This completes the proof of the proposition.

At the time of writing, Conjecture 4 has been verified up to $n_0 \leq 2^{68}$. See [3]. With this bound, the results of [4] and its Table 2 on page 54 imply that, besides the trivial cycle $\{1, 2\}$ under $T$, no other cycle, if any, can have length less than 114,208,327,604. See [1] for a general reference on the conjecture, and [6] for recent strong results about it.

### 3. Links with the Collatz function

We now address the two questions about $\mathcal{L} = \{\langle n \rangle | n \in \mathbb{N}\}$ asked in the Introduction, and show that in both cases, the answer naturally involves the Collatz function $T$.

#### 3.1. Extending admissible words

Here is the first question. Given $w \in \mathcal{L}$, which extensions among $w0, w1, w2$ still belong to $\mathcal{L}$?

**Proposition 7.** Let $w \in \mathcal{L}$, say $w = \langle n \rangle$ for some $n \in \mathbb{N}$. Then:

$$\begin{cases}
w1 \in \mathcal{L} \iff n \equiv 1 \pmod{2}, \text{ and then } w1 = \langle (3n+1)/2 \rangle = \langle T(n) \rangle; \\
w0 \in \mathcal{L} \iff n \equiv 0 \pmod{2} \iff w2 \in \mathcal{L}, \text{ and then } w0 = \langle 3n/2 \rangle \text{ and } w2 = \langle (3n+2)/2 \rangle.
\end{cases}$$

**Proof.** If $\langle n \rangle 1 \in \mathcal{L}$, Proposition 2 implies $1 \equiv n \pmod{2}$ and $w1 = \langle (3n+1)/2 \rangle$. Similarly, if $\langle n \rangle 0 \in \mathcal{L}$ then $0 \equiv n \pmod{2}$ and $w0 = \langle 3n/2 \rangle$. Finally, if $\langle n \rangle 2 \in \mathcal{L}$ then $2 \equiv n \pmod{2}$ and $w2 = \langle (3n+2)/2 \rangle$. The stated equivalences follow.

**Corollary 8.** Let $n \in \mathbb{N}$ be odd. Then $\langle T(n) \rangle = \langle n \rangle 1$.

Proof. Immediate from the above proposition.

Remark 9. The map $n \mapsto n/2$ for $n$ even is straightforward in the base 2 representation of $n$: just remove the last digit, 0. Symmetrically, Corollary 8 shows that the map $n \mapsto (3n+1)/2$ for $n$ odd is straightforward in the base 3/2 representation of $n$: just add 1 as rightmost digit. By any chance, could it happen that considering the map $n \mapsto T(n)$ simultaneously in base 2 and in rational base 3/2 may lead to new insights on the Collatz conjecture?

3.2. Saturated words

Given a number system $\mathcal{B}$ over a finite set of digits, we say that a positive integer $n \geq 1$ is saturated if its representation $\langle n \rangle_{\mathcal{B}}$ in base $\mathcal{B}$ is of length strictly less than that of $\langle m \rangle_{\mathcal{B}}$ for all $m \geq n+1$. Accordingly, we say that $\langle n \rangle_{\mathcal{B}}$ is a saturated word. For instance in base 10, the saturated integers and corresponding words are the $n = 10^{\ell} - 1 = 9 \cdots 9$.

The digits 1,2 of the saturated words in rational base 3/2 turn out to be unpredictable in some sense and closely related to the $3x+1$ problem. Recall that $|w|$ denotes the length of the finite word $w$.

Notation 10. Given $k \geq 1$, we denote by sat($k$) the largest positive integer whose representation in base 3/2 is of length $k$. That is,

$$\text{sat}(k) = \max \left\{ n \in \mathbb{N}, |\langle n \rangle| = k \right\}.$$

Proposition 11. For all $k \geq 1$, $\langle \text{sat}(k) \rangle$ is the unique admissible word of length $k$ with digits in $\{1,2\}$.

Proof. By the odometer as described in Proposition 3, if $\langle n \rangle$ is of length $k$ and contains a 0 digit, then $\langle n+1 \rangle$ is of the same length $k$. This shows that the inequality $|\langle n+1 \rangle| > |\langle n \rangle|$ happens exactly when $\langle n \rangle$ contains no 0 digit except possibly as an irrelevant prefix.

For instance, a look at $\langle n \rangle$ for $1 \leq n \leq 27$ in Table 1 yields sat($k$) and the corresponding word for $k \leq 7$ in Table 2. Observe in Table 2 that $\langle \text{sat}(k-1) \rangle$ is a prefix of $\langle \text{sat}(k) \rangle$. Indeed, this is true for all $k \geq 1$.

Proposition 12. For all $k \geq 2$, we have $\langle \text{sat}(k) \rangle = \langle \text{sat}(k-1) \rangle a_0$ where $a_0 \in \{1,2\}$ and $a_0 \equiv \text{sat}(k-1) \mod 2$.

Proof. Since $\mathcal{L}$ is prefix-closed, it follows from Proposition 11 that the length $k-1$ prefix of $\langle \text{sat}(k) \rangle$ equals $\langle \text{sat}(k-1) \rangle$. Thus $\langle \text{sat}(k) \rangle = \langle \text{sat}(k-1) \rangle a_0$ where $a_0 \in \{1,2\}$, and $a_0 \equiv \text{sat}(k-1) \mod 2$ by Proposition 2.

Table 2. The first seven saturated numbers and words.

| $k$ | sat($k$) | $\langle \text{sat}(k) \rangle$ |
| :--- | :--- | :--- |
| 1 | 1 | 2 |
| 2 | 2 | 21 |
| 3 | 4 | 212 |
| 4 | 7 | 2122 |
| 5 | 11 | 21221 |
| 6 | 17 | 212211 |
| 7 | 26 | 2122111 |

3.3. The function $U$

It turns out that the sequence $\left(\text{sat}(k)\right)_{k \geq 1}$ coincides with the sequence of iterates $U^{(k)}(0)$ of a certain function $U$ closely related to the Collatz function $T$. See Proposition 16 below.

**Notation 13.** Let $U : \mathbb{N} \to \mathbb{N}$ be defined as

$$U(n) = \begin{cases}
(3n + 2)/2 = T(n) + n + 1 & \text{if } n \equiv 0 \pmod{2}, \\
(3n + 1)/2 = T(n) & \text{if } n \equiv 1 \pmod{2}.
\end{cases}$$

**Remark 14.** We have $U(n) \equiv T(n) + n + 1 \pmod{2}$ for all $n \in \mathbb{N}$.

Starting from any $n_0 \in \mathbb{N}$, let us consider the sequence of iterates $U^{(k)}(n_0)$ for $k \geq 1$. The following proposition shows that, for the sequence of corresponding words $\langle U^{(k)}(n_0) \rangle$ in rational base 3/2, each term is a prefix of the next one and the added digit is either 1 or 2.

**Proposition 15.** Let $n \in \mathbb{N}$. Then:

$$\langle U(n) \rangle = \begin{cases}
\langle n \rangle 1 & \text{if } n \equiv 1 \pmod{2}, \\
\langle n \rangle 2 & \text{if } n \equiv 0 \pmod{2}.
\end{cases}$$

**Proof.** Straightforward from Proposition 7.

A particularly interesting sequence of iterates $U^{(k)}(n_0)$ is for $n_0 = 0$.

**Proposition 16.** For all $k \geq 1$, we have $\text{sat}(k) = U^{(k)}(0)$.

**Proof.** For $k = 1$, we have $\text{sat}(1) = 2$ and $U(1) = T(1) = 2$. For $k \geq 2$, we only need show $\text{sat}(k) = U\left(\text{sat}(k - 1)\right)$. Indeed, it follows from Proposition 12 that

$$\text{sat}(k) = \frac{3 \text{ sat}(k - 1) + a_0}{2}$$

where $a_0 \in \{1, 2\}$ and $a_0 \equiv \text{sat}(k - 1) \pmod{2}$. Hence $\text{sat}(k) = U\left(\text{sat}(k - 1)\right)$ by definition of $U$, as desired.

Consequently, the growth factor of the sequence $\text{sat}(k)$ tends to $3/2$.

4. Open questions

We conclude this note with two questions and two conjectures.

**Question 17.** Is the Collatz conjecture equivalent to some behavior of the iteration of the function $U$? For instance, starting with any $n_0 \in \mathbb{N}$, is it true that the proportion of 1’s in $\langle U^{(k)}(n_0) \rangle$ tends to 1/2 as $k$ goes to infinity, as supported by numerical evidence? Note that by Proposition 15, the number of digits “0” remains constant along the trajectory of $n_0$.

More specifically, for $n_0 = 0$, we have $U^{(k)}(0) = \text{sat}(k)$ for all $k \geq 1$ by Proposition 16. Having computed $\text{sat}(k)$ up to $k = 2^{20} = 1,048,576$, we find that the word $w = \langle \text{sat}(2^{20}) \rangle$, of length $k = 2^{20}$, counts exactly 525,067 digits “1” and 523,509 digits “2”. Moreover, for all $1 \leq \ell < 17$, the word $w$ contains all $2^\ell$ words in $\{1, 2\}^{\ell}$ as subwords. See Table 3 for the word $\langle \text{sat}(200) \rangle$, with exactly 100 digits “1”. This numerical evidence leads us to the following conjecture.

**Conjecture 18.** The proportion of digits “1” in the word $\langle \text{sat}(k) \rangle$ tends to 1/2 as $k$ tends to infinity.

Is Conjecture 18 equivalent to the Collatz conjecture? The question arises from the close relationship between the functions $T$ and $U$, Remark 14 and the analogy with Conjecture 5. At any rate, even if not equivalent to Conjecture 5, Conjecture 18 might well be of the same order of difficulty.

In fact, the numerical evidence below Question 17 leads to an even stronger conjecture. Since $\langle \text{sat}(k-1) \rangle$ is a prefix of $\langle \text{sat}(k) \rangle$ for all $k \geq 2$, we may define the limit

$$\langle \text{sat}(\infty) \rangle = \lim_{k \to \infty} \langle \text{sat}(k) \rangle,$$

an infinite word over $\{1,2\}$. Informally, recall that an infinite word $w$ over a finite alphabet $B$ of cardinality $|B| = b$ is said to be normal if for all $\ell \geq 1$, all $b^\ell$ words in $B^\ell$ occur as subwords in $w[n]$, the length $n$ prefix of $w$, with frequency tending to $1/b^\ell$ as $n \to \infty$. Our stronger conjecture runs as follows.

Conjecture 19. The word $\langle \text{sat}(\infty) \rangle$ is normal.

Table 3. The word $\langle \text{sat}(200) \rangle = \langle U^{200}(0) \rangle$.

$$\begin{array}{c}
212211122121122121211221211112212111111212222112212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121212121

References

[1] J. C. Lagarias (ed.), *The ultimate challenge: the 3x + 1 problem*, American Mathematical Society, 2010, pp. xiv+344.

[2] S. Akiyama, C. Frougny and J. Sakarovitch, “Powers of rationals modulo 1 and rational base number systems”, *Isr. J. Math.* **168** (2008), pp. 53–91.

[3] D. Barina, “Convergence verification of the Collatz problem”, *J. Supercomput.* **77** (2021), pp. 2681–2688.

[4] S. Eliahou, “The 3x + 1 problem: new lower bounds on nontrivial cycle lengths”, *Discrete Math.* **118** (1993), no. 1-3, pp. 45–56.

[5] J. F. Morgenbesser, W. Steiner and J. M. Thuswaldner, “Patterns in rational base number systems”, *J. Fourier Anal. Appl.* **19** (2013), no. 2, pp. 225–250.

[6] T. Tao, “Almost all orbits of the Collatz map attain almost bounded values”, *Forum Math. Pi* **10** (2022), article no. E12 (56 pages).
