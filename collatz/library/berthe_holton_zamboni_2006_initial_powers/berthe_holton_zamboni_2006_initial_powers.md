# INITIAL POWERS OF STURMIAN SEQUENCES

VALÉRIE BERTHÉ, CHARLES HOLTON, AND LUCA Q. ZAMBONI

**ABSTRACT.** We investigate powers of prefixes in Sturmian sequences. We obtain an explicit formula for  $\text{ice}(\omega)$ , the initial critical exponent of a Sturmian sequence  $\omega$ , defined as the supremum of all real numbers  $p > 0$  for which there exist arbitrary long prefixes of  $\omega$  of the form  $u^p$ , in terms of its  $S$ -adic representation. This formula is based on Ostrowski's numeration system. We characterize those irrational slopes  $\alpha$  of which there exists a Sturmian sequence  $\omega$  beginning in only finitely many words of the form  $u^{2+\varepsilon}$  for every fixed  $\varepsilon > 0$ , that is for which  $\text{ice}(\omega) = 2$ . In the process we recover the known results for the index (or critical exponent) of a Sturmian sequence.

## 1. INTRODUCTION.

There are a number of recent papers on powers of words occurring in Sturmian sequences (see for instance [1, 2, 3, 8, 9, 19, 18, 29, 34, 40, 43]). Quantities of interest include the supremum of powers of factors of a sequence (the *index* or *critical exponent* of the sequence), and the limit superior of powers of longer and longer factors of the sequence. It is well-known that these numbers are finite if and only if the partial quotients of the continued fraction expansion of the slope of the Sturmian sequence are bounded (see [33]). An explicit formula for the index of a Sturmian sequence was given by Vandeth (see Theorem 16 in [43]) in terms of the partial quotients of its slope.

This paper deals with powers of factors occurring at the beginning of Sturmian sequences, which we call initial powers. The work is motivated in part by a simple observation about the Fibonacci Sturmian shift, the shift space of all Sturmian sequences of slope  $\frac{2}{1+\sqrt{5}}$ . This space is infinite, minimal and uniquely ergodic; one might expect prefix powers to be somewhat uniform. Yet its characteristic sequence begins in no  $\frac{3+\sqrt{5}}{2} \approx 2.62$  power at all, while every sequence outside the shift orbit of the characteristic sequence begins in arbitrarily long words repeated 3 or more times. This example leads us to define the *initial critical exponent* of a sequence  $\omega$  over a finite alphabet, denoted  $\text{ice}(\omega)$ , as the supremum of all real numbers  $p > 0$  for which there exist arbitrarily long prefixes  $u$  of  $\omega$  such that  $u^p$  is also a prefix of  $\omega$ . We obtain an explicit formula for the initial critical exponent of a Sturmian sequence, in terms of a particular  $S$ -adic expansion. For characteristic Sturmian sequences, our formula for  $\text{ice}$  has probably been known since [36], though Hedlund and Morse did not address this question specifically. One can also obtain the formula for  $\text{ice}$  of a characteristic sequence using Cassaigne's formula for the recurrence quotient in [14]. See also [9, 45].

Every Sturmian sequence  $\omega$  on the alphabet  $\{0, 1\}$  admits a unique  $S$ -adic representation as an infinite composition of the form

$$\omega = T^{c_1} \circ \tau_0^{a_1} \circ T^{c_2} \circ \tau_1^{a_2} \circ T^{c_3} \circ \tau_0^{a_3} \circ T^{c_4} \circ \tau_1^{a_4} \circ \dots,$$

---

1991 *Mathematics Subject Classification.* Primary 37B10; Secondary 37A25,11J70,68R15.

The second author was partially supported by NSF grant DMS-0091946.

The third author was partially supported by NSF grant INT-9726708.

where  $T$  denotes the one-sided shift map,  $\tau_0$  and  $\tau_1$  are the morphisms on  $\{0, 1\}^*$  defined by

$$\tau_0(0) = 0 \quad \tau_1(0) = 10,$$

$$\tau_0(1) = 01 \quad \tau_1(1) = 1,$$

 $a_k \geq c_k \geq 0$  for all  $k$ ,  $a_k \geq 1$  for  $k \geq 2$ , and if  $c_k = a_k$  then  $c_{k-1} = 0$ . The sequence  $(a_k)_{k \geq 1}$  turns out to be the sequence of partial quotients of the slope (defined as the density of the symbol 1), while  $(c_k)_{k \geq 1}$  is the sequence of digits in the arithmetic *Ostrowski expansion* of the intercept of the Sturmian sequence (see for instance [20, 21, 30, 31, 28, 37, 41, 42] and the references in [10]). From this point of view, the *characteristic* (or *standard*) Sturmian sequence of a particular slope is the one having  $c_k = 0$  for all  $k$ . This expansion of  $\omega$  is just one of many possible expansions as an infinite composition of morphisms (see work of Arnoux [39], Arnoux-Fisher [4], Arnoux-Ferenczi-Hubert [6]). In each case these expansions are intimately linked to the Ostrowski numeration system.

In [3] it is shown that each Sturmian sequence begins in infinitely many squares (see also [19]), and hence  $\text{ice}(\omega) \geq 2$  for all Sturmian sequences  $\omega$ . We show that the value 2 is attainable, and give the following characterization of those slopes for which there is a Sturmian sequence with initial critical exponent equal to 2 :

**Theorem 1.1.** *Let  $\alpha = [0; a_1, a_2, a_3, \dots]$  be an irrational number and let  $X_\alpha$  be the set of all Sturmian sequences of slope  $\alpha$ . Then there is a Sturmian sequence  $\omega \in X_\alpha$  with  $\text{ice}(\omega) = 2$  if and only if for each pair of positive integers  $(s, t)$  with  $s > 1$  there are only finitely many indices  $k$  for which  $(a_k, a_{k+1}) = (s, t)$  or  $(a_k, a_{k+1}, a_{k+2}) = (1, 1, t)$ .*

We also show how to explicitly construct a Sturmian sequence  $\omega \in X_\alpha$  with  $\text{ice}(\omega) = 2$  in case one exists.

Write  $\text{ind}^*(\omega)$  for the limit superior of powers of longer and longer words appearing in a sequence  $\omega$ . We prove the following relation between  $\text{ice}$  and  $\text{ind}^*$  for characteristic Sturmian sequences:

**Theorem 1.2.** *Let  $\omega$  be the characteristic Sturmian sequence of slope  $\alpha$ . Then*

$$\text{ind}^*(\alpha) = 1 + \text{ice}(\omega).$$

The paper is organized as follows. After first recalling some basic facts on Sturmian sequences and on  $\text{ice}$ , we introduce in Section 2 two  $S$ -adic representations of Sturmian sequences (additive and multiplicative versions) based on Ostrowski's numeration system, and conclude the section with a characterization of primitive substitutive Sturmian sequences. We derive an explicit formula for the  $\text{ice}$  of a Sturmian sequence in Section 3. We study general properties of  $\text{ice}$  in Section 4; special attention is given to the Fibonacci shift in Section 4.4. We end with a proof of Theorem 1.1 in Section 5.

## 2. PRELIMINARIES.

**2.1. Definitions and notation.** Throughout the paper,  $\alpha$  denotes an irrational number in  $(0, 1)$ . Consider two two-interval exchange transformations,  $R_\alpha : [-\alpha, 1 - \alpha] \rightarrow [-\alpha, 1 - \alpha]$  and  $\tilde{R}_\alpha : (-\alpha, 1 - \alpha] \rightarrow (-\alpha, 1 - \alpha]$ , defined by

$$R_\alpha(z) = \begin{cases} z + \alpha & \text{if } z \in [-\alpha, 1 - 2\alpha] \\ z + \alpha - 1 & \text{if } z \in [1 - 2\alpha, 1 - \alpha] \end{cases}$$

and

$$\tilde{R}_\alpha(z) = \begin{cases} z + \alpha & \text{if } z \in (-\alpha, 1 - 2\alpha] \\ z + \alpha - 1 & \text{if } z \in (1 - 2\alpha, 1 - \alpha]. \end{cases}$$

Both can be considered as rotations of angle  $2\pi\alpha$ , since these are conjugate, after identification of points  $-\alpha$  and  $1 - \alpha$ , to a circle rotation. A Sturmian sequence  $\omega \in \{0, 1\}^{\mathbb{N}}$  of *slope*  $\alpha$  is simply the forward itinerary (with respect to the natural partition) of a point  $x \in [-\alpha, 1 - \alpha]$  (called the *intercept* of  $\omega$ ) under the action of one of these transformations, i.e., either

$$\forall k \in \mathbb{N} (\omega_k = 0 \iff R_\alpha^k(x) \in [-\alpha, 1 - 2\alpha])$$

or

$$\forall k \in \mathbb{N} (\omega_k = 0 \iff \tilde{R}_\alpha^k(x) \in (-\alpha, 1 - 2\alpha]).$$

It is clear from this interpretation that the slope of a Sturmian sequence is the density of the symbol 1.

**Notation.** In all that follows, the *coding of the orbit of the point  $y$  with respect to the partition  $(I, J)$  under the action of the two-interval exchange  $E$*  means the sequence  $v \in \{0, 1\}^{\mathbb{N}}$  defined by

$$\forall k \in \mathbb{N} (v_k = 0 \iff E^k(y) \in I).$$

A *factor* of a sequence  $\omega$  is a finite subsequence of the form  $\omega[i, j) := \omega_i \omega_{i+1} \dots \omega_{j-1}$ , i.e., a finite *word* that appears in  $\omega$ . The *complexity function*  $p : \mathbb{N} \rightarrow \mathbb{N}$  for a sequence  $\omega$  is given by

$$p(n) = \text{the number of distinct factors of } \omega \text{ of length } n.$$

Sturmian sequences are exactly those one-sided infinite sequences with complexity  $p(n) = n + 1$  for every  $n$  (see [36, 15]). Write  $X_\alpha$  for the set of all Sturmian sequences of slope  $\alpha$ , and denote by  $T$  the shift map on sequences, i.e.,  $(T(\omega))_i = \omega_{i+1}$ . Then  $X_\alpha$  is a compact,  $T$ -invariant subset of  $\{0, 1\}^{\mathbb{N}}$  and the restriction of  $T$  to  $X_\alpha$  (we shall abuse notation and call it  $T$  also) gives us an infinite, minimal, uniquely ergodic (one-sided) shift space. Recall that a map on a topological space is *minimal* if the only closed non-empty invariant subset is the whole space, and is *uniquely ergodic* if there exists a unique invariant Borel probability measure on the space. The characteristic sequence of slope  $\alpha$  is the unique *left-special* sequence in  $X_\alpha$ , i.e., the sequence having more than one  $T$ -preimage in  $X_\alpha$ ; this is the sequence with intercept 0 (it is the same for  $R_\alpha$  and  $\tilde{R}_\alpha$ ) and its two shift preimages code respectively the orbits of  $-\alpha$  under  $R_\alpha$  and  $1 - \alpha$  under  $\tilde{R}_\alpha$ . For more details on Sturmian sequences, see [32, 39].

We shall use in Section 2.3 and 2.4 the notion of induction of a rotation. The *induced transformation* of the rotation  $R_\alpha$  (or similarly of  $\tilde{R}_\alpha$ ) on a subinterval  $I$  of  $[-\alpha, 1 - \alpha]$  is defined as follows. For  $x \in I$ , we call *the first return time* of  $x$  in  $I$  and denote by  $n_I(x)$  the smallest integer  $m > 0$  such that  $R_\alpha^m(x) \in I$  ( $m$  is finite since  $\alpha$  is irrational). The induced transformation of  $R_\alpha$  on  $I$  is the map  $x \mapsto R_\alpha^{n_I(x)}(x)$  on  $I$ .

A sequence is called *recurrent* if each of its factors appears infinitely many times, and *uniformly recurrent* if each of its factor appears with bounded gaps. If a shift space is minimal, then any of its sequences is uniformly recurrent, and any shift space generated by a uniformly recurrent sequence, as the closure of the orbit of this sequence under the action of the shift, is minimal. A shift space  $(X, T)$  is said to be *linearly recurrent* if there exists a constant  $K$  such that, for each  $n \in \mathbb{N}$ , every factor of length  $n$  of a sequence of  $X$  appears

in every factor of length  $nK$ . If a shift space  $(X, T)$  is linearly recurrent, then it is minimal, and it has *sublinear complexity*, that is, there exists  $C > 0$  such that, for all  $n \in \mathbb{N}$ , there are at most  $Cn$  different factors of length  $n$  in sequences of  $X$ . For more details on these notions, see for instance [39] and [23].

If  $i \in \{0, 1\}$  we denote by  $\bar{i}$  the other symbol in  $\{0, 1\}$ . Thus  $\bar{i} = 1 - i$ ,  $\tau_i(i) = i$ , and  $\tau_i(\bar{i}) = i\bar{i}$ . Throughout the paper we write  $\theta$  for the golden mean,  $(1 + \sqrt{5})/2$ . We use Greek letters  $\omega$  and  $v$  for infinite sequences, and Roman letters  $u, v, w$  for finite words. The length of a word  $w$  over the alphabet  $\{0, 1\}$  is denoted by  $|w|$ . We write  $\mathbb{N}$  for the set of nonnegative integers ( $0 \in \mathbb{N}$ ) and  $\mathbb{N}^*$  for the set of positive integers.

**2.2. Initial critical exponent.** Positive integer powers of a finite word  $w$  are defined by

$$w^1 = w \quad \text{and} \quad w^n = w^{n-1}w \text{ for } n > 1.$$

We define  $w^0$  to be the empty word, i.e., the unique word of length 0, and for arbitrary  $p \geq 0$ , the  $p$ th power of  $w$  is given by

$$w^p = w^{\lfloor p \rfloor} u$$

where  $u$  is the prefix of  $w$  of length  $\lceil (p - \lfloor p \rfloor) |w| \rceil$ . Thus,  $w^p$  has length  $\lceil p|w| \rceil$ . A word is called *primitive* if it is not an integer power of some shorter word. The *power* of a word  $w$  in a sequence  $\omega$  is the largest  $p$  (possibly  $\infty$ ) so that  $w^p$  is a factor of  $\omega$ . The *prefix power* of a word  $w$  in a sequence  $\omega$  is the largest  $p$  (possibly  $\infty$ ) so that  $w^p$  is a prefix of  $\omega$ . We define *the initial critical exponent* of  $\omega$ , denoted by  $\text{ice}(\omega)$ , as the limit superior of the prefix powers of the words  $\omega[0, n)$  in  $\omega$ . We similarly define  $\text{ind}^*(\omega)$  for a sequence  $\omega$  as the limit superior as  $n$  tends to  $\infty$  of the largest powers of the factors of length  $n$  appearing in  $\omega$ . For a minimal shift space  $X$ , we write  $\text{ind}^*(X)$  for the common value of  $\text{ind}^*$  on sequences of  $X$ . Let us prove some properties of ice and  $\text{ind}^*$ .

**Proposition 2.1.** *Let  $(X, T)$  be a (one-sided) shift space. Then*

1. (1) *For any  $\omega \in X$  one has  $\text{ice}(\omega) \leq \text{ice}(T\omega)$ , and if the inequality is strict then  $T\omega$  is the shift image of at least two different members of  $X$ , i.e.,  $\omega$  is a left-special element of  $X$ .*
2. (2) *If  $(X, T)$  is minimal then  $\max_{\omega \in X} \text{ice}(\omega) = \text{ind}^*(X)$ .*
3. (3) *If  $X$  is infinite and minimal then some  $\omega \in X$  has  $\text{ice}(\omega) \leq 1 + \theta = (3 + \sqrt{5})/2$ .*
4. (4) *If  $(X, T)$  is minimal with sublinear complexity then ice is shift invariant off of the union of a finite set of orbits; hence ice is almost everywhere constant with respect to any ergodic Borel measure.*
5. (5) *If  $(X, T)$  is linearly recurrent then ice is almost everywhere equal to  $\text{ind}^*(X)$  with respect to any finite invariant Borel measure.*

*Proof.* Let  $\omega \in X$ . If  $w$  is a prefix of  $\omega$  with prefix power  $p$  then the *first right conjugate* of  $w$ , i.e., the word  $v$  obtained from  $w$  by moving the first letter to the end, is a prefix of  $T\omega$  with prefix power  $p - \frac{1}{|w|}$ . The inequality in (1) follows by taking limits as  $|w|$  tends to infinity.

Now suppose the inequality in (1) is strict. Then  $\text{ice}(T\omega) > 1$ . Let  $v_k$  be an increasing sequence of prefixes of  $T\omega$  whose corresponding prefix powers  $q_k$  converge to  $\text{ice}(T\omega)$ . Let  $a$  be the first letter of  $\omega$  and let  $b$  be a common last letter for infinitely many of the  $v_k$ . By passing to a subsequence we may assume that  $q_k > 1$  and  $v_k$  ends in  $b$  for all  $k$ . Note that

 $a \neq b$ , since otherwise, for all  $k$ , the first left conjugate of  $v_k$  is a prefix of  $\omega$  with prefix power  $q_k + \frac{1}{|v_k|}$  and we obtain a contradiction:

$$\lim_{k \rightarrow \infty} q_k + \frac{1}{|v_k|} \leq \text{ice}(\omega) < \text{ice}(T\omega) = \lim_{k \rightarrow \infty} q_k.$$

For each  $k$ ,  $T\omega$  begins in  $v_k v_k^{q_k-1}$  and  $\omega$  begins in  $av_k^{q_k}$ , hence  $av_k^{q_k-1}$  and  $bv_k^{q_k-1}$  are both factors of sequences of  $X$ . But  $|v_k^{q_k-1}| \rightarrow \infty$  and each  $v_k^{q_k-1}$  is a prefix of  $T\omega$ , hence  $aT\omega$  and  $bT\omega$  both belong to  $X$ .

To prove (2) we need the following:

(2') For every  $p \in (0, \text{ind}^*(X))$ , every word which appears in sequences of  $X$  is a prefix of some word whose  $p$ th power appears in sequences of  $X$ .

Proof of (2'). By minimality, if  $w$  appears in sequences of  $X$  then it appears in bounded gaps, i.e., there exists  $N = N(w)$  such that for all  $\omega$  in  $X$ , at least one of  $\omega, T\omega, \dots, T^{N(w)-1}\omega$  begins in  $w$ . Choose  $\eta > 0$  such that  $p + \eta < \text{ind}^*(X)$ , and let  $v$  be a word of length at least  $N/\eta$  such that  $v^{p+\eta}$  appears in sequences of  $X$ . Then one of the first  $N-1$  right conjugates of  $v$  has  $w$  as a prefix and appears to power  $p$  in sequences of  $X$ .

Proof of (2). By (2') we can find a sequence  $w_k$  of words which appear in sequences of  $X$ , such that, for each  $k$ ,  $w_k^{p_k}$  is a prefix of  $w_{k+1}$ , where  $p_k \geq 1$  and  $p_k \rightarrow \text{ind}^*(X)$  and  $|w_k| \rightarrow \infty$  as  $k \rightarrow \infty$ . There is a unique  $\omega \in X$  having each  $w_k$  as a prefix, and the construction guarantees  $\text{ice}(\omega) \geq \text{ind}^*(X)$ . We always have  $\text{ice} \leq \text{ind}^*(X)$ , of course.

Part (3) follows from [35].

To prove (4), we use Cassaigne's result from [13]: The first difference of the complexity function is bounded if complexity is sublinear. Let  $C > 0$  be an upper bound for the first difference of the complexity. By minimality, every word  $w$  in  $X$  of length  $n$  has at least one left extension, that is, a word  $aw$  occurring in  $X$  for some letter  $a$ ; hence there can be no more than  $C$  words of length  $n$  which have two or more left extensions and the set of sequences  $\omega$  in  $X$  that have more than one shift preimage has at most  $C$  elements.

Assertion (5) holds trivially if  $X$  consists of a single periodic orbit, so let us assume that  $X$  is an infinite set. Then  $(X, T)$  is minimal and has sublinear complexity, and  $\text{ind}^*(X) < \infty$ . Let  $\mu$  be a (nonzero) finite invariant Borel measure for  $(X, T)$ . Suppose, for a contradiction, that  $\mu\{\omega \in X : \text{ice}(\omega) < \text{ind}^*(X)\} > 0$ . For some  $\varepsilon > 0$  we must have  $\mu\{\omega \in X : \text{ice}(\omega) < \text{ind}^*(X) - \varepsilon\} > 0$ . Fix such an  $\varepsilon$ , and set  $E = \{\omega \in X : \text{ice}(\omega) < \text{ind}^*(X) - \varepsilon\}$ . Let  $\nu$  be the Borel probability measure defined by  $\nu(B) = \frac{\mu(E \cap B)}{\mu E}$ . As in the proof of part (4),  $\text{ice}$  is invariant off a finite set of orbits. Thus,  $\mu(T^{-1}E \setminus E) = 0$ , and  $\nu$  is an invariant measure. Choose a subsequence  $(n_k)_{k \geq 0}$  of the positive integers such that the sequence of maximal powers  $p_k$  of words of length  $n_k$  converges to  $\text{ind}^*(X)$ . Linear recurrence implies that the  $p_k$  are bounded and the  $\nu$ -measure of the set of sequences beginning in a word of length  $n_k$  to power at least  $p_k - \varepsilon$  is bounded away from 0 (see for instance [23]). But then we must have  $\nu\{\omega \in X : \text{ice}(\omega) \geq \text{ind}^*(X) - \varepsilon\} > 0$ , a contradiction.  $\square$ 

The focus of this paper is on the values of  $\text{ice}$  on the set  $X_\alpha$  of all Sturmian sequences of some fixed irrational slope  $\alpha$ . It follows from known results (see for instance [43]) that

$$\text{ind}^*(\alpha) := \text{ind}^*(X_\alpha) = 2 + \limsup_{k \rightarrow \infty} [a_k; a_{k-1}, \dots, a_1],$$

where  $[a_k; a_{k-1}, \dots, a_1]$  denotes the continued fraction of  $a_k, a_{k-1}, \dots, a_1$ . This implies in particular that any Sturmian sequence contains cubes (see also [9]) and that a Sturmian

sequence has finite index if and only if its slope has bounded partial quotients (this last result is in [34]). See [14] for a study of the topological structure of the set of values taken by the index. Recall that  $X_\alpha$  is uniquely ergodic.

**Lemma 2.2.** *The almost everywhere value of ice on  $X_\alpha$  is  $\text{ind}^*(\alpha)$ .*

*Proof.* Suppose first that  $\text{ind}^*(\alpha) = \infty$ . Let  $p > 2$  and  $N \geq 3$ . There is a primitive word  $u$  of length at least  $N$  and a power  $p' \geq Np + 1$  such that  $u^{p'}$  appears in  $X_\alpha$  and the exponent  $p'$  is maximal for words having the same length as  $u$ .

We claim that  $u^{p'-1}$  is *left special*, i.e., both  $0u^{p'-1}$  and  $1u^{p'-1}$  appear in  $X_\alpha$ . To see this, let  $a$  be the last letter of  $u$ . Since  $au^{p'}$  is the same as the first left conjugate of  $u$  to power  $p' + \frac{1}{|u|}$ , maximality of  $p'$  implies that this word does not appear in  $X_\alpha$ . One of the symbols  $b \in \{0, 1\}$  is such that  $bu^{p'}$  appears in  $X_\alpha$ , and we have just shown that  $b \neq a$ . Thus  $au^{p'-1}$  and  $bu^{p'-1}$  both appear in  $X_\alpha$ , the former as a suffix of  $u^{p'}$  and the latter as a prefix of  $bu^{p'}$ .

A *return word* to a factor  $h$  in a sequence  $\omega$  is a factor  $\omega[i, j)$ , where  $h$  occurs in  $\omega$  starting at the  $i$ th and  $j$ th places and nowhere between. Sturmian sequences have the following properties (see for instance [44]):

- - there is exactly one left special factor of each length;
- - every factor has exactly two return words;
- - the sum of the lengths of the return words to a factor  $v$  is at least  $|v| + 1$ ; and
- - the length of a return word to a left special factor  $v$  is bounded above by  $|v| + 1$ .

We know that  $u$  is a return word for  $u^{p'-1}$  because  $u$  is primitive and  $p' > 3$ . The other return word to  $u^{p'-1}$  must be a prefix of  $u^{p'-1}0$  or  $u^{p'-1}1$  of length at least  $(p' - 2)|u| + 1$ . This implies that the set of points of  $X_\alpha$  beginning in a suffix of  $u^{p'-1}$  of length at least  $(p' - 1)|u|/N$  has measure at least

$$\frac{\left\lceil \frac{(N-1)(p'-1)|u|}{N} \right\rceil}{(p' - 2)|u| + 1} \geq \frac{N-1}{N}$$

and such points begin in a word of length  $|u|$  to power  $p$ . The result follows easily from this.

In case  $\text{ind}^*(\alpha) < \infty$ , the partial quotients of  $\alpha$  are bounded and  $X_\alpha$  is linearly recurrent following [23]. Part (5) of Proposition 2.1 applies directly.  $\square$ 

Using this lemma and the formula for  $\text{ind}^*(\alpha)$  above, we see that the a.e. value of ice on  $X_\alpha$  is greater than 4 unless the partial quotients  $a_k$  are eventually 1. Lebesgue almost every slope  $\alpha \in (0, 1)$  has unbounded partial quotients, and thus, for Lebesgue a.e.  $\alpha$ , ice is a.e. infinite on  $X_\alpha$ .

**2.3. An additive  $S$ -adic representation.** Let  $\omega \in \{0, 1\}^{\mathbb{N}}$  be a Sturmian sequence of slope  $\alpha$ . Exactly one of the words  $ii$  ( $i \in \{0, 1\}$ ) is a factor of  $\omega$  and there is a unique sequence  $\omega'$  such that  $\omega = T^b(\tau_i(\omega'))$ , where  $b = 0$  if  $\omega$  begins in  $i$  and  $b = 1$  otherwise. The map  $\omega \mapsto \omega'$  on  $X_\alpha$  is really just induction on the longer of the two intervals in the associated two-interval exchange. Specifically, suppose  $\omega$  codes the orbit of a point  $x$ ; if  $x$  is in the longer interval then  $\omega'$  codes the orbit of  $x$  in the induced interval exchange, and if  $x$  is in the other (shorter) interval then  $\omega'$  codes the orbit of the preimage of  $x$  (which is in the longer interval) in the induced interval exchange. With this interpretation it is clear that  $\omega'$  is also Sturmian. Thus we may iterate this “desubstitution” process to obtain our *additive  $S$ -adic expansion*:

**Proposition 2.3.** *Let  $\omega$  be a Sturmian sequence. There exist a sequence of Sturmian sequences  $(\omega^{(n)})_{n \geq 1}$  and two sequences  $(b_n)_{n \geq 1}, (i_n)_{n \geq 1}$  with values in  $\{0, 1\}$  such that*

1. (1)  $\omega = T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(\omega^{(n)})$  for each  $n$ ,
2. (2)  $(i_n)$  is not eventually constant,
3. (3) if  $i_n = i_{n+1}$  and  $b_{n+1} = 0$  then  $b_n = 0$ ,
4. (4) if  $i_n \neq i_{n+1}$  then  $b_n$  and  $b_{n+1}$  are not both 1.

*Proof.* The induction process described above gives us the three sequences satisfying assertion (1). If  $(i_n)_{n \geq 1}$  were eventually constant, say  $i_n = i$  for all  $n \geq N$ , then  $\omega$  would contain arbitrary powers of  $\tau_{i_1} \circ \dots \circ \tau_{i_N}(i)$ , which is impossible since  $\omega$  is Sturmian.

Assertions (3) and (4) are easily deduced from the facts that  $\omega_0^{(n)}$  is the first letter of  $T^{b_{n+1}} \circ \tau_{i_{n+1}}$ , i.e.,

$$\omega_0^{(n)} = \begin{cases} i_{n+1} & \text{if } b_{n+1} = 0, \\ \bar{i}_{n+1} & \text{if } b_{n+1} = 1, \end{cases}$$

and

$$b_n = 1 \implies \omega_0^{(n)} = \bar{i}_n.$$

□

It is helpful to think of  $T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}$  as a composition of “inflations” (the  $\tau_{i_m}$ ) and “cuts” (the  $T^{b_m}$ ) where the amount cut after applying  $\tau_{i_m}$  to  $\omega^{(m)}$  is less than the inflated image of the first letter of  $\omega^{(m)}$ , i.e.,  $b_m < |\tau_{i_m}(\omega_0^{(m)})|$ . Extending this notion of  $T$  as the map which cuts off the first letter of a sequence, we shall abuse notation slightly and write  $Tw$  for the suffix of a word  $w$  obtained by deleting the first letter. Let us note that, by definition,  $|T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(\omega_0^{(n)})| \geq 1$  for all  $n$ , hence

$$T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(\omega^{(n)}) = T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(\omega_0^{(n)}) \star \tau_{i_1} \circ \dots \circ \tau_{i_n}(\omega_k^{(n)})_{k \geq 1},$$

where, for clarity, we have written  $\star$  for concatenation. It is possible that

$$|T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(\omega_0^{(n)})| = 1 \text{ for all } n.$$

This happens, for example, when  $i_n = b_n = n \bmod 2$  for all  $n$ .

The following useful lemma can be proved by straightforward induction.

**Lemma 2.4.** *If  $v$  and  $v'$  are sequences in  $\{0, 1\}$  beginning in different letters and  $\tau$  is any composition of the  $\tau_i$  then the longest common prefix of  $\tau(v)$  and  $\tau(v')$  has length  $|\tau(01)| - 2$ .*

We next show that what we have is indeed an additive  $S$ -adic expansion in the sense of [23, 25]. The important thing is that the sequences  $(i_n)_{n \geq 1}$  and  $(b_n)_{n \geq 1}$  entirely determine  $\omega$  – we do not need to keep track of the  $\omega^{(n)}$ .

**Proposition 2.5.** *Every pair of sequences  $(i_n)_{n \geq 1}, (b_n)_{n \geq 1}$  with values in  $\{0, 1\}$  satisfying (2)–(4) of Proposition 2.3 is the additive  $S$ -adic expansion of a unique Sturmian sequence.*

*Proof.* Suppose  $(i_n), (b_n)$  satisfy (2)–(4) of Proposition 2.3. If  $v, v' \in \{0, 1\}^{\mathbb{N}}$  then it follows from Lemma 2.4 and the previous remarks on cuts and inflations that  $T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(v)$  and  $T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(v')$  have a common prefix of length at least  $|\tau_{i_1} \circ \tau_{i_2} \circ \dots \circ \tau_{i_n}(i_n)| - 1$ , which tends to infinity as  $n$  tends to infinity. Thus  $\bigcap_{n=1}^{\infty} T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(\{0, 1\}^{\mathbb{N}})$ 

consists of a single point,  $\omega$ . We claim that  $\omega$  is Sturmian. Indeed, if  $v$  is any Sturmian sequence then

$$\omega = \lim_{n \rightarrow \infty} T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_n} \circ \tau_{i_n}(v).$$

The morphisms  $\tau_0$  and  $\tau_1$  are Sturmian (i.e., they take Sturmian sequences to Sturmian sequences, see [32]) and the complexity of a limit is less than or equal to the limit of the complexities, hence  $\omega$  has complexity  $p(n) \leq n + 1$  and is therefore either Sturmian or eventually periodic. It follows from the fact that  $(i_n)_{n \geq 1}$  is not eventually constant that  $\omega$  is not eventually periodic, so  $p(n) \geq n + 1$  and  $\omega$  is Sturmian. One checks by induction that  $\omega$  has  $(i_n)_{n \geq 1}, (b_n)_{n \geq 1}$  as its  $S$ -adic expansion.  $\square$ 

Such an expansion will be called the *additive Ostrowski  $S$ -adic expansion* associated with the sequence  $\omega$ . We will see below that Ostrowski expansions in the sense of [37] appear in a natural way when one considers a multiplicative version of these expansions.

**2.4. A multiplicative  $S$ -adic expansion.** A more compact version of the additive  $S$ -adic representation is desirable. As a sequence in  $\{0, 1\}$  we can write

$$i_1 i_2 \dots = 0^{a_1} 1^{a_2} 0^{a_3} 1^{a_4} \dots$$

with  $a_i \geq 1$  for  $i \geq 2$ . Let  $s_k = \sum_{j=1}^k a_j$  and  $c_k = \sum_{n=s_{k-1}+1}^{s_k} b_n$ . For all  $n \geq 1$  we have  $0 \leq c_n \leq a_n$  and if  $c_{n+1} = a_{n+1}$  then  $c_n = 0$ . We also have

$$b_1 b_2 \dots = 0^{a_1-c_1} 1^{c_1} 0^{a_2-c_2} 1^{c_2} \dots,$$

and for  $k > 0$ 

$$\omega = \tau_0^{a_1-c_1} \circ (T \circ \tau_0)^{c_1} \circ \tau_1^{a_2-c_2} \circ (T \circ \tau_1)^{c_2} \circ \dots \circ \tau_{k-1 \bmod 2}^{a_k-c_k} \circ (T \circ \tau_{k-1 \bmod 2})^{c_k} (\omega^{(s_k)}).$$

To avoid cumbersome notation we shall henceforth write  $\tau_n$  for  $\tau_{n \bmod 2}$ . We can further simplify to obtain

$$\omega = T^{c_1} \tau_0^{a_1} \circ T^{c_2} \tau_1^{a_2} \circ T^{c_3} \tau_0^{a_3} \circ \dots \circ T^{c_k} \tau_{k-1}^{a_k} (\omega^{(s_k)}).$$

Let  $\alpha = [0; a_1 + 1, a_2, a_3, \dots]$ . Set

$$\begin{aligned} p_0 &= 0 & q_0 &= 1 \\ p_1 &= 1 & q_1 &= a_1 + 1 \end{aligned}$$

and for  $k \geq 2$ ,

$$p_k = a_k p_{k-1} + p_{k-2} \quad q_k = a_k q_{k-1} + q_{k-2}.$$

Set  $\delta_{-1} = 1 - \alpha$ , and for  $k \geq 0$  put  $\delta_k = |q_k \alpha - p_k| = (-1)^k (q_k \alpha - p_k)$ . One has

$$\forall k \in \mathbb{N}, \delta_{k-1} = a_{k+1} \delta_k + \delta_{k+1}.$$

The *continued fraction convergents* of  $\alpha$  are the rational numbers  $p_k/q_k$ , which, as the name suggests, converge to  $\alpha$ . The convergents are, in a sense, the best possible rational approximations to  $\alpha$ . The following lemma can be proved by straightforward induction.

**Lemma 2.6.** Write  $|w|_j$  for the number of occurrences of the letter  $j$  in word  $w$ . Then for  $i \in \{0, 1\}$ 

$$(|\tau_0^{a_1} \circ \dots \circ \tau_{k-1}^{a_k}(i)|_0, |\tau_0^{a_1} \circ \dots \circ \tau_{k-1}^{a_k}(i)|_1) = \begin{cases} (q_k - p_k, p_k) & i = k \bmod 2 \\ (q_{k-1} - p_{k-1}, p_{k-1}) & i \neq k \bmod 2. \end{cases}$$

It follows that the slope of  $\omega$  is equal to  $\lim p_k/q_k = \alpha$ . This means that the  $a_k$  and hence also the sequence  $(i_n)_{n \geq 1}$  are determined by the slope of  $\omega$ . Translating the condition on the sequences  $(i_n)_{n \geq 1}$  and  $(b_n)_{n \geq 1}$  to a condition on the  $c_k$ , we have shown how Sturmian sequences of slope  $\alpha = [0; a_1 + 1, a_2, \dots]$  are in one-to-one correspondence with sequences  $(c_k)_{k \geq 1}$  such that  $0 \leq c_k \leq a_k$  and if  $c_{k+1} = a_{k+1}$  then  $c_k = 0$ .

**Proposition 2.7.** Let  $\alpha = [0; a_1 + 1, a_2, a_3, \dots]$ . Let  $\omega$  be a Sturmian sequence which codes the orbit of the point  $x$  under the action of  $R_\alpha$  or  $\tilde{R}_\alpha$ . There exists a sequence of integers  $(c_n)_{n \in \mathbb{N}}$  where

$$(1) \quad \forall n, \quad \begin{cases} 0 \leq c_n \leq a_n, \\ c_{n+1} = a_{n+1} \Rightarrow c_n = 0, \end{cases}$$

and a sequence of Sturmian sequences  $(v^{(k)})$  such that

$$(2) \quad \forall k, \quad \omega = T^{c_1} \tau_0^{a_1} \circ T^{c_2} \tau_1^{a_2} \circ T^{c_3} \tau_0^{a_3} \circ \dots \circ T^{c_k} \tau_{k-1}^{a_k}(v^{(k)}),$$

and

$$x = \sum_{k=1}^{\infty} c_k (-1)^{k-1} \delta_{k-1} = \sum_{k=1}^{\infty} c_k (q_{k-1} \alpha - p_{k-1}).$$

*Proof.* Let us suppose that  $\omega$  codes the orbit of  $x$  in  $[-\alpha, 1 - \alpha)$  under the rotation  $R_\alpha$  with respect to the partition  $([-\alpha, 1 - 2\alpha), [1 - 2\alpha, 1 - \alpha))$  (the  $\tilde{R}_\alpha$  case is similar). We define two-interval exchanges  $E^{(n)}$  for  $n \geq 0$  as follows:

If  $n$  is even then  $E^{(n)} : [-\delta_n, \delta_{n-1}) \rightarrow [-\delta_n, \delta_{n-1})$  is given by

$$E^{(n)}(z) = \begin{cases} z + \delta_n & \text{if } z \in [-\delta_n, -\delta_n + \delta_{n-1}) \\ z - \delta_{n-1} & \text{if } z \in [-\delta_n + \delta_{n-1}, \delta_{n-1}) \end{cases}.$$

If  $n$  is odd then  $E^{(n)} : [-\delta_{n-1}, \delta_n) \rightarrow [-\delta_{n-1}, \delta_n)$  is given by

$$E^{(n)}(z) = \begin{cases} z + \delta_{n-1} & \text{if } z \in [-\delta_{n-1}, -\delta_{n-1} + \delta_n) \\ z - \delta_n & \text{if } z \in [-\delta_{n-1} + \delta_n, \delta_n) \end{cases}.$$

Note that  $E^{(0)}$  equals  $R_\alpha$ . We also define inductively a sequence of points  $(x^{(n)})_{n \geq 0}$  where

$$x^{(n)} \in \begin{cases} [-\delta_n, \delta_{n-1}) & \text{if } n \text{ is even} \\ [-\delta_{n-1}, \delta_n) & \text{if } n \text{ is odd} \end{cases},$$

and a sequence of nonnegative integers  $(c_n)_{n \geq 1}$  by setting  $x^{(0)} = x$ , and for  $n > 0$ :

If  $n$  is even then

$$c_{n+1} = \begin{cases} 0 & \text{if } x^{(n)} \in [-\delta_n, \delta_{n+1}) \\ \left\lfloor \frac{x^{(n)} - \delta_{n+1}}{\delta_n} \right\rfloor + 1 & \text{if } x^{(n)} \in [\delta_{n+1}, \delta_{n-1}) \end{cases}$$

and

$$x^{(n+1)} = x^{(n)} - c_{n+1}\delta_n.$$

If  $n$  is odd then

$$c_{n+1} = \begin{cases} 0 & \text{if } x^{(n)} \in [-\delta_{n+1}, \delta_n) \\ \left\lceil -\frac{x^{(n)} + \delta_{n+1}}{\delta_n} \right\rceil & \text{if } x^{(n)} \in [-\delta_{n-1}, -\delta_{n+1}) \end{cases}$$

and

$$x^{(n+1)} = x^{(n)} + c_{n+1}\delta_n.$$

Let us check that the admissibility condition (1) holds. We have easily that  $c_k \leq a_k$  for all  $k \geq 1$ . If  $c_{2k+1} \neq 0$  then  $x^{(2k+1)} \in [\delta_{2k+1} - \delta_{2k}, \delta_{2k+1})$ , and thus  $c_{2k+2} \neq a_{2k+2}$ . If  $c_{2k+2} \neq 0$  then  $x^{(2k+2)} \in [-\delta_{2k+2}, -\delta_{2k+2} + \delta_{2k+1})$ , and thus  $c_{2k+3} \neq a_{2k+3}$ .

Furthermore, for all  $n \in \mathbb{N}$  we have  $x = x^{(n)} + \sum_{k=0}^{n-1} c_{k+1}(-1)^k \delta_k$  and thus

$$x = \sum_{k=0}^{\infty} c_{k+1}(-1)^k \delta_k.$$

We claim that if  $n$  is even then  $E^{(n+1)}$  is the induced transformation of  $E^{(n)}$  on the interval  $[-\delta_n, \delta_{n+1})$ . Let us check this. If  $z \in [-\delta_n, -\delta_n + \delta_{n+1})$  then

$$E^{(n)}(z) = z + \delta_n \in [0, \delta_{n+1})$$

and thus the induced transformation agrees with  $E^{(n+1)}$  on  $[-\delta_n, -\delta_n + \delta_{n+1})$ . If  $z \in [-\delta_n + \delta_{n+1}, \delta_{n+1})$  then

$$(E^{(n)})^k(z) = z + k\delta_n \geq \delta_{n+1} \text{ for } 1 \leq k \leq a_{n+1}$$

and

$$(E^{(n)})^{a_{n+1}+1} = z + (a_{n+1})\delta_n - \delta_{n-1} = z - \delta_{n+1} \in [-\delta_n, 0),$$

as desired. One similarly checks that for  $n$  odd,  $E^{(n+1)}$  is the induced transformation on the interval  $[-\delta_{n+1}, \delta_n)$  of the map  $E^{(n)}$ .

For  $n \geq 1$  we let  $v^{(n)}$  be the Sturmian sequence coding the orbit of  $x^{(n)}$  in the two-interval exchange  $E^{(n)}$  with respect to the partition  $([-\delta_n, -\delta_n + \delta_{n-1}), [-\delta_n + \delta_{n-1}, \delta_{n-1}))$  if  $n$  is even, and to the partition  $([-\delta_{n-1}, -\delta_{n-1} + \delta_n), [-\delta_{n-1} + \delta_n, \delta_n))$  if  $n$  is odd. It follows that  $v^{(n)} = T^{c_{n+1}} \tau_{n+1}^{a_{n+1}}(v^{(n+1)})$  holds for every  $n$ .  $\square$ 

**Remarks.** Such an expansion will be called the *(multiplicative) Ostrowski S-adic expansion* associated with the sequence  $\omega$ . More generally, an expansion of the form

$$x = \sum_{k=0}^{\infty} c_{k+1}(q_k \alpha - p_k),$$

where the sequence of integer digits  $(c_k)_{k \geq 1}$  satisfies the admissibility condition (1) is called an *Ostrowski expansion* following [37] (see also [10, 20, 21, 30, 31, 28, 37, 41, 42]). Note that the characteristic sequence of slope  $\alpha$  corresponds to intercept  $x = 0$ , having all  $c_k$  equal to 0.

**2.5. The Ostrowski odometer.** Let  $\alpha = [0; a_1 + 1, a_2, \dots]$  and set

$$K_\alpha = \{(c_k)_{k \geq 1} \mid \forall k \geq 1 \ (c_k \in \mathbb{N}, 0 \leq c_k \leq a_k) \text{ and } (c_{k+1} = a_{k+1} \Rightarrow c_k = 0)\}.$$

It is easy to see that

$$K_\alpha = \{(c_k)_{k \geq 1} \mid \forall k \geq 1, c_k \in \mathbb{N}, c_1 q_0 + \dots + c_k q_{k-1} \leq q_k - 1\}.$$

Let  $c = (c_k)_{k \geq 1} \in K_\alpha$ , set

$$D(c) = \{k \geq 1 \mid c_1 q_0 + \dots + c_k q_{k-1} = q_{k+1} - 1\},$$

and put  $m(c) = \sup D(c)$  if  $D(c)$  is nonempty, and  $m(c) = -1$  otherwise. Note that  $m(c) = +\infty$  if and only if  $c$  is of the form

$$a_1 0 a_3 0 \dots \text{ or } 0 a_2 0 a_4 \dots,$$

and if  $m(c) > 0$  then

$$c = \begin{cases} a_1 0 a_3 0 \dots a_{m(c)-1} 0 c_{m(c)+1} c_{m(c)+2} \dots & \text{if } m(c) \text{ is even} \\ 0 a_2 0 a_4 \dots 0 a_{m(c)-1} 0 c_{m(c)+1} c_{m(c)+2} \dots & \text{if } m(c) \text{ is odd.} \end{cases}$$

Following [26], one can define on the compact set  $K_\alpha$  (endowed with the product of the discrete topologies on the finite sets  $\{0 \leq d \leq a_k\}$ ) the addition  $\sigma$  by 1,

$$\sigma(c) = \begin{cases} 0^{m(c)+1} (c_{m(c)+1} + 1) c_{m(c)+2} \dots & \text{if } m(c) < \infty, \\ 0^\infty & \text{otherwise.} \end{cases}$$

The map  $\sigma$  is called the *Ostrowski  $\alpha$ -odometer*. The map  $\sigma : K_\alpha \rightarrow K_\alpha$  is onto and continuous, and  $(K_\alpha, \sigma)$  is minimal (for more details, see [26, 7]).

**Proposition 2.8.** *The dynamical systems  $(K_\alpha, \sigma)$  and  $(X_\alpha, T)$  are topologically conjugate.*

*Proof.* The sets  $X_\alpha$  and  $K_\alpha$  are in one-to-one correspondence via the map  $\Psi : X_\alpha \rightarrow K_\alpha$ ,  $\omega \mapsto (c_k)_{k \geq 1}$ , where  $(c_k)_{k \geq 1}$  is the Ostrowski  $S$ -adic expansion of Proposition 2.7.

Suppose  $\omega \in X_\alpha$  and  $\Psi(\omega) = c$  does not have a tail in common with  $a_1 0 a_3 0 \dots$  or  $0 a_2 0 a_4 \dots$ . Put  $m = \max D(c)$  and let  $v^{(k)}$  be as in Proposition 2.7. Then  $c_{m+1} < a_{m+1}$  and

$$\begin{aligned} T(\omega) &= T(T^{c_1} \tau_0^{a_1} \circ \dots \circ T^{c_m} \tau_{m-1}^{a_m} (v^{(m)})) \\ &= \tau_0^{a_1} \circ \dots \circ \tau_{m-1}^{a_m} (T v^{(m)}) \\ &= \tau_0^{a_1} \circ \dots \circ \tau_{m-1}^{a_m} \circ T^{c_{m+1}+1} \tau_m^{a_{m+1}} (v^{(m+1)}), \end{aligned}$$

whence  $\Psi(T\omega) = \sigma(\Psi(\omega))$ . This holds for a dense set of  $\omega \in X_\alpha$ .  $\square$ 

**2.6. A characterization of primitive substitutive Sturmian sequences.** Let  $\mathcal{A}$  be a finite alphabet and denote by  $\mathcal{A}^*$  the free monoid generated by  $\mathcal{A}$  with concatenation as the multiplication, i.e,  $\mathcal{A}^*$  is the set of finite words over the alphabet  $\mathcal{A}$ . A *substitution* is a morphism of the free monoid  $\mathcal{A}^*$  taking each element of  $\mathcal{A}$  to a nonempty word. A substitution  $\tau$  is *primitive* if there exists an integer  $k$  such that for all letters  $a, b$  in the alphabet  $\mathcal{A}$ ,  $a$  is a factor of  $\tau^k(b)$ . A sequence  $u$  is *primitive substitutive* if there exist a primitive substitution  $\tau$  over an alphabet  $\mathcal{B}$  and a letter-to-letter morphism  $\varphi : \mathcal{B} \rightarrow \mathcal{A}$  such that  $u = \varphi(v)$ , where  $v = \tau(v) \in \mathcal{B}^{\mathbb{N}}$  is fixed by  $\tau$ . We shall characterize primitive substitutive Sturmian sequences in this section. For characterizations of Sturmian sequences that are fixed points of substitutions, see [16, 38, 46]. Let us recall a fact about Ostrowski's numeration (see for instance [28]):

**Theorem 2.9.** *Let*

$$x = \sum_{k=1}^{\infty} c_{k+1}(q_k \alpha - p_k),$$

where the sequence  $(c_k)_{k \geq 1}$  satisfies the admissibility conditions (1). Suppose  $\alpha$  is quadratic. Then  $(c_k)_{k \geq 1}$  is eventually periodic if and only if  $x \in \mathbb{Q}(\alpha)$ .

Let  $\omega$  be a uniformly recurrent sequence, and let  $h$  be a factor of  $\omega$ . Recall that a return word to  $h$  is a factor  $\omega[i, j)$ , where  $h$  occurs in  $\omega$  starting at the  $i$ th and  $j$ th places and nowhere between. Let  $\mathcal{A}_h$  be the set of return words to  $h$  in  $\omega$ . A sequence  $v$  with the same set of factors as  $\omega$  and having  $h$  as a prefix can be recoded over the alphabet  $\mathcal{A}_h$ . Indeed we can naturally write the sequence  $v$  as a concatenation of return words to  $h$  and this decomposition is unique. We enumerate the elements of the set  $\mathcal{A}_h$  of return words to  $h$  in the order of their first appearance in the sequence  $\omega$ , turning this set into a new alphabet. We then can recode the sequence  $v$  over this new alphabet. The recoded sequence, called a *derived sequence* of  $v$ , is denoted by  $\mathcal{D}_h(v)$ . One can also associate a derived sequence with a sequence  $v$  not having  $h$  as a prefix as follows. Let  $p$  be a prefix of a return word in  $\mathcal{A}_h$  such that the sequence  $pv$  starts with  $h$  and has the same set of factors as  $\omega$ . We will also call a derived sequence the sequence over  $\mathcal{A}_h$  obtained by coding the sequence  $pv$ . We will use the following result [22, 27, 24]:

**Theorem 2.10.** *A uniformly recurrent sequence is primitive substitutive if and only if the set of derived sequences (up to the alphabet) over all its factors is finite.*

Note that an expansion of the form

$$\omega = \tau_0^{a_1-c_1} \circ (T \circ \tau_0)^{c_1} \circ \tau_1^{a_2-c_2} \circ (T \circ \tau_1)^{c_2} \circ \dots \circ \tau_{k-1}^{a_k-c_k} \circ (T \circ \tau_{k-1})^{c_k} (\omega^{(s_k)}).$$

can explicitly be written as a standard  $S$ -adic expansion, that is, as a limit of the composition of a finite number of substitutions following [25, 23], by introducing the morphisms  $\tau'_i$  for  $i \in \{0, 1\}$  defined by  $\tau'_i(i) = i$  and  $\tau'_i(j) = ji$ , for  $j \neq i$ . Indeed we have

$$\omega = \tau_0^{a_1-c_1} \circ (\tau'_0)^{c_1} \circ \tau_1^{a_2-c_2} \circ (\tau'_1)^{c_2} \circ \dots \circ \tau_{k-1}^{a_k-c_k} \circ (\tau'_{k-1})^{c_k} (\omega^{(s_k)}).$$

**Proposition 2.11.** *A Sturmian sequence  $\omega$  of slope  $\alpha$  which codes the orbit of  $x$  is primitive substitutive if and only if  $\alpha$  is a quadratic irrational and  $x \in \mathbb{Q}(\alpha)$ .*

*Proof.* If  $\alpha$  is quadratic and  $x \in \mathbb{Q}(\alpha)$ , then  $(a_k)_{k \geq 1}$  and  $(c_k)_{k \geq 1}$  are eventually periodic. The standard  $S$ -adic expansion above (using the  $\tau_i$  and  $\tau'_i$ ) is eventually periodic, and  $\omega$  is seen to be primitive substitutive.

Conversely, suppose  $\omega$  is primitive substitutive. We will use the notation of Proposition 2.7. The sequences  $v^{(k)}$  are derived sequences. More precisely, if  $k \bmod 2$  denotes the letter in  $\{0, 1\}$  with value  $k \bmod 2$ , then

$$v^{(k+1)} = \mathcal{D}_{(k \bmod 2)^{a_{k+1}}} ((k \bmod 2)^{c_{k+1}} v^{(k)}),$$

where  $(k \bmod 2)^{c_{k+1}} v^{(k)}$  denotes the sequence made of the word  $(k \bmod 2)^{c_{k+1}}$  concatenated with the sequence  $v^{(k)}$ . Indeed,  $(k \bmod 2)^{c_{k+1}}$  and  $(k \bmod 2)^{c_{k+1}+1}$  are exactly the two return words of  $(k \bmod 2)^{c_{k+1}}$  in  $\omega$ , the second one corresponding to the interval of induction. The derived sequence of a derived sequence is again a derived sequence (up to the alphabet). Hence following Theorem 2.10, there are two sequences  $v^{(k)}$  and  $v^{(\ell)}$  which are equal, hence  $(a_k)_{k \geq 1}$  and  $(c_k)_{k \geq 1}$  are eventually periodic.  $\square$ 

### 3. CALCULATING INITIAL POWERS.

The paradigm for our study is that large initial powers of  $\omega$  come from large initial powers of the  $\omega^{(n)}$ . Before giving a more precise statement let us prove a simpler fact. Let  $\omega$  be a Sturmian sequence and let  $i_n, b_n, \omega^{(n)}$  be defined as in the previous section. Recall that a word is primitive if it is not an integer power of a shorter word.

**Lemma 3.1.** *If  $\omega$  begins in a word  $w^r$  where  $r > 1$ ,  $|w| > 2$ , and  $w$  is primitive then there is a prefix  $w^{(1)}$  of  $\omega^{(1)}$  such that  $w$  is a cyclic permutation of  $\tau_{i_1}(w^{(1)})$ . Furthermore,  $|w^{(1)}| \geq 2$  and  $w^{(1)}$  is primitive.*

*Proof.* If  $b_1 = 0$  then  $\omega_0 = \omega_{|w|} = i_1$ . The only place that  $i_1$  occurs in the image of a letter under  $\tau_{i_1}$  is as the first letter. Thus the longest word of the form  $\tau_{i_1}(\omega_0^{(1)})\tau_{i_1}(\omega_1^{(1)})\dots\tau_{i_1}(\omega_j^{(1)})$  which is a prefix of  $w$  must in fact be  $w$ , so that  $w^{(1)} = \omega^{(1)}[0, j]$  does the job.

In the case  $b_1 = 1$ , we have  $\tau_{i_1}(\omega^{(1)}) = i_1\omega$ , and  $\omega_0 = \omega_{|w|} = \bar{i}_1$ . Since no sequence in the image of  $\tau_{i_1}$  can have  $\bar{i}_1\bar{i}_1$  as a factor, it must be that  $\omega_{|w|-1} = i_1$ . The same argument used in the first case produces a prefix  $w^{(1)}$  of  $\omega^{(1)}$  for which  $\tau_{i_1}(\omega^{(1)}) = i_1w[0, |w| - 2]$ , and  $i_1w[0, |w| - 2]$  is a cyclic permutation of  $w$ .

Now  $|\tau_{i_1}(u)| \leq 2|u|$  for any word  $u$ , and  $|\tau_{i_1}(w^{(1)})| = |w| > 2$ , so we must have  $|w^{(1)}| \geq 2$ , and if  $w^{(1)}$  were an integer power of some shorter word then  $w$  would be also, contrary to the hypothesis.  $\square$ 

We are now prepared to prove an important fact about initial powers. Let us recall that for all  $k > 0$ ,  $s_k = \sum_{j=1}^k a_j$ , and

$$\begin{aligned} \omega &= \tau_0^{a_1-c_1} \circ (T \circ \tau_0)^{c_1} \circ \tau_1^{a_2-c_2} \circ (T \circ \tau_1)^{c_2} \circ \dots \circ \tau_{k-1}^{a_k-c_k} \circ (T \circ \tau_{k-1})^{c_k}(\omega^{(s_k)}) \\ &= T^{c_1}\tau_0^{a_1} \circ T^{c_2}\tau_1^{a_2} \circ T^{c_3}\tau_0^{a_3} \circ \dots \circ T^{c_k}\tau_{k-1}^{a_k}(\omega^{(s_k)}). \end{aligned}$$

**Proposition 3.2.** *Suppose  $\omega$  begins in a word  $w$  to power  $r \geq 2$ , where  $|w| \geq 2$ , and  $w$  is primitive. Then there is a nonnegative integer  $m$  such that  $w$  is a cyclic permutation of  $\tau_{i_1} \circ \dots \circ \tau_{i_m}(01)$ , and  $\omega^{(m)}$  begins in 01 or 10 to power  $> \lfloor r \rfloor - 1$ . Furthermore,  $m$  is one of the numbers  $s_k - 1$  or  $s_k - c_k - 1$ . If  $r \geq 3$  then  $m$  is one of the numbers  $s_k - 1$ .*

*Proof.* Let  $w^{(1)}$  be the prefix of  $\omega^{(1)}$  given by Lemma 3.1. If  $|w^{(1)}| > 2$  and the prefix power of  $w^{(1)}$  in  $\omega^{(1)}$  is  $> 1$  then we can apply the lemma again to get a prefix  $w^{(2)}$  of  $\omega^{(2)}$ . Continue in this way as long as possible, at the  $n$ th step obtaining a prefix  $w^{(n)}$  of  $\omega^{(n)}$  for which  $\tau_{i_n}(w^{(n)})$  is a cyclic permutation of  $w^{(n-1)}$ , stopping after  $m$  steps when either  $|w^{(m)}| = 2$  or the prefix power  $r'$  of  $w^{(m)}$  in  $\omega^{(m)}$  is 1. We shall show that  $r' > 1$  and  $|w^{(m)}| = 2$ , from which it follows that  $w^{(m)}$  is 01 or 10 since  $w^{(m)}$  is primitive, and hence  $w$  is a cyclic permutation of  $\tau_{i_1} \circ \dots \circ \tau_{i_m}(01)$ .

Write  $(w^{(m)})^\infty$  for the infinite periodic word  $w^{(m)}w^{(m)}w^{(m)}\dots$ . The longest common prefix shared by  $(w^{(m)})^\infty$  and  $\omega^{(m)}$  is  $(w^{(m)})^{r'}$ , so by Lemma 2.4 the longest common prefix of

$$\tau_{i_1} \circ \dots \circ \tau_{i_m}((w^{(m)})^\infty)$$

and

$$\tau_{i_1} \circ \dots \circ \tau_{i_m}(\omega^{(m)})$$

has length

$$|\tau_{i_1} \circ \dots \circ \tau_{i_m}((w^{(m)})^{r'})| + |\tau_{i_1} \circ \dots \circ \tau_{i_m}(01)| - 2 < |\tau_{i_1} \circ \dots \circ \tau_{i_m}((w^{(m)})^{r'+1})|,$$

since  $w^{(m)}$  must contain both a 0 and a 1, by primitivity of  $w^{(m)}$  and  $|w^{(m)}| > 1$  in view of Lemma 3.1.

On the other hand,

$$T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_m} \circ \tau_{i_m}((w^{(m)})^\infty)$$

and

$$T^{b_1} \circ \tau_{i_1} \circ \dots \circ T^{b_m} \circ \tau_{i_m}(\omega^{(m)})$$

have  $w^r$  as their longest common prefix and thus

$$\tau_{i_1} \circ \dots \circ \tau_{i_m}((w^{(m)})^\infty)$$

and

$$\tau_{i_1} \circ \dots \circ \tau_{i_m}(\omega^{(m)})$$

have a common prefix of length  $\geq r|w|$ . Putting these inequalities together we have

$$|\tau_{i_1} \circ \dots \circ \tau_{i_m}((w^{(m)})^{r'+1})| > r|\tau_{i_1} \circ \dots \circ \tau_{i_m}(\omega^{(m)})|$$

from which we may deduce that  $\lfloor r' \rfloor \geq \lfloor r \rfloor - 1$  and if  $r$  or  $r'$  is an integer then  $r' > r - 1$ . Thus  $r' > 1$  and hence  $|w^{(m)}| = 2$  as claimed. This shows that  $\omega^{(m)}$  begins in 01 or 10 to power  $r' > \lfloor r \rfloor - 1$ .

Let us now examine  $m$  more closely. We know that  $\omega^{(m)}$  begins in 010 or 101; indeed  $\omega^{(m)} = 01$  or 10 and  $r' > 1$ . By symmetry we need only to consider the former possibility.

Case 1:  $i_{m+1} = 0$ . Since  $\omega^{(m)}$  begins in 01, then  $b_{m+1} = 0$  and  $\omega^{(m+1)}$  must begin in 1. If  $i_{m+2} = 0$  then this means  $b_{m+2} = 1$ , i.e.,  $m$  is one of the numbers  $s_k - c_k - 1$ , where  $0 < c_k < a_k$ . Otherwise  $i_{m+2} = 1$  and  $m$  is one of the  $s_k - 1$ .

Case 2:  $i_{m+1} = 1$ . Then  $b_{m+1} = 1$  and  $\omega^{(m+1)}$  begins in 00, which means  $i_{m+2} = 0$ , and hence  $m$  is one of the  $s_k - 1$ .

From the first case we see that if  $m$  is one of the numbers  $s_k - c_k - 1$  ( $0 < c_k < a_k$ ) then  $\omega^{(m)} = \tau_0 \circ T \circ \tau_0(\omega^{(m+2)})$  and  $\omega^{(m+2)}$  begins in 1, and thus in 10 since 11 does not occur as a factor in  $\omega^{(m+2)}$  (one has  $i_{m+2} = 0$ ), which is enough to guarantee that  $\omega^{(m)}$  begins in 0100, i.e.,  $r' = 3/2$ . This cannot happen if  $r \geq 3$ , since  $\lfloor r' \rfloor \geq \lfloor r \rfloor - 1$ .  $\square$ 

Now that we know where prefix powers  $r \geq 2$  in  $\omega$  come from we can compute them exactly.

**Proposition 3.3.** *Let  $w$  and  $r$  be as in Proposition 3.2 and let  $m, \omega^{(m)}$ , and  $w^{(m)}$  be as in its proof. Assume that  $r$  is the largest power of  $w$  which is a prefix of  $\omega$ . Then*

$$r = \begin{cases} \mathbf{1}_{a_{k+2}=c_{k+2}} + \frac{\sum_{j=1}^{k+1}(a_j-c_j)q_{j-1}}{q_k} & \text{if } m = s_k - 1 \\ 1 + \frac{\sum_{j=1}^k(a_j-c_j)q_{j-1}}{q_k-c_kq_{k-1}} & \text{if } m = s_k - c_k - 1 \text{ with } 0 < c_k < a_k \end{cases}$$

where  $\mathbf{1}_{a_{k+2}=c_{k+2}}$  is 1 if  $a_{k+2} = c_{k+2}$  and 0 otherwise.

Conversely, for each  $k$ ,  $\omega$  begins in a cyclic permutation of  $\tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-1}^{a_k}(01)$  with prefix power  $\mathbf{1}_{a_{k+2}=c_{k+2}} + \frac{\sum_{j=1}^{k+1}(a_j-c_j)q_{j-1}}{q_k}$  and for each  $k$  such that  $0 < c_k < a_k$ ,  $\omega$  begins in a cyclic permutation of the word  $\tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-1}^{a_k-c_k-1}(01)$  with prefix power  $1 + \frac{\sum_{j=1}^k(a_j-c_j)q_{j-1}}{q_k-c_kq_{k-1}}$ .

Before proving the proposition let us state a lemma closely related to Lemma 2.6 to be used in the calculation. It is proved easily by induction.

**Lemma 3.4.** *Let  $k > 0$  and set  $i = k \bmod 2$ . Then*

$$\begin{aligned} |\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i\bar{i})| &= q_k + q_{k-1} = 2 + \sum_{j=1}^k a_j q_{j-1}, \\ |\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i)| &= q_k, \\ |T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(i)| &= q_k - \sum_{j=1}^k c_j q_{j-1}, \\ |T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(i\bar{i})| &= 2 + \sum_{j=1}^k (a_j - c_j) q_{j-1}. \end{aligned}$$

*Proof of Proposition 3.3.* First suppose  $m = s_k - 1$ . Set  $i = k \bmod 2$ . The sequence  $\omega^{(s_k)}$  begins in  $i^{\mathbf{1}_{a_{k+2}=c_{k+2}+a_{k+1}-c_{k+1}}\bar{i}}$ . Indeed,  $\omega^{(s_k)} = T^{c_{k+1}} \circ \tau_i^{a_{k+1}} \omega^{(s_{k+1})}$ ; if  $a_{k+2} \neq c_{k+2}$ , then  $\omega^{(s_{k+1})}$  begins in  $\bar{i}$  and  $\omega^{(s_k)}$  begins in  $i^{a_{k+1}-c_{k+1}}\bar{i}$ ; if  $a_{k+2} = c_{k+2}$ ,  $\omega^{(s_{k+1})}$  begins in  $i\bar{i}$  and since  $c_{k+1} = 0$ ,  $\omega^{(s_k)}$  begins in  $i^{1+a_{k+1}}\bar{i}$ . The longest common prefix of

$$\omega = T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(\omega^{(s_k)})$$

and

$$T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(i^\infty)$$

has the following length from Lemma 2.4:

$$\begin{aligned} & |T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(i^{\mathbf{1}_{a_{k+2}=c_{k+2}+a_{k+1}-c_{k+1}}})| + |\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i\bar{i})| - 2 \\ &= (\mathbf{1}_{a_{k+2}=c_{k+2}} + a_{k+1} - c_{k+1} - 1) |\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i)| \\ &\quad + |T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(i)| + |\tau_0^{a_1} \circ \cdots \circ \tau_{k-1}^{a_k}(i\bar{i})| - 2 \\ &= (\mathbf{1}_{a_{k+2}=c_{k+2}} + a_{k+1} - c_{k+1}) |\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i)| \\ &\quad + |T^{c_1} \circ \tau_0^{a_1} \circ \cdots \circ T^{c_k} \circ \tau_{k-1}^{a_k}(i\bar{i})| - 2 \\ &= \sum_{j=1}^k (a_j - c_j) q_{j-1} + (\mathbf{1}_{a_{k+2}=c_{k+2}} + a_{k+1} - c_{k+1}) q_k \\ &= \sum_{j=1}^{k+1} (a_j - c_j) q_{j-1} + q_k (\mathbf{1}_{a_{k+2}=c_{k+2}}). \end{aligned}$$

Thus  $\omega$  begins in a cyclic permutation of  $\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i)$  to power

$$\frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1} + q_k \mathbf{1}_{a_{k+2}=c_{k+2}}}{|\tau_0^{a_1} \circ \tau_1^{a_2} \circ \cdots \circ \tau_{k-1}^{a_k}(i)|} = \mathbf{1}_{a_{k+2}=c_{k+2}} + \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}.$$

Since  $\tau_{k-1}(i) = \bar{i}$ , this power is exactly the value of  $r$ .

Next we consider the case  $m = s_k - c_k - 1$  with  $0 < c_k < a_k$ . Again, set  $i = k \bmod 2$ . From

$$\omega = \tau_0^{a_1-c_1} \circ (T \circ \tau_0)^{c_1} \circ \tau_1^{a_2-c_2} \circ (T \circ \tau_1)^{c_2} \circ \cdots \circ \tau_{k-1}^{a_k-c_k} \circ (T \circ \tau_{k-1})^{c_k} (\omega^{(s_k)}),$$

it is easy to see that  $\omega^{(s_k-c_k)}$  begins in  $i\bar{i}$ . Indeed, since  $c_k \neq 0$ , then  $c_{k+1} \neq a_{k+1}$ , and  $\omega^{(s_k)}$  begins in  $i$ , which gives  $\omega^{(s_k-c_k)} = (T \circ \tau_{k-1})^{c_k} (\omega^{(s_k)})$  begins in  $i$ , and then in  $i\bar{i}$ , since  $ii$  does

not occur in  $\omega^{(s_k - c_k)}$ . We thus deduce that the longest common prefix of

$$\omega = T^{c_1} \circ \tau_0^{a_1} \circ \dots \circ T^{c_{k-1}} \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (\omega^{(s_k - c_k)})$$

and

$$T^{c_1} \circ \tau_0^{a_1} \circ \dots \circ T^{c_{k-1}} \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i^\infty)$$

has length

$$\begin{aligned} & \left| T^{c_1} \circ \tau_0^{a_1} \circ \dots \circ T^{c_{k-1}} \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i) \right| \\ & + \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (\bar{i}) \right| - 2 \\ & = \left| T^{c_1} \circ \tau_0^{a_1} \circ \dots \circ T^{c_{k-1}} \circ \tau_{k-2}^{a_{k-1}} (\bar{i}^{a_k - c_k} i) \right| + \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} (\bar{i}) \right| \\ & + \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i) \right| - 2 \\ & = \left| T^{c_1} \circ \tau_0^{a_1} \circ \dots \circ T^{c_{k-1}} \circ \tau_{k-2}^{a_{k-1}} (\bar{i}) \right| + (a_k - c_k) \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} (\bar{i}) \right| \\ & + \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i) \right| - 2 \\ & = \sum_{j=1}^{k-1} (a_j - c_j) q_{j-1} + (a_k - c_k) q_{k-1} + \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i) \right| \\ & = \sum_{j=1}^k (a_j - c_j) q_{j-1} + \left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i) \right|. \end{aligned}$$

We also have

$$\left| \tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i) \right| = q_k - c_k q_{k-1}$$

and thus  $\omega$  begins in a cyclic permutation of  $\tau_0^{a_1} \circ \tau_1^{a_2} \circ \dots \circ \tau_{k-2}^{a_{k-1}} \circ \tau_{k-1}^{a_k - c_k} (i)$  to power

$$1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_k - c_k q_{k-1}}.$$

As in the first case, this is exactly the value of  $r$ .

To prove the “conversely” part of the proposition, simply note that the formulas for the lengths above do not depend on  $r$  or  $m$  at all.  $\square$ 

**Corollary 3.5.**

$$\text{ice}(\omega) = \limsup_{k \rightarrow \infty} \max \left( \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}, 1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_k - c_k q_{k-1}} \right).$$

*Proof.* Set  $x(k) = \mathbf{1}_{a_{k+2} = c_{k+2}} + \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}$  and  $y(k) = 1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_k - c_k q_{k-1}}$ . One has from Proposition 3.3,

$$\text{ice}(\omega) = \max \left( \limsup_{k \rightarrow \infty} x(k), \limsup_{k \rightarrow \infty} y(k) \right).$$

Observe that

- • If  $c_k = a_k$  then  $y(k) = x(k - 2)$ . Thus, if  $c_{k+2} = a_{k+2}$  then  $x(k) = y(k + 2)$ .
- • If  $c_k = 0$  and  $c_{k+1} = a_{k+1}$  then  $y(k) < y(k + 1) = x(k - 1)$ .
- • If  $c_k = 0$  and  $c_{k+1} < a_{k+1}$  then  $y(k) \leq x(k)$ .

4. ICE FOR SOME SPECIAL STURMIAN SEQUENCES.4.1. **Notation.** In all that follows,

$$\begin{aligned} x(k) &= \mathbf{1}_{a_{k+2}=c_{k+2}} + \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}, \\ x'(k) &= \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}, \\ y(k) &= 1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_k - c_k q_{k-1}}. \end{aligned}$$

One has

$$\text{ice}(\omega) = \limsup_{k \rightarrow \infty} \max(x(k), y(k)) = \limsup_{k \rightarrow \infty} \max(x'(k), y(k)).$$

4.2. **Characteristic sequence.** Recall that the characteristic sequence  $\omega$  of slope  $\alpha$  is the sequence obtained by setting all of the  $c_j$  equal to 0. We prove now Theorem 1.2 that we recall below.

**Theorem 1.2** *Let  $\omega$  be the characteristic Sturmian sequence of slope  $\alpha$ . Then*

$$\text{ind}^*(\alpha) = 1 + \text{ice}(\omega).$$

*Proof.* We can easily compute  $\text{ice}(\omega)$  for such sequences from Corollary 3.5:

$$\begin{aligned} \text{ice}(\omega) &= \limsup_{k \rightarrow \infty} \max \left( \frac{\sum_{j=1}^{k+1} a_j q_{j-1}}{q_k}, 1 + \frac{\sum_{j=1}^k a_j q_{j-1}}{q_k} \right) \\ &= \limsup_{k \rightarrow \infty} \frac{\sum_{j=1}^{k+1} a_j q_{j-1}}{q_k} \\ &= \limsup_{k \rightarrow \infty} \frac{q_{k+1} + q_k - 2}{q_k} \\ &= \limsup_{k \rightarrow \infty} 1 + \frac{q_{k+1}}{q_k} \\ &= 1 + \limsup_{k \rightarrow \infty} [a_{k+1}; a_k, \dots, a_1] \\ &= \text{ind}^*(\alpha) - 1. \end{aligned}$$

□

This quantity is finite if and only if the  $a_k$  are bounded. One has  $\text{ice}(\omega) \leq 3$  if and only if all but finitely many of the  $a_k$  are equal to 1, in which case  $\alpha \in \mathbb{Q}(\theta)$  and  $\text{ice}(\omega) = 1 + \theta$ .

We can recover the shift invariance of ice off the orbit of  $\omega$  as follows. Let  $\omega(-\alpha)$  be the Sturmian sequence of slope  $\alpha$  coding the orbit of  $-\alpha$  under under  $R_\alpha$ , and let  $\omega(1 - \alpha)$  be the Sturmian sequence of slope  $\alpha$  coding the orbit of  $1 - \alpha$  under  $\tilde{R}_\alpha$ . These sequences are the two shift preimages of the characteristic sequence  $\omega$ , i.e.,

$$\omega(-\alpha) = 0\omega \quad \text{and} \quad \omega(1 - \alpha) = 1\omega.$$

Since  $\sigma(0a_2 0a_4 \dots) = \sigma(a_1 0a_3 0 \dots) = 0000 \dots = \Psi(\omega)$ , it follows from Proposition 2.8 that

$$\Psi(\omega(-\alpha)) = 0a_2 0a_4 \dots \quad \text{and} \quad \Psi(\omega(1-\alpha)) = a_1 0a_3 0 \dots$$

Corollary 3.5 shows that for  $c \in K_\alpha$ ,  $\text{ice}(\Psi^{-1}(c))$  depends only on the tail of  $c$ , which is by definition the same as that of  $\sigma(c)$  unless  $c \in \{a_1 0a_3 0 \dots, 0a_2 0a_4 \dots\}$ . Thus  $\text{ice} = \text{ice} \circ T$  on  $X_\alpha \setminus \{\omega(-\alpha), \omega(1-\alpha)\}$ .

By Corollary 3.5, one checks that for  $\omega(-\alpha)$ ,  $x'(2k) \geq x'(2k+1)$  and  $y(2k) \geq y(2k+1)$  for all  $k$ , and

$$\begin{aligned} \limsup_{k \rightarrow \infty} \max(x'(2k), y(2k)) &= \limsup_{k \rightarrow \infty} \max\left(\frac{\sum_{j=1, odd}^{2k+1} a_j q_{j-1}}{q_{2k}}, 1 + \frac{\sum_{j=1, odd}^{2k} a_j q_{j-1}}{q_{2k-2}}\right) = \\ &= \limsup_{k \rightarrow \infty} \max\left(\frac{q_{2k+1}}{q_{2k}}, 1 + \frac{q_{2k-1}}{q_{2k-2}}\right), \end{aligned}$$

hence

$$\text{ice}(\omega(-\alpha)) = \limsup_{k \rightarrow \infty} \max\left(a_{2k+1} + \frac{q_{2k-1}}{q_{2k}}, 1 + a_{2k-1} + \frac{q_{2k-3}}{q_{2k-2}}\right),$$

and similarly

$$\text{ice}(\omega(1-\alpha)) = \limsup_{k \rightarrow \infty} \max\left(a_{2k+2} + \frac{q_{2k}}{q_{2k+1}}, 1 + a_{2k} + \frac{q_{2k-2}}{q_{2k-1}}\right).$$

This implies  $\text{ice}(\omega(-\alpha)) \leq \text{ice}(\omega)$  and  $\text{ice}(\omega(1-\alpha)) \leq \text{ice}(\omega)$ . One may have equality as in the Fibonacci case ( $\alpha = \theta = [1; 1, 1, \dots]$ ), as well as a strict inequality as, for instance, for  $\alpha = [0; 3, 1, 3, 1, \dots]$ .

**4.3. The “keep one” sequence.** The aim of this section is to prove that there exists a Sturmian sequence of slope  $\alpha$  with very little repetition at the beginning, even if  $\alpha$  has unbounded partial quotients (and thus  $X_\alpha$  has arbitrarily large powers in its language).

**Proposition 4.1.** *For every irrational slope  $\alpha$  there exists a Sturmian sequence  $\omega \in X_\alpha$  such that  $\text{ice}(\omega) \leq 1 + \theta$ .*

*Proof.* This is a special case of (3) of Proposition 2.1, but we find it interesting to specifically give the  $S$ -adic expansion of such a point  $\omega$ . Set  $c_k = a_k - 1$  for all  $k$  and let  $\omega \in X_\alpha$  be the corresponding Sturmian sequence. We claim that  $\text{ice}(\omega) \leq \theta + 1$ . By Corollary 3.5,

$$\begin{aligned} \text{ice}(\omega) &= \limsup_{k \rightarrow \infty} \max\left(\frac{\sum_{j=1}^{k+1} q_{j-1}}{q_k}, 1 + \frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}}\right) \\ &= \limsup_{k \rightarrow \infty} \max\left(1 + \frac{\sum_{j=1}^k q_{j-1}}{q_k}, 1 + \frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}}\right) \\ &= 1 + \limsup_{k \rightarrow \infty} \frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}}. \end{aligned}$$

Our next lemma completes the proof. □

**Lemma 4.2.** *The continued fraction convergents  $q_j$  satisfy*

$$\frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}} < \theta.$$

*Proof.* Our proof is far from elegant and requires consideration of several cases. Let  $f_n$  be the Fibonacci sequence  $f_0 = 0, f_1 = 1$  and  $f_{n+1} = f_n + f_{n-1}$ . Also, set  $a'_1 = a_1 + 1$  and  $a'_n = a_n$  for  $n \geq 2$ .

If all of the  $a'_j$ ,  $j = 1, \dots, k-1$ , are equal to 1 then  $q_j = f_{j+1}$  for  $0 \leq j \leq k$  and

$$\frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}} = \frac{f_{k+2} - 1}{f_{k+1}} < \theta,$$

since  $f_{k+2}/f_{k+1}$  is one of the continued fraction convergents for  $\theta$ .

Otherwise we let  $\ell \in \{1, 2, \dots, k-2\}$  be the greatest index for which  $a'_\ell \neq 1$ , or we set  $\ell = 1$  if  $a'_1 = \dots = a'_{k-2} = 1$  (and thus  $a'_{k-1} > 1$ ). We have

$$q_r = f_{r-\ell+1}q_\ell + f_{r-\ell}q_{\ell-1} \quad \text{for } \ell \leq r \leq k-2,$$

and from the recursive definitions,

$$\begin{aligned} \frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}} &= \frac{(f_{k-\ell+2} - 1)q_\ell + (f_{k-\ell+1} - 1)q_{\ell-1} + (a'_{k-1} - 1)q_{k-2} + \sum_{j=1}^\ell q_{j-1}}{f_{k-\ell+1}q_\ell + f_{k-\ell}q_{\ell-1} + (a'_{k-1} - 1)q_{k-2}} \\ &= \frac{(f_{k-\ell+2} - 1 + (a'_{k-1} - 1)f_{k-\ell-1})q_\ell + (f_{k-\ell+1} + (a'_{k-1} - 1)f_{k-\ell-2})q_{\ell-1} + \sum_{j=1}^{\ell-1} q_{j-1}}{(f_{k-\ell+1} + (a'_{k-1} - 1)f_{k-\ell-1})q_\ell + (f_{k-\ell} + (a'_{k-1} - 1)f_{k-\ell-2})q_{\ell-1}} \\ &= \frac{(f_{k-\ell+2} + (a'_{k-1} - 1)f_{k-\ell-1})q_\ell + (f_{k-\ell+1} - a'_\ell + (a'_{k-1} - 1)f_{k-\ell-2})q_{\ell-1} + \sum_{j=1}^{\ell-2} q_{j-1}}{(f_{k-\ell+1} + (a'_{k-1} - 1)f_{k-\ell-1})q_\ell + (f_{k-\ell} + (a'_{k-1} - 1)f_{k-\ell-2})q_{\ell-1}} \\ &\leq \frac{(f_{k-\ell+2} + (a'_{k-1} - 1)f_{k-\ell-1})q_\ell + (f_{k-\ell+1} - (a'_\ell - 1) + (a'_{k-1} - 1)f_{k-\ell-2})q_{\ell-1}}{(f_{k-\ell+1} + (a'_{k-1} - 1)f_{k-\ell-1})q_\ell + (f_{k-\ell} + (a'_{k-1} - 1)f_{k-\ell-2})q_{\ell-1}}, \end{aligned}$$

since  $q_0 + \dots + q_{\ell-3} < q_{\ell-1}$ . We shall use the fact that  $\frac{a+b}{c+d}$  is between  $\frac{a}{c}$  and  $\frac{b}{d}$  for any positive real numbers  $a, b, c, d$ .

If  $a'_{k-1} > 1$  then, since  $\frac{f_{n+1}+m}{f_n+m} < \theta$  for any positive integers  $m, n$ ,

$$\frac{f_{k-\ell+2} + (a'_{k-1} - 1)f_{k-\ell-1}}{f_{k-\ell+1} + (a'_{k-1} - 1)f_{k-\ell-1}} < \theta$$

and

$$\frac{f_{k-\ell+1} - (a'_\ell - 1) + (a'_{k-1} - 1)f_{k-\ell-2}}{f_{k-\ell} + (a'_{k-1} - 1)f_{k-\ell-2}} < \theta,$$

and the desired inequality follows.

We are left to consider the possibility that  $a'_{k-1} = 1$  and  $a'_\ell > 1$ . The inequality above simplifies to

$$\frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}} \leq \frac{f_{k-\ell+2}q_\ell + (f_{k-\ell+1} - (a'_\ell - 1))q_{\ell-1}}{f_{k-\ell+1}q_\ell + f_{k-\ell}q_{\ell-1}}.$$

If  $k - \ell$  is even then  $\frac{f_{k-\ell+2}}{f_{k-\ell+1}} < \theta$  and  $\frac{f_{k-\ell+1} - (a'_\ell - 1)}{f_{k-\ell}} \leq \frac{f_{k-\ell+1} - 1}{f_{k-\ell}} < \theta$ , and the desired inequality follows. In case  $k - \ell$  is odd, we have  $k - \ell \geq 3$  and  $\frac{f_{k-\ell+1}}{f_{k-\ell}} < \theta$ . Since  $(a'_\ell - 1)q_{\ell-1} > \frac{a'_\ell - 1}{a'_\ell + 1}q_\ell \geq \frac{1}{3}q_\ell$ , we have

$$\frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}} \leq \frac{(f_{k-\ell+2} - \frac{1}{3})q_\ell + f_{k-\ell+1}q_{\ell-1}}{f_{k-\ell+1}q_\ell + f_{k-\ell}q_{\ell-1}}$$

**Remarks.** By Proposition 3.3, all prefix powers  $r \geq 2$  in the “keep one” Sturmian sequence of slope  $\alpha$  are of the form

$$1 + \frac{\sum_{j=1}^k q_{j-1}}{q_k} \quad \text{or} \quad 1 + \frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}}.$$

We have  $q_k \geq q_{k-1} + q_{k-2}$  for  $k \geq 2$  and thus, by Lemma 4.2, the Sturmian sequence obtained this way begins in no  $1 + \theta$  power at all. It is easy to see from the proof of Lemma 4.2 that  $\limsup_{k \rightarrow \infty} 1 + \frac{\sum_{j=1}^k q_{j-1}}{q_{k-1} + q_{k-2}} \leq 1 + \theta$  with equality if and only if  $(a_k)_{k \geq 1}$  has arbitrarily long strings of consecutive ones. Thus,  $\text{ice}(\text{“keep one”}) \leq 1 + \theta$ . One can show that equality holds in this last expression if and only if every sequence of slope  $\alpha$  has  $\text{ice} \geq 1 + \theta$ .

**4.4. The Fibonacci case.** We prove some characteristic properties of the Fibonacci Sturmian shift  $X_{\frac{1}{\theta}} = X_{\theta-1}$ , which we henceforth denote by  $X_\theta$ . Let us recall that according to the results of Section 4.2, the function  $\text{ice}$  is shift invariant on  $X_\theta$ , and  $\text{ice}(\omega) = 1 + \theta$  if  $\omega$  belongs to the  $\mathbb{Z}$ -orbit of the characteristic sequence. The first statement of the following proposition also occurs in [9].

**Proposition 4.3.** *Every  $\omega$  in the Fibonacci shift  $X_\theta$  begins in arbitrarily large cubes except those  $\omega$  in the shift orbit of the characteristic sequence. Furthermore, suppose  $\omega \in X_\theta$  is not in the shift orbit of the characteristic sequence. Then  $\text{ice}(\omega) = 2 + \theta$  if and only if the Ostrowski expansion  $(c_k)_{k \geq 1}$  of  $\omega$  contains arbitrarily long strings of consecutive 0s.*

*Proof.* Here we have  $a_1 = 0$  and  $a_j = 1$  for all  $j \geq 2$ . Observe that for  $\omega \in X_\theta$ ,

$$\text{ice}(\omega) = \limsup_{k \rightarrow \infty} y(k).$$

Indeed, this is an immediate consequence of the following:

- • if  $a_{k+1} = c_{k+1} = 1$ , then  $c_k = 0$ , and  $y(k) = x'(k) + 1$ ;
- • if  $c_{k+1} = c_k = 0$ , then  $y(k) = x'(k)$ ;
- • if  $c_{k+1} = 0$  and  $c_k = 1$ , then  $c_{k-1} = 0$ , and  $y(k) = 1 + x'(k - 2)$ .

Let  $\omega$  be a Sturmian sequence of slope  $\theta$ , with Ostrowski expansion  $(c_k)_{k \geq 1}$ , not belonging to the shift orbit of the characteristic sequence. That is,  $(c_k)_{k \geq 1}$  ends with neither  $010100 \dots$  nor  $00000 \dots$ .

The pattern 001 must appear infinitely often in the sequence  $(c_k)_{k \geq 1}$ . Consider an integer  $k$  for which  $(c_{k-2}, c_{k-1}, c_k) = (0, 0, 1)$ . We have

$$y(k) = 1 + \frac{q_{k-2} + q_{k-3} + \sum_{j=2}^{k-3} (1 - c_j)q_{j-1}}{q_{k-2}}.$$

One easily proves by induction that for any positive integer  $\ell$ ,

$$\sum_{j=2}^{\ell} (1 - c_j)q_{j-1} \geq q_{\ell-1} - 1,$$

with equality if and only if  $c_{\ell-i} \equiv \ell - i + 1 \pmod{2}$ , for  $j = 0, 1, \dots, \ell - 1$ . Thus, if  $k$  is large enough that  $(c_j)_{j=1}^{k-3}$  contains two consecutive 0s, the prefix of  $\omega$  of length  $q_{k-2}$  has prefix power

$$y(k) \geq 2 + \frac{q_{k-3} + q_{k-4}}{q_{k-2}} = 3.$$

Consider now an arbitrary index  $k$ . If  $c_k = 0$  then

$$\begin{aligned} y(k) &= 1 + \frac{\sum_{j=2}^{k-1} (1 - c_j)q_{j-1}}{q_k} \\ &\leq 1 + \frac{\sum_{j=2}^{k-1} q_{j-1}}{q_k} \\ &= 1 + \frac{q_{k+1} - 2}{q_k} \\ &< 1 + \theta, \end{aligned}$$

and if  $c_k = 1$  then

$$\begin{aligned} y(k) &= 2 + \frac{\sum_{j=2}^{k-2} (1 - c_j)q_{j-1}}{q_{k-2}} \\ &= 2 + \frac{q_{k-1} - \sum_{j=2}^{k-2} c_j q_{j-1}}{q_{k-2}}. \end{aligned}$$

Since  $\frac{q_{k-1}}{q_{k-2}} \rightarrow \theta$  as  $k \rightarrow \infty$ , we see that  $\text{ice}(\omega) = 2 + \theta$  if and only if  $(c_k)_{k \geq 1}$  contains arbitrarily long strings of consecutive 0s and infinitely many 1s.  $\square$ 

## 5. SMALLEST PREFIX POWERS.

Now we turn our attention to minimizing ice over  $X_\alpha$  and proving Theorem 1.1, which we recall below.

**Theorem 1.1** *Let  $\alpha = [0; a_1, a_2, a_3, \dots]$  be an irrational number and  $X_\alpha$  be the set of all Sturmian sequences of slope  $\alpha$ . Then there is a Sturmian sequence  $\omega \in X_\alpha$  with  $\text{ice}(\omega) = 2$  if and only if for each pair of positive integers  $(s, t)$  with  $s > 1$  there are only finitely many  $k$  for which  $(a_k, a_{k+1}) = (s, t)$  or  $(a_k, a_{k+1}, a_{k+2}) = (1, 1, t)$ .*

We deduce from this theorem that if  $\min(\text{ice}(X_\alpha)) = 2$  then  $\alpha$  has unbounded partial quotients and only finitely many strings of more than than two consecutive 1s in its sequence of partial quotients  $(a_k)_{k \geq 1}$ . The set of  $\alpha$  with this property has measure zero, since every finite sequence of positive integers appears infinitely many times in the sequence of partial quotients of almost every real number (see for instance [11]). In particular, no Sturmian shift with a quadratic slope can contain a sequence of ice equal to 2, and by Proposition 2.11, there are no substitutive Sturmian sequences  $\omega$  with  $\text{ice}(\omega) = 2$ .

**5.1. Some first restrictions.** Given the partial quotients  $a_k$  of  $\alpha$  we must choose the  $c_k$  (satisfying the admissibility condition (1)) so as to minimize the lim sup in Corollary 3.5. A couple of observations will help narrow the playing field:

- • If  $a_k - c_k > 2$  for infinitely many  $k$  then  $\text{ice}(\omega) \geq 3$ . Indeed if  $a_k - c_k \geq 3$ , then  $x'(k-1) \geq \frac{(a_k - c_k)q_{k-1}}{q_{k-1}} \geq 3$ .
- • Given a sequence  $(c_k)$  we can define a new sequence  $c'_k$  by setting

$$c'_k = \begin{cases} c_k & \text{if } a_k = c_k \text{ or } a_{k+1} = c_{k+1} \\ a_k - 1 & \text{otherwise.} \end{cases}$$

The sequence  $c'_k$  also satisfies the admissibility condition (1) and determines a Sturmian sequence of slope  $\alpha$ , and the only quantities in the formula of Corollary 3.5 which are increased by substituting the  $c'_k$  for the  $c_k$  are the ones of the form  $y(k) = 1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_k - c_k q_{k-1}}$  where  $k$  is an index for which  $c'_k \neq c_k$ , in which case  $c'_k = a_k - 1 > c_k$  and

$$\begin{aligned} 1 + \frac{\sum_{j=1}^k (a_j - c'_j) q_{j-1}}{q_k - c'_k q_{k-1}} &= 1 + \frac{\sum_{j=1}^k (a_j - c'_j) q_{j-1}}{q_{k-1} + q_{k-2}} \\ &< 1 + \frac{\sum_{j=1}^k (a_j - c'_j) q_{j-1}}{q_{k-1}} \\ &\leq \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_{k-1}} \end{aligned}$$

so that ice of the new sequence is no greater than that of the given sequence.

Consequently, in our quest to minimize ice over  $X_\alpha$  we need only consider sequences where for each  $k$ 

- •  $c_k \in \{0, a_k - 1, a_k\}$ ,
- • if  $c_k = 0$  or if  $c_{k+1} = a_{k+1}$ , then  $a_k = 1$ .

**5.2. Special slopes.** We describe those slopes  $\alpha$  for which  $X_\alpha$  has a sequence with ice equal to 2. First we rule out some of the noncontenders. As before,  $\alpha = [0; a_1 + 1, a_2, a_3, \dots]$ ,  $x(k) = \mathbf{1}_{a_{k+2} = c_{k+2}} + \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}$ ,  $x'(k) = \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k}$  and  $y(k) = 1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_k - c_k q_{k-1}}$ .

**Proposition 5.1.** *If  $(s, t)$  is a pair of integers with  $s > 1$  such that  $(a_k, a_{k+1}) = (s, t)$  for infinitely many  $k$  then every  $\omega \in X_\alpha$  has  $\text{ice}(\omega) \geq 2 + \frac{1}{2(s+1)(t+1)+1}$ .*

*Proof.* From the results of the previous section, we can restrict ourselves to sequences  $(c_k)_{k \geq 1}$  which satisfy: for all  $k$ , if  $c_k = 0$  then  $a_k = 1$ . Fix now an index  $k$  for which  $a_k > 1$  (and hence  $c_k \geq 1$ ). There are three cases to consider:

**C1:**  $c_{k+2} = a_{k+2}$ . Then  $c_{k+1} = 0$ . We have

$$\begin{aligned} y(k+2) &= 1 + \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_k} \\ &\geq 1 + a_{k+1} + \frac{a_{k-1} q_{k-2}}{q_k} \\ &\geq 1 + a_{k+1} + \frac{1}{2a_k + 1}. \end{aligned}$$

**C2:**  $c_{k+2} \leq a_{k+2} - 2$ . We have

$$\begin{aligned} x(k+1) &\geq a_{k+2} - c_{k+2} + \frac{\sum_{j=1}^{k+1} (a_j - c_j) q_{j-1}}{q_{k+1}} \\ &\geq a_{k+2} - c_{k+2} + \frac{a_k q_{k-1}}{q_{k+1}} \\ &\geq a_{k+2} - c_{k+2} + \frac{1}{2a_{k+1} + 1}. \end{aligned}$$

**C3:**  $c_{k+2} = a_{k+2} - 1$ . Using the fact that  $c_{k+1} < a_{k+1}$ , which follows here from the hypothesis that  $a_k > 1$ , we have

$$\begin{aligned} y(k+2) &= 1 + \frac{q_{k+1} + \sum_{j=1}^{k+1} (a_j - c_j)q_{j-1}}{q_{k+1} + q_k} \\ &\geq 1 + \frac{q_{k+1} + q_k + \sum_{j=1}^k (a_j - c_j)q_{j-1}}{q_{k+1} + q_k} \\ &\geq 2 + \frac{a_{k-1}q_{k-2}}{q_{k+1} + q_k} \\ &\geq 2 + \frac{1}{2(a_k + 1)(a_{k+1} + 1) + 1}. \end{aligned}$$

In every case, one of  $x(k+1)$ ,  $y(k+1)$  and  $y(k+2)$  is at least  $2 + \frac{1}{2(a_k+1)(a_{k+1}+1)+1}$ . The result follows from this fact and Proposition 3.3.  $\square$ 

**Proposition 5.2.** *If  $t$  is an integer such that  $(a_k, a_{k+1}, a_{k+2}) = (1, 1, t)$  for infinitely many  $k$  then every  $\omega \in X_\alpha$  has ice( $\omega$ )  $\geq 2 + \frac{1}{8t+1}$ .*

*Proof.* Fix an index  $k$  for which  $a_k = a_{k+1} = 1$ , and set  $t = a_{k+2}$ . We can save ourselves some labor by noting that in our proof of Proposition 5.1 the assumption  $a_k > 1$  was used only in the third of the three cases, to deduce that  $c_{k+1} < a_{k+1}$ ; in the first two cases the same estimates are valid and we see that one of  $x(k+1)$  and  $y(k+2)$  is at least  $2 + 1/9 \geq 2 + 1/(8a_{k+2} + 1) = 2 + 1/(8t + 1)$ .

In the case that  $c_{k+1} = a_{k+1}$  we must have  $c_{k+2} < a_{k+2}$ ; if we replace  $k$  with  $k+1$  in our proof of Proposition 5.1, we find that one of  $x(k+2)$  and  $y(k+3)$  is at least  $2 + 1/(4(a_{k+2} + 1) + 1) \geq 2 + 1/(8a_{k+2} + 1) = 2 + 1/(8t + 1)$ .  $\square$ 

**5.3. Proof of Theorem 1.1.** Finally, we can prove the main theorem.

*Proof of Theorem 1.1.* One direction follows from the preceding propositions. Let us prove the converse. Let  $\alpha$  be as in the statement of the theorem, that is, for each pair of positive integers  $(s, t)$  with  $s > 1$  there are only finitely many indices  $k$  for which

$$(3) \quad (a_k, a_{k+1}) = (s, t) \text{ or } (a_k, a_{k+1}, a_{k+2}) = (1, 1, t).$$

We shall define the sequence  $(c_k)_{k \geq 1}$  and check that the Sturmian sequence it represents has ice equal to 2. Since ice does not depend on the first values of  $c_k$ , we will define the  $c_k$  for  $k$  large enough such that the pattern 111 no longer appears in  $a_k, a_{k+1}, \dots$ . We just require that the first values of  $(c_k)_{k \geq 1}$  satisfy the admissibility condition (1). Here it is:

$$c_k = \begin{cases} a_k - 1 & \text{if } a_k > 1, a_{k-1} > 1, \\ a_k - 1 & \text{if } a_k > 1, a_{k-1} = a_{k-2} = 1, \\ a_k & \text{if } a_k > 1, a_{k-1} = 1, a_{k-2} > 1, \\ 0 & \text{if } a_k = 1 \text{ and } a_{k-1} > 1 \\ a_k & \text{if } a_k = 1 \text{ and } a_{k-1} = 1. \end{cases}$$

We verify the admissibility condition: If  $c_k = a_k$  then either  $a_k > 1$ ,  $a_{k-1} = 1$  and  $a_{k-2} > 1$  or  $a_k = 1$ ,  $a_{k-1} = 1$  and thus  $a_{k-2} > 1$ ; in both cases we have  $c_{k-1} = 0$ .

Note that  $a_k - c_k \in \{0, 1\}$  for all  $k \geq 1$ , hence  $x'(k) \leq y(k)$  for every  $k \geq 1$ . Assume that  $\text{ice}(\omega) > 2$ . Then there exists  $\varepsilon > 0$  such that  $y(k) \geq 2 + \varepsilon$  holds for infinitely many integers  $k$ ; among those  $k$ , one of the following four possibilities holds for infinitely many of them:

- **A:**  $a_k > 1$  and  $c_k = a_k - 1$ ;
- **B:**  $a_k > 1$  and  $c_k = a_k$ ;
- **C:**  $a_k = a_{k-1} = 1$ ;
- **D:**  $a_k = 1$  and  $a_{k-1} > 1$ .

Case **A**: Suppose  $a_k > 1$  and  $c_k = a_k - 1$ . Then either  $a_{k-1} > 1$  or  $a_{k-1} = a_{k-2} = 1$ . We thus get

$$2 + \varepsilon \leq y(k) \leq 1 + \frac{\sum_{j=1}^k (a_j - c_j) q_{j-1}}{q_{k-1} + q_{k-2}},$$

therefore

$$(1 + \varepsilon)(q_{k-1} + q_{k-2}) \leq \sum_{j=1}^k q_{j-1} \leq q_{k-1} + q_{k-2} + q_{k-3} + \sum_{j=1}^{k-3} q_{j-1}.$$

Since

$$\sum_{j=1}^{k-3} q_{j-1} \leq \sum_{j=1}^{k-3} a_j q_{j-1} \leq q_{k-3} + q_{k-4},$$

we have

$$\varepsilon(q_{k-1} + q_{k-2}) \leq 2q_{k-3} + q_{k-4},$$

hence

$$\varepsilon(a_{k-1} q_{k-2} + a_{k-2} q_{k-3}) \leq 3q_{k-3} \leq 3q_{k-2}.$$

In particular,  $\varepsilon(a_{k-1} q_{k-2}) \leq 3q_{k-2}$  and  $\varepsilon(a_{k-2} q_{k-3}) \leq 3q_{k-3}$  hold for infinitely many  $k$ , therefore there exists a pair of integers  $(s, t)$  such that  $(a_{k-2}, a_{k-1}) = (s, t)$  for infinitely many  $k$ . It follows from our assumption (3) on  $\alpha$  that  $s = 1$ . There are two cases to consider:

- •  $s = t = 1$ , and thus for infinitely many  $k$ ,

$$(4) \quad \begin{aligned} a_k > 1, \quad a_{k-1} &= a_{k-2} = 1, \quad c_k = a_k - 1, \quad c_{k-1} = a_{k-1}, \\ a_{k-3} &> 1, \quad c_{k-2} = 0, \quad c_{k-3} \geq a_{k-3} - 1, \end{aligned}$$

and

$$\begin{aligned} 2 + \varepsilon &\leq y(k) \leq 1 + \frac{q_{k-1} + q_{k-3} + q_{k-4} + \sum_{j=1}^{k-4} (a_j - c_j) q_{j-1}}{q_{k-1} + q_{k-2}} \\ &= 1 + \frac{q_{k-1} + q_{k-2} + \sum_{j=1}^{k-4} (a_j - c_j) q_{j-1}}{q_{k-1} + q_{k-2}}, \end{aligned}$$

and thus

$$\varepsilon(q_{k-1} + q_{k-2}) \leq 2q_{k-4}.$$

As

$$q_{k-1} + q_{k-2} = q_{k-2} + q_{k-3} + q_{k-3} + q_{k-4} = 3q_{k-3} + 2q_{k-4} \geq (3a_{k-3} + 2)q_{k-4},$$

we see that

$$\varepsilon(3a_{k-3} + 2)q_{k-4} \leq 2q_{k-4}.$$

Since this inequality holds for infinitely many  $k$ , there exists an integer  $s' > 1$  such that  $a_{k-3} = s'$ , and  $a_{k-2} = t = 1$  (by (4)) for infinitely many  $k$ , a contradiction with (3).

- •  $s = 1$  and  $t > 1$ . We thus have  $a_k > 1$ ,  $a_{k-1} = t > 1$ ,  $a_{k-2} = 1$ , and  $c_k = a_k - 1$ . One can assume  $a_{k-3} > 1$ , by assumption (3) on  $\alpha$  (the pattern  $11t$  appears only finitely many times). Hence  $c_{k-1} = a_{k-1}$  and  $c_{k-2} = 0$ . We thus obtain by arguing as in case  $s = t = 1$ ,

$$\varepsilon((t+2)a_{k-3} + (t+1))q_{k-4} \leq 2q_{k-4}.$$

Since this inequality holds for infinitely many  $k$ , there exists an integer  $t'$  such that  $a_{k-3} = t'$ ,  $a_{k-2} = 1$  and  $a_{k-1} = t$  for infinitely many  $k$ , a contradiction with (3).

Case **B**: Suppose  $a_k > 1$ ,  $c_k = a_k$ . Then  $a_{k-1} = 1$ ,  $a_{k-2} > 1$  and  $c_{k-1} = 0$ . We have

$$2 + \varepsilon \leq y(k) = 1 + \frac{q_{k-2} + \sum_{j=1}^{k-2}(a_j - c_j)q_{j-1}}{q_{k-2}} = 2 + \frac{\sum_{j=1}^{k-2}(a_j - c_j)q_{j-1}}{q_{k-2}},$$

hence

$$\varepsilon q_{k-2} \leq q_{k-3} + \sum_{j=1}^{k-3}(a_j - c_j)q_{j-1} \leq 3q_{k-3},$$

and

$$\varepsilon a_{k-2} q_{k-3} \leq 3q_{k-3}.$$

Since this inequality holds for infinitely many  $k$ , there exists an integer  $s > 1$  such that  $a_{k-1} = 1$  and  $a_{k-2} = s$  for infinitely many  $k$ , a contradiction with (3).

Case **C**: Suppose  $a_k = a_{k-1} = 1$ . Then, by hypothesis,  $a_{k-2} > 1$ ,  $c_k = 1$  and  $c_{k-1} = 0$ . We have

$$2 + \varepsilon \leq y(k) = 1 + \frac{q_{k-2} + q_{k-3} + \sum_{j=1}^{k-3}(a_j - c_j)q_{j-1}}{q_{k-2}},$$

that is,

$$\varepsilon q_{k-2} \leq 3q_{k-3},$$

and

$$\varepsilon a_{k-2} q_{k-3} \leq 3q_{k-3}.$$

Since this inequality holds for infinitely many  $k$ , there once again exists an integer  $s > 1$  such that for  $a_{k-1} = 1$  and  $a_{k-2} = s$  for infinitely many  $k$ , contrary to hypothesis (3).

Case **D**: Suppose  $a_k = 1$  and  $a_{k-1} > 1$ . Then  $c_k = 0$ . One has

$$2 + \varepsilon \leq y(k) \leq 1 + \frac{q_{k-1} + q_{k-2} + \sum_{j=1}^{k-2}(a_j - c_j)q_{j-1}}{q_k} = 1 + \frac{q_k + \sum_{j=1}^{k-2}(a_j - c_j)q_{j-1}}{q_k},$$

hence

$$\varepsilon q_k \leq q_{k-2} + q_{k-3},$$

and

$$\varepsilon(a_{k-1} + 1)q_{k-2} \leq \varepsilon(q_{k-1} + q_{k-2}) \leq 2q_{k-2}.$$

These inequalities hold for infinitely many  $k$ . It follows that for some  $s > 1$  we have  $a_k = 1$  and  $a_{k-1} = s$  for infinitely many  $k$ , a contradiction with (3).  $\square$ 

**Acknowledgements.** We would like to thank Boris Adamczewski, Jean-Paul Allouche, Fabien Durand and Alain Rémondière for many stimulating discussions.

REFERENCES

- [1] B. ADAMCZEWSKI, Répétitions dans les codages de rotations, *Adv. Appl. Math.* **34** (2005), 1–29.
- [2] B. ADAMCZEWSKI, Y. BUGEAUD, Transcendental continued fractions, preprint 2005.
- [3] J.-P. ALLOUCHE, J. P. DAVISON, M. QUEFFÉLEC, L. Q. ZAMBONI, Transcendence of Sturmian or morphic continued fractions, *J. Number Theory* **91** (2001), 39–66.
- [4] P. ARNOUX, A.M. FISCHER, The scenery flow for geometric structures on the torus: the linear setting, *Chin. Ann. of Math.* **22B** (2001), 1–44.
- [5] P. ARNOUX, G. RAUZY, Représentation géométrique de suites de complexité  $2n + 1$ , *Bull. Soc. Math. France* **119** (1991), 199–215.
- [6] P. ARNOUX, S. FERENCZI, P. HUBERT, Trajectories of rotations, *Acta. Arith.* **87** (1999), 209–217.
- [7] G. BARAT, P. LIARDET, Dynamical systems originated in the Ostrowski alpha-expansion, *Publ. Math. Debrecen*, to appear.
- [8] J. BERSTEL, Recent results in Sturmian words, in *Developments in Language Theory*, (Eds. J. Dassow, A. Salomaa), World Scientific, Singapore (1996), 13–24.
- [9] J. BERSTEL, On the index of Sturmian words, *Jewels are Forever*, Springer, Berlin (1999), 287–294.
- [10] V. BERTHÉ, Autour du système de numération d'Ostrowski, *Bull. Belg. Math. Soc. Simon Stevin* **8** (2001), 209–239.
- [11] P. BILLINGSLEY, *Ergodic theory and information*, John Wiley & Sons Inc., New York, 1965.
- [12] W.-T. CAO, Z.-Y. WEN, Some properties of the factors of Sturmian sequences, *Theoret. Comput. Sci.* **304** (2003), 365–385.
- [13] J. CASSAIGNE, Special factors of sequences with linear subword complexity, *Developments in Language Theory II (DLT'95), Magdeburg (Allemagne)*, World Scientific (1996), 25–34.
- [14] J. CASSAIGNE, Limit values of the recurrence quotient in Sturmian sequences, *Theoret. Comput. Science* **218** (1999), 3–12.
- [15] E. M. COVEN, G. A. HEDLUND, Sequences with minimal block growth, *Math. Systems Theory* **7** (1973), 138–153.
- [16] D. CRISP, W. MORAN, A. POLLINGTON, P. SHIUE, Substitution invariant cutting sequences, *J. Théorie des Nombres de Bordeaux* **5** (1993), 123–137.
- [17] D. DAMANIK, D. LENZ, Uniform spectral properties of one-dimensional quasicrystals, I. Absence of eigenvalues, *Comm. Math. Phys.* **207** (1999), 687–696.
- [18] D. DAMANIK, D. LENZ, The index of Sturmian sequences, *Europ. J. Combinatorics* **23** (2002), 23–29.
- [19] D. DAMANIK, R. KILLIP, D. LENZ, Uniform spectral properties of one-dimensional quasicrystals, III.  $\alpha$ -continuity, *Comm. Math. Phys.* **212** (2000), 191–204.
- [20] I. R. DESCOMBES, Sur la répartition des sommets d'une ligne polygonale régulière non fermée, *Ann. Sci. École Norm. Sup.* **75** (1956), 284–355.
- [21] Y. DUPAIN, V. T. SÓS, On the one-sided boundedness of the discrepancy-function of the sequence  $n\alpha$ , *Acta Arith.* **27** (1980), 363–374.
- [22] F. DURAND, A characterization of substitutive sequences using return words, *Discrete Math.* **179** (1998), 89–101.
- [23] F. DURAND, Linearly recurrent subshifts have a finite number of non-periodic subshift factors, *Ergodic Theory Dynam. Systems* **20** (2000), 1061–1078.
- [24] F. DURAND, Combinatorial and Dynamical study of substitutions around the Theorem of Cobham, Dynamics and Randomness, *Nonlinear Phenomena and Complex Systems*, Kluwer Acad. Pub (2002), 53–94.
- [25] S. FERENCZI, Rank and symbolic complexity, *Ergodic Theory Dynam. Systems* **16** (1996), 663–682.
- [26] P.J. GRABNER, P. LIARDET, R. TICHY, Odometers and systems of numeration, *Acta Arith.* **70** (1995), 103–123.
- [27] C. HOLTON, L. Q. ZAMBONI, Descendants of primitive substitutions, *Theory Comput. Systems* **32** (1999), 133–157.
- [28] S. ITO, H. NAKADA, Approximations of real numbers by the sequence  $n\alpha$  and their metrical theory, *Acta Math. Hung.* **52** (1988), 91–100.

- [29] J. JUSTIN, G. PIRILLO, Fractional powers in Sturmian words, *Theoret. Comput. Science* **223** (2001), 363–376.
- [30] J. LESCA, Sur la répartition modulo 1 des suites  $n\alpha$ , *Séminaire Delange-Pisot-Poitou* (1966–67), Théorie des Nombres, Fasc. 1, Exp. 15, 7 pp.
- [31] J. LESCA, Sur la répartition modulo 1 de la suite  $n\alpha$ , *Acta Arith.* **20** (1972), 345–352.
- [32] M. LOTHAIRE, *Algebraic combinatorics on words*, Cambridge University Press 2002.
- [33] F. MIGNOSI, Infinite words with linear subword complexity, *Theoret. Comput. Science* **65** (1989), 221–242.
- [34] F. MIGNOSI, G. PIRILLO, Repetitions in the Fibonacci infinite word, *RAIRO Inform. Theor. Appl.* **26** (1992), 199–204.
- [35] F. MIGNOSI, A. RESTIVO, S. SALEMI, Periodicity and the golden ratio, *Theoret. Comput. Sci.* **204**(1988), 153–167.
- [36] M. MORSE, G. A. HEDLUND, Symbolic dynamics II: Sturmian trajectories, *Amer. J. Math.* **62** (1940), 1–42.
- [37] A. OSTROWSKI, Bemerkungen zur Theorie der Diophantischen Approximationen, I, II, *Abh. Math. Sem. Hamburg I* (1922), 77–98 and 250–251.
- [38] B. PARVAIX, Substitution invariant Sturmian bisequences, *J. Théorie des Nombres de Bordeaux* **11** (1999), 201–210.
- [39] N. PYTHEAS FOGG, Substitutions in Dynamics, Arithmetics and Combinatorics, (Eds. V. Berthé, C. Mauduit, A. Siegel), *Lecture Note in Mathematics* **1794**, Springer Verlag (2002).
- [40] R. RISLEY, L.Q. ZAMBONI, A generalization of Sturmian sequences; combinatorial structure and transcendence, *Acta Arith.* **95** (2000), 167–184.
- [41] V. T. SÓS, On the distribution mod 1 of the sequence  $n\alpha$ , *Ann. Univ. Sci. Budapest, Eötvös Sect. Math.* **1** (1958), 127–134.
- [42] M. STEWART, Irregularities of uniform distribution, *Acta Math. Acad. Sci. Hung.* **37** (1981), 185–221.
- [43] D. VANDETH, Sturmian words and words with a critical exponent, *Theoret. Comput. Science* **242** (2000), 283–300.
- [44] L. VUILLON, A characterization of Sturmian words by return words, *European J. Combin.* **22** (2001), 263–275.
- [45] Z.-X. WEN, Z.-Y. WEN, Some properties of the singular words of the Fibonacci word, *Europ. J. Combin.* **15** (1994), 1–12.
- [46] S.-i. YASUTOMI, Sturmian sequences which are invariant under some substitutions, *Number theory and its applications*, (Eds. K. Gyory, S. Kanemitsu), Kluwer (1999), 347–373.

LIRMM, 161 RUE ADA, F-34392 MONTPELLIER CEDEX 5, FRANCE

*E-mail address:* berthe@lirmm.fr

DEPARTMENT OF MATHEMATICS, UNIVERSITY OF TEXAS, AUSTIN TX 78712-0257, US

*E-mail address:* cholton@math.utexas.edu

DEPARTMENT OF MATHEMATICS, UNIVERSITY OF NORTH TEXAS, DENTON, TX 76203-5116, US

*E-mail address:* luca@unt.edu