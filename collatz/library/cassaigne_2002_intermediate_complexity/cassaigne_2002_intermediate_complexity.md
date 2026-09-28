# Constructing Infinite Words of Intermediate Complexity

Institut de Mathématiques de Luminy  
CNRS UPR 9016 / FRUMAM  
Case 907, 163 avenue de Luminy  
F-13288 Marseille cedex 9

**Abstract.** We present two constructions of infinite words with a complexity function that grows faster than any polynomial, but slower than any exponential. The first one is rather simple but produces a word which is not uniformly recurrent. The second construction, more involved, produces uniformly recurrent words and allows to choose the growth of the complexity function in a large family.

## 1 Introduction

Let  $A$  be a finite alphabet, and  $\mathbf{u} \in A^{\mathbb{N}}$  an infinite word on  $A$  with indices in  $\mathbb{N}$ . A *factor* of  $\mathbf{u}$  is a finite word that occurs as a block of consecutive letters in  $\mathbf{u}$ . The structure of the language  $F(\mathbf{u})$  of all factors of  $\mathbf{u}$  plays an essential role in the combinatorial and dynamical properties of  $\mathbf{u}$ , and in particular the rate of growth of the associated *complexity function*  $p_{\mathbf{u}}: \mathbb{N} \rightarrow \mathbb{N}$ , where  $p_{\mathbf{u}}(n)$  is the number of factors of  $\mathbf{u}$  of length  $n$  (this function was introduced in [6], but already appears under the name *block growth* in [10]; see also [1]).

The complexity function of an infinite word is a nondecreasing function which obviously satisfies the inequality  $1 \leq p_{\mathbf{u}}(n) \leq \#A^n$ . Moreover, its logarithm is sub-additive, i.e.,  $p_{\mathbf{u}}(m+n) \leq p_{\mathbf{u}}(m)p_{\mathbf{u}}(n)$  for all  $m$  and  $n$  in  $\mathbb{N}$ . Not all such functions can be obtained as complexity functions, however, and characterizing the set of possible complexity functions is a challenging and probably very difficult problem. Only partial results in this direction are known currently, either explicit constructions of sequences having certain particular complexity functions [1,4], or classes of functions that cannot be complexity functions [3].

The complexity function of numerous infinite words has been computed, many of which have *low complexity*, i.e.,  $p_{\mathbf{u}}(n)$  grows at most as a polynomial function of  $n$ . This is in particular the case of Sturmian words [9, Chapter 2], of fixed points of substitutions [6,11], of codings of dynamical systems like interval exchanges and billiards [8], etc., see [1,9] for more examples. Other infinite words have *high complexity*, i.e.,  $p_{\mathbf{u}}(n)$  grows exponentially; for instance, words of topological entropy  $h$  for any  $h > 0$  can be constructed [7] (the topological entropy is the limit  $h_{\text{top}}(\mathbf{u}) = \lim_{n \rightarrow \infty} \ln p_{\mathbf{u}}(n)/n$ ). Another construction [2] yields a word of complexity  $n(\sqrt{2})^n$  up to a bounded factor.

However, not many examples are known which have *intermediate complexity*, i.e., for which  $h_{\text{top}}(\mathbf{u}) = 0$  but  $\ln p_{\mathbf{u}}(n)/\ln n$  is unbounded. Our purpose is to construct such examples. A typical intermediate complexity function would for instance grow as  $2^{\sqrt{n}}$ . We were not able to achieve  $p_{\mathbf{u}}(n) \sim 2^{\sqrt{n}}$ , so instead we will take a weaker notion of growth rate and require only that  $\log p_{\mathbf{u}}(n) \sim \sqrt{n}$ .

In the sequel, we shall denote by  $\ln(t)$  the natural logarithm of  $t$ , and by  $\log(t)$  its logarithm in base 2. Most words considered here are on the alphabet  $A_2 = \{0, 1\}$ .

## 2 First Construction

It is easy to construct a language that contains exactly  $2^k$  words of length  $k^2$ . For instance, let  $Q$  be the set of all words of the form

$$x_1x_200x_30000x_4000000\dots x_k0^{2k-2}$$

where  $x_1x_2\dots x_k$  is any word in  $A_2^k$ . However, this language is not the language of factors of an infinite word. By concatenating all these words in a certain order, we can obtain an infinite word with a complexity at least equal to  $2^{\lceil \sqrt{n} \rceil}$ , but we have no guarantee that the complexity is not much higher due to new factors that appear when concatenating elements of  $Q$ . It is nevertheless possible to control these new factors.

Let  $\mathbf{c} = c_0c_1c_2\dots$  be a binary infinite word on  $A_2$  of maximal complexity, i.e.,  $p_{\mathbf{c}}(n) = 2^n$  for all  $n$ , for instance the binary Champernowne word [5]:

$$\mathbf{c} = 1.10.11.100.101.110.111.1000.1001.1010.1011.1100.1101.1110.1111\dots$$

Consider the family of finite words  $(q_k)$  defined as follows:

$$q_k = c_{k-1}c_{k-2}00c_{k-3}0000\dots c_00^{2k-2}$$

so that  $|q_k| = k^2$ , and the infinite word  $\mathbf{u} = q_1q_2q_3\dots$  obtained by concatenating them in order,

$$\mathbf{u} = 1.1100.010010000.1000100001000000.110000000100000010000000\dots$$

**Theorem 1.** *The complexity function of the infinite word  $\mathbf{u}$  defined above satisfies*

$$2^{\lceil \sqrt{n} \rceil} \leq p_{\mathbf{u}}(n) \leq n^2 2^{\lceil \sqrt{n} \rceil}$$

for all  $n \geq 1$ , and consequently  $\log p_{\mathbf{u}}(n) \sim \sqrt{n}$ .

*Proof.* First, let us check that  $Q \subseteq F(\mathbf{u})$ , which implies the lower bound on  $p_{\mathbf{u}}(n)$ . Let  $x = x_1x_2\dots x_k$  be any word in  $A_2^k$ . Let  $\tilde{x} = x_kx_{k-1}\dots x_2x_1$  be the mirror image (also called retrograde) of  $x$ . Then  $\tilde{x}$  occurs at some position  $j$  in  $\mathbf{c}$ , since  $\mathbf{c}$  has maximal complexity, i.e.,  $c_j = x_k$ ,  $c_{j+1} = x_{k-1}$ , ...,  $c_{j+k-1} = x_1$ . Then $x_1x_200x_30000x_4000000\dots x_k0^{2k-2}$  is a prefix of  $q_{j+k}$ : every element of  $Q$  is a prefix of some  $q_i$ , therefore a factor of  $\mathbf{u}$ .

We now have to establish the upper bound. First observe that when  $1 \leq n \leq 10$ ,

$$p_{\mathbf{u}}(n) \leq 2^n \leq n^2 2^{\lceil \sqrt{n} \rceil}$$

so that we can assume that  $n \geq 11$ . Let us denote by  $a_k$  the length of the prefix  $q_1q_2\dots q_k$ , namely  $a_k = |q_1q_2\dots q_k| = k(k+1)(2k+1)/6$ . Let  $w$  be any factor of length  $n$  of  $\mathbf{u}$ , and consider the position  $j$  of its first occurrence in  $\mathbf{u}$ . We discuss on how the first occurrence of  $w$  intersects the factorisation of  $\mathbf{u}$  by the  $q_i$ 's: three cases are possible.

Case 1. First, if for some  $k \geq 1$  one has  $j \leq a_{k-1} < a_k \leq j+n$ , i.e., if some  $q_k$  occurs entirely inside  $w$ , then  $n \geq |q_k| = k^2$  and  $j \leq a_{k-1} \leq k^3/3 \leq n^{3/2}/3$ . Since  $w$  is entirely determined by  $n$  and  $j$ , the number of such factors for fixed  $n$  is at most  $n^{3/2}/3 + 1$ .

Case 2. Assume now that for some  $k \geq 1$  one has  $a_{k-1} < j < a_k < j+n < a_{k+1}$ , i.e., that the first occurrence of  $w$  is across the boundary between  $q_k$  and  $q_{k+1}$ . Then we can write  $w = w_1w_2$ , where  $w_1$  is a non-empty suffix of  $q_k$  and  $w_2$  is a non-empty prefix of  $q_{k+1}$ . There are two subcases.

Case 2a. If  $k \leq (n+1)/2$ , then  $j < a_k \leq (n+1)(n+2)(n+3)/24$ . As in case 1, since  $w$  is entirely determined by  $n$  and  $j$ , the number of such factors is at most  $(n+3)^3/24$ .

Case 2b. If  $k > (n+1)/2$ , then  $q_k$  ends in  $0^{2k-2}$ , and  $2k-2 \geq n$ , therefore  $w_1 = 0^h$  for some  $h$ . The word  $w_2$  is a prefix of length  $n-h$  of some element of  $Q$ , and for fixed  $n-h$  there are exactly  $2^{\lceil \sqrt{n-h} \rceil}$  possibilities for such a prefix. As  $0 < h < n$ , there are altogether less than  $n2^{\lceil \sqrt{n} \rceil}$  possibilities for  $w$ .

Case 3. Finally, if one has  $a_k \leq j < j+n \leq a_{k+1}$  for some  $k \geq 1$ , i.e., if  $w$  occurs inside some  $q_k$ , there are again two subcases.

Case 3a. If  $w$  contains at most one 1, then  $w = 0^n$  or  $w = 0^h 10^{n-h-1}$ , which makes  $n+1$  possibilities.

Case 3b. If  $w$  contains at least two 1's, then it can be written as

$$w = 0^h c_{k-i-1} 0^{2i} c_{k-i-2} 0^{2i+2} \dots c_{k-i-1} 0^{h'}$$

with  $1 \leq i+1 < i+l \leq k$ , and

$$\begin{aligned} n &= h + (2i+1) + (2i+3) + \dots + (2i+2l-3) + 1 + h' \\ &= h + 2i(l-1) + (l-1)^2 + 1 + h' > (l-1)^2 , \end{aligned}$$

hence  $l \leq \lceil \sqrt{n} \rceil$ , and also  $0 \leq h < n$  and  $0 \leq i \leq (n-2)/2$ . As  $w$  is completely determined by the choice of  $h$ ,  $i$ , and by the word  $c_{k-i-1} c_{k-i-2} \dots c_{k-i-l}$ , there are at most  $(n^2/2) 2^{\lceil \sqrt{n} \rceil}$  possibilities for  $w$ .

$$p_{\mathbf{u}}(n) \leq n^{3/2}/3 + 1 + (n+3)^3/24 + n2^{\lceil \sqrt{n} \rceil} + n + 1 + (n^2/2)2^{\lceil \sqrt{n} \rceil} \leq n^2 2^{\lceil \sqrt{n} \rceil} \text{ for } n \geq 11$$

since  $n^{3/2}/3 + 1 + n + 1 \leq (n^2/8)2^{\lceil \sqrt{n} \rceil}$ ,  $(n+3)^3/24 \leq (n^2/8)2^{\lceil \sqrt{n} \rceil}$ , and  $n2^{\lceil \sqrt{n} \rceil} \leq (n^2/4)2^{\lceil \sqrt{n} \rceil}$  when  $n \geq 11$ . ■

The construction in Theorem 1 has one major drawback: it is often desired, especially for applications in ergodic theory, to have *recurrent* words (where every factor occurs infinitely often), and preferably *uniformly recurrent* words (where every factor occurs infinitely often with bounded gaps; the symbolic dynamical systems generated by such words are also called *minimal* [9, Chapter 1]). Unfortunately, the infinite word  $\mathbf{u}$  is not uniformly recurrent, and not even recurrent.

**Proposition 1.** *The infinite word  $\mathbf{u}$  contains infinitely many factors of the form  $10^h 11$ , and each of them occurs only once.*

*Proof.* Let  $j$  be the smallest index such that  $c_j = 1$ . Then  $q_1 q_2 \dots q_j = 0^{a_j}$ , and for any  $k > j$ ,  $q_k$  ends in  $10^{2(j+1)k-j^2-2j-2}$ . By construction, 11 can only occur at the beginning of some  $q_k$ , and it does occur at the beginning of infinitely many of them. Thus at each of these  $q_k$ 's there is an occurrence of  $10^{2(j+1)k-j^2-4j-2} 11$ , and this word occurs nowhere else. ■

It is however possible, with a little modification of the construction, to ensure recurrence. Uniform recurrence is much more difficult to achieve, since it forbids the use of spacer blocks like  $0^h$ : we shall see how to overcome this problem in the next section.

Let us first define a recurrent infinite word  $\mathbf{v}$  on the infinite alphabet  $\mathbb{N}$ . This word, sometimes called the *Infinibonacci word*, or *dyadic valuation word*, is a very useful tool to construct infinite words with various properties. Define first a sequence of finite words  $z_j$  on  $\mathbb{N}$  (known as *Zimin words* or *sesquipowers* [9, Chapters 3 and 4]) by  $z_1 = 0$  and  $z_{j+1} = z_j j z_j$ . Then  $\mathbf{v}$  is the limit of the sequence of words  $(z_j)$ . Alternatively,  $\mathbf{v} = v_1 v_2 v_3 \dots$  where  $v_n$  is the dyadic valuation of  $n$ , i.e., the largest integer  $h$  such that  $2^h$  divides  $n$ . A prefix of  $\mathbf{v}$  is as follows:

$$\mathbf{v} = 01020103010201040102010301020105010201030102010401020103 \dots$$

Let now  $\mathbf{u}' = q_1 q_2 q_1 q_3 q_1 q_2 q_1 q_4 q_1 q_2 q_1 \dots$  be the image of  $\mathbf{v}$  under the substitution  $\psi$  that maps  $j$  to  $q_{j+1}$ , where  $q_{j+1}$  is defined as before:

$$\mathbf{u}' = 1.1100.1.010010000.1.1100.1.1000100001000000.1.1100.1 \dots$$

**Theorem 2.** *The infinite word  $\mathbf{u}'$  defined above is recurrent, and its complexity function satisfies*

$$2^{\lceil \sqrt{n} \rceil} \leq p_{\mathbf{u}'}(n) \leq n^2 2^{\lceil \sqrt{n} \rceil}$$

for all  $n \geq 1$ , and consequently  $\log p_{\mathbf{u}'}(n) \sim \sqrt{n}$ .

*Proof.* The proof is very similar to that of Theorem 1. The lower bound is proved by exactly the same argument. For the upper bound, we can again assume that  $n \geq 11$ .

Let  $w$  be any factor of length  $n$  of  $\mathbf{u}'$ . We discuss again on how  $w$  intersects the factorisation of  $\mathbf{u}'$  by the  $q_i$ 's. This time, instead of the position of the first occurrence of  $w$  in  $\mathbf{u}'$ , consider  $k$ , the smallest integer such that  $w$  is a factor of  $\psi(z_k)$ . By hypothesis,  $w$  is not a factor of  $\psi(z_{k-1})$  so it intersects  $q_k$  (recall that  $\psi(z_k) = \psi(z_{k-1})\psi(k-1)\psi(z_{k-1}) = \psi(z_{k-1})q_k\psi(z_{k-1})$ ). There are now four cases.

Case 1. Assume first that  $w = w_1q_kw_2$ , where  $w_1$  is a suffix of  $\psi(z_{k-1})$  and  $w_2$  is a prefix of  $\psi(z_{k-1})$ . Then  $w_1$  and  $w_2$  are entirely defined by their length, since  $\psi(z_{k-1})$  is both a prefix and a suffix of  $\psi(z_j)$  for all  $j \geq k-1$  (actually,  $w_2$  is a prefix of  $\mathbf{u}'$ , and  $w_1$  a suffix of the leftward infinite word  $\psi(\tilde{\mathbf{v}})$ ). So  $w$  itself is entirely defined by  $h = |w_1|$  and  $k$  (from which  $|w_2|$  can be deduced). As in case 1 of the proof of Theorem 1, we have  $n \geq |q_k| = k^2$ , so  $1 \leq k \leq \sqrt{n}$ , and  $0 \leq h < n$ , therefore the number of possibilities for  $w$  is at most  $n^{3/2}$ .

Case 2. Assume now that  $w$  occurs as a factor of  $q_k\psi(z_{k-1})$ , without being a factor of  $q_k$ . Then  $w = w_1w_2$ , where  $w_1$  is a suffix of  $q_k$  and  $w_2$  is a prefix of  $\psi(z_{k-1})$ . The factor  $w$  is entirely determined by  $k$  and  $h = |w_2|$ , with  $0 < h < n$ . There are two subcases.

Case 2a. If  $k \leq (n+1)/2$ , then the number of possibilities is at most  $n(n+1)/2$ .

Case 2b. If  $k > (n+1)/2$ , then  $q_k$  ends in  $0^{2k-2}$ , and  $2k-2 \geq n$ , therefore  $w_1 = 0^{n-h}$ . Then  $w$  is entirely determined by  $h$  and there are at most  $n$  such factors.

Case 3. Assume now that  $w$  occurs as a factor of  $\psi(z_{k-1})q_k$ , without being a factor of  $q_k$ . Then  $w = w_1w_2$ , where  $w_1$  is a suffix of  $\psi(z_{k-1})$  and  $w_2$  is a prefix of  $q_k$ . The factor  $w$  is entirely determined by  $w_2$  and  $h = |w_1|$ , with  $0 < h < n$ . As in case 2b of the proof of Theorem 1, we have less than  $n2^{\lceil \sqrt{n} \rceil}$  possibilities for  $w$ .

Case 4. Finally, if  $w$  is a factor of  $q_k$ , then as in case 3 of the proof of Theorem 1, the number of possibilities is bounded by  $n + 1 + (n^2/2)2^{\lceil \sqrt{n} \rceil}$ .

Summing all these bounds, we get

$$\begin{aligned} p_{\mathbf{u}'}(n) &\leq n^{3/2} + n(n+1)/2 + n + n2^{\lceil \sqrt{n} \rceil} + n + 1 + (n^2/2)2^{\lceil \sqrt{n} \rceil} \\ &\leq n^2 2^{\lceil \sqrt{n} \rceil} \text{ for } n \geq 11 \end{aligned}$$

since  $n^{3/2} + n(n+1)/2 + n + n + 1 \leq (n^2/4)2^{\lceil \sqrt{n} \rceil}$  and  $n2^{\lceil \sqrt{n} \rceil} \leq (n^2/4)2^{\lceil \sqrt{n} \rceil}$  when  $n \geq 11$ . ■

### 3 Second Construction

To get uniformly recurrent words, we need a new construction without arbitrarily long spacer blocks  $0^h$ . Instead, we will use prefixes of the infinite word

Also, we will choose a more general setting and construct not just one complexity function of intermediate growth, but a whole family of such functions.

For simplicity, we shall use the notation  $f(t) \gg g(t)$ , or  $g(t) \ll f(t)$ , meaning that  $g(t)/f(t)$  tends to 0 when  $t$  tends to  $+\infty$ .

- (i)  $\varphi(t) \gg \log t$ ;
- (ii)  $\varphi$  is differentiable, except possibly at  $0$ ;
- (iii)  $\varphi'(t) \ll t^{-\beta}$  for some positive constant  $\beta$ ;
- (iv)  $\varphi'$  is decreasing.

*Then there exists a uniformly recurrent infinite word  $\mathbf{u} \in A_2^{\mathbb{N}}$  such that*

$$\log p_{\mathbf{u}}(n) \sim \varphi(n) .$$

In particular,  $\varphi(n)$  can be taken equal to  $n^\alpha$  for any  $\alpha$  with  $0 < \alpha < 1$ , which includes the case  $\varphi(n) = \sqrt{n}$ . This construction can also be used with slower growing functions like  $\varphi(n) = (\log(n+3))^2$ . More exotic functions are also possible, for instance  $\varphi(n) = (n+10)^{1/2+\cos(\ln(\ln(n+10)))/4}$ , which oscillates very slowly between  $n^{1/4}$  and  $n^{3/4}$ .

*Proof.* Without loss of generality, we can assume that  $\varphi(0) = 0$ ,  $\varphi(1) = 1$ , and  $\varphi(t) > \log t$  for all  $t > 0$ . Note that  $\varphi$  is increasing and continuous, so that its inverse function  $\varphi^{-1}$  is well-defined.

We define inductively the substitution  $\psi: \mathbb{N}^* \rightarrow A_2^*$  and the family  $(x_k)_{k \in \mathbb{N}}$  of prefixes of the dyadic valuation word  $\mathbf{v}$  (see Section 2) as follows:

- –  $\psi(0) = 0$ ,  $\psi(1) = 1$ ;
- –  $x_k$  is the longest prefix of  $\mathbf{v}$  such that

$$|\psi(x_k)| \leq \max(\varphi^{-1}(k+1) - \varphi^{-1}(k) - 1, 0) ;$$

- – for all  $j \geq 1$ ,  $\psi(2j) = \psi(x_{\lfloor \log j \rfloor})0\psi(j)$  and  $\psi(2j+1) = \psi(x_{\lfloor \log j \rfloor})1\psi(j)$ .

Let then  $\mathbf{u} = \psi(\mathbf{v})$ . We have to prove that this indeed defines an infinite word  $\mathbf{u}$  (see Lemma 1 below), and that  $\mathbf{u}$  has the desired properties (see Lemmas 4 and 7 below).

**Lemma 1.** *The infinite word  $\mathbf{u}$  is well-defined.*

*Proof.* We have to check that the inductive definition is correct. To determine  $x_k$ , we need to be able to compute the length of the image under  $\psi$  of long enough prefixes of  $\mathbf{v}$ . Obviously, the constructed substitution  $\psi$  will be non-erasing (the image of a letter is never the empty word), so that  $|\psi(z_i)| \geq |z_i| = 2^i - 1$ . Since we assumed that  $\varphi(t) > \log t$ , we have  $\varphi^{-1}(k+1) - \varphi^{-1}(k) - 1 < 2^{k+1} - 1 \leq |\psi(z_{k+1})|$ . Therefore  $x_k$  can only be a proper prefix of  $z_{k+1}$ , and to determine it exactly we need only the lengths of the images of letters occurring in  $z_{k+1}$ , that is up to  $k$ . In particular,  $x_0$  and  $x_1$  are readily defined.

Now, assume that, for some  $j \geq 1$ ,  $\psi(i)$  is known for  $i < 2j$ . We can then compute  $\psi(x_{\lfloor \log j \rfloor})$  (since  $\lfloor \log j \rfloor < 2j$ ), and we know  $\psi(j)$ , therefore we can compute  $\psi(2j)$  and  $\psi(2j+1)$ . ■

$$b_k = -1 + \int_k^{k+1} \frac{1}{\varphi'(\varphi^{-1}(t))} dt .$$

As  $\varphi'$  is decreasing and tends to 0,  $\varphi$  is increasing and so is  $\frac{1}{\varphi} \circ \varphi^{-1}$ . Therefore the sequence  $(b_k)$  is increasing, so that by construction  $x_k$  is a prefix of  $x_{k+1}$  and thus  $(|x_k|)$  is nondecreasing. Note that as  $b_0 = 0$ ,  $b_k$  is never negative and  $\max(b_k, 0) = b_k$ .

The assumption  $\varphi'(t) \ll t^{-\beta}$  implies that  $\varphi(t) \ll t^{1-\beta} \ll t$ . If  $(b_k)$  were bounded by a constant  $C$ , then for all  $k$  we would have

$$\varphi^{-1}(k) = \sum_{i=0}^{k-1} (b_i + 1) \leq k(C+1) ,$$

and consequently  $\varphi(k(C+1)) \geq k$ , in contradiction with  $\varphi(t) \ll t$ . Therefore  $(b_k)$  tends to infinity, and so does  $(|x_k|)$ . ■

**Lemma 3.** *The sequence  $(|\psi(j)|)$  is nondecreasing. Moreover, for  $j \geq 1$ ,  $|\psi(j)|$  depends only on  $\lfloor \log j \rfloor$  and*

$$1 + \varphi^{-1}(\lfloor \log j \rfloor) - \lfloor \log j \rfloor(1 + \varphi^{-1}(\lfloor \log \lfloor \log j \rfloor \rfloor)) \leq |\psi(j)| \leq 1 + \varphi^{-1}(\lfloor \log j \rfloor) .$$

*Proof.* By construction, for all  $j \geq 1$  we have  $|\psi(2j)| = |\psi(2j+1)| > |\psi(j)|$ . By induction on  $k \in \mathbb{N}$ , we deduce that  $|\psi(j)|$  is constant for  $j$  between  $2^k$  and  $2^{k+1} - 1$ , and that the sequence  $(|\psi(2^k)|)$  is strictly increasing. More precisely,  $|\psi(2^{k+1})| - |\psi(2^k)| = |\psi(x_k)| + 1 \leq \varphi^{-1}(k+1) - \varphi^{-1}(k)$ , hence  $|\psi(j)| \leq 1 + \varphi^{-1}(\lfloor \log j \rfloor)$ .

Let  $a$  be the letter that follows  $x_k$  in  $\mathbf{v}$ . By definition of  $x_k$ ,  $|\psi(x_k a)| > \varphi^{-1}(k+1) - \varphi^{-1}(k) - 1$ . As  $x_k$  is a proper prefix of  $z_{k+1}$  (see the proof of Lemma 1),  $a$  is at most  $k$  so  $|\psi(a)| \leq 1 + \varphi^{-1}(\lfloor \log k \rfloor)$ . Then

$$\begin{aligned} |\psi(x_k)| &= |\psi(x_k a)| - |\psi(a)| \\ &\geq \varphi^{-1}(k+1) - \varphi^{-1}(k) - 1 - (1 + \varphi^{-1}(\lfloor \log k \rfloor)) . \end{aligned}$$

Summing, we get

$$\begin{aligned} |\psi(2^k)| &= 1 + \sum_{h=0}^{k-1} (|\psi(x_h)| + 1) \\ &\geq 1 + \varphi^{-1}(k) - k(1 + \varphi^{-1}(\lfloor \log k \rfloor)) , \end{aligned}$$

hence the lower bound on  $|\psi(j)|$ . ■

*Proof.* Let  $w$  be a factor of **u**. We want to prove that  $w$  occurs in **u** with bounded gaps.

By Lemma 2, there exists an index  $k_0$  such that the prefix  $\psi(x_{k_0})$  of **u** is long enough to contain the first occurrence of  $w$ . Let  $j_0 = 2^{k_0+1}$ . Then, for all  $j \geq j_0$ ,  $\psi(x_{k_0})$  is a prefix of  $\psi(x_{\lfloor \log j \rfloor - 1})$ , which in turn, by construction of  $\psi$ , is a prefix of  $\psi(j)$ . So  $w$  is a factor of  $\psi(j)$  for all  $j \geq j_0$ .

Let now  $L = |\psi(j_0 z_{j_0} j_0)|$ . We claim that every factor of **u** of length  $L$  contains an occurrence of  $w$ . Let  $y$  be such a factor, and consider the first occurrence of  $y$  in **u**. Two cases are possible:

Case 1. The first occurrence of  $y$  intersects at least two images of letters. Then  $y = s\psi(r)p$ , where  $s$  is a suffix of  $\psi(j_1)$ ,  $p$  is a prefix of  $\psi(j_2)$ ,  $j_1$  and  $j_2$  are two letters, and  $j_1 r j_2$  is a factor of **v**. Since  $|y| = L$ , at least one of the following three inequalities holds:

- Case 1a.  $|s| \geq |\psi(j_0)|$ . Then, by Lemma 3,  $j_1 \geq j_0$ . Let  $h$  be the largest integer such that  $j_1 \geq 2^h j_0$ , and  $j = \lfloor 2^{-h} j_1 \rfloor$ , so that  $|\psi(j)| = |\psi(j_0)|$ . Both  $s$  and  $\psi(j)$  are suffixes of  $\psi(j_1)$ , and  $s$  is longer, so  $\psi(j)$  is a suffix of  $s$ . As  $\psi(j)$  contains  $w$ , so does  $y$ .
- Case 1b.  $|p| \geq |\psi(j_0)|$ . Then, by Lemma 3,  $j_2 \geq j_0$ . Both  $p$  and  $\psi(x_{k_0})$  are prefixes of  $\psi(j_2)$ , and  $p$  is longer, so  $\psi(x_{k_0})$  is a prefix of  $p$ . As  $\psi(x_{k_0})$  contains  $w$ , so does  $y$ .
- Case 1c.  $|\psi(r)| > |\psi(z_{j_0})|$ . Then  $r$  cannot be a factor of  $z_{j_0}$ , so it must contain some letter  $j \geq j_0$  (indeed, all factors of **v** that do not contain any letter larger than or equal to  $j_0$  are factors of  $z_{j_0}$ ). Then  $y$  contains  $\psi(r)$  which contains  $\psi(j)$  which in turn contains  $w$ .

Case 2. The first occurrence of  $y$  is inside some  $\psi(j)$ . Recall that

$$\psi(j) = \psi(x_{\lfloor \log j \rfloor - 1})e\psi(\lfloor j/2 \rfloor)$$

where  $e = j \bmod 2 \in A_2$ . Since this is the first occurrence of  $y$ , it is neither inside  $\psi(x_{\lfloor \log j \rfloor - 1})$ , nor inside  $\psi(\lfloor j/2 \rfloor)$ , as both have already occurred before. So  $y$  can be written as  $y = s\psi(r)ep$ , where  $s$  is a suffix of  $\psi(j_1)$  for some letter  $j_1$ ,  $p$  is a prefix of  $\psi(\lfloor j/2 \rfloor)$ , and  $j_1 r$  is a suffix of  $x_{\lfloor \log j \rfloor - 1}$ . Since  $|y| = L$ , at least one of the following three inequalities hold:

- Case 2a.  $|s| \geq |\psi(j_0)|$ . Then, as in case 1a above,  $w$  occurs in  $y$ .
- Case 2b.  $|p| \geq |\psi(j_0)|$ . Then, as in case 1b above (with  $j_2 = \lfloor j/2 \rfloor$ ),  $w$  occurs in  $y$ .
- Case 2c.  $|\psi(r)| > |\psi(z_{j_0})|$ . Then, as in case 1c above,  $w$  occurs in  $y$ .

In all cases, we have found an occurrence of  $w$  in  $y$ . ■

For all  $n \in \mathbb{N}$ , define the quantities

$$k(n) = \min\{k : |\psi(2^k)| \geq n\}$$

$$m(n) = \min\{k : |\psi(x_{k-1})| \geq n\} .$$

**Lemma 5.** *The functions  $k(n)$  and  $m(n)$  satisfy the following relations:  $k(n) \sim \varphi(n)$  and  $m(n) \ll n^\alpha$  for some  $\alpha > 0$ .*

*Proof.* Observe first that  $|\psi(2^k)| \geq k + 1$ , and thus  $k(n) \leq n - 1$ . Applying Lemma 3 successively to  $j = 2^{k(n)}$  and  $j = 2^{k(n)-1}$ , we get

$$n \leq |\psi(2^{k(n)})| \leq 1 + \varphi^{-1}(k(n))$$

and

$$1 + \varphi^{-1}(k(n) - 1) - (k(n) - 1)(1 + \varphi^{-1}(\lfloor \log(k(n) - 1) \rfloor)) \leq |\psi(2^{k(n)-1})| \leq n - 1 .$$

The first line yields  $k(n) \geq \varphi(n - 1)$ , which is equivalent to  $\varphi(n)$  since  $\varphi'(t) \ll \varphi(t)$ . The second one yields

$$\begin{aligned} k(n) - 1 &\leq \varphi(n - 2 + (k(n) - 1)(1 + \varphi^{-1}(\lfloor \log(k(n) - 1) \rfloor))) \\ &\leq \varphi(n + k(n)(1 + \varphi^{-1}(\log n))) . \end{aligned}$$

Condition (iv), i.e., the concavity of  $\varphi$ , allows to replace  $\varphi$  with its order one expansion at  $n$ :

$$k(n) - 1 \leq \varphi(n) + \varphi'(n)k(n)(1 + \varphi^{-1}(\log n)) .$$

By condition (iii),  $\varphi'(n) \ll n^{-\beta}$ , and by condition (i),  $\varphi^{-1}(\log n) \ll n^\eta$  for any  $\eta > 0$ , so the order one term is neglectable with respect to  $k(n)$ , and we conclude that  $k(n) \sim \varphi(n)$ .

In the proof of Lemma 3, we saw that

$$|\psi(x_k)| \geq \varphi^{-1}(k + 1) - \varphi^{-1}(k) - 1 - (1 + \varphi^{-1}(\lfloor \log k \rfloor)) .$$

A small computation using condition (iii) and the integral formula in the proof of Lemma 2 shows that  $\varphi^{-1}(k + 1) - \varphi^{-1}(k) \gg (\varphi^{-1}(k))^\beta \gg k^\beta$ . Then

$$k^\beta \ll |\psi(x_k)| + 2 + \varphi^{-1}(\lfloor \log k \rfloor) .$$

Let now  $k = m(n) - 2$ , so that  $|\psi(x_k)| \leq n - 1$ . We get

$$(m(n) - 2)^\beta \ll n + 1 + \varphi^{-1}(\lfloor \log(m(n) - 2) \rfloor)$$

where the term  $\varphi^{-1}(\lfloor \log(m(n) - 2) \rfloor)$  is neglectable in front of  $m(n)$  by condition (i), so  $m(n) \ll n^{1/\beta}$ . ■

For  $n \in \mathbb{N}$ , let  $\pi(n)$  be the total number of words of length  $n$  which are prefixes of  $\psi(j)$  for some  $j$ , and similarly  $\sigma(n)$  be the total number of words of length  $n$  which are suffixes of  $\psi(j)$  for some  $j$ .

*Proof.* If  $w$  is a suffix of length  $n$  of  $\psi(j)$ , then  $j \geq 2^{k(n)}$  (otherwise  $\psi(j)$  would be too short). Let  $j' = \lfloor 2^{k(n)-\lfloor \log j \rfloor} \rfloor$ , so that  $2^{k(n)} \leq j' < 2^{k(n)+1}$  and  $\psi(j')$  is a suffix of  $\psi(j)$ . Then  $w$  is the suffix of length  $n$  of  $\psi(j')$ , and all these suffixes are different, so there are exactly  $2^{k(n)}$  possibilities for  $w$ .

If  $w$  is a prefix of length  $n$  of  $\psi(j)$ , then  $j \geq 2^{k(n)}$  as above. On the other hand, if  $j \geq 2^{m(n)}$ , then  $|\psi(x_{\lfloor \log j \rfloor - 1})| \geq n$  and  $w$  is a prefix of  $\psi(x_{\lfloor \log j \rfloor - 1})$ , hence of  $\mathbf{u}$ , so it is uniquely defined. If  $2^{k(n)} \leq j < 2^{m(n)}$ , then  $w$  is a prefix of  $\psi(x_k)e_1\psi(x_{k-1})e_2 \dots \psi(x_{k-h+1})e_h\psi(x_{k-h})$ , where  $k = \lfloor \log j \rfloor - 1 < m(n) - 1$ ,  $h$  is the largest integer such that  $|\psi(x_k)e_1\psi(x_{k-1})e_2 \dots \psi(x_{k-h+1})e_h| \leq n$ , and  $e_1e_2 \dots e_h \in A_2^h$ . The integer  $h$  is at most  $k + 1$ , with in that case the convention  $x_{-1} = 1$ . By Lemma 2,

$$\begin{aligned} |\psi(x_k)e_1\psi(x_{k-1})e_2 \dots \psi(x_{k-h+1})e_h| &\geq |\psi(x_{h-1})e_1\psi(x_{h-2})e_2 \dots \psi(x_0)e_h| \\ &= |\psi(2^h)| - 1 , \end{aligned}$$

so  $|\psi(2^h)| \leq n + 1$ , which implies that  $h < k(n + 2)$ . Since  $w$  is entirely defined by  $k$  and  $e_1e_2 \dots e_h$ , there are at most  $m(n)2^{k(n+2)}$  possibilities for such a  $w$ . ■

**Lemma 7.** *The complexity function of  $\mathbf{u}$  satisfies  $\log p_{\mathbf{u}}(n) \sim \varphi(n)$ .*

*Proof.* A lower bound is given by Lemmas 5 and 6: obviously  $p(n) \geq \sigma(n)$  and  $\log \sigma(n) = k(n) \sim \varphi(n)$ .

Let  $w$  be a factor of length  $n \geq 2$  of  $\mathbf{u}$ . As in the proof of Theorem 2, we consider  $j$ , the smallest integer such that  $w$  is a factor of  $\psi(z_{j+1})$ . By hypothesis,  $w$  is not a factor of  $\psi(z_j)$  so it intersects  $\psi(j)$ . There are four cases, partly similar to the four cases of Theorem 2:

- Case 1. Assume first that  $w = w_1\psi(j)w_2$ , where  $w_1$  is a suffix of  $\psi(z_j)$  and  $w_2$  is a prefix of  $\psi(z_j)$ . Then  $w_1$  and  $w_2$  are entirely defined by their length, and  $w$  itself is entirely defined by  $h = |w_1|$  and  $j$ . As  $|\psi(j)| \leq n$ , we have  $j < 2^{k(n+1)}$ , so the number of possibilities for  $w$  is at most  $n2^{k(n+1)}$ .
- Case 2. Assume now that  $w$  occurs as a factor of  $\psi(jz_j)$ , without being a factor of  $\psi(j)$ . Then  $w = w_1w_2$ , where  $w_1$  is a suffix of  $\psi(j)$  and  $w_2$  is a prefix of  $\psi(z_j)$ . The factor  $w$  is entirely determined by  $w_1$ , so there are  $\sum_{h=1}^n \sigma(h)$  possibilities. By Lemma 6, this is bounded by  $n2^{k(n)}$ .
- Case 3. Assume now that  $w$  occurs as a factor of  $\psi(z_jj)$ , without being a factor of  $\psi(j)$ . Then  $w = w_1w_2$ , where  $w_1$  is a suffix of  $\psi(z_j)$  and  $w_2$  is a prefix of  $\psi(j)$ . The factor  $w$  is entirely determined by  $w_2$ , so there are  $\sum_{h=1}^n \pi(h)$  possibilities. By Lemma 6, this is bounded by  $n(1 + m(n)2^{k(n+2)})$ .
- Case 4. Finally, if  $w$  is a factor of  $\psi(j)$ , necessarily (see case 2 in the proof of Lemma 4)  $w$  can be written as  $w = w_1ew_2$ , where  $w_1$  is a suffix of  $\psi(x_{\lfloor \log j \rfloor - 1})$ ,  $e = j \bmod 2 \in A_2$ , and  $w_2$  is a prefix of  $\psi(\lfloor j/2 \rfloor)$ . We now discuss on  $j$ .

Case 4a. If  $j \geq 2^{m(n)+1}$ , then  $n \leq |\psi(x_{\lfloor \log j \rfloor - 2})|$ , and  $w_2$  is a prefix of  $\psi(x_{\lfloor \log j \rfloor - 2})$ , hence also of  $\mathbf{u}$ , so it is entirely determined by its length. Let  $j'$  be the largest letter such that  $\psi(j')$  intersects  $w_1$  (viewed as a suffix of  $\psi(x_{\lfloor \log j \rfloor - 1})$ ): then there is a prefix  $r$  of  $z_{j'}$  such that  $z_{j'}j'r$  is a suffix of  $x_{\lfloor \log j \rfloor - 1}$ ,  $w_1$  is a suffix of  $\psi(z_{j'}j'r)$ , and  $w_1$  is not a suffix of  $\psi(r)$ . There are again two subcases.

Case 4a1.  $\psi(j'r)$  is a proper suffix of  $w_1$ . Then, as in case 1 above,  $w_1$  is entirely defined by its length,  $j'$ , and  $|r|$ . As  $|\psi(j')| < n$ , we have  $j' < 2^{k(n)}$ , so the number of possibilities for  $w$  is at most  $2n^2 2^{k(n)}$ .

Case 4a2.  $w_1$  is a suffix of  $\psi(j'r)$ . Then  $w_1 = w_3\psi(r)$ , where  $w_3$  is a suffix of  $\psi(j')$ , and  $w$  is entirely defined by  $w_3$ ,  $|r|$ , and  $e$  (from which  $|w_2|$  can be deduced). The number of possibilities is therefore at most  $2n^2 2^{k(n)}$ .

Case 4b. If  $j < 2^{m(n)+1}$ , then  $1 \leq \lfloor \log j \rfloor \leq m(n)$ . Given its length, the word  $w_1$  is entirely determined by  $\lfloor \log j \rfloor$ , so there are at most  $m(n)$  possibilities for it. There are  $\pi(|w_2|)$  possibilities for  $w_2$  given its length, and by Lemma 6 this is bounded by  $1 + m(n)2^{k(n+2)}$ . Consequently the number of possibilities for  $w$  is at most  $2nm(n)(1 + m(n)2^{k(n+2)})$ .

Summing all these bounds, we get

$$\begin{aligned} p_{\mathbf{u}}(n) &\leq n2^{k(n+1)} + n2^{k(n)} + n(1 + m(n)2^{k(n+2)}) + \\ &\quad 2n^2 2^{k(n)} + 2n^2 2^{k(n)} + 2nm(n)(1 + m(n)2^{k(n+2)}) \\ &\leq 12n^2 m(n)2^{k(n+2)} . \end{aligned}$$

By Lemma 5,  $m(n)^2 \ll n^{2\alpha}$  so  $\log(12n^2 m(n)^2)$  grows logarithmically in  $n$ , which is neglectable with respect to  $\varphi(n)$ . It remains

$$\log p_{\mathbf{u}}(n) \sim k(n + 2) \sim \varphi(n) .$$

■

Lemmas 1, 4, and 7 conclude the proof of Theorem 3. ■

*Example.* Let  $\varphi(n) = \sqrt{n}$ . Then  $x_k$  is the longest prefix of  $\mathbf{v}$  such that  $|\psi(x_k)| \leq 2k$ . The first values of  $\psi(j)$  and  $x_k$  are computed below:

- – by definition,  $\psi(0) = 0$  and  $\psi(1) = 1$ ;
- –  $x_0 = \varepsilon$ ,  $\psi(x_0) = \varepsilon$ ,  
   $x_1 = 01$ ,  $\psi(x_1) = 01$ ;
- –  $\psi(2) = \psi(x_0)0\psi(1) = 01$ ,  
   $\psi(3) = \psi(x_0)1\psi(1) = 11$ ,  
   $\psi(4) = \psi(x_1)0\psi(2) = 01001$ ,  
   $\psi(5) = \psi(x_1)1\psi(2) = 01101$ ,  
   $\psi(6) = \psi(x_1)0\psi(3) = 01011$ ,  
   $\psi(7) = \psi(x_1)1\psi(3) = 01111$ ;
- –  $x_2 = 010$ ,  $\psi(x_2) = 010$  (as  $\psi(0102) = 01001$  is too long),  
   $x_3 = 01020$ ,  $\psi(x_3) = 010010$ ,

$$\begin{aligned}
 x_4 &= 0102010, \psi(x_4) = 01001010, \\
 x_5 &= 01020103, \psi(x_5) = 0100101011, \\
 x_6 &= 0102010301, \psi(x_6) = 010010101101, \\
 x_7 &= 01020103010, \psi(x_7) = 0100101011010, \\
 x_8 &= 0102010301020, \psi(x_8) = 0100101011010010, \\
 x_9 &= 010201030102010, \psi(x_9) = 010010101101001010, \\
 x_{10} &= x_{11} = x_9 \text{ (as } |\psi(x_9)| = 23 \text{ is too long),} \\
 x_{12} &= 01020103010201040, \psi(x_{12}) = 010010101101001010010010, \\
 &\text{etc. (the knowledge of } \psi(0) \text{ to } \psi(7) \text{ is enough to compute up to } x_{181}); \\
 - \psi(8) &= \psi(x_2)0\psi(4) = 010001001, \text{ etc.}
 \end{aligned}$$

Then the infinite word  $\mathbf{u} = \psi(\mathbf{v})$ , which starts as follows:

$$\mathbf{u} = 0.1.0.01.0.1.0.11.0.1.0.01.0.1.0.01001.0.1.0.01.0.1.0.11.0.1.0.01 \dots$$

is uniformly recurrent and  $\log p_{\mathbf{u}}(n) \sim \sqrt{n}$ .

## References

1. 1. JEAN-PAUL ALLOUCHE, Sur la complexité des suites infinies, *Bull. Belg. Math. Soc.* **1** (1994), 133–143.
2. 2. GEORGES BLANC AND NOËLLE BLEUZEN-GUERNALEC, Production en temps réel et complexité de structure de suites infinies, *RAIRO Inf. Théor. Appl.* **23** (1989), 195–216.
3. 3. JULIEN CASSAIGNE, Special factors of sequences with linear subword complexity, in *Developments in Language Theory II (DLT'95)*, pages 25–34, World Scientific, 1996.
4. 4. JULIEN CASSAIGNE, Complexité et facteurs spéciaux, *Bull. Belg. Math. Soc.* **4** (1997), 67–88.
5. 5. DAVID G. CHAMPERNOWNE, The construction of decimals normal in the scale of ten, *J. London Math. Soc.* **8** (1933), 254–260.
6. 6. ANDRZEJ EHRENFEUCHT, K. P. LEE, AND GRZEGORZ ROZENBERG, Subword complexities of various classes of deterministic developmental languages without interaction, *Theoret. Comput. Sci.* **1** (1975), 59–75.
7. 7. CHRISTIAN GRILLENBERGER, Constructions of strictly ergodic systems — I. Given entropy, *Z. Wahr. verw. Geb.* **25** (1973), 323–334.
8. 8. PASCAL HUBERT, Complexité des suites définies par des billards rationnels, *Bull. Soc. Math. France* **123** (1995), 257–270.
9. 9. M. LOTHAIRE, *Algebraic Combinatorics on Words*, Cambridge University Press, 2002.
10. 10. MARSTON MORSE AND GUSTAV A. HEDLUND, Symbolic dynamics, *Amer. J. Math.* **60** (1938), 815–866.
11. 11. JEAN-JACQUES PANSIOT, Complexité des facteurs des mots infinis engendrés par morphismes itérés, in *ICALP '84*, pages 380–389, *Lect. Notes Comp. Sci.* **172**, Springer-Verlag, 1984.