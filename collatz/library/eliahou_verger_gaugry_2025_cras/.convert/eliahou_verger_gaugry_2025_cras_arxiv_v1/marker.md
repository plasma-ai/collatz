# THE NUMBER SYSTEM IN RATIONAL BASE 3/2 AND THE 3x + 1 PROBLEM

#### SHALOM ELIAHOU AND JEAN-LOUIS VERGER-GAUGRY

Abstract. The representation of numbers in rational base p/q was introduced in 2008 by Akiyama, Frougny and Sakarovitch, with a special focus on the case p/q = 3/2. Unnoticed since then, natural questions related to representations in that specific base turn out to intimately involve the Collatz 3x + 1 function. Our purpose in this note is to expose these links and motivate further research into them.

## 1. Introduction

The representation of numbers in rational base p/q with p, q coprime positive integers was introduced in 2008 in [\[1\]](#page-8-0), with a focus on the case p/q = 3/2 to study Mahler's Z-number problem and the Josephus problem.

Given n ∈ N, its representation in rational base 3/2 is the unique expression of the form

$$n = \sum_{i=0}^{k} \frac{a_i}{2} \left(\frac{3}{2}\right)^i$$

with digits a<sup>i</sup> ∈ {0, 1, 2} for all i ≥ 0 and a<sup>k</sup> 6= 0 if n ≥ 1. We then denote the corresponding word in {0, 1, 2} <sup>∗</sup> by

$$\langle n \rangle = a_k a_{k-1} \cdots a_0.$$

We set h0i = ǫ, the empty word, and we identify any word 0w ∈ {0, 1, 2} <sup>∗</sup> with w.

Denoting L = {hni | n ∈ N} ⊂ {0, 1, 2} ∗ , here are two natural questions about L:

- (1) If w ∈ L, which extensions among w0, w1, w2 still belong to L?
- (2) Given k ≥ 1, what is the lexicographically largest word of length k in L? Equivalently, what is the largest n ∈ N such that hni is of length k?

Apparently unnoticed so far, answers to these questions turn out to intimately involve the Collatz 3x + 1 function, namely T : N → N defined by

(1) 
$$T(n) = \begin{cases} n/2 & \text{if } n \equiv 0 \bmod 2, \\ (3n+1)/2 & \text{if } n \equiv 1 \bmod 2. \end{cases}$$

<span id="page-0-0"></span>2020 *Mathematics Subject Classification.* 11B83, 68R15.

*Key words and phrases.* Collatz conjecture, iteration, numeration, odometer.

The purpose of this note is to expose these links and motivate further research into them. Its contents are as follows. In Section [2,](#page-1-0) we recall basic properties of the numeration system in rational base 3/2, in particular the recursive construction of the word hni in Section [2.1](#page-1-1) and the odometer allowing to construct hn + 1i from hni in Section [2.2.](#page-2-0) We also propose a variant of the Collatz conjecture in Section [2.3.](#page-3-0) In Sections [3.1](#page-4-0) and [3.2,](#page-4-1) we address the above questions (1) and (2), respectively. Section [4](#page-6-0) concludes the note with two questions and two conjectures closely related to the Collatz conjecture and possibly of the same order of difficulty.

# 2. Basics

<span id="page-1-0"></span>Following [\[1\]](#page-8-0), every n ∈ N has a unique expression of the form

$$n = \frac{1}{2} (a_k (3/2)^k + a_{k-1} (3/2)^{k-1} + \dots + a_0)$$

with a<sup>i</sup> ∈ {0, 1, 2} for all i and a<sup>k</sup> 6= 0 if n ≥ 1. Accordingly, we associate to n the word

$$\langle n \rangle = a_k a_{k-1} \cdots a_0 \in \{0, 1, 2\}^*,$$

called the *representation of* n *in rational base* 3/2. We set h0i = ǫ, the empty word, and we identify any word 0w ∈ {0, 1, 2} <sup>∗</sup> with w.

By Lemma 4.1 in [\[5\]](#page-8-1), the length of the word hni is given by |hni| = log3/<sup>2</sup> (n)+O(1).

Definition 2.1. *We say that a word* w ∈ {0, 1, 2} ∗ *is* admissible *if* w = hni *for some* n ∈ N*. We denote by* L ⊂ {0, 1, 2} ∗ *the language of admissible words, i.e.*

$$\mathcal{L} = \{ \langle n \rangle \mid n \in \mathbb{N} \}.$$

As observed in [\[1\]](#page-8-0), *the language* L *is prefix-closed*, i.e. stable under taking prefixes. That is, every prefix w ′ of an admissible word w = w ′w ′′ is itself admissible.

Conversely, given an admissible word w ∈ L, which extensions among w0, w1, w2 remain admissible? The answer involves the Collatz 3x + 1 function. See Proposition [3.1.](#page-4-2)

<span id="page-1-1"></span>2.1. Construction of hni. Given n ∈ N, a recursive construction of hni ∈ {0, 1, 2} ∗ may be described as follows. Set h0i = ǫ, the empty word.

<span id="page-1-2"></span>Proposition 2.2. *Let* n<sup>0</sup> ∈ N \ {0}*. Denote* hn0i = a<sup>k</sup> · · · a<sup>0</sup> *with* a<sup>i</sup> ∈ {0, 1, 2} *for all* i*. Then*

$$\begin{cases} a_0 \equiv 2n_0 \mod 3, \\ \langle n_0 \rangle = \langle n_1 \rangle a_0 \text{ where } n_1 = (2n_0 - a_0)/3. \end{cases}$$

*Moreover, we have* a<sup>0</sup> = 2n<sup>0</sup> − 3n<sup>1</sup> *and* a<sup>0</sup> ≡ n<sup>1</sup> mod 2*.*

*Proof.* As hn0i = a<sup>k</sup> · · · a<sup>0</sup> , we have

$$n_0 = \frac{1}{2} (a_k (3/2)^k + \dots + a_1 (3/2) + a_0)$$
$$= \left( \frac{1}{2} (a_k (3/2)^{k-1} + \dots + a_1) \right) \frac{3}{2} + \frac{a_0}{2}.$$

Hence a<sup>0</sup> ≡ 2n<sup>0</sup> mod 3, and setting n<sup>1</sup> = (2n<sup>0</sup> − a0)/3, we have hn1i = a<sup>k</sup> · · · a1. The claims follow.

<span id="page-2-0"></span>2.2. The odometer. The *odometer* constructs the word hn + 1i from the word hni. It is described as a finite automaton in [\[1\]](#page-8-0). Here is an equivalent description.

Let σ = (2 1 0) be the cyclic permutation 2 7→ 1 7→ 0 7→ 2. For a word u ∈ {0, 1, 2} ∗ , let u <sup>σ</sup> ∈ {0, 1, 2} <sup>∗</sup> denote the word obtained by applying σ to each letter of u. For instance, 12012<sup>σ</sup> = 01201, then identified to 1201.

<span id="page-2-2"></span>Proposition 2.3. *Let* n ∈ N*. If* hni = u0v ∈ {0, 1, 2} <sup>∗</sup> *with* v ∈ {1, 2} ∗ *, then* hn + 1i = u2v σ *.*

Proof. See [1, Section 3.2.3, pp. 66-67]. 
$$\square$$

The rule applies even if u or v is the empty word. In particular, if hni = v ∈ {1, 2} ∗ , then identifying v with 0v, we get hn + 1i = 2v σ . Table [1](#page-2-1) below, listing hni for 1 ≤ n ≤ 27, was constructed by hand using this description of the odometer. The interested reader will effortlessly extend it much farther.

| n | hni   | n  | hni     | n  | hni      |
|---|-------|----|---------|----|----------|
| 1 | 2     | 10 | 21202   | 19 | 2101102  |
| 2 | 21    | 11 | 21221   | 20 | 2101121  |
| 3 | 210   | 12 | 210110  | 21 | 2120010  |
| 4 | 212   | 13 | 210112  | 22 | 2120012  |
| 5 | 2101  | 14 | 212001  | 23 | 2120201  |
| 6 | 2120  | 15 | 212020  | 24 | 2120220  |
| 7 | 2122  | 16 | 212022  | 25 | 2120222  |
| 8 | 21011 | 17 | 212211  | 26 | 2122111  |
| 9 | 21200 | 18 | 2101100 | 27 | 21011000 |

<span id="page-2-1"></span>Table 1. The words hni for 1 ≤ n ≤ 27

<span id="page-3-0"></span>2.3. The Collatz conjecture. Dating back to the 1930's, this conjecture deals with iterates T (k) of the Collatz function T : N → N defined in [\(1\)](#page-0-0).

<span id="page-3-1"></span>Conjecture 2.4. *Let* n<sup>0</sup> ∈ N*,* n<sup>0</sup> ≥ 1*. Then there exists* k ≥ 1 *such that* T (k) (n0) = 1*.*

<span id="page-3-2"></span>Here is an equivalent version, as shown below.

Conjecture 2.5. *Let* n<sup>0</sup> ∈ N*,* n<sup>0</sup> ≥ 1*. Then the proportion of even numbers in the sequence of iterates* T (k) (n0) *tends to* 1/2 *as* k *tends to infinity.*

Proposition 2.6. *Conjectures [2.4](#page-3-1) and [2.5](#page-3-2) are equivalent.*

We thank the anonymous referee for insisting to formally state Proposition 6 and carefully prove it, as opposed to just a remark with informal arguments as in the original version of this article.

*Proof.* If Conjecture [2.4](#page-3-1) holds, then at some point the sequence of iterates T (k) (n0) collapses to 1, 2, 1, 2, 1, 2, . . ., whence Conjecture [2.5.](#page-3-2)

Conversely, assume Conjecture [2.5](#page-3-2) holds. Given an integer n ≥ 1, let Ω(n) = (n, T(n), T(2)(n), . . .) denote the trajectory of n under iteration of T. Moreover, given k ≥ 1, let

<span id="page-3-3"></span>
$$\Omega_k(n) = (n, T(n), T^{(2)}(n), \dots, T^{(k-1)}(n)),$$

and let k<sup>1</sup> denote the number of odd integers in Ωk(n). Assume for a contradiction that Conjecture [2.4](#page-3-1) fails. Then there is an integer m ≥ 10 such that min Ω(m) = m. (Note that min Ω(n) = 1 for n ≤ 9.) We claim that for all k ≥ 1, we have

(2) 
$$T^{(k)}(m) \le \frac{(3.1)^{k_1}}{2^k} m.$$

The proof is straightforward, by induction on k. Indeed, [\(2\)](#page-3-3) holds for k = 1, since m is odd by minimality in Ω(m) and T(m) = (3m + 1)/2 = (3 + 1/m)m/2 ≤ (3.1)m/2 since m ≥ 10. Let now k ≥ 1 and assume that T (k) (m) ≤ (3.1)<sup>k</sup><sup>1</sup>/2 <sup>k</sup>m. Denote n = T (k) (m). If n is even, then T (k+1)(m) = T(n) = n/2 ≤ (3.1)<sup>k</sup><sup>1</sup>/2 <sup>k</sup>+1m, as desired. If n is odd, then

$$T^{(k+1)}(m) = T(n) = (3+1/n)n/2 \le (3+1/m)n/2 \le (3.1)n/2$$

since n ≥ m ≥ 10. Hence T (k+1)(m) ≤ (3.1)<sup>k</sup>1+1/2 <sup>k</sup>+1m, as desired. The claim is proved.

Now (3.1)<sup>k</sup><sup>1</sup>/2 <sup>k</sup> ≥ 1 if and only if k1/k ≥ ln(2)/ ln(3.1), and ln(2)/ ln(3.1) > 0.6. By Conjecture 5, for k large enough, the proportion k1/k will fall below 0.6. Hence T (k) (m) ≤ (3.1)<sup>k</sup><sup>1</sup>/2 <sup>k</sup>m < m, contradicting the minimality of m. This completes the proof of the proposition.

At the time of writing, Conjecture [2.4](#page-3-1) has been verified up to n<sup>0</sup> ≤ 2 <sup>68</sup>. See [\[2\]](#page-8-2). With this bound, the results of [\[3\]](#page-8-3) and its Table 2 on page 54 imply that, besides the trivial cycle {1, 2} under T, no other cycle, if any, can have length less than 114, 208, 327, 604. See [\[4\]](#page-8-4) for a general reference on the conjecture, and [\[6\]](#page-8-5) for recent strong results about it.

## 3. Links with the Collatz function

We now address the two questions about L = {hni | n ∈ N} asked in the Introduction, and show that in both cases, the answer naturally involves the Collatz function T.

<span id="page-4-0"></span>3.1. Extending admissible words. Here is the first question. Given w ∈ L, which extensions among w0, w1, w2 still belong to L?

<span id="page-4-2"></span>Proposition 3.1. Let 
$$w \in \mathcal{L}$$
, say  $w = \langle n \rangle$  for some  $n \in \mathbb{N}$ . Then 
$$\begin{cases} w1 \in \mathcal{L} \iff n \equiv 1 \mod 2, & and then \ w1 = \langle (3n+1)/2 \rangle = \langle T(n) \rangle. \\ w0 \in \mathcal{L} \iff n \equiv 0 \mod 2 \iff w2 \in \mathcal{L}, & and then \ w0 = \langle 3n/2 \rangle & and \ w2 = \langle (3n+2)/2 \rangle. \end{cases}$$
 Proof. If  $\langle n \rangle 1 \in \mathcal{L}$ , Proposition 2.2 implies  $1 \equiv n \mod 2$  and  $w1 = \langle (3n+1)/2 \rangle$ . Similarly, if  $\langle n \rangle 0 \in \mathcal{L}$  then  $0 \equiv n \mod 2$  and  $w0 = \langle 3n/2 \rangle$ . Finally, if  $\langle n \rangle 2 \in \mathcal{L}$  then  $2 \equiv n \mod 2$  and  $w2 = \langle (3n+2)/2 \rangle$ . The stated equivalences follow.

<span id="page-4-3"></span>Corollary 3.2. *Let* n ∈ N *be odd. Then* hT(n)i = hni1*.*

*Proof.* Immediate from the above Proposition.

- Remark 3.3. *The map* n 7→ n/2 *for* n *even is straightforward in the base* 2 *representation of* n*: just remove the last digit,* 0*. Symmetrically, Corollary [3.2](#page-4-3) shows that the map* n 7→ (3n + 1)/2 *for* n *odd is straightforward in the base* 3/2 *representation of* n*: just add* 1 *as rightmost digit. By any chance, could it happen that considering the map* n 7→ T(n) *simultaneously in base* 2 *and in rational base* 3/2 *may lead to new insights on the Collatz conjecture?*
- <span id="page-4-1"></span>3.2. Saturated words. Given a number system B over a finite set of digits, we say that a positive integer n ≥ 1 is *saturated* if its representation hni<sup>B</sup> in base B is of length strictly less than that of hmi<sup>B</sup> for all m ≥ n+ 1. Accordingly, we say that hni<sup>B</sup> is a *saturated word*. For instance in base 10, the saturated integers and corresponding words are the n = 10<sup>ℓ</sup> − 1 = 9 · · · 9.

The digits 1, 2 of the saturated words in rational base 3/2 turn out to be unpredictable in some sense and closely related to the 3x + 1 problem. Recall that |w| denotes the length of the finite word w.

Notation 3.4. *Given* k ≥ 1*, we denote by* sat(k) *the largest positive integer whose representation in base* 3/2 *is of length* k*. That is,*

$$\operatorname{sat}(k) = \max\{n \in \mathbb{N}, |\langle n \rangle| = k\}.$$

<span id="page-5-1"></span>Proposition 3.5. *For all* k ≥ 1*,* hsat(k)i *is the unique admissible word of length* k *with digits in* {1, 2}*.*

*Proof.* By the odometer as described in Proposition [2.3,](#page-2-2) if hni is of length k and contains a 0 digit, then hn+1i is of the same length k. This shows that the inequality |hn + 1i| > |hni| happens exactly when hni contains no 0 digit except possibly as an irrelevant prefix.

For instance, a look at hni for 1 ≤ n ≤ 27 in Table [1](#page-2-1) yields sat(k) and the corresponding word for k ≤ 7 in Table [2](#page-5-0) below.

| k | sat(k) | hsat(k)i |
|---|--------|----------|
| 1 | 1      | 2        |
| 2 | 2      | 21       |
| 3 | 4      | 212      |
| 4 | 7      | 2122     |
| 5 | 11     | 21221    |
| 6 | 17     | 212211   |
| 7 | 26     | 2122111  |

<span id="page-5-0"></span>Table 2. The first seven saturated numbers and words

Observe in Table [2](#page-5-0) that hsat(k − 1)i is a prefix of hsat(k)i. Indeed, this is true for all k ≥ 1.

<span id="page-5-2"></span>Proposition 3.6. *For all* k ≥ 2*, we have* hsat(k)i = hsat(k − 1)ia<sup>0</sup> *where* a<sup>0</sup> ∈ {1, 2} *and* a<sup>0</sup> ≡ sat(k − 1) mod 2*.*

*Proof.* Since L is prefix-closed, it follows from Proposition [3.5](#page-5-1) that the length k − 1 prefix of hsat(k)i equals hsat(k−1)i. Thus hsat(k)i = hsat(k−1)ia<sup>0</sup> where a<sup>0</sup> ∈ {1, 2}, and a<sup>0</sup> ≡ sat(k − 1) mod 2 by Proposition [2.2.](#page-1-2)

3.3. The function U. It turns out that the sequence (sat(k))k≥<sup>1</sup> coincides with the sequence of iterates U (k) (0) of a certain function U closely related to the Collatz function T. See Proposition [3.10](#page-6-1) below.

Notation 3.7. *Let* U : N → N *be defined as*

$$U(n) = \begin{cases} (3n+2)/2 = T(n) + n + 1 & \text{if } n \equiv 0 \bmod 2, \\ (3n+1)/2 = T(n) & \text{if } n \equiv 1 \bmod 2. \end{cases}$$

<span id="page-6-3"></span>Remark 3.8. *We have* U(n) ≡ T(n) + n + 1 mod 2 *for all* n ∈ N*.*

Starting from any n<sup>0</sup> ∈ N, let us consider the sequence of iterates U (k) (n0) for k ≥ 1. The following proposition shows that, for the sequence of corresponding words hU (k) (n0)i in rational base 3/2, *each term is a prefix of the next one and the added digit is either* 1 *or* 2*.*

<span id="page-6-2"></span>Proposition 3.9. *Let* n ∈ N*. Then*

$$\langle U(n) \rangle = \begin{cases} \langle n \rangle 1 & \text{if } n \equiv 1 \mod 2, \\ \langle n \rangle 2 & \text{if } n \equiv 0 \mod 2. \end{cases}$$

*Proof.* Straightforward from Proposition [3.1.](#page-4-2)

<span id="page-6-1"></span>A particularly interesting sequence of iterates U (k) (n0) is for n<sup>0</sup> = 0.

Proposition 3.10. *For all* k ≥ 1*, we have* sat(k) = U (k) (0)*.*

*Proof.* For k = 1, we have sat(1) = 2 and U(1) = T(1) = 2. For k ≥ 2, we only need show sat(k) = U(sat(k − 1)). Indeed, it follows from Proposition [3.6](#page-5-2) that

$$\operatorname{sat}(k) = \frac{3\operatorname{sat}(k-1) + a_0}{2}$$

where a<sup>0</sup> ∈ {1, 2} and a<sup>0</sup> ≡ sat(k − 1) mod 2. Hence sat(k) = U(sat(k − 1)) by definition of U, as desired.

<span id="page-6-0"></span>Consequently, the growth factor of the sequence sat(k) tends to 3/2.

## 4. Open questions

We conclude this note with two questions and two conjectures.

Question 4.1. *Is the Collatz conjecture equivalent to some behavior of the iteration of the function* U*? For instance, starting with any* n<sup>0</sup> ∈ N*, is it true that the proportion of* 1*'s in* hU (k) (n0)i *tends to* 1/2 *as* k *goes to infinity, as supported by numerical evidence? Note that by Proposition [3.9,](#page-6-2) the number of digits "0" remains constant along the trajectory of* n0*.*

 $\frac{212211122121122121122121121211111122121111$ 

<span id="page-7-0"></span>Table 3. The word 
$$\langle \operatorname{sat}(200) \rangle = \langle U^{200}(0) \rangle$$

More specifically, for  $n_0 = 0$ , we have  $U^{(k)}(0) = \operatorname{sat}(k)$  for all  $k \geq 1$  by Proposition 3.10. Having computed  $\operatorname{sat}(k)$  up to  $k = 2^{20} = 1048\,576$ , we find that the word  $w = \langle \operatorname{sat}(2^{20}) \rangle$ , of length  $k = 2^{20}$ , counts exactly 525 067 digits "1" and 523 509 digits "2". Moreover, for all  $1 \leq \ell < 17$ , the word w contains all  $2^{\ell}$  words in  $\{1, 2\}^{\ell}$  as subwords, showing a great degree of randomness of its digits. See Table 3 for the word  $\langle \operatorname{sat}(200) \rangle$ , with exactly 100 digits "1". This numerical evidence leads us to the following conjecture.

<span id="page-7-1"></span>**Conjecture 4.2.** The proportion of digits "1" in the word  $\langle \operatorname{sat}(k) \rangle$  tends to 1/2 as k tends to infinity.

Is Conjecture 4.2 equivalent to the Collatz conjecture? The question arises from the close relationship between the functions T and U, Remark 3.8 and the analogy with Conjecture 2.5. At any rate, even if not equivalent to Conjecture 2.5, Conjecture 4.2 might well be of the same order of difficulty.

In fact, the numerical evidence below Table 3 leads to an even stronger conjecture. Since  $\langle \operatorname{sat}(k-1) \rangle$  is a prefix of  $\langle \operatorname{sat}(k) \rangle$  for all  $k \geq 2$ , we may define the limit

$$\langle \operatorname{sat}(\infty) \rangle = \lim_{k \to \infty} \langle \operatorname{sat}(k) \rangle,$$

an infinite word over  $\{1,2\}$ . Informally, recall that an infinite word w over a finite alphabet  $\mathcal{B}$  of cardinality  $|\mathcal{B}| = b$  is said to be *normal* if for all  $\ell \geq 1$ , all  $b^{\ell}$  words in  $\mathcal{B}^{\ell}$  occur as subwords in w[n], the length n prefix of w, with frequency tending to  $1/b^{\ell}$  as  $n \to \infty$ . Our stronger conjecture runs as follows.

Conjecture 4.3. The word  $\langle \operatorname{sat}(\infty) \rangle$  is normal.

Our second question is about fully understanding the Collatz map T in rational base 3/2.

**Question 4.4.** For n odd, we have seen that  $\langle T(n) \rangle = \langle n \rangle 1$ . For n even, how does one determine  $\langle T(n) \rangle$  from  $\langle n \rangle$ ? Is any answer susceptible to lead to new insights on the Collatz conjecture?

Note that determining the parity of  $n \in \mathbb{N}$  from the digits  $a_i$  of the word  $\langle n \rangle = a_k \cdots a_0 \in \mathcal{L}$  is more cumbersome than in base 2 or 10. Indeed, the following criterion is straightforward but not quite practical for calculations by hand.

**Proposition 4.5.** Let  $n \in \mathbb{N} \setminus \{0\}$  and  $\langle n \rangle = a_k \cdots a_0 \in \mathcal{L}$ . Then

$$n \equiv 0 \bmod 2 \iff \sum_{i=0}^{k} 2^{k-i} 3^i a_i \equiv 0 \bmod 2^{k+2}.$$

*Proof.* We have 
$$n = \frac{1}{2}(\sum_{i=0}^{k}(3/2)^{i}a_{i}) = 2^{-(k+1)}(\sum_{i=0}^{k}2^{k-i}3^{i}a_{i})$$
. Hence  $n \equiv 0 \mod 2 \iff 2^{k+1}n \equiv 0 \mod 2^{k+2} \iff \sum_{i=0}^{k}2^{k-i}3^{i}a_{i} \equiv 0 \mod 2^{k+2}$ .

**Acknowledgment.** We thank the anonymous referee for his/her careful reading and constructive comments.

#### References

- <span id="page-8-0"></span>[1] Shigeki Akiyama, Christiane Frougny, and Jacques Sakarovitch. Powers of rationals modulo 1 and rational base number systems. *Israel J. Math.*, 168:53–91, 2008.
- <span id="page-8-3"></span><span id="page-8-2"></span>[2] David Barina. Convergence verification of the Collatz problem. J. Supercomputing, 77:2681–2688, 2021.
- [3] Shalom Eliahou. The 3x + 1 problem: new lower bounds on nontrivial cycle lengths. Discrete Math., 118(1-3):45-56, 1993.
- <span id="page-8-4"></span>[4] Jeffrey C. Lagarias. The ultimate challenge: the 3x + 1 problem. Amer. Math. Soc., Providence, RI, 2010.
- <span id="page-8-1"></span>[5] Johannes F. Morgenbesser, Wolfgang Steiner, and Jörg M. Thuswaldner. Patterns in rational base number systems. *J. Fourier Anal. Appl.*, 19(2):225–250, 2013.
- <span id="page-8-5"></span>[6] Terence Tao. Almost all orbits of the Collatz map attain almost bounded values. Forum Math. Pi, 10:Paper No. E12, 56, 2022.

#### Authors addresses

• Shalom Eliahou<sup>a,b</sup>,

<sup>a</sup>Univ. Littoral Côte d'Opale, UR 2597 - LMPA - Laboratoire de Mathématiques Pures et Appliquées Joseph Liouville, F-62100 Calais, France <sup>b</sup>CNRS, FR2037, France

eliahou@univ-littoral.fr

• Jean-Louis Verger-Gaugry,

Université-Grenoble-Alpes, Université Savoie Mont Blanc, F-73000 Chambéry, France verger-gaugry.jean-louis@unsechat-math.fr