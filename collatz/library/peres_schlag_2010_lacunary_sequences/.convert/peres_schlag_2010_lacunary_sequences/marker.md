# TWO ERDOS PROBLEMS ON LACUNARY SEQUENCES: ˝ CHROMATIC NUMBER AND DIOPHANTINE APPROXIMATION

### YUVAL PERES AND WILHELM SCHLAG

Abstract. Let {nk} be an increasing lacunary sequence, i.e., nk+1/n<sup>k</sup> > 1 + ǫ for some ǫ > 0. In 1987, P. Erd˝os asked for the chromatic number χ(G) of a graph G with vertex set Z, where two integers x, y ∈ Z are connected by an edge iff their difference |x − y| is in the sequence {nk}. Y. Katznelson found a connection to a Diophantine approximation problem (also due to Erd˝os): the existence of θ ∈ (0, 1) such that all the multiples n<sup>j</sup> θ are at least distance δ(θ) > 0 from Z. Katznelson showed that χ(G) ≤ Cǫ<sup>−</sup><sup>2</sup> | log ǫ|. We apply the Lov´asz local lemma to establish that δ(θ) > cǫ| log ǫ| −1 for some θ, which implies that χ(G) < Cǫ<sup>−</sup><sup>1</sup> | log ǫ|. This is sharp up to the logarithmic factor.

# 1. Introduction

The chromatic number χ(G) of a graph G is the minimal number of colors that can be assigned to the vertices of G so that no edge connects two vertices of the same color. In 1987, Paul Erd˝os posed the following problem[1](#page-0-0) :

Problem A: Let ǫ > 0 be fixed and suppose S = {nj} ∞ <sup>j</sup>=1 is a sequence of positive integers such that n<sup>j</sup>+1 > (1 + ǫ)n<sup>j</sup> for all j ≥ 1. Define a graph G = G(S) with vertex set Z (the integers) by letting the pair (n, m) be an edge iff |n − m| ∈ S. Is the chromatic number χ(G) finite?

There is a related Diophantine approximation problem, posed earlier by Erd˝os [\[5\]](#page-7-0):

Problem B: Let ǫ > 0 and S be as above. Is there a number θ ∈ (0, 1) so that the sequence {njθ} ∞ <sup>j</sup>=1 is not dense modulo 1?

<sup>1991</sup> Mathematics Subject Classification. Primary: 05C15 Secondary: 42A55, 11B05.

Key words and phrases. Lacunary sequence, chromatic number, diophantine approximation.

Research of Peres was partially supported by NSF grant DMS-0605166. Research of Schlag was partially supported by NSF grant DMS-0617854.

<span id="page-0-0"></span><sup>1</sup> according to Y. Katznelson [\[10\]](#page-7-1).

The relation between Problem A and Problem B was discovered by Katznelson [10]: Let  $\delta > 0$  and  $\theta \in (0,1)$  be such that  $\inf_j \|\theta n_j\| > \delta$ , where  $\|\cdot\|$  denotes the distance to the closest integer. Partition the circle  $\mathbb{T} = [0,1)$  into  $k = \lceil \delta^{-1} \rceil$  disjoint intervals  $I_1, \ldots, I_k$  of length  $\frac{1}{k} \leq \delta$ . Let  $\mathcal{G}$  be the graph from Problem A and color the vertex  $n \in \mathbb{Z}$  with color j iff  $n\theta \in I_j \pmod{1}$ . Clearly, any two vertices connected by an edge must have different colors. Therefore,  $\chi(\mathcal{G}) \leq k = \lceil \delta^{-1} \rceil$ . From this, one can easily deduce that  $\chi(\mathcal{G}) < \infty$  for any lacunary sequence with ratio at least  $1 + \epsilon$  by partitioning into several subsequences (see the end of the introduction); however, the bound obtained this way grows exponentially in  $\epsilon^{-1}$ .

Problem B was solved by de Mathan [11] and Pollington [15] and their proofs provide bounds on  $\chi(\mathcal{G})$  that grow polynomially in  $\epsilon^{-1}$ . More precisely, they show that there exists  $\theta \in (0,1)$  such that

$$\inf_{j>1} \|\theta n_j\| > c\epsilon^4 |\log \epsilon|^{-1}$$

where c > 0 is some constant. This bound was improved by Katznelson [10], who showed that there exists a  $\theta$  such that

<span id="page-1-0"></span>
$$\inf_{j>1} \|\theta n_j\| > c\epsilon^2 |\log \epsilon|^{-1}. \tag{1.1}$$

Akhunzhanov and Moshchevitin [1] removed the logarithmic factor on the right hand side of (1.1), see also Dubickas [4].

We can now state the main result of this note.

<span id="page-1-2"></span>**Theorem 1.1.** Suppose  $S = \{n_j\}$  satisfies  $n_{j+1}/n_j \ge 1 + \epsilon$ , where  $0 < \epsilon < 1/4$ . Then there exists  $\theta \in (0,1)$  such that

<span id="page-1-1"></span>
$$\inf_{j>1} \|\theta n_j\| > c\epsilon |\log \epsilon|^{-1}, \tag{1.2}$$

where c > 0 is a universal constant. Therefore, the graph  $\mathcal{G} = \mathcal{G}(\mathcal{S})$  described in Problem A satisfies  $\chi(\mathcal{G}) \leq 1 + c^{-1}\epsilon^{-1}|\log \epsilon|$ .

Up to the  $|\log \epsilon|^{-1}$  factor, (1.2) cannot be improved. Indeed, let  $n_j = j$  for  $j = 1, 2, ..., \lfloor \epsilon^{-1} \rfloor$  and continue this as a lacunary sequence with ratio  $1 + \epsilon$ . It is clear that  $\chi(\mathcal{G}) > \lfloor \epsilon^{-1} \rfloor$  in this case, so that the power of  $\epsilon$  in (1.2) cannot be decreased.

In order to prove Theorem 1.1, we use the Lovász local lemma from probabilistic combinatorics, see [6] or [2, Chap. 5]. Loosely speaking, given events  $A_1, A_2, \ldots$  in a probability space, this lemma bounds  $\mathbb{P}\left(\bigcap_{j=1}^{N} A_j^c\right)$  from below if the events  $A_j$  have small probability and

each  $A_i$  is almost independent of most of the others. See the following section for a precise statement. Theorem 1.1 is established in Section 3.

Finally, we recall how the aforementioned relation between problems A and B yields an easy proof that  $\chi(\mathcal{G}) < \infty$  for any  $\epsilon > 0$ . See [10], [19, Chap. 5] and [17] for variants of this argument. First suppose that  $n_{j+1}/n_j > 4$  for all j. In this case,

<span id="page-2-0"></span>
$$\bigcap_{j=1}^{\infty} \left\{ \theta \in \mathbb{T} : \|\theta n_j\| > \frac{1}{4} \right\} \neq \emptyset. \tag{1.3}$$

Indeed, fix some j and notice that the set  $\{\theta \in \mathbb{T} : \|\theta n_j\| > \frac{1}{4}\}$  is the union of the middle halves of intervals  $\left[\frac{\ell}{n_j}, \frac{\ell+1}{n_j}\right]$  where  $\ell = 0, 1, \ldots, n_j - 1$ . Since  $n_{j+1} > 4n_j$ , each such middle half contains an entire interval of the form  $\left[\frac{\ell'}{n_{j+1}}, \frac{\ell'+1}{n_{j+1}}\right]$ . Iterating this yields a sequence of nested intervals and establishes (1.3).

Now suppose just that  $n_{j+1}/n_j > 1 + \epsilon > 1$ . Pick  $K = \lceil 2\epsilon^{-1} \rceil$  so that  $(1+\epsilon)^K > 4$ . Divide the given sequence S into K subsequences  $\{n_{Kj+r}\}_{j=0}^{\infty}$ , with r = 1, 2, ..., K. Applying (1.3) to each such subsequence yields  $(\theta_1, ..., \theta_K) \in \mathbb{T}^K$  so that

$$\inf_{j>0} ||n_{Kj+r} \, \theta_r|| \ge \frac{1}{4} \text{ for all } r = 1, 2, \dots, K.$$

Coloring each integer m according to which quarter of the unit interval  $m\theta_r$  falls into for  $1 \leq r \leq K$ , shows that  $\chi(\mathcal{G}) \leq 4^K$ . Observe that as  $\epsilon \to 0$ , this bound grows exponentially in  $\frac{1}{\epsilon}$ .

## 2. A one-sided version of the local lemma

The following lemma is the variant of the Lovász local lemma [6] that we apply to Problem B above. Since it is not exactly stated in this form (neither in terms of the hypotheses nor the conclusion) in [6] or [2], we provide a proof for the reader's convenience. We stress, however, that it is a simple adaptation of the argument given in chapter 5 of [2].

<span id="page-2-2"></span>**Lemma 2.1.** Let  $\{A_j\}_{j=1}^N$  be events in a probability space  $(\Omega, \mathcal{F}, \mathbb{P})$  and let  $\{x_j\}_{j=1}^N$  be a sequence of numbers in (0,1). Assume that for every  $i \leq N$ , there is an integer  $0 \leq m(i) < i$  so that

<span id="page-2-1"></span>
$$\mathbb{P}\left(A_i \middle| \bigcap_{j < m(i)} A_j^c\right) \leq x_i \prod_{j=m(i)}^{i-1} (1 - x_j). \tag{2.1}$$

Then for any integer  $n \in [1, N]$ , we have

<span id="page-3-2"></span>
$$\mathbb{P}\Big(\bigcap_{i=1}^{n} A_i^c\Big) \geq \prod_{\ell=1}^{n} (1 - x_\ell). \tag{2.2}$$

*Proof.* Denote  $B_1 = \Omega$  and  $B_\ell = A_1^c \cap \ldots \cap A_{\ell-1}^c$  for  $\ell > 1$ . We claim that for each  $\ell \ge 1$ ,

<span id="page-3-1"></span>
$$\mathbb{P}(A_{\ell} | B_{\ell}) \leq x_{\ell}. \tag{2.3}$$

Since

$$\mathbb{P}\left(\bigcap_{i=1}^{n} A_{i}^{c}\right) = \prod_{\ell=1}^{n} \left(1 - \mathbb{P}(A_{\ell} | B_{\ell})\right),$$

(2.3) implies (2.2). The claim (2.3) is verified inductively:

<span id="page-3-3"></span>
$$\mathbb{P}\left(A_{\ell} \left| B_{\ell}\right) = \frac{\mathbb{P}\left(A_{\ell} \cap B_{\ell} \left| B_{m(\ell)}\right)\right)}{\mathbb{P}\left(B_{\ell} \left| B_{m(\ell)}\right)\right)} \le \frac{\mathbb{P}\left(A_{\ell} \left| B_{m(\ell)}\right)\right)}{\mathbb{P}\left(B_{\ell} \left| B_{m(\ell)}\right)\right)}.$$
(2.4)

The denominator in the rightmost fraction can be written as a product

$$\mathbb{P}\left(B_{\ell} \left| B_{m(\ell)} \right) = \prod_{j=m(\ell)}^{\ell-1} \left( 1 - \mathbb{P}(A_j \left| B_j \right) \right). \tag{2.5}$$

<span id="page-3-0"></span>By the inductive hypothesis, this product is at least  $\prod_{j=m(\ell)}^{\ell-1}(1-x_j)$ , whereas the numerator in the right-hand side of (2.4) is at most  $x_\ell \prod_{j=m(\ell)}^{\ell-1}(1-x_j)$  by (2.1). This finishes the proof.  $\square$ 

### 3. Rotation orbits sampled along a lacunary sequence

In this section we present our quantitative result on problem B, which extends Theorem 1.1 and is also applicable to unions of lacunary sequences. Observe that if  $S = \{n_j\}$  is lacunary with ratio  $1 + \epsilon$ , then it satisfies the hypothesis of the next theorem with  $M = \lceil \epsilon^{-1} \rceil$ . More generally, if  $S_1, \ldots, S_\ell$  are lacunary with ratios  $1 + \epsilon_1, \ldots, 1 + \epsilon_\ell$  respectively, then their union satisfies the hypothesis with  $M = \sum_{i=1}^{\ell} \lceil \epsilon_i^{-1} \rceil$ . We shall assume that  $M \geq 4$ .

**Theorem 3.1.** Suppose  $S = \{n_j\}$  satisfies  $n_{j+M} > 2n_j$  for all j. Define

$$E_j = \left\{ \theta \in \mathbb{T} : \|n_j \theta\| < \frac{c_0}{M \log_2 M} \right\}$$
 (3.1)

for  $j \ge 1$ . If  $240 c_0 \le 1$ , then

$$\bigcap_{j=1}^{\infty} E_j^c \neq \emptyset. \tag{3.2}$$

Proof. Set

<span id="page-4-4"></span>
$$\delta = \frac{c_0}{M \log_2 M}. (3.3)$$

For each  $j = 1, 2, \ldots$  define an integer  $\ell_j$  by

<span id="page-4-1"></span>
$$2^{-\ell_j - 1} < \frac{2\delta}{n_j} \le 2^{-\ell_j}. \tag{3.4}$$

Let  $A_j$  be the union of all the open dyadic intervals of size  $2^{-\ell_j}$  that intersect  $E_j$ . Observe that  $E_j$  is the union of  $n_j$  intervals of length  $\frac{2\delta}{n_j}$ , and each one of them is covered by at most two dyadic intervals of length  $2^{-\ell_j}$ . Therefore,

<span id="page-4-3"></span>
$$\mathbb{P}(A_i) \le 2 \cdot 2^{-\ell_j} n_i \le 8\delta. \tag{3.5}$$

where  $\mathbb{P}$  is Lebesgue measure on [0,1]. Define

<span id="page-4-2"></span>
$$h = \lceil C_1 \log_2 M \rceil M, \tag{3.6}$$

where  $C_1 \geq 5$  is a constant to be determined. Our goal is to apply Lemma 2.1 with m(i) = i - h and  $x_i = x = h^{-1}$  for all  $i \in \mathbb{Z}^+$ . To verify (2.1), fix some i > h. Then

$$\bigcap_{j < i - h} A_j^c = \bigcup_s I_s$$

with dyadic intervals  $I_s$  of length  $|I_s| = 2^{-\ell_{i-h-1}}$ . Hence

<span id="page-4-0"></span>
$$\mathbb{P}\left(A_{i} \cap \bigcap_{j < i-h} A_{j}^{c}\right) = \sum_{s} \mathbb{P}(A_{i} \cap I_{s}) \leq \sum_{s} (1 + |I_{s}|n_{i}) 2^{1-\ell_{i}}$$

$$\leq \mathbb{P}\left(\bigcap_{j < i-h} A_{j}^{c}\right) \left[2 n_{i} 2^{-\ell_{i}} + 2^{1+\ell_{i-h-1}-\ell_{i}}\right]$$

$$\leq \mathbb{P}\left(\bigcap_{j < i-h} A_{j}^{c}\right) \left[8\delta + 4 \frac{n_{i-h-1}}{n_{i}}\right].$$
(3.7)

To pass to (3.7), one uses (3.4). By (3.6),

$$\frac{n_{i-h-1}}{n_i} \le 2^{-C_1 \log_2 M} = M^{-C_1}. \tag{3.8}$$

Inserting this bound into (3.7) yields

<span id="page-5-0"></span>
$$\mathbb{P}\left(A_i \mid \bigcap_{j < i-h} A_j^c\right) \le 12\delta, \text{ provided that}$$
 (3.9)

$$\frac{c_0 M^{C_1}}{M \log_2 M} \ge 1, \text{ which is the same as } M^{-C_1} \le \delta.$$
 (3.10)

By (3.5), the estimate (3.9) holds also if  $i \leq h$ . In order to satisfy (2.1), we need to ensure that

<span id="page-5-1"></span>
$$12\delta \le x(1-x)^h. \tag{3.11}$$

Since  $x = h^{-1} \le 1/16$ , we have  $(1-x)^h \ge 1/3$ . Thus (3.11) will be satisfied if

<span id="page-5-2"></span>
$$36\delta \le x = h^{-1}. (3.12)$$

By (3.3) and (3.6),  $h\delta = \lceil C_1 \log_2 M \rceil c_0 / \log_2 M \le \frac{10}{9} C_1 c_0$ , since  $M \ge 4$  and  $C_1 \ge 5$ . Therefore, (3.12) will hold if

<span id="page-5-3"></span>
$$40C_1c_0 \le 1. (3.13)$$

Take  $C_1 = 6$  and  $c_0 = \frac{1}{240}$ ; then (3.13) and (3.10) are both satisfied. By Lemma 2.1,

$$\mathbb{P}\Big(\bigcap_{i=1}^{n} A_i^c\Big) \ge \left(1 - x\right)^n. \tag{3.14}$$

Since each of the  $A_j^c$  is compact, and  $A_j^c \subset E_j^c$ , the intersection  $\bigcap_{j=1}^{\infty} E_j^c$  is nonempty, as claimed.

# 4. Intersective sets

Let  $S = \{n_j\}$  with  $n_{j+1} \geq (1+\epsilon)n_j$  be a lacunary sequence of positive integers with ratio  $1+\epsilon > 1$ . Denote  $M = \lceil \epsilon^{-1} \rceil$ . We have shown that there is a coloring of the graph  $\mathcal{G}$  with at most  $CM \log M$  colors. Let  $\mathcal{A}_{\text{max}}$  be a set of integers of the same color with upper density

$$D^*(\mathcal{A}_{max}) = \limsup_{N \to \infty} \frac{\operatorname{card}(\mathcal{A}_{\max} \cap [-N, N])}{2N + 1} > \frac{c}{M \log M},$$

where c is a constant. By the definition of coloring

$$(\mathcal{A}_{\max} - \mathcal{A}_{\max}) \cap \mathcal{S} = \emptyset.$$

A set  $\mathcal{H}$  is called *intersective* if

$$(\mathcal{A} - \mathcal{A}) \cap \mathcal{H} \neq \emptyset$$

for any A ⊂ Z with D<sup>∗</sup> (A) > 0. Intersective sets are precisely the Poincar´e sets considered by F¨urstenberg [\[8\]](#page-7-8), see [\[3\]](#page-7-9) and [\[13\]](#page-7-10). Generally speaking, it is not a simple matter to decide whether a given set is intersective or not. F¨urstenberg [\[7\]](#page-7-11) and S´ark¨ozy [\[18\]](#page-8-2) showed that the squares (and more generally, the set {P(n)}n∈<sup>Z</sup> where P is a polynomial over Z that vanishes at some integer) are intersective. In particular, intersective sets can have zero density. On the other hand, the previous discussion shows that any finite union of lacunary sequences is not intersective. There are some related concepts of intersectivity which we briefly recall; for a nice introduction to this subject see chapter 2 in Montgomery's book [\[12\]](#page-7-12). A set of integers H is called a van der Corput set, if for any sequence {xj}<sup>j</sup> of numbers with the property that {x<sup>j</sup>+<sup>h</sup> − xj}<sup>j</sup> is uniformly distributed modulo 1 for all h ∈ H, one has that {xj}<sup>j</sup> is uniformly distributed modulo 1. It was shown by Kamae and Mendes–France [\[9\]](#page-7-13) that any van der Corput set is intersective. There is a more quantitative version of this fact, due to Ruzsa [\[16\]](#page-7-14): Define

$$\gamma_{\mathcal{H}} = \inf \int_0^1 T(x) \, dx \text{ where } T(x) = a_0 + \sum_{h \in \mathcal{H}} a_h \cos(2\pi h x) \ge 0 \text{ and } T(0) = 1,$$

T being a trigonometric polynomial. It it is known that H is a van der Corput set iff γ<sup>H</sup> = 0, see [\[16\]](#page-7-14) and [\[12\]](#page-7-12). Also, let

$$\delta_{\mathcal{H}} = \sup\{D^*(\mathcal{A}) : (\mathcal{A} - \mathcal{A}) \cap \mathcal{H} = \emptyset\}.$$

By definition, H is intersective iff δ<sup>H</sup> = 0. It was shown in [\[16\]](#page-7-14) that δ<sup>H</sup> ≤ γH. In view of this fact, our Theorem [1.1](#page-1-2) has the following consequence.

Corollary 4.1. Let S = {nj}<sup>j</sup> be lacunary with ratio 1 + ǫ, and suppose T is a nonnegative trigonometric polynomial of the form

$$T(x) = a_0 + \sum_{j} a_j \cos(2\pi n_j x)$$
 with  $T(0) = 1$ .

Then for some universal constant c > 0,

<span id="page-6-0"></span>
$$\int_0^1 T(x) \, dx = a_0 > c\epsilon \, |\log \epsilon|^{-1}. \tag{4.1}$$

If one could show that the bound given by [\(4.1\)](#page-6-0) is optimal, then it would follow that the | log ǫ| −1 factor in [\(1.2\)](#page-1-1) cannot be removed.

Remark. The first author heard Y. Katznelson present his proof of [\(1.1\)](#page-1-0) in a lecture at Stanford in 1991, but that proof only appeared ten years later [\[10\]](#page-7-1). The proof of our main result, Theorem [1.1,](#page-1-2) was obtained in 1999 and presented in a lecture [\[14\]](#page-7-15) at the IAS, Princeton in 2000. We thank J. Grytczuk for urging us to publish this result and providing references for recent work on related problems.

## References

- <span id="page-7-7"></span><span id="page-7-4"></span>[1] Akhunzhanov, R.K. and Moshchevitin, N. G., On the Chromatic Number of the Distance Graph Associated with a Lacunary Sequence. Doklady Akademii Nauk. Ross. 397 (2004), 295–296.
- <span id="page-7-9"></span>[2] Alon, N., Spencer, J. The probabilistic method. Wiley and Sons, New York, 1992.
- [3] Bertrand-Mathis, A. Ensembles intersectifs et rcurrence de Poincar´e. Colloque de Th´eorie Analytique des Nombres "Jean Coquet" (Marseille, 1985), 55–72, Publ. Math. Orsay, 88-02, Univ. Paris XI, Orsay, 1988.
- <span id="page-7-5"></span><span id="page-7-0"></span>[4] Dubickas, A. On the fractional parts of lacunary sequences. Mathematica Scand. 99 (2006), 136–146.
- <span id="page-7-6"></span>[5] Erd˝os, P. Repartition mod 1. Lecture Notes in Math. 475, Springer–Verlag, N.Y., 1975.
- <span id="page-7-11"></span>[6] Erd˝os, P., Lov´asz, L. Problems and results on 3–chromatic hypergraphs and some related problems. In A. Hajnal et al., eds., Infinite and Finite Sets, North–Holland, Amsterdam, (1975), 609–628.
- <span id="page-7-8"></span>[7] F¨urstenberg, H. Ergodic behavior of diagonal measures and a theorem of Szemerdi on arithmetic progressions. J. Analyse Math. 31 (1977), 204–256.
- <span id="page-7-13"></span>[8] F¨urstenberg, H. Poincar´e recurrence and number theory. Bull. Amer. Math. Soc. (N.S.) 5 (1981), 211–234.
- <span id="page-7-1"></span>[9] Kamae, T., Mendes–France, M. van der Corput's difference theorem. Israel Journal Math. 31 (1978), 335–342.
- <span id="page-7-2"></span>[10] Katznelson, Y. Chromatic numbers of Cayley graphs on Z and recurrence. Combinatorica 21 (2001), 211–219.
- <span id="page-7-12"></span>[11] de Mathan, B. Numbers contravening a condition in density modulo 1. Acta Math. Acad. Sci. Hungar. 36 (1980), 237–241.
- <span id="page-7-10"></span>[12] Montgomery, H. Ten lectures on the interface between analytic number theory and harmonic analyis. CBMS lectures notes #84, AMS 1994.
- <span id="page-7-15"></span>[13] Peres, Y. Application of Banach limits to the study of sets of integers. Israel J. Math. 62 (1988), 17–31.
- [14] Peres, Y. Two Erdos problems on lacunary sequences: Chromatic number and diophantine approximation. Lecture at the Institute of Advanced Study, Princeton, New Jersey, January 2000. http://www.math.ias.edu/∼[warfield/abstr2000.html#peres](http://www.math.ias.edu/~warfield/abstr2000.html#peres)
- <span id="page-7-14"></span><span id="page-7-3"></span>[15] Pollington, A. D. On the density of the sequence {nkξ}. Illinois J. Math. 23 (1979), no. 4, 511–515.
- [16] Ruzsa, I. Z. Connections between the uniform distribution of a sequence and its differences, Topics in Classical Number Theory (Budapest 1981), North-Holland, Amsterdam (1984), 1419–1443.

- <span id="page-8-2"></span><span id="page-8-1"></span>[17] Ruzsa, I. Z., Tuza, Z. and Voigt, M. Distance Graphs with Finite Chromatic Number. Jour. Combin. Theory B 85 (2002), 181–187.
- <span id="page-8-0"></span>[18] S´ark¨ozy, A. On difference sets of sequences of integers. I. Acta Math. Acad. Sci. Hungar. 31 (1978), 125–149.
- [19] Weiss, B. Single orbit dynamics. CBMS Regional Conference Series in Mathematics, 95. Amer. Math. Soc., Providence, RI (2000).

Microsoft Research, Redmond, WA and University of California, Berkeley, CA E-mail address: peres@microsoft.com

Department of Mathematics, University of Chicago.

E-mail address: schlag@math.uchicago.edu