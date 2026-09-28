# EXPONENTIAL SUMS OVER SMALL SUBGROUPS, REVISITED

#### EMMANUEL KOWALSKI

ABSTRACT. This is an expository account of the proof of the theorem of Bourgain, Glibichuk and Konyagin which provides non-trivial bounds for exponential sums over very small multiplicative subgroups of prime finite fields.

... this peaking of the whale's flukes is perhaps the grandest sight to be seen in all animated nature, H. Melville, Moby-Dick, Ch. lxxxvi.

### 1. Introduction

In the theory of exponential sums in number theory, the study of "short" sums remains one of the most mysterious. Truly robust methods, suitable for the variety of sums that appear in applications, are lacking in many cases.

This note is an exposition of the proof by Bourgain, Glibichuk and Konyagin of a remarkable estimate of this kind. It concerns exponential sums over "small" subgroups of  $\mathbf{F}_p^{\times}$ , and is especially noteworthy for the techniques, based on additive combinatorics, which enter into the proof.

<span id="page-0-0"></span>The precise result is the following:

**Theorem 1.1** (Bourgain, Glibichuk and Konyagin). Let  $\gamma > 0$  be a real number. There exists a real number  $\nu > 0$ , depending only on  $\gamma$ , such that for any prime number p and any subgroup  $H \subset \mathbf{F}_p^{\times}$  with  $|H| \geqslant p^{\gamma}$ , we have

$$\sum_{x \in \mathcal{H}} e\left(\frac{ax}{p}\right) \ll |\mathcal{H}| p^{-\nu}$$

for any  $a \in \mathbf{F}_p^{\times}$ , where the implied constant depends only on  $\gamma$ .

Theorem 1.1 has an equivalent formulation in terms of Gauss sums

$$G_d(a; p) = \sum_{x \in \mathbf{F}_p} e\left(\frac{ax^d}{p}\right)$$

with exponent  $d \mid p-1$ . Indeed, considering the subgroup

$$H_d = \{x^d \mid x \in \mathbf{F}_n^{\times}\}$$

<sup>2010</sup> Mathematics Subject Classification. 11L07, 11T23.

Key words and phrases. Exponential sums, additive combinatorics, sum-product phenomenon, Balog-Szemerédi-Gowers Theorem, multiplicative energy, random walks on finite abelian groups.

of order (p-1)/d, we have

$$G_d(a; p) = 1 + \sum_{x \in \mathbf{F}_p^{\times}} e\left(\frac{ax^d}{p}\right) = 1 + d\sum_{y \in \mathbf{H}_d} e\left(\frac{ay}{p}\right) = 1 + \frac{p-1}{|\mathbf{H}_d|} \sum_{y \in \mathbf{H}} e\left(\frac{ay}{p}\right)$$

since each  $y \in H_d$  is of the form  $y = x^d$  for d different values of  $x \in \mathbf{F}_p^{\times}$ . Hence we see that the estimate of the theorem is equivalent to the bound  $G_d(a; p) \ll p^{1-\nu}$ , valid provided  $d \leq (p-1)p^{-\gamma}$  for some  $\gamma > 0$ .

Similarly, let H be a subgroup of  $\mathbf{F}_{p}^{\times}$ . We can write

$$\sum_{y \in \mathcal{H}} e\left(\frac{ay}{p}\right) = \frac{|\mathcal{H}|}{p-1} \sum_{\mathcal{H} \subset \ker(\chi)} \sum_{y \in \mathbf{F}_p} \chi(y) e\left(\frac{ay}{p}\right),$$

where  $\chi$  runs over the subgroup of characters trivial on H (which has order (p-1)/|H|); using the fact that Gauss sums for non-trivial characters have modulus  $\sqrt{p}$ , we see that the sums in Theorem 1.1 have modulus at most  $\sqrt{p}$ . This is non-trivial for |H| a bit larger than  $\sqrt{p}$ . (See Remark 5.2, (3) for a different proof of this which does not use Gauss sums.)

Remark 1.2. (1) Using similar methods in combination with significant other ingredients, a number of generalizations of this bound have been obtained, among which we single out the result of Bourgain [3] where non-trivial estimates are obtained for the sums

$$\sum_{x \in \mathbf{F}_p^{\times}} e\left(\frac{f(x)}{p}\right)$$

for  $f \in \mathbf{Z}[X]$  of possibly very large degree, provided the degrees of the non-zero monomials appearing in f satisfy suitable conditions relative to p.

We focus on Theorem 1.1 for definiteness and clarity.

(2) One can wonder about even smaller subgroups, but some restriction is certainly needed since H could be of bounded order. For instance, if p is odd, there is always a subgroup of order 2, namely  $\{-1,1\}$ , for which the behavior of the sums is quite clearly rather different.

It would be interesting to see if one could say something interesting for subgroups H of size  $\approx (\log p)^{C}$  for some constant C > 0.

(3) The dependency of the exponent  $\nu$  on  $\gamma$  can be made explicit in Theorem 1.1; currently the sharpest result (whose proof involves new ideas) is due to Shkredov [11, Cor. 16].

**Remark 1.3.** Some of the motivation, generalizations and applications of Theorem 1.1 are discussed in a talk at IAS by Bourgain in December 2008, which is available online [2].

P. Kurlberg [9] has already written a detailed account of the proof of Theorem 1.1, from which we benefited a lot. The first version of the present text was written as part of lecture notes for an introductory course on additive combinatorics taught in the Fall Semester 2023 at ETH Zürich (see [8] for the current draft), but the current presentation is also quite different from that.

Some of the changes we make in comparison with the original paper of Bourgain, Glibichuk and Konyagin (and with Kurlberg's account) are the following:

- The argument, which was originally phrased in terms of probability measures on F<sup>p</sup> is presented in probabilistic language. At least for some readers (starting from the author), this focus brings some additional insights and intuition.
- In addition, we order and phrase the main steps of the proof rather differently (compare Proposition [5.1](#page-11-1) with [\[9,](#page-21-1) Prop. 3.1], for instance; these are the places in the proof where the sum-product theorem is applied). This is done partly to highlight a reading of the proof which has recognizable connections with more "classical" analytic number theory.
- We also include a full proof of one of the two basic ingredients from additive combinatorics that occur in the proof of Theorem [1.1.](#page-0-0) This is a version of the Balog– Szemer´edi–Gowers Theorem (see Theorem [2.2](#page-4-0) below), for which Schoen has recently given a short proof (see [\[10\]](#page-21-3)); our presentation is based on an unpublished note of B. Green. This proof also has a clear probabilistic flavor, and thus fits our presentation very well. (On the other, we only quote the sum-product theorem over finite fields of Bourgain, Katz and Tao [\[1\]](#page-20-2), which is the other key ingredient from additive combinatorics.)
- On a more technical level, we use the same basic probabilistic lemma to verify the assumptions in the two applications of the Balog–Szemer´edi–Gowers Theorem in the proof (see Section [4\)](#page-9-0), and we streamline or uniformize a few other small steps. This should hopefully make the ideas easier to memorize or digest.

# Notation

We use f = O(g) and f ≪ g (or g ≫ f) synonymously: for functions f and g defined on a set X, this means that there exists a real number C > 0, called sometimes the *implied constant*, such that |f(x)| 6 g(x) for all x ∈ X.

We denote by |X| the cardinality of a set X.

We denote by 1<sup>Y</sup> the characteristic function of a subset Y of a set X.

We note that although we did not attempt to keep track of the constants in the final estimate, we have done so for the "easier" steps. The values of these constants (e.g. in Proposition [6.1\)](#page-14-0) are of course not very important in themselves.

# Acknowledgements

We thank B. Green for sending his account of Schoen's result. We also especially thank all the students of the "Additive Combinatorics" class for their interest and active participation in the course, and C. Bortolotto for organizing the exercise sessions. Thanks to A. Gamburd for sending the link to Bourgain's talk [\[2\]](#page-20-1) and to I. Shkredov for pointing out his improved bound in [\[11\]](#page-21-0).

# 2. Preliminaries

We summarize here the background results used in the proof of Theorem [1.1.](#page-0-0) This section can be skipped until needed during the proof of the theorem.

<span id="page-3-0"></span>**Lemma 2.1.** Let X be a bounded non-negative random variable. Let  $M \geqslant 0$  be such that  $X \leqslant M$ . Assume that

$$\mathbf{E}(\mathbf{X}) \geqslant (1 - \delta)\mathbf{M}$$

for some  $\delta > 0$ . We then have

<span id="page-3-1"></span>
$$\mathbf{P}\left(\mathbf{X} \geqslant (1 - \gamma)\mathbf{M}\right) \geqslant 1 - \frac{\delta}{\gamma}$$

for any  $\gamma$  such that  $0 < \gamma \leq 1$ .

In particular, if  $\mathbf{E}(X) \geqslant \alpha^{-1}M$  for some  $\alpha \geqslant 1$ , then

(2.1) 
$$\mathbf{P}\left(\mathbf{X} \geqslant \frac{\mathbf{M}}{2\alpha}\right) \geqslant \frac{1}{2\alpha}.$$

*Proof.* We use Chebychev's inequality to obtain the complementary upper-bound:

$$\mathbf{P}\Big(X\leqslant (1-\gamma)M\Big) = \mathbf{P}(M-X\geqslant \gamma M) \leqslant \frac{\mathbf{E}(M-X)}{\gamma M} \leqslant \frac{\delta}{\gamma}.$$

In the final assertion, we have  $1 - \delta = \alpha^{-1}$  and  $1 - \gamma = 1 - \frac{1}{2}\alpha^{-1}$ , so that

$$1 - \frac{\delta}{\gamma} = \frac{\frac{1}{2}\alpha^{-1}}{1 - \frac{1}{2}\alpha^{-1}} \geqslant \frac{1}{2\alpha},$$

and the second inequality follows.

We now discuss the version of the Balog–Szemerédi–Gowers Theorem that we will use. We first fix some notation, to be used throughout.

Given a group G (not necessarily abelian, although this will be the case in the applications below) and finite subsets A and B  $\subset$  G, we denote by  $r_{A\cdot B}$  the representation function for the product set  $A \cdot B = \{ab \mid (a,b) \in A \times B\}$ , namely

$$r_{A \cdot B}(x) = \sum_{\substack{(a,b) \in A \times B \\ ab = x}} 1.$$

This function satisfies  $0 \le r_{A \cdot B}(x) \le |A|$  for all  $x \in G$ , and

$$\sum_{x \in G} r_{A \cdot B}(x) = |A||B|.$$

Moreover, its second moment is the so-called *multiplicative energy* (or just energy) of (A, B), which we denote E(A, B):

$$E(A,B) = \sum_{x \in G} r_{A \cdot B}(x)^2 = |\{(a_1, a_2, b_1, b_2) \in A^2 \times B^2 \mid a_1 b_1 = a_2 b_2\}|.$$

If A and B are non-empty, we denote by e(A, B) the normalized energy, defined by

$$e(A, B) = \frac{E(A, B)}{(|A||B|)^{3/2}}.$$

Finally, we denote by  $A^{-1}$  the set of inverses of elements of A. If G is abelian, then since ab = cd is equivalent to  $ac^{-1} = db^{-1}$ , it follows that  $E(A, A) = E(A, A^{-1})$ .

<span id="page-4-0"></span>**Theorem 2.2.** Let G be a group and  $A \subset G$  a non-empty finite subset. Let  $\alpha \geqslant 1$  be such that  $e(A) \geqslant \alpha^{-1}$ . There exists a subset  $B \subset A$  such that

(2.2) 
$$|B| \geqslant \frac{|A|}{4\alpha}, \qquad |B \cdot B^{-1}| \leqslant 2^{14} \alpha^6 |B|,$$

where the implied constant is absolute.

We will give the proof below.

The last (and crucial) part of the proof is the sum-product theorem of Bourgain, Katz and Tao [1].

<span id="page-4-4"></span>**Theorem 2.3** (Bourgain–Katz–Tao). For any  $\gamma > 0$ , there exists  $\delta > 0$  such that for any prime number p and any set  $A \subset \mathbb{F}_p$  such that  $|A| \leq p^{1-\gamma}$ , we have

(2.3) 
$$\max(|A + A|, |A \cdot A|) \gg |A|^{1+\delta},$$

where the implied constant depends only on  $\gamma$ .

Remark 2.4. The original version of the theorem includes also the assumption that  $|A| \ge p^{\gamma}$ , but this was found to be unnecessary by Konyagin (although it would pose no problem in the application to Theorem 1.1). Two proofs, written in similar style to this paper, can be found in the lecture notes [8, § 4.2] (besides the proof in [1], these notes contain a proof based on ideas of Breuillard [6] related to growth in the affine-linear group).

We finish this section by giving the proof of Theorem 2.2, following essentially a write-up by B. Green of the argument of Schoen [10]. Again, readers who want to focus on the proof of Theorem 1.1 may skip to the beginning of the next section.

The key step is to find a large subset X of A such that the elements of  $X \cdot X^{-1}$  have a large number of representations as elements of  $A \cdot A^{-1}$ . The precise statement is the following:

<span id="page-4-3"></span>**Proposition 2.5.** Let G be a group and  $A \subset G$  a non-empty finite subset. Let  $\alpha \geqslant 1$  be such that  $e(A) \geqslant \alpha^{-1}$ . Fix a real number  $\delta$  such that  $0 < \delta < 1$ . Denote by r the representation function for  $A \cdot A^{-1}$ .

There exists  $x \in G$  such that

$$(2.4) |A \cap A \cdot x| \geqslant \frac{|A|}{2\alpha}$$

and

<span id="page-4-2"></span>(2.5) 
$$\left| \left\{ (a,b) \in (\mathbf{A} \cap \mathbf{A} \cdot x)^2 \mid r(ab^{-1}) \geqslant \frac{\delta |\mathbf{A}|}{2\alpha^2} \right\} \right| \geqslant (1-\delta)|\mathbf{A} \cap \mathbf{A} \cdot x|^2.$$

*Proof.* The key idea is to take x "at random", but not according to the uniform probability measure on G. Rather, we pick a given element x with probability proportional to r(x). More precisely, since

<span id="page-4-1"></span>
$$\sum_{x \in G} r(x) = |A||A^{-1}| = |A|^2,$$

we let X be a G-valued random variable such that

$$\mathbf{P}(\mathbf{X} = x) = \frac{r(x)}{|\mathbf{A}|^2}$$

for any  $x \in G$ . We further denote  $B = A \cap A \cdot X$ , which is a random subset of G, contained in A.

Let  $\gamma > 0$  be a parameter to be chosen later. We define

$$Y = \{(a, b) \in A \times A \mid r(ab^{-1}) < \gamma |A| \}.$$

We will show that for  $\gamma = \delta/(2\alpha^2)$ , the inequality

(2.6) 
$$\mathbf{E}\left(|\mathbf{B}|^2 - \delta^{-1}|(\mathbf{B} \times \mathbf{B}) \cap \mathbf{Y}|\right) \geqslant \frac{|\mathbf{A}|^2}{2\alpha^2}$$

holds. It implies the existence of some element  $x \in G$  such that

<span id="page-5-0"></span>
$$|A \cap A \cdot x|^2 - \delta^{-1}|(A \cap A \cdot x)^2 \cap Y| \geqslant \frac{|A|^2}{2\alpha^2},$$

and from this we deduce, on the one hand, that  $|A \cap A \cdot x|^2 \ge |A|^2/(2\alpha^2)$ , which implies (2.4), and on the other hand that

$$|(A \cap A \cdot x)^2 \cap Y| \le \delta |A \cap A \cdot x|^2$$

which is equivalent to (2.5).

To prove (2.6), we first find a lower-bound for  $\mathbf{E}(|\mathbf{B}|^2)$ . By the Cauchy–Schwarz inequality, we have  $\mathbf{E}(|\mathbf{B}|^2) \geq \mathbf{E}(|\mathbf{B}|)^2$ , and the expectation of the size of B is

$$\mathbf{E}(|\mathbf{B}|) = \sum_{a \in \mathbf{A}} \mathbf{P}(a \in \mathbf{A} \cdot \mathbf{X}) = \sum_{a \in \mathbf{A}} \sum_{b \in \mathbf{A}} \mathbf{P}(\mathbf{X} = b^{-1}a) = \frac{1}{|\mathbf{A}|^2} \sum_{a \in \mathbf{A}} \sum_{b \in \mathbf{A}} r(b^{-1}a),$$

by definition of X. By replacing  $r(b^{-1}a)$  by its definition, we compute

$$\frac{1}{|\mathbf{A}|^2} \sum_{a \in \mathbf{A}} \sum_{b \in \mathbf{A}} r(b^{-1}a) = \frac{1}{|\mathbf{A}|^2} \sum_{a \in \mathbf{A}} \sum_{b \in \mathbf{A}} \sum_{\substack{(x,y) \in \mathbf{A}^2 \\ xy^{-1} = b^{-1}a}} 1 = \frac{\mathbf{E}(\mathbf{A}, \mathbf{A})}{|\mathbf{A}|^2} = |\mathbf{A}|e(\mathbf{A}).$$

Using the assumption  $e(A) \ge \alpha^{-1}$ , we therefore get the lower bound

$$\mathbf{E}(|\mathbf{B}|^2) \geqslant \frac{|\mathbf{A}|^2}{\alpha^2}.$$

We now handle separately an upper bound for the expectation of  $(B \times B) \cap Y$ . We simply write

$$\mathbf{E}(|(\mathbf{B} \times \mathbf{B}) \cap \mathbf{Y}|) \leqslant |\mathbf{A}|^2 \max_{(a,b) \in \mathbf{Y}} \mathbf{P}(\{a,b\} \subset \mathbf{B}),$$

and estimate the probability that  $\{a,b\} \subset B$  for each  $(a,b) \in Y$  separately. Since  $Y \subset A^2$ , this is

$$\mathbf{P}(a \in \mathbf{B} \text{ and } b \in \mathbf{B}) = \mathbf{P}(a \in \mathbf{A} \cdot \mathbf{X} \text{ and } b \in \mathbf{A} \cdot \mathbf{X}) = \mathbf{P}(\mathbf{X} \in \mathbf{A}^{-1} \cdot a \cap \mathbf{A}^{-1} \cdot b).$$

From the crude bound  $r(x) \leq |A|$ , it follows that  $P(X = x) \leq 1/|A|$  for any  $x \in G$ , and we deduce that

$$P(X \in A^{-1} \cdot a \cap A^{-1} \cdot b) \le \frac{1}{|A|} |A^{-1} \cdot a \cap A^{-1} \cdot b|.$$

We now note that

$$|\mathbf{A}^{-1} \cdot a \cap \mathbf{A}^{-1} \cdot b| = |\{(x, y) \in \mathbf{A}^2 \mid xy^{-1} = ab^{-1}\}|$$

(because of the bijection f which sends an element  $w \in A^{-1} \cdot a \cap A^{-1} \cdot b$  to  $(aw^{-1}, bw^{-1})$ , with inverse  $(x, y) \mapsto a^{-1}x = b^{-1}y$ ). Thus we get

$$P(a \in B \text{ and } b \in B) \leq \frac{1}{|A|} \sum_{\substack{(x,y) \in A^2 \\ xy^{-1} = ab^{-1}}} 1 = \frac{r(ab^{-1})}{|A|},$$

and by definition of Y, this is  $\langle \gamma | A |$ . Thus we have

$$\mathbf{E}(|\mathbf{B}|^2 - \delta^{-1}|(\mathbf{B} \times \mathbf{B}) \cap \mathbf{Y}|) \geqslant \frac{|\mathbf{A}|^2}{\alpha^2} - \frac{\gamma |\mathbf{A}|^2}{\delta},$$

and this is  $\geq |A|^2/(2\alpha^2)$  if we take  $\gamma = \delta/(2\alpha^2)$ , as claimed.

*Proof of Theorem 2.2.* We apply Proposition 2.5 with  $\delta = 1/10$ ; we denote by C the set  $A \cap A \cdot x$  which it provides, and let

<span id="page-6-0"></span>
$$Y = \left\{ y \in G \mid r(y) \geqslant \frac{\delta |A|}{2\alpha^2} \right\},$$

where r is again the representation function for  $A \cdot A^{-1}$ . We note that

$$(2.7) |Y| \leqslant 20\alpha^2 |A|$$

by Chebychev's inequality. Further, for any element  $a \in A$ , we denote by N(a) the set of  $b \in C$  such that  $ab^{-1} \in Y$ .

We have  $0 \leq |N(c)| \leq |C|$  for any  $c \in C$ ; moreover, by (2.5), we have

$$\frac{1}{|\mathcal{C}|} \sum_{c \in \mathcal{C}} |\mathcal{N}(c)| \geqslant (1 - \delta)|\mathcal{C}|,$$

and this implies that N(c) must often be quite close to its maximal value. Precisely, from Lemma 2.1 (with X the random variable  $c \mapsto N(c)$  on C with uniform probability), we get

$$|\{c \in \mathcal{C} \mid \mathcal{N}(c) \geqslant (1 - \gamma)|\mathcal{C}|\}| \geqslant \left(1 - \frac{\delta}{\gamma}\right)|\mathcal{C}|,$$

whenever  $0 < \gamma < 1$ . Taking  $\gamma = \sqrt{\delta}$ , we find that there are at least  $(1 - \sqrt{\delta})|C|$  elements of C such that  $|N(c)| \ge (1 - \sqrt{\delta})|C|$ .

Let B be the subset of C (hence of A) defined by this condition on N(c); since Proposition 2.5 implies that  $|C| \ge |A|/(2\alpha)$ , we already get

$$|\mathbf{B}| \geqslant (1 - \sqrt{\delta})|\mathbf{C}| \geqslant \frac{|\mathbf{C}|}{2} \geqslant \frac{|\mathbf{A}|}{4\alpha}.$$

To conclude the proof, we claim that

(2.8) 
$$B \cdot B^{-1} \subset \left\{ x \in G \mid s(x) \geqslant \frac{|C|}{3} \right\},$$

where s is the representation function for  $Y \cdot Y^{-1}$ . Assuming this, we observe that the right-hand set satisfies

<span id="page-6-1"></span>
$$\left|\left\{x \in \mathcal{G} \mid s(x) \geqslant \frac{|\mathcal{C}|}{3}\right\}\right| \leqslant \frac{3|\mathcal{Y}|^2}{|\mathcal{C}|}$$

(by Chebychev's inequality again). Using  $|C| \ge |A|/(2\alpha)$  together with (2.7), we deduce

$$|B \cdot B^{-1}| \leqslant \frac{3|Y|^2}{|C|} \leqslant 6 \cdot 20^2 \cdot \alpha^5 |A| \leqslant 4 \cdot 6 \cdot 20^2 \cdot \alpha^6 |B| \leqslant 2^{14} |B|,$$

which finishes the proof of the theorem.

To prove (2.8), pick any a and b in B; we need a lower bound for  $s(ab^{-1})$ , or in other words for the size of the set

$$\{(u, v) \in Y \times Y \mid uv^{-1} = ab^{-1}\}.$$

There is an injective map

$$N(a) \cap N(b) \to \{(u, v) \in Y \times Y \mid uv^{-1} = ab^{-1}\}\$$

defined by  $f(z) = (az^{-1}, bz^{-1})$  (the crucial point here is that this map is well-defined: we have  $(az^{-1}, bz^{-1}) \in Y \times Y$  by definition of N(a) and N(b)). Hence  $s(ab^{-1}) \ge |N(a) \cap N(b)|$ . But, by definition, |N(a)| and |N(b)| are very large, and so is their intersection. In fact, we get

$$|N(a) \cap N(b)| \ge (1 - 2\sqrt{\delta})|C| \ge \frac{|C|}{3},$$

<span id="page-7-0"></span>(recall that  $\delta = 1/10$ ), so that  $s(ab^{-1}) \ge |C|/3$ , as desired.

## 3. Two probabilistic constructions

We already mentioned that we will present the proof of Theorem 1.1 in probabilistic language. This relies on two elementary constructions which we present here, in greater generality than required.

We consider a finite group G. Given a G-valued random variable X (defined on some probability space  $\Omega$  which we need not specify precisely), we will denote by  $\varrho_X$  its "density" function, i.e.,  $\varrho_X : G \to \mathbf{R}$  is the function such that  $\varrho_X(x) = \mathbf{P}(X = x)$  for all  $x \in X$ .

**Stepping.** We say that a G-valued random variable Y is a *stepping* of X if  $Y = X_1X_2^{-1}$ , where  $(X_1, X_2)$  are independent random variables, both independent of X and distributed like X. In particular, X and Y are then independent. We have

$$\varrho_{Y}(y) = \mathbf{P}(Y = y) = \mathbf{P}(X_{1}X_{2}^{-1} = y) = \sum_{x \in G} \mathbf{P}(X = x)\mathbf{P}(X = x^{-1}y),$$

and in particular

(3.1) 
$$\varrho_{\mathbf{Y}}(0) = \sum_{x \in G} \mathbf{P}(\mathbf{X} = x)^2.$$

Applying the Cauchy–Schwarz inequality to the formula for  $\varrho_{Y}(x)$ , we see that  $\varrho_{Y}(x) \leq \varrho_{Y}(0)$  for all  $x \in G$ .

**Remark 3.1.** In additive notation, we have  $Y = X_1 - X_2$  with  $(X, X_1, X_2)$  independent and identically distributed.

**Peaking.** We now assume that G is commutative, with additive notation, and we denote by  $\widehat{G}$  its character group. For any G-valued random variable X, we denote by  $\varphi_X$  the "characteristic function" of X (in the probabilistic sense, hence essentially its Fourier transform), namely the function on  $\widehat{G}$  defined by

$$\varphi_{X}(\chi) = \mathbf{E}(\chi(X))$$

for  $\chi \in \widehat{G}$ . We have  $\varphi_{-X} = \overline{\varphi_X}$ , and if  $X_1$  and  $X_2$  are independent, then  $\varphi_{X_1+X_2} = \varphi_{X_1}\varphi_{X_2}$ .

Let now  $Y = X_1 - X_2$  be a stepping of X. According to the above, we have  $\varphi_Y = |\varphi_X|^2$ . In particular, since  $\varphi_Y = |\varphi_X|^2 \ge 0$ , and since  $\varphi_Y(0) = 1$ , we can consider a random variable  $\widehat{Y}$  on  $\widehat{G}$  such that

$$\mathbf{P}(\widehat{\mathbf{Y}} = \chi) = \frac{\varphi_{\mathbf{Y}}(\chi)}{\mathbf{M}_{\mathbf{X}}} = \frac{|\varphi_{\mathbf{X}}(\chi)|^2}{\mathbf{M}_{\mathbf{X}}}$$

for  $\chi \in \widehat{G}$ , where

$$M_X = \sum_{\chi \in \widehat{G}} |\varphi_X(\chi)|^2.$$

Moreover, we may (and do) insist that  $\widehat{Y}$  is independent from  $(X, X_1, X_2)$ , hence also from Y. (Similarly, whenever we consider  $\widehat{Z}$  for some other random variable Z, it will be understood that  $\widehat{Z}$  is independent of any previously described random variables.)

Intuitively, the random variable  $\widehat{Y}$  emphasizes the characters  $\chi$  where  $\varphi_X(\chi)$  is large, and for this reason we will say that  $\widehat{Y}$  is a *peaking* of Y, or of X.

**Remark 3.2.** If  $G = \mathbf{Z}/q\mathbf{Z}$  for some integer  $q \ge 1$ , we can identify as usual the character group with G by associating to  $a \in \mathbf{Z}/q\mathbf{Z}$  the character  $x \mapsto e(ax/q)$ . Thus we also identify the characteristic function  $\varphi_X$  with a function  $\mathbf{Z}/q\mathbf{Z} \to \mathbf{C}$ , with

$$\varphi_{\mathbf{X}}(a) = \mathbf{E}\Big(e\Big(\frac{a\mathbf{X}}{q}\Big)\Big).$$

Steppings and peakings are related by a simple but crucial formula, which reflects the Fourier duality. We identify as usual the dual group of  $\widehat{G}$  with G, the element  $x \in G$  corresponding to the character  $\chi \mapsto \chi(x)$  of  $\widehat{G}$ .

<span id="page-8-0"></span>**Lemma 3.3.** Let G be a finite commutative group. For any G-valued random variable X, with stepping Y and peaking  $\widehat{Y}$ , and for any  $y \in G$ , we have

$$\varrho_{\mathbf{Y}}(y) = \frac{\mathbf{M}_{\mathbf{X}}}{|\mathbf{G}|} \varphi_{\widehat{\mathbf{Y}}}(y),$$

where the characteristic function of  $\widehat{Y}$  is identified with a function on G.

*Proof.* We use the orthogonality of characters to represent the (set-theoretic!) characteristic function of an element  $y \in G$  by

$$\frac{1}{|G|} \sum_{\chi \in \widehat{G}} \chi(x - y) = \begin{cases} 1 & \text{if } x = y \\ 0 & \text{if } x \neq y, \end{cases}$$

and get

$$\varrho_{\mathbf{Y}}(y) = \mathbf{E}\left(\frac{1}{|\mathbf{G}|} \sum_{\chi \in \widehat{\mathbf{G}}} \chi(\mathbf{Y} - y)\right) = \frac{1}{|\mathbf{G}|} \sum_{\chi \in \widehat{\mathbf{G}}} \chi(-y) \varphi_{\mathbf{Y}}(\chi) = \frac{\mathbf{M}_{\mathbf{X}}}{|\mathbf{G}|} \varphi_{\widehat{\mathbf{Y}}}(-y),$$

by definition of Y. This proves the lemma since b ̺Y(−y) = ̺Y(y).

In particular, we note the formula

(3.2) 
$$\varrho_{\mathbf{Y}}(0) = \frac{\mathbf{M}_{\mathbf{X}}}{|\mathbf{G}|}.$$

Remark 3.4. If X is uniformly distributed on G, then Y is also uniformly distributed on G, and Y is a Dirac mass at the unit element 1 of G. Conversely, if X is a Dirac mas b s at some x ∈ G, then Y is a Dirac mass at 1, and Y is uniformly distributed on b G. b

# <span id="page-9-2"></span>4. Probabilistic lemmas

<span id="page-9-0"></span>In order to apply Theorem [2.2,](#page-4-0) we will use two lemmas giving probabilistic conditions that guarantee large energy. We use the definition of a "stepping" of a random variable from the previous section.

<span id="page-9-1"></span>Lemma 4.1. *Let* G *be a finite group and let* A *be a non-empty subset of* G*. Let* X *be a* G*-valued random variable and* Y *a stepping of* X*. We assume that* β > 1 *is such that*

$$\mathbf{E}(r_{\mathbf{A}\cdot\mathbf{A}^{-1}}(\mathbf{X})) \geqslant \beta^{-1}|\mathbf{A}|.$$

*We then have*

$$e(\mathbf{A}) \geqslant \frac{1}{4\beta^4 \varrho_{\mathbf{Y}}(0)|\mathbf{A}|}.$$

*Proof.* Let

$$L = \{ x \in G \mid r_{A \cdot A^{-1}}(x) \geqslant \frac{1}{2}\beta^{-1}|A| \},$$

so that we have the lower-bound

$$E(A) = \sum_{x \in G} r_{A \cdot A^{-1}}(x)^2 \geqslant \sum_{x \in L} r_{A \cdot A^{-1}}(x)^2 \geqslant \beta^{-2}|A|^2|L|.$$

Noting that rA·A−1(x) 6 |A| for all x, the assumption implies that

$$\mathbf{P}(\mathbf{L}) = \mathbf{P}\left(r_{\mathbf{A}\cdot\mathbf{A}^{-1}}(\mathbf{X}) \geqslant \frac{|\mathbf{A}|}{2\beta}\right) \geqslant \frac{1}{2\beta}$$

(see [\(2.1\)](#page-3-1)), but the Cauchy–Schwarz inequality and positivity imply that

$$\mathbf{P}(\mathbf{L}) = \sum_{x \in \mathbf{L}} \mathbf{P}(\mathbf{X} = x) \le |\mathbf{L}|^{1/2} \left( \sum_{x \in \mathbf{G}} \mathbf{P}(\mathbf{X} = x)^2 \right)^{1/2} = |\mathbf{L}|^{1/2} \varrho_{\mathbf{Y}}(0)^{1/2},$$

and hence |L| > (2β) <sup>−</sup><sup>2</sup>̺Y(0)<sup>−</sup><sup>1</sup> . The previous lower-bound gives

$$E(A) \geqslant 2^{-2}\beta^{-4}\varrho_{Y}(0)^{-1}|A|^{2},$$

which implies the desired result.

The second and final lemma uses this to conclude that the energy of the set of "elements with large probability" will be big if those sets are of "typical" size.

<span id="page-10-0"></span>**Lemma 4.2.** Let G be a finite group. Let X be a G-valued random variable and let  $Y = X_1X_2^{-1}$  be a stepping of X. Let  $\alpha \geqslant 1$  and define

$$A = \left\{ x \in G \mid \mathbf{P}(Y = x) \geqslant \frac{\varrho_Y(0)}{\alpha} \right\}.$$

Let  $B \subset A$  and let  $\beta > 0$  be such that

$$|B| \geqslant \frac{1}{\beta \varrho_{Y}(0)}.$$

We have then

$$e(B) \geqslant \frac{1}{4\alpha^9\beta^4}$$
.

*Proof.* Let  $r = r_{B \cdot B^{-1}}$  be the representation function for  $B \cdot B^{-1}$ . We have

$$\mathbf{E}(r(Y)) = \sum_{a,b \in B} \mathbf{P}(Y = ab^{-1}) = \sum_{a,b \in A} \mathbf{P}(X_1 a^{-1} = X_2 b^{-1}),$$

and this implies that

$$\mathbf{E}(r(\mathbf{Y})) = \sum_{y \in G} \sum_{a,b \in B} \mathbf{P}(\mathbf{X}_1 a^{-1} = y \text{ and } \mathbf{X}_2 b^{-1} = y)$$
$$= \sum_{y \in G} \sum_{a,b \in B} \mathbf{P}(\mathbf{X}_1 a^{-1} = y) \mathbf{P}(\mathbf{X}_2 b^{-1} = y) = \sum_{y \in G} \mathbf{P}(\mathbf{X}_1 \in y B)^2.$$

The "reversed" Cauchy–Schwarz inequality now shows that for any choice of  $f(y) \ge 0$  for  $y \in G$ , not all zero, we have

$$\mathbf{E}(r(\mathbf{Y})) \geqslant \frac{\mathbf{V}^2}{\mathbf{W}}$$

with

$$V = \sum_{y \in G} f(y) \mathbf{P}(X_1 \in yB), \qquad W = \sum_{y \in G} f(y)^2.$$

We pick  $f(y) = \mathbf{P}(X_2 = y)$ ; in this case, we have

$$V = \mathbf{P}(Y \in B), \qquad W = \mathbf{P}(Y = 0),$$

and therefore

$$\mathbf{E}(r(\mathbf{Y})) \geqslant \frac{\mathbf{P}(\mathbf{Y} \in \mathbf{B})^2}{\rho_{\mathbf{Y}}(0)} \geqslant \frac{\varrho_{\mathbf{Y}}(0)}{\alpha^2} |\mathbf{B}|^2,$$

where the last step follows from the assumption that  $B \subset A$ , so that  $\mathbf{P}(Y = y) \geqslant \alpha^{-1}\varrho_{Y}(0)$  for  $y \in B$ . Since we also assumed that  $\varrho_{Y}(0)|B| \geqslant \beta^{-1}$ , this gives  $\mathbf{E}(r(Y)) \geqslant \alpha^{-2}\beta^{-1}|B|$ .

Applying Lemma 4.1 to the random variable Y and the set B, we get

$$e(B) \geqslant \frac{1}{4\alpha^8 \beta^4 \varrho_Z(0)|B|},$$

where Z is a stepping of Y. But we have

$$\varrho_{\mathbf{Z}}(0) = \mathbf{P}(\mathbf{Z} = 0) = \sum_{y \in \mathbf{G}} \mathbf{P}(\mathbf{Y} = y)^2 \leqslant \mathbf{P}(\mathbf{Y} = 0) \sum_{y \in \mathbf{G}} \mathbf{P}(\mathbf{Y} = y) = \mathbf{P}(\mathbf{Y} = 0) = \varrho_{\mathbf{Y}}(0),$$

and thus  $\varrho_Z(0)|B| \leq \varrho_Y(0)|A|$ , which is  $\leq \alpha$  by Chebychev's inequality, so we get finally the lower bound

$$e(B) \geqslant \frac{1}{4\alpha^8 \beta^4 \rho_Y(0)|B|} \geqslant \frac{1}{4\alpha^9 \beta^4},$$

as claimed.

### 5. Main steps of the proof

We will describe in this section the strategy of the proof of Theorem 1.1, extracting two intermediate steps before the final conclusion.

**Step 1.** The first step is an estimate for a specific average of values of the discrete Fourier transform of random variables on  $\mathbf{F}_p$ , which involves the "peaking" of Section 3.

<span id="page-11-1"></span>**Proposition 5.1.** Let p be a prime number. Let X be an  $\mathbf{F}_p$ -valued random variable, and let  $Y = X_1 - X_2$  be a stepping of X and  $\widehat{Y}$  a peaking of X.

Let  $\eta > 0$  be a real number. There exists  $\beta > 0$ , depending only on  $\eta$ , such that

(5.1) 
$$\mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}\widehat{\mathbf{Y}})|^2) \ll \varrho_{\mathbf{X}}(0) + \varrho_{\mathbf{Y}}(0)^{\beta} + \frac{p^{-1+\eta}}{\varrho_{\mathbf{Y}}(0)}.$$

<span id="page-11-0"></span>Remark 5.2. (1) To get a feeling for this inequality, note the obvious lower bounds

<span id="page-11-2"></span>
$$\mathbf{E}(|\varphi_X(X\widehat{Y})|^2) \geqslant \mathbf{P}(X=0), \qquad \mathbf{E}(|\varphi_X(X\widehat{Y})|^2) \geqslant \mathbf{P}(\widehat{Y}=0).$$

The term  $\varrho_{\rm X}(0)$  on the right-hand side of (5.1) accounts for the first of these, and the third term accounts for (a quantity larger than) the second, since by (3.2), we have

$$\mathbf{P}(\widehat{\mathbf{Y}} = 0) = \frac{1}{\mathbf{M}_{\mathbf{X}}} = \frac{p^{-1}}{\rho_{\mathbf{Y}}(0)}.$$

- (2) Although the bound (5.1) may look conventional enough, it is in its proof that additive combinatorics is crucial. In other words: if (5.1) could be proved "with classical means", i.e. without invoking the sum-product phenomenon, or the Balog–Szemerédi–Gowers Theorem, or other results from additive combinatorics, then this would give a "classical" proof of Theorem 1.1.
- (3) In "concrete" terms, without probabilistic notation, the quantity  $\mathbf{E}(|\varphi_X(X\widehat{Y})|^2)$  is the average

$$\frac{1}{\mathcal{M}_{\mathcal{X}}^{2}} \sum_{x \in \mathbf{F}_{p}} \sum_{a \in \mathbf{F}_{p}} \varrho_{\mathcal{X}}(x) |\varphi_{\mathcal{X}}(a)|^{2} |\varphi_{\mathcal{X}}(ax)|^{2}.$$

From an analytic number theory point of view, this can be interpreted as a kind of "amplified" average of the values of  $|\varphi_X|^2$ . To see why this can be useful, take the random variable X to be uniformly distributed over a subgroup H of  $\mathbf{F}_n^{\times}$ . Observe (as we will repeat later) that  $\varphi_{X}(ah) = \varphi_{X}(a)$  for any  $h \in H$  and  $a \neq 0$ ; it follows that  $\varrho_{Y}(0) = 1/|H|$ , and a simple computation shows that  $X\widehat{Y}$  is distributed like Y and that

$$M_X = \sum_{a \in \mathbf{F}_p} \left| \frac{1}{p} \sum_{x \in \mathbf{H}} e\left(\frac{ax}{p}\right) \right|^2 = \frac{p}{|\mathbf{H}|}.$$

Therefore, for any  $a \in \mathbf{F}_{p}^{\times}$ , we have a lower bound

$$\mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}\widehat{\mathbf{Y}})|^2) \geqslant |\varphi_{\mathbf{X}}(a)|^2 \mathbf{P}(\mathbf{X}\widehat{\mathbf{Y}} \in \mathbf{H}) \geqslant |\varphi_{\mathbf{X}}(a)|^2 \times |\mathbf{H}| \frac{|\varphi_{\mathbf{X}}(a)|^2}{\mathbf{M}_{\mathbf{X}}} = |\varphi_{\mathbf{X}}(a)|^4 \frac{|\mathbf{H}|^2}{p}.$$

This shows that even the trivial bound  $\mathbf{E}(|\varphi_{\mathbf{X}}(\widehat{\mathbf{X}\widehat{\mathbf{Y}}})|^2) \leq 1$  is sufficient to deduce that  $|\varphi_{\mathbf{X}}(a)|^4 \leq p|\mathbf{H}|^{-2}$ , which is non-trivial as soon as H has size a bit larger than  $\sqrt{p}$  – the same range in which a "direct" use of Gauss sums leads to a non-trivial bound.

Furthermore, if we apply Proposition 5.1 instead of the trivial bound, with  $\eta = \gamma/2$ , say, then we get some  $\beta > 0$  such that

$$\frac{|\mathbf{H}|^2}{p}|\varphi_{\mathbf{X}}(a)|^4 \ll \frac{1}{|\mathbf{H}|} + \frac{1}{|\mathbf{H}|^{1+\beta}} + \frac{|\mathbf{H}|p^{\eta}}{p}$$

hence

$$|\varphi_{\mathbf{X}}(a)|^4 \ll p^{1-3\gamma} + p^{1-(2+\beta)\gamma} + p^{-\gamma/2},$$

which proves Theorem 1.1 when  $|H| = p^{\gamma}$  with  $\gamma > \max(\frac{1}{3}, \frac{1}{2+\beta})$ , hence also for  $\gamma$  slightly smaller than 1/2. This is already a highly non-trivial fact. A result of that type was first proved by Shparlinski [12] (for |H| a bit larger than  $p^{3/7}$ ), using estimates of Garcia and Voloch on the number of points on Fermat curves over finite fields, also combined with a fourth moment computation.

Step 2. We now describe for which random variables we will apply Proposition 6.1. Let  $H \subset \mathbf{F}_p^{\times}$  be a multiplicative subgroup. We fix a random variable S which is uniformly distributed on H (so that  $\varrho_{\mathbf{S}}(x) = 0$  unless  $x \in \mathbf{H}$ , in which case  $\varrho_{\mathbf{S}}(x) = 1/|\mathbf{H}|$ ). We denote by  $(\mathbf{S}_k)_{k\geqslant 1}$  a sequence of independent random variables, all independent from S and also uniformly distributed on H.

We will consider the random variables

$$X_k = S_1 - S_2 + \dots + S_{2k-1} - S_{2k}$$

for  $k \ge 1$ . Probabilistically, these correspond to a simple random walk on  $\mathbf{F}_p$  where the steps are taken alternately from H and from  $-\mathrm{H}$  (so the picture could be simplified a bit in the case where  $-1 \in \mathrm{H}$ , since then each  $\mathrm{S}_i$  would be distributed in the same way as  $-\mathrm{S}_i$ , and we would have a "standard" random walk). Note that

$$\varphi_{\mathbf{X}_k}(a) = |\varphi_{\mathbf{S}}(a)|^{2k},$$

by independence; moreover, note that

$$X_{2k} = (S_1 - S_2 + \dots + S_{2k-1} - S_{2k}) - (S_{2k+2} - S_{2k+1} + \dots + S_{4k} - S_{4k-1}),$$

which shows that  $X_{2k}$  is a stepping of  $X_k$ .

For  $\nu > 0$ , we define the set

$$\Lambda_{\nu} = \{ a \in \mathbf{F}_p \mid |\varphi_{S}(a)| > p^{-\nu} \}.$$

Note that  $0 \in \Lambda_{\nu}$  in all cases, and that, since

$$\varphi_{\mathbf{S}}(a) = \frac{1}{|\mathbf{H}|} \sum_{x \in \mathbf{H}} e\left(\frac{ax}{p}\right),$$

we can restate Theorem 1.1 as claiming the existence of some  $\nu > 0$  such that  $\Lambda_{\nu}$  only contains 0. This is therefore our objective. The following simple lemma encapsulates the specific property of the distribution of the random variable S.

<span id="page-13-2"></span>**Lemma 5.3.** For any  $x \in H$ , the random variable xS is uniformly distributed on H. In particular the following properties hold:

- (1) For any  $a \in \mathbf{F}_p$ , we have  $\varphi_{S}(ax) = \varphi_{S}(a)$ , and hence also  $\varphi_{X_k}(ax) = \varphi_{X_k}(a)$ .
- (2) The set  $\Lambda_{\nu} = \{0\}$  is either empty or is a union of H-cosets. In the second case, we have  $|\Lambda_{\nu}| \geqslant |H|$ .

*Proof.* The first statement simply reflects the fact that H is a multiplicative subgroup of  $\mathbf{F}_p^{\times}$ . The equality  $\varphi_{\mathbf{S}}(ax) = \varphi_{\mathbf{S}}(a)$  follows, and it means that  $a\mathbf{H} \subset \Lambda_{\nu}$  whenever  $a \in \Lambda_{\nu} - \{0\}$ , which gives the last fact.

<span id="page-13-0"></span>The content of the second step is as follows:

**Proposition 5.4.** Let  $\theta > 0$  be a real number. If p is a large enough prime number, depending only on  $\theta$ , then there exist a positive real number  $\nu < \frac{1}{2}\theta$ , depending only on  $\theta$ , and an integer  $k \ge 1$  such that

<span id="page-13-1"></span>
$$(5.2) p^{-1-\theta}|\Lambda_{\nu}| \leqslant \varrho_{X_{2k}}(0) \leqslant p^{-1+\theta}|\Lambda_{\nu}|$$

and

(5.3) 
$$\mathbf{E}(|\varphi_{\mathbf{X}_k}(\mathbf{X}_k\widehat{\mathbf{X}}_{2k})|^2) \geqslant p^{-10\theta}.$$

Step 3. We now conclude the proof of Theorem 1.1. Recall that  $|H| \ge p^{\gamma}$  by assumption; we pick  $\theta > 0$  such that  $10\theta < \gamma$ . Applying Proposition 5.4 and then Proposition 5.1, for some  $\eta > 0$  to be determined later, we find random variables  $X = X_k$  and  $Y = X_{2k}$  satisfying the bounds (5.2) and such that

<span id="page-13-3"></span>
$$p^{-10\theta} \leqslant \mathbf{E}(|\varphi_{X}(X\widehat{Y})|^{2}) = \mathbf{E}(|\varphi_{X_{k}}(X_{k}\widehat{X}_{2k})|^{2}) \ll \varrho_{X}(0) + \varrho_{Y}(0)^{\beta} + \frac{p^{-1+\eta}}{\varrho_{Y}(0)},$$

for some  $\beta > 0$ .

The first term is easily handled: by induction on k, we find that

$$\mathbf{P}(\mathbf{X}_k = 0) \leqslant \max_{x \in \mathbf{F}_p} \mathbf{P}(\mathbf{S} = x) = \frac{1}{|\mathbf{H}|}$$

for any  $k \ge 1$ , hence the assumption  $|H| \ge p^{\gamma}$  gives

$$p^{-10\theta} \ll p^{-\gamma} + \varrho_{\rm Y}(0)^{\beta} + \frac{p^{-1+\eta}}{\varrho_{\rm Y}(0)}.$$

Using (5.2) to estimate  $\varrho_{\rm Y}(0)$  in terms of  $|\Lambda_{\nu}|$ , this becomes

$$p^{-10\theta} \ll p^{-\gamma} + \left(\frac{|\Lambda_{\nu}|}{p^{1-\theta}}\right)^{\beta} + \frac{p^{\eta+\theta}}{|\Lambda_{\nu}|}.$$

We always have  $|\Lambda_{\nu}| \leq p^{1+2\nu} |\mathbf{H}|^{-1}$  by Chebychev's inequality. Moreover, if we assume that  $\Lambda_{\nu}$  is not reduced to 0, then this set contains at least  $|\mathbf{H}| \geq p^{\gamma}$  elements. Recalling that  $2\nu < \eta$ , we would then get the bounds

$$p^{-10\theta} \ll p^{\beta(2\nu+\theta-\gamma)} + p^{\eta+\theta-\gamma} \ll p^{\beta(\eta+\theta-\gamma)} + p^{\eta+\theta-\gamma},$$

which is impossible for p large enough if  $\eta$  is chosen small enough in terms of  $\gamma$ . Thus we must have  $\Lambda_{\nu} = \{0\}$ , and (by definition) this means that

$$\left| \frac{1}{|\mathcal{H}|} \sum_{x \in \mathcal{H}} e\left(\frac{ax}{p}\right) \right| \leqslant p^{-\nu}$$

for all  $a \in \mathbf{F}_p^{\times}$ , provided p is large enough.

### 6. Completion of the proof

We now prove Propositions 5.1 and 5.4. The sum-product theorem appears decisively in the proof of the first of these, and more precisely in the following key proposition.

<span id="page-14-0"></span>**Proposition 6.1.** Let p be a prime number. Let X be an  $\mathbf{F}_p$ -valued random variable, and let  $Y = X_1 - X_2$  be a stepping of X as above. Let  $\alpha \geqslant 1$  be a real number such that

(6.1) 
$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})) \geqslant \frac{\varrho_{\mathbf{Y}}(0)}{\alpha}.$$

Assuming that

(6.2) 
$$\mathbf{P}(X=0) \leqslant \frac{1}{4\alpha}, \qquad \mathbf{P}(Y=0) \leqslant \frac{1}{4\alpha},$$

there exists a subset  $A \subset \mathbf{F}_p^{\times}$  such that

<span id="page-14-2"></span><span id="page-14-1"></span>
$$\frac{1}{2^{31}\alpha^{10}\varrho_{\mathbf{Y}}(0)} \leqslant |\mathbf{A}| \leqslant \frac{8\alpha}{\varrho_{\mathbf{Y}}(0)}$$

with the property that

$$\max(|A + A|, |A \cdot A|) \le 2^{878} \alpha^{294} |A|.$$

**Remark 6.2.** As already indicated, the constants should really be interpreted as being of the form  $c\alpha^d$  for some absolute constants c>0 and d>0.

**Remark 6.3.** The use of the random variable  $\widehat{Y}$  (which emphasizes values  $a \in \mathbf{F}_p$  where  $|\varphi_{\mathbf{X}}(a)|^2$  is "large") is reminiscent of the similar use of a non-uniform distribution in the proof of Theorem 2.2.

*Proof.* We will use frequently the fact that  $\varrho_{Y}(y) \leq \varrho_{Y}(0)$  for all  $y \in \mathbf{F}_{p}$ , which we already mentioned.

We define

$$A_1 = \left\{ y \in \mathbf{F}_p \mid \varrho_{\mathbf{Y}}(y) \geqslant \frac{\varrho_{\mathbf{Y}}(0)}{8\alpha} \right\}$$

and  $A_2 = A_1 - \{0\} \subset \mathbf{F}_p^{\times}$  (note that  $0 \in A_1$ ). The main properties of  $A_2$  are given by the next lemma.

Lemma 6.4. We have

(6.3) 
$$\frac{1}{4\alpha\varrho_{Y}(0)} \leqslant |A_{2}| \leqslant \frac{8\alpha}{\varrho_{Y}(0)},$$

and the representation function  $r_2$  for  $A_2 \cdot A_2^{-1}$  satisfies

(6.4) 
$$\mathbf{E}(r_2(\mathbf{X})) \geqslant \frac{|\mathbf{A}_2|}{32\alpha^2}.$$

*Proof.* First, simply by Chebychev's inequality, we have

$$(6.5) |A_2| \leqslant |A_1| \leqslant \frac{8\alpha}{\varrho_Y(0)}.$$

We now claim that the assumption (6.1), namely

<span id="page-15-4"></span><span id="page-15-3"></span><span id="page-15-1"></span><span id="page-15-0"></span>
$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})) \geqslant \frac{\varrho_{\mathbf{Y}}(0)}{\varrho_{\mathbf{Y}}}$$

together with (6.2), implies that

(6.6) 
$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})\mathbf{1}_{\mathbf{X}\neq 0,\,\mathbf{Y}\in\mathbf{A}_{1}\cap\mathbf{X}^{-1}\mathbf{A}_{1}})\geqslant \frac{\varrho_{\mathbf{Y}}(0)}{2\alpha}.$$

This is a matter of showing that the contributions to  $\mathbf{E}(\varrho_Y(XY))$  from the complementary event, where X = 0 or  $Y \notin A_1$ , or  $XY \notin A_1$ , are small enough. And indeed, first of all the first part of (6.2) gives the upper bound

$$\mathbf{E}\Big(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})\mathbf{1}_{\mathbf{X}=\mathbf{0}}\Big) = \varrho_{\mathbf{Y}}(\mathbf{0})\mathbf{P}(\mathbf{X}=\mathbf{0}) \leqslant \frac{\varrho_{\mathbf{Y}}(\mathbf{0})}{4\alpha},$$

while

$$\mathbf{E}(\varrho_{Y}(XY)\mathbf{1}_{X\neq 0,\ XY\notin A_{1}})\leqslant \frac{1}{8\alpha}\mathbf{E}(\varrho_{Y}(XY))\leqslant \frac{\varrho_{Y}(0)}{8\alpha}.$$

To bound the last contribution with  $X \neq 0$  and  $Y \notin A_1$ , we write

$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})\mathbf{1}_{\mathbf{X}\neq 0,\ \mathbf{Y}\notin \mathbf{A}_{1}}) = \sum_{y\notin \mathbf{A}_{1}}\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})\mathbf{1}_{\mathbf{X}\neq 0,\ \mathbf{Y}=y}) = \sum_{y\notin \mathbf{A}_{1}}\mathbf{E}(\varrho_{\mathbf{Y}}(y\mathbf{X})\mathbf{1}_{\mathbf{X}\neq 0,\ \mathbf{Y}=y}).$$

Using the independence of X and Y, we deduce that

$$\begin{split} \mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})\mathbf{1}_{\mathbf{X}\neq0,\ \mathbf{Y}\notin\mathbf{A}_{1}}) &= \sum_{y\in\mathbf{F}_{p}=\mathbf{A}_{1}}\mathbf{P}(\mathbf{Y}=y)\mathbf{E}(\varrho_{\mathbf{Y}}(y\mathbf{X})\mathbf{1}_{\mathbf{X}\neq0}) \\ &\leqslant \frac{\varrho_{\mathbf{Y}}(0)}{8\alpha}\mathbf{E}\Big(\sum_{y\notin\mathbf{A}_{1}}\varrho_{\mathbf{Y}}(y\mathbf{X})\mathbf{1}_{\mathbf{X}\neq0}\Big) \leqslant \frac{\varrho_{\mathbf{Y}}(0)}{8\alpha}\mathbf{E}\Big(\sum_{y\in\mathbf{F}_{p}}\varrho_{\mathbf{Y}}(y\mathbf{X})\mathbf{1}_{\mathbf{X}\neq0}\Big) \leqslant \frac{\varrho_{\mathbf{Y}}(0)}{8\alpha}, \end{split}$$

using in the last step the fact that, for any given  $x \neq 0$ , we have

<span id="page-15-2"></span>
$$\sum_{y \in \mathbf{F}_p} \varrho_{\mathbf{Y}}(yx) = \mathbf{P}(\mathbf{Y} \neq 0) \leqslant 1.$$

We next deduce from (6.6) a lower-bound for  $|A_1|$  complementing the upper-bound (6.5), namely

(6.7) 
$$\frac{1}{2\alpha\varrho_{\mathbf{Y}}(0)} \leqslant |\mathbf{A}_1| \leqslant \frac{8\alpha}{\varrho_{\mathbf{Y}}(0)},$$

which in turn implies that  $|A_1| \ge 2$  (by (6.2) since  $\varrho_Y(0) = \mathbf{P}(Y=0)$ ), and therefore also  $|A_2| = |A_1| - 1 \ge \frac{1}{2} |A_1|$ , hence

$$\frac{1}{4\alpha\varrho_{\rm Y}(0)} \leqslant |A_2| \leqslant \frac{8\alpha}{\varrho_{\rm Y}(0)},$$

Indeed, we obtain (6.7) by noting that, by (6.6), we have

$$\frac{\varrho_{Y}(0)}{2\alpha} \leqslant \mathbf{E}(\varrho_{Y}(XY)\mathbf{1}_{X\neq 0, Y\in A_{1}}) \leqslant \varrho_{Y}(0)\mathbf{P}(Y\in A_{1}) \leqslant \varrho_{Y}(0)^{2}|A_{1}|.$$

The next step is to relate the bound (6.6) to the representation function  $r_2$  for  $A_2 \cdot A_2^{-1}$ . For this, we start with the formula

$$\mathbf{E}(r_2(X)) = \sum_{y,z \in A_2} \mathbf{P}(X = y^{-1}z) = \sum_{y \in A_2} \mathbf{E}\left(\sum_{z \in A_2} \mathbf{P}(yX = z)\right) = \sum_{y \in A_2} \mathbf{P}(yX \in A_2).$$

On the other hand, by independance of X and Y, we have

$$\begin{split} \mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})\mathbf{1}_{\mathbf{X}\neq0,\,\mathbf{Y}\in\mathbf{A}_{1}\cap\mathbf{X}^{-1}\mathbf{A}_{1}}) &= \sum_{y\in\mathbf{A}_{1}}\varrho_{\mathbf{Y}}(y)\mathbf{E}(\varrho_{\mathbf{Y}}(y\mathbf{X})\mathbf{1}_{\mathbf{X}\neq0,\,y\mathbf{X}\in\mathbf{A}_{1}})\\ &\leqslant\varrho_{\mathbf{Y}}(0)^{2}\mathbf{E}\Big(\sum_{y\in\mathbf{A}_{1}}\mathbf{1}_{\mathbf{X}\neq0,\,\,y\mathbf{X}\in\mathbf{A}_{1}}\Big) = \varrho_{\mathbf{Y}}(0)^{2}\sum_{y\in\mathbf{A}_{1}}\mathbf{P}(\mathbf{X}\neq0\text{ and }y\mathbf{X}\in\mathbf{A}_{1}). \end{split}$$

Isolating the contribution of  $y = 0 \in A_1$ , we then have

$$\sum_{y \in A_1} \mathbf{P}(X \neq 0 \text{ and } yX \in A_1) = \mathbf{P}(X \neq 0) + \mathbf{E}(r_2(X)) \leqslant 1 + \mathbf{E}(r_2(X)),$$

and thus (6.6) implies that

$$\frac{\varrho_{\mathbf{Y}}(0)}{2\alpha} \leqslant \varrho_{\mathbf{Y}}(0)^2 \mathbf{E}(r_2(\mathbf{X})) + \varrho_{\mathbf{Y}}(0)^2.$$

The assumption  $P(Y = 0) = \varrho_Y(0) \leqslant (4\alpha)^{-1}$  (see (6.2)) now leads to the lower-bound

$$\mathbf{E}(r_2(\mathbf{X})) \geqslant \frac{1}{4\alpha\varrho_{\mathbf{Y}}(0)} \geqslant \frac{|\mathbf{A}_2|}{32\alpha^2},$$

concluding the proof.

Using (6.4), we can apply Lemma 4.1 to the random variable X on  $\mathbf{F}_p^{\times}$ , with  $\beta = 32\alpha^2$ ; we obtain

$$e(A_2) \geqslant \frac{1}{2^{22}\alpha^8 \varrho_Y(0)|A_2|} \geqslant \frac{1}{2^{25}\alpha^9},$$

and therefore, by the Balog–Szemerédi–Gowers Theorem (Theorem 2.2, applied to  $A_2 \subset \mathbf{F}_p^{\times}$ ), there exists a subset  $A_3 \subset A_2$  with

$$|A_2| \leqslant 4(2^{25}\alpha^9)|A_3| = 2^{27}\alpha^9|A_3|, \qquad |A_3 \cdot A_3| \leqslant 2^{14}(2^{25}\alpha^9)^6|A_3| = 2^{164}\alpha^{54}|A_3|.$$

But we can also control the additive properties of  $A_3$ . Precisely, we can apply Lemma 4.2 to the group  $\mathbf{F}_p$ , the random variables X and Y, and the set  $B = A_3$ , with parameters $(\alpha, \beta) = (8\alpha, 2^{29}\alpha^{10})$ , since  $A_3 \subset A_1$  and

$$|A_3| \geqslant \frac{|A_2|}{2^{27}\alpha^9} \geqslant \frac{1}{2^{29}\alpha^{10}\rho_Y(0)}$$

thanks to (6.3). The conclusion is that

$$e(A_3) \geqslant \frac{1}{4(8\alpha)^9(2^{29}\alpha^{10})^4} = \frac{1}{2^{144}\alpha^{49}}.$$

Applying Theorem 2.2 to  $A_3 \subset \mathbb{F}_p$ , we find a subset  $A_4 \subset A_3$  with  $|A_3| \leq 4\alpha |A_4|$  and

$$|A_4 + A_4| \le 2^{14} (2^{144} \alpha^{49})^6 |A_4| = 2^{878} \alpha^{294} |A_4|.$$

Since, in addition, we have

$$|A_4 \cdot A_4| \leqslant |A_3 \cdot A_3| \leqslant 2^{164} \alpha^{54} |A_3| \leqslant 2^{166} \alpha^{55} |A_4|,$$

and

$$\frac{1}{2^{31}\alpha^{10}\varrho_{Y}(0)}\leqslant \frac{|A_{3}|}{4\alpha}\leqslant |A_{4}|\leqslant |A_{3}|\leqslant \frac{8\alpha}{\varrho_{Y}(0)},$$

we finally have proved Proposition 6.1 with the set A equal to  $A_4$ .

In order to prove Proposition 5.1, we combine this with a consequence of Lemma 3.3, using Fourier analysis to obtain a "diophantine" interpretation of  $\mathbf{E}(|\varphi_X(X\widehat{Y})|^2)$ .

# <span id="page-17-0"></span>Lemma 6.5. We have

$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})) = \varrho_{\mathbf{Y}}(0)\mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}\widehat{\mathbf{Y}})|^2).$$

*Proof.* Using the formula  $\varrho_{\rm Y}(0)={\rm M_X}/p$  and Lemma 3.3, we have

$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})) = \varrho_{\mathbf{Y}}(0)\mathbf{E}(\varphi_{\widehat{\mathbf{Y}}}(\mathbf{X}\mathbf{Y})),$$

and it only remains to appeal to the symmetry formula

$$\mathbf{E}(\varphi_{\widehat{\mathbf{v}}}(\mathbf{X}\mathbf{Y})) = \mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}\widehat{\mathbf{Y}})|^2)$$

to conclude. This last identity can be seen as a (very simple) instance of Fubini's formula:

$$\begin{split} \mathbf{E}(\varphi_{\widehat{\mathbf{Y}}}(\mathbf{X}\mathbf{Y})) &= \mathbf{E}\Big(\mathbf{E}\Big(e\Big(\frac{\mathbf{X}\mathbf{Y}\widehat{\mathbf{Y}}}{p}\Big)\Big)\Big) = \mathbf{E}\Big(\mathbf{E}\Big(e\Big(\frac{\mathbf{X}(\mathbf{X}_1 - \mathbf{X}_2)\widehat{\mathbf{Y}}}{p}\Big)\Big)\Big) \\ &= \mathbf{E}\Big(\Big|\mathbf{E}\Big(e\Big(\frac{\mathbf{X}\mathbf{X}_1\widehat{\mathbf{Y}}}{p}\Big)\Big)\Big|^2\Big) = \mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}_1\widehat{\mathbf{Y}}))|^2), \end{split}$$

leading to the conclusion since X and  $X_1$  are identically distributed.

Proof of Proposition 5.1. We define  $\alpha \ge 1$  by  $\mathbf{E}(|\varphi_X(X\widehat{Y})|^2) = \alpha^{-1}$ . By Lemma 6.5, we have then

$$\mathbf{E}(\varrho_{\mathbf{Y}}(\mathbf{X}\mathbf{Y})) = \frac{\varrho_{\mathbf{Y}}(0)}{\alpha}.$$

If the conditions (6.2) are not valid, then by construction this implies that the bound

$$\mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}\widehat{\mathbf{Y}})|^2) = \alpha^{-1} \leqslant 4(\varrho_{\mathbf{X}}(0) + \varrho_{\mathbf{Y}}(0))$$

holds. On the other hand, if these conditions are satisfied, then we can apply Proposition 6.1 to deduce the existence of  $A \subset \mathbf{F}_p^{\times}$  with

$$\max(A + A, A \cdot A) \ll \alpha^d |A|$$

and

$$\frac{1}{\alpha^d \varrho_{\mathbf{Y}}(0)} \ll |\mathbf{A}| \ll \frac{\alpha}{\varrho_{\mathbf{Y}}(0)},$$

where d and the implied constants are absolute (and explicit).

Let  $\eta > 0$ . We distinguish two further cases:

(1) If  $|A| \leq p^{1-\eta}$ , then denoting by  $\delta > 0$  the exponent in Theorem 2.3 for  $\gamma = \eta$ , we have  $\alpha^d \gg |A|^{\delta}$ . It follows that  $\alpha^d \gg \alpha^{-d\delta} \varrho_Y(0)^{-\delta}$ , and hence

$$\mathbf{E}(|\varphi_{X}(X\widehat{Y})|^{2}) = \alpha^{-1} \ll \varrho_{Y}(0)^{\delta/(d+d\delta)}.$$

(2) If  $|A| > p^{1-\eta}$ , then

$$\mathbf{E}(|\varphi_{\mathbf{X}}(\mathbf{X}\widehat{\mathbf{Y}})|^2) = \alpha^{-1} \ll \frac{1}{|\mathbf{A}|\varrho_{\mathbf{Y}}(0)} \ll \frac{p^{-1+\eta}}{\varrho_{\mathbf{Y}}(0)}.$$

All three of the bounds thus obtained imply that the estimate (5.1) holds (with  $\beta = \min(1, \delta/(d+d\delta))$ ), concluding the proof.

We now come to the proof of Proposition 5.4. Only in the last step will the specific properties of the distribution of S be important.

Proof of Proposition 5.4. We recall the definition

<span id="page-18-0"></span>
$$X_k = \sum_{i=1}^k (S_{2i-1} - S_{2k}), \quad k \geqslant 1,$$

of the random walk and the formula  $\varphi_{X_k} = |\varphi_S|^{2k}$ .

We observe first that for any integer  $k \ge 1$  and  $\nu > 0$ , provided the condition  $4k\nu \le \theta$  is satisfied, the estimate

(6.8) 
$$\varrho_{X_{2k}}(0) = \frac{M_{X_k}}{p} = \frac{1}{p} \sum_{a \in \mathbf{F}_p} |\varphi_S(a)|^{4k} \geqslant |\Lambda_\nu| p^{-1-\theta}$$

holds by (3.2) and the definition of  $\Lambda_{\nu}$ .

We now claim that if p is large enough, depending only on  $\theta$ , then we can find some integer  $k \ge 1$  and  $\nu < \frac{1}{2}\theta$ , independent of p, such that  $4k\nu \le \theta$  and

$$(6.9) p^{-\theta} \leqslant \frac{|\Lambda_{\nu}|}{\mathrm{M}_{\mathrm{X}_{b}}},$$

which, together with (6.8) and the formula  $\varrho_{X_{2k}}(0) = M_{X_k}/p$ , ensures that (5.2) holds for these choices of k and  $\nu$ .

To prove the claim, we first note that there is a general upper bound

<span id="page-18-1"></span>
$$M_{X_k} \leq |\Lambda_{1/k}| + p \cdot (p^{-4k})^k = |\Lambda_{1/k}| + p^{-3} \leq |\Lambda_{1/k}| (1 + p^{-3}),$$

valid for any integer  $k \ge 1$ . Now, given  $k \ge 1$ , we denote  $k_+ = \lceil \frac{\theta}{k^2} \rceil$ . If the inequality  $M_{X_k} > p^{\theta} |\Lambda_{1/k_+}|$  holds, then it follows that

$$|\Lambda_{1/k_+}| \le |\Lambda_{1/k}| p^{-\theta} (1 + p^{-3}).$$

Iterating this observation m times, starting from k=4, we see that either we find  $k \ge 1$  such that (6.9) holds for  $\nu = 1/k_+$ , or we have

<span id="page-19-0"></span>
$$|\Lambda_{1/k}| \leqslant p^{1-m\theta} (1+p^{-3})^m$$

for  $m \ge 1$  and some k depending on m. But for suitable m, we obtain  $|\Lambda_{1/k}| < 1$ , which is a contradiction since  $0 \in \Lambda_{\nu}$  for all  $\nu$ .

Our next goal is the inequality

(6.10) 
$$\mathbf{E}(|\varphi_{\mathbf{X}_k}(a\mathbf{X}_k)|^2) \geqslant \varphi_{\mathbf{S}}(a)^{4k}$$

for all  $k \ge 1$  and  $a \in \mathbf{F}_p$ , and this will depend on the specific choice of the random walk. Indeed, we first have

$$\mathbf{E}(|\varphi_{X_k}(aX_k)|^2) = \mathbf{E}(\varphi_{X_k}(aX_{2k})) = \mathbf{E}(|\varphi_{S}(aX_{2k})|^{2k}) \geqslant \mathbf{E}(\varphi_{S}(aX_{2k}))^{2k}$$

by Jensen's inequality. However, by a discrete Fubini, we have

$$\mathbf{E}(\varphi_{\mathbf{S}}(a\mathbf{X}_{2k})) = \mathbf{E}(|\varphi_{\mathbf{X}_k}(a\mathbf{S})|^2)$$

and  $\mathbf{E}(|\varphi_{X_k}(aS)|^2) = \varphi_{X_k}(a)^2$  since  $\varphi_{X_k}(aS) = \varphi_{X_k}(a)$  (the crucial fact from Lemma 5.3), which gives (6.10).

We can then finally deduce (5.3). From (6.9) and the condition  $4k\nu \leq \theta$ , we deduce the lower bound

$$\mathbf{P}(\widehat{\mathbf{X}}_{2k} \in \Lambda_{\nu}) \geqslant p^{-\theta} \frac{|\Lambda_{\nu}|}{\mathbf{M}_{\mathbf{X}_{k}}} \geqslant p^{-2\theta},$$

and then from (6.10), we get

$$\mathbf{E}(|\varphi_{\mathbf{X}_k}(\mathbf{X}_k\widehat{\mathbf{X}}_{2k})|^2) \geqslant \mathbf{E}(\varphi_{\mathbf{X}_k}(\widehat{\mathbf{X}}_{2k})^{4k}) \geqslant p^{-4k^2\nu} \mathbf{P}(\widehat{\mathbf{X}}_{2k} \in \Lambda_{\nu}) \geqslant p^{-4k^2\nu - 2\theta} \geqslant p^{-10\theta}.$$

### 7. Remarks

We conclude with a few brief remarks.

(1) One interpretation of Theorem 1.1 is that it is one more avatar of the fact that the additive and multiplicative structures of a finite field (or of the integers) are fairly "independent": it concerns the *additive* Fourier transform of a *multiplicative* subgroup. In this sense, it is of a flavor comparable with the sum-product theorem.

One may however then wonder about exchanging the role of addition and multiplication. And whereas the sum-product theorem is fully symmetric, the "dual" of Theorem 1.1 would become the problem of estimating sums of multiplicative (Dirichlet) characters modulo p over very short intervals in  $\mathbf{F}_p$  – a problem which is intimately related with the Generalized Riemann Hypothesis and properties of Dirichlet L-functions. (We see short intervals as analogues of small multiplicative subgroups in view of their additive properties, which makes them behave quite similarly to non-existent small additive subgroups; this is reasonable especially because Theorem 1.1 does extend to geometric progressions in addition to multiplicative subgroups.)

Could the proof of Theorem 1.1 give insight about such character sums? This doesn't seem to be likely, because there is no analogue of Lemma 5.3 (e.g., the existence of one large character sum for a non-trivial character does not, a priori, lead to the existence of any other). Ultimately, this reflects the fact that addition and multiplication are not symmetric in the definition of a field: multiplication is distributive with respect to addition, and not the opposite, so that multiplication by non-zero elements give automorphisms of the additive group of a field, leading to symmetry properties of the additive Fourier transform of multiplicative subgroups.

(2) One can also ask if there are echoes in this proof of more classical ideas in the study of exponential sums (such as those of Weyl, van der Corput and Vinogradov, see e.g. [7, Ch. 8]).

We see at least two clear links of this type:

- The use of  $|\varphi_S|^2$  and higher powers is very much in the spirit of "creating new points of summation" or Weyl differencing.
- The link in Lemma 6.5, based on harmonic analysis, between averages of the Fourier transform and averages of the "density"  $\varrho_{Y}$  is an example of reduction of averages of exponential sums to point counting.

One related remark is that if we consider, instead of the crucial expression  $\mathbf{E}(|\varphi_{\mathbf{X}}(\widehat{\mathbf{X}}\widehat{\mathbf{Y}})|^2)$  in Proposition 5.1, the simpler  $\mathbf{E}(|\varphi_{\mathbf{X}}(\widehat{\mathbf{Y}})|^2)$ , then we get (up to normalization) simply the fourth moment of  $\varphi_{\mathbf{X}}(a)$ , instead of a kind of average "twisted" fourth moment.

(3) Another parallel is with the work of Bourgain and Gamburd [5] on expansion properties of Cayley graphs of  $\mathbf{SL}_2(\mathbf{F}_p)$ , which is almost contemporary with Theorem 1.1. For instance, the crucial "L²-flattening lemma" of Bourgain and Gamburd [5, Prop. 2] can be interpreted as a quantitative statement of decay of  $\mathbf{P}(Y=0)$  for a stepping Y of certain random variables X on  $\mathbf{SL}_2(\mathbf{F}_p)$ . Lemma 5.3 also has a similar flavor to the use of the "pseudo-randomness" of  $\mathbf{SL}_2(\mathbf{F}_p)$  (i.e., the absence of non-trivial irreducible representations of small dimension) in [5, Prop. 1].

### References

- <span id="page-20-2"></span>[1] J. Bourgain, N.H. Katz and T. Tao: A sum-product estimate in finite fields, and applications, GAFA 14 (2004), 27–57.
- <span id="page-20-1"></span>[2] J. Bourgain: Exponential sums, equidistribution and pseudo-randomness, talk at I.A.S, December 3, 2008; https://www.youtube.com/watch?v=s1EhZQ5kSNw.
- <span id="page-20-0"></span>[3] J. Bourgain: Mordell's exponential sums estimate revisited, Journal A.M.S. 18 (2005), 477–499.
- [4] J. Bourgain, A.A. Glibichuk and S. Konyagin: Estimates for the number of sums and products and for exponential sums in fields of prime order, J. London Math. Soc. 73 (2006), 380–398.
- <span id="page-20-5"></span>[5] J. Bourgain and A. Gamburd: Uniform expansion bounds for Cayley graphs of  $\mathbf{SL}_2(\mathbf{F}_p)$ , Ann. of Math. 167 (2008), 625–642.
- <span id="page-20-3"></span>[6] E. Breuillard: A brief introduction to approximate groups, in "Thin groups and super-strong approximation", edited by E. Breuillard and H. Oh, MSRI Publications Vol. 61, Cambridge Univ. Press, 2014.
- <span id="page-20-4"></span>[7] H. Iwaniec and E. Kowalski: Analytic Number Theory, Colloquium Publ. 53, A.M.S, 2004.

- <span id="page-21-2"></span><span id="page-21-1"></span>[8] E. Kowalski: Introduction to additive combinatorics, ETH lecture notes (2023); <https://www.math.ethz.ch/~kowalski/additive-combinatorics.pdf>
- [9] P. Kurlberg: Bounds on exponential sums over small multiplicative subgroups, in "Additive combinatorics", CRM Proc. Lecture Notes, 43, A.M.S, 2007.
- <span id="page-21-3"></span><span id="page-21-0"></span>[10] T. Schoen: New bounds in Balog–Szemer´edi–Gowers, Combinatorica 35 (2015), 695–701.
- [11] I. Shkredov: Some remarks on the asymmetric sum-product phenomenon, Moscow J. Comb. Number Th. 8 (2019), 15–41.
- <span id="page-21-4"></span>[12] I. Shparlinski: Estimates for Gauss sums, Mat. Zametki 50 (1991), 122–130.

(E. Kowalski) D-MATH, ETH Zurich, R ¨ amistrasse 101, 8092 Z ¨ urich, Switzerland ¨ Email address: kowalski@math.ethz.ch