# On the complexity of subshifts and infinite words

Be’eri Greenfeld, Carlos Gustavo Moreira and Efim Zelmanov

## Abstract.

We characterize the complexity functions of subshifts up to asymptotic equivalence. The complexity function of every aperiodic subshift is non-decreasing, submultiplicative and grows at least linearly. We prove that conversely, every function satisfying these conditions is asymptotically equivalent to the complexity function of a recurrent subshift, equivalently, a recurrent infinite word. Our construction is explicit, algorithmic in nature and is philosophically based on constructing certain ‘Cantor sets of integers’, whose ‘gaps’ correspond to blocks of zeros.

We also prove that every non-decreasing submultiplicative function is asymptotically equivalent, up to a linear error term, to the complexity function of a minimal subshift.

## 1. Introduction

Let $\Sigma$ be a finite alphabet. A subshift $\mathcal{X}$ is a non-empty, closed, shift-invariant subspace of $\Sigma^{\mathbb{N}}$. The complexity function of $\mathcal{X}$ counts finite factors, that is, finite words which occur as subwords of $\mathcal{X}$:

$$p_{\mathcal{X}}(n)=\#\{\text{Factors of}\ \mathcal{X}\ \text{of length}\ n\}=\#\{u\in\Sigma^{n}\ |\ \exists w\in\mathcal{X}\ \text{s.t.}\ w=\cdots u\cdots\}.$$

An important special case is when $\mathcal{X}$ is a transitive subshift, that is, the closure of the shift-orbit of a single infinite word:

$$w=w_{0}w_{1}w_{2}\cdots\in\Sigma^{\mathbb{N}}.$$

In this case, the complexity function counts the finite factors of $w$, and is denoted:

$$p_{w}(n)=\#\{\text{Factors of}\ w\ \text{of length}\ n\}=\#\{w_{i}\cdots w_{i+n-1}\ |\ i=0,1,2,\dots\}.$$

It has been a long-standing open question to characterize the complexity functions of subshifts and specifically of infinite words [6, 8, 9] (Cassaigne [6] describes this problem as “challenging and probably very difficult”), or even only the possible orders of magnitudes of complexity functions of infinite words [18].

The complexity function of every subshift is:

1.  Non-decreasing: $p_{\mathcal{X}}(n)\leq p_{\mathcal{X}}(n+1)$

2.  Submultiplicative: $p_{\mathcal{X}}(n+m)\leq p_{\mathcal{X}}(n)p_{\mathcal{X}}(m)$

3.  Either bounded ($p_{\mathcal{X}}(n)\leq C$) or at least linear ($p_{\mathcal{X}}(n)\geq n+1$), by the Morse-Hedlund theorem [20].

Many partial results have been proven in the converse direction, namely, realizing functions satisfying the above conditions as complexity functions of infinite words, see [1, 5, 6, 7, 8, 9] and references therein. Notice that the above conditions are not sufficient for a function to be realizable as the complexity function of an infinite word (see [7]).

Our main result shows that the three aforementioned conditions are in fact sufficient for a function to be asymptotically equivalent as the complexity function of a subshift. Let $f,g\colon\mathbb{N}\rightarrow\mathbb{N}$ be non-decreasing functions. We write $f\preceq g$ if $f(n)\leq Cg(Dn)$ for some constants $C,D>0$, and $f\sim g$ (asymptotically equivalent) if both $f\preceq g$ and $g\preceq f$. The notion of asymptotic equivalence is fundamental in large scale geometry, geometric group theory and combinatorial algebra. In particular, growth functions of groups, semigroups, associative algebras, and Lie algebras are independent of the choice of generating set only up to asymptotic equivalence. For related results, see [2, 13, 15, 16, 24, 25]. In the context of complexity functions, asymptotic equivalence identifies ‘weighted’ complexity functions within the same subshift, allowing for assigning arbitrary positive real weights to each alphabet letter.

**Theorem 1.1.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing function, satisfying $f(n)\geq n+1$ and $f(2n)\leq f(n)^{2}$ for every $n\in\mathbb{N}$. Then there exists an infinite word $w$ such that $f\sim p_{w}$. Moreover, $w$ can be taken to be a recurrent word.

Notice that non-trivial outcomes of Theorem 1.1 is that the complexity function of every subshift is asymptotically equivalent to the complexity function of a single infinite word, and furthermore of a recurrent word – that is, an infinite word in which every finite factor appears infinitely many times – which is of high importance in symbolic dynamics.

The proof of this theorem depends on an explicit algorithmic construction, which is philosophically based on constructing certain ‘Cantor sets of integers’, whose ‘gaps’ correspond to blocks of zeros; the structure of these ‘Cantor sets’ may oscillate, some times resembling the usual middle-third Cantor set, and some times resembling a positive measure Cantor set, depending on the desired growth of the complexity function. Constructions of infinite words based on ‘positive measure Cantor sets of integers’ were used by Mauduit and by the second named author in [18, 19] to study sets of infinite words with complexity functions bounded by a given function.

A wider framework for complexity functions is given by formal languages. The growth function of a formal language is counts words in it of length at most $n$, for each $n\in\mathbb{N}$. The set of finite factors of any subshift is a formal language which is hereditary (that is, closed under taking subwords). However, there exist hereditary languages whose growth functions are not asymptotically equivalent to those of any subshift. Growth functions of hereditary languages coincide with the growth functions of associative algebras and semigroups. Interesting realization theorems of different functions as growth functions of hereditary languages (equivalently, algebras or semigroups) were found in [3, 24, 25]; a complete characterization of growth functions of hereditary languages, to which Theorem 1.1 is analogous, was finally done by Bell and by the third named author in [2]. Interesting examples of hereditary languages with highly oscillating (in the strongest possible sense) growth functions were constructed by Belov, Borisenko and Latyshev in [3]; we refer the reader to their book for more on the connection between infinite words and associative algebras.

A subshift is minimal if it admits no proper subshifts. Every infinite word in any minimal subshift has a dense shift-orbit inside it, and in combinatorial terms, is uniformly recurrent – that is, every finite factor of it appears within every other sufficiently large factor of it; this is a stronger property than recurrence. We prove an approximate realization result for complexity function of minimal subshifts:

**Proposition 1.2.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing, unbounded, submultiplicative function. Then there exists a minimal subshift $\mathcal{X}$ such that $f(n)\preceq p_{\mathcal{X}}(n)\preceq nf(n)$.

Finally, we derive some applications to the growth of algebras.

## Acknowledgement

We are grateful to the referee for a careful and thorough reading of our manuscript, and for many comments, corrections and suggestions which significantly improved the paper.

## 2. Complexity functions of subshifts, words and algebras

Let $\Sigma$ be a finite alphabet. A hereditary language over $\Sigma$ is a non-empty collection of finite words $\mathcal{L}\subseteq\Sigma^{*}=\bigcup_{n=0}^{\infty}\Sigma^{n}$, closed under taking subwords. A hereditary language $\mathcal{L}$ is (right) extendable if for every $\alpha\in\mathcal{L}$ there exists some non-empty word $\alpha^{\prime}$ such that $\alpha\alpha^{\prime}\in\mathcal{L}$. A subshift over $\Sigma$ is a non-empty, closed subset of $\mathcal{X}\subseteq\Sigma^{\mathbb{N}}$ with respect to the product topology, which is invariant under the shift operator:

$$\begin{aligned}T\colon\Sigma^{\mathbb{N}}&\longrightarrow&\Sigma^{\mathbb{N}}\\ w_{0}w_{1}w_{2}\cdots&\mapsto&w_{1}w_{2}w_{3}\cdots\end{aligned}$$

The set of finite factors of every subshift $\mathcal{X}$, denoted $\mathcal{L}(\mathcal{X})$ is an extendable hereditary language; conversely, every extendable hereditary language is the language of finite factors of a uniquely determined subshift.

The notion of complexity readily extends to formal languages which are not necessarily extendable. If $L\subseteq\Sigma^{*}$ is a (hereditary) language, let $p_{L}(n)=\#\left(L\cap\Sigma^{n}\right)$. Clearly, any function $f\colon\mathbb{N}\rightarrow\mathbb{N}$ occurs as the complexity functions of some formal language; the case of hereditary languages is much more restricted and interesting. Since complexity functions of non-extendable languages are not necessarily non-decreasing, it is useful to introduce the notions of growth functions of hereditary languages as the global counting function of the complexity function: $P_{L}(n)=\sum_{i=0}^{n}p_{L}(i)=\#\left(L\cap\Sigma^{\leq n}\right)$. Similarly, one can define the growth function of a subshift by $P_{\mathcal{X}}=P_{\mathcal{L}(\mathcal{X})}$. The class of growth functions of hereditary languages coincides with the class of growth functions of associative algebras and of semigroups (for more on this, see [4, 17]). The discrete derivative of a function $f\colon\mathbb{N}\rightarrow\mathbb{N}$ is given by $f^{\prime}(n)=f(n)-f(n-1)$ for $n>1$, and $f^{\prime}(0)=f(0)$. Thus, $p_{L}=P^{\prime}_{L}$.

A hereditary language $L$ is recurrent (or irreducible) if for every $\alpha_{1},\alpha_{2}\in L$ there exists some $\beta\in L$ such that $\alpha_{1}\beta\alpha_{2}\in L$. Recurrent hereditary languages are extendable and correspond to recurrent subshifts and to recurrent infinite words. In fact, our strategy to construct the prescribed infinite words in Theorem 1.1 is to construct a hereditary language of desired complexity and then show that it is recurrent. Algebraically, recurrent hereditary languages define precisely those monomial algebras which are prime.

For the reader’s convenience, we repeat the basic necessary properties satisfied by any complexity function of a subshift.

**Proposition 2.1.** Let $\mathcal{X}$ be a subshift over a finite alphabet $\Sigma$. Then: (i) $p_{\mathcal{X}}$ is non-decreasing; (ii) $p_{\mathcal{X}}(n+m)\leq p_{\mathcal{X}}(n)p_{\mathcal{X}}(m)$ for every $n,m\in\mathbb{N}$, and (iii) either $p_{\mathcal{X}}$ is bounded or $p_{\mathcal{X}}(n)\geq n+1$ for every $n$.

*Proof.* Let $\mathcal{L}$ be the hereditary language of finite factors of $\mathcal{X}$. For each $w\in\mathcal{L}\cap\Sigma^{n}$, fix some (any) word $w^{\prime}\in\mathcal{L}\cap\Sigma^{n+1}$ whose length-$n$ prefix is $w$; this is possible since $w$ factors an infinite word from $\mathcal{X}$. The function $w\mapsto w^{\prime}$ is an injective function $\mathcal{L}\cap\Sigma^{n}\rightarrow\mathcal{L}\cap\Sigma^{n+1}$, proving (i). Furthermore, every length-$n+m$ factor of $\mathcal{X}$ is uniquely determined by its length-$n$ prefix and its length-$m$ suffix, both of which are still factors of $\mathcal{X}$, proving (ii). Finally, (iii) is the Morse-Hedlund theorem [21]. ∎

We freely use the following standard asymptotic properties of functions throughout.

**Lemma 2.2.** Let $f,g\colon\mathbb{N}\rightarrow\mathbb{N}$ be non-decreasing functions and let $(n_{k})_{k=1}^{\infty}$ be a sequence of positive integers satisfying $n_{k}<n_{k+1}\leq Cn_{k}$ for some constant $C>1$. If $f(n_{k})\leq Dg(Dn_{k})$ for some constant $D>0$ then $f\preceq g$.

*Proof.* Let $n\in\mathbb{N}$ be arbitrary. Fix $k$ such that $n_{k}\leq n\leq n_{k+1}$. Then $f(n)\leq f(n_{k+1})\leq Dg(Dn_{k+1})\leq Dg(CDn_{k})\leq Cg(CDn)$. ∎

**Lemma 2.3.** Let $f,g\colon\mathbb{N}\rightarrow\mathbb{N}$ be non-decreasing functions with non-decreasing discrete derivatives. If $f^{\prime}(n)\leq Cg^{\prime}(Cn)$ for some $C>0$ then $f(n)\leq g(Dn)$ for some $D>0$.

*Proof.* $f(n)=\sum_{i=0}^{n}f^{\prime}(i)\leq C\sum_{i=0}^{n}g^{\prime}(Ci)\leq\sum_{i=0}^{2C^{2}n}g^{\prime}(i)=g(2C^{2}n)$. ∎

Theorem 1.1 can be reformulated to characterize the growth functions of subshifts and infinite words:

**Theorem 2.4 (A reformulation of Theorem 1.1).** Let $F\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing function, such that $F^{\prime}$ is non-decreasing, $F^{\prime}(n)\geq n+1$ and $F^{\prime}(2n)\leq F^{\prime}(n)^{2}$ for every $n\in\mathbb{N}$. Then there exists a recurrent infinite word $w$ such that $F\sim P_{w}$.

By the above lemma, in this reformulation the asymptotic equivalence notion does not require the outer constant. This version of Theorem 1.1 is analogous to the main result in [2], which characterizes growth functions of hereditary languages. The assumptions in Theorem 1.1 are stronger than those in [2], which is necessary to realize given functions as complexity or growth functions of infinite words and not just hereditary languages. Indeed, there exist hereditary languages whose growth functions are not asymptotically equivalent to the growth function of any extendable language (e.g. [10, Theorem 1.4]). Alternatively, this follows from the following.

**Example 2.5.** Let $F\colon\mathbb{N}\rightarrow\mathbb{N}$ be given by $F(0)=1$ and, for every integer $n\geq 1$,

$$F^{\prime}(n)=F(n)-F(n-1)=\left\{\begin{array}[]{ll}(2k+2)!&\ \text{if}\ (2k-1)!\leq n<(2k)!\\
(2k+1)!^{2}&\ \text{if}\ (2k)!\leq n<(2k+1)!\\
\end{array}\right.$$

We have $F^{\prime}(n)\geq n+1$ and $F^{\prime}(m)\leq F^{\prime}(n)^{2}$ for every $n\geq 1$ and $m\in\{n,n+1,\dots,2n\}$, and therefore by [2, Corollary 4.5], $F$ is asymptotically equivalent to the growth function of some hereditary language.

However, $F^{\prime}$ is not a non-decreasing function, and indeed $F$ is not asymptotically equivalent to the growth function of any extendable language. In order to see this, notice that if there is a constant $C>1$ such that $F(n/C)<G(n)<F(Cn)$ for some growth function $G$ of an extendable language, we should have $G^{\prime}$ non-decreasing, but for $k$ large, we would have the following estimates:

$$\begin{aligned}G\left(\frac{1}{C}(2k+2)!\right)-G(C(2k+1)!)&\leq&F((2k+2)!)-F((2k+1)!)\\ &=&(2k+1)(2k+1)!(2k+4)!\,\end{aligned}$$

and:

$$\begin{aligned}G(C(2k+1)!)-G\left(\frac{1}{C}(2k)!\right)&\geq&F((2k+1)!)-F((2k)!)\\ &=&(2k)(2k)!(2k+1)!^{2},\end{aligned}$$

from which we conclude that the average of the discrete derivative $G^{\prime}$ of $G$ in the interval $[C(2k+1)!,\frac{1}{C}(2k+2)!)]$ is $\leq(1+o(1))C(2k+4)!$, while the the average of $G^{\prime}$ in the interval $[\frac{1}{C}(2k)!,C(2k+1)!)]$ is $\geq\frac{1+o(1)}{C}(2k+1)!^{2}$, which is much greater than $(1+o(1))C(2k+4)!$, a contradiction, since $G^{\prime}$ is non-decreasing.

## 3. Construction

Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be as in the assumption of Theorem 1.1. Since $f(n)\geq n+1$ then $f(Cn)\geq Cn+1$ and so, up to equivalence, we may assume that $f(n)\geq 8n$, replacing $f(n)$ by $g(n):=f(8n)$. Notice that $g(2n)=f(16n)\leq f(8n)^{2}=g(n)^{2}$, so the submultiplicativity condition remains and there is no loss of generality in assuming $f(n)\geq 8n$. (In fact, we may even assume that $f$ is increasing, replacing it by $g(n)=f(n)+n$.) We may further assume that $f(0)=1$. Let $b=f(1)$, which by the above, can be assumed to be $\geq 8$. Let $\Sigma=\{0,1,\dots,\lfloor\frac{b}{2}\rfloor\}$ be our alphabet. Define two sequences of positive integers, $(n_{k})_{k=1}^{\infty}$ and $(s_{k})_{k=1}^{\infty}$. For each $k\geq 1$ we will define $X_{k}\subseteq\Sigma^{n_{k}}\setminus\left(0\Sigma^{*}\cup\Sigma^{*}0\right)$, namely, a set of length-$n_{k}$ words over the alphabet $\Sigma$ not starting or ending with $0$, of cardinality $|X_{k}|=s_{k}$. We think of each $X_{k}$ as an ordered set. Furthermore, for every $k\geq 1$ we will have $2n_{k}<n_{k+1}\leq 8n_{k}$. Eventually, we will take $L$ to be the set of all finite factors of $\bigcup_{k=1}^{\infty}X_{k}$, namely, its hereditary closure. Then, it will be shown that $L$ coincides with the set of finite factors of a certain infinite recurrent word, whose shift orbit closure is the desired subshift $\mathcal{X}$. To start, we let $n_{1}=1$, $s_{1}=\lfloor\frac{b}{2}\rfloor$ and $X_{1}=\{1,2,\dots,\lfloor\frac{b}{2}\rfloor\}$. We proceed by induction, assuming $n_{1},\dots,n_{k},s_{1},\dots,s_{k},X_{1},\dots,X_{k}$ have been defined.

**Figure 1.** A flow diagram of the different cases and routines used in the proof of Theorem 1.1.

**Definition 3.1.** We say that $k$ is balanced if:

$$\frac{1}{3}f\left(\lfloor\frac{n_{k}}{3}\rfloor\right)\leq 2n_{k}s_{k}\leq f(n_{k}).$$

By the end of each one of the cases, we end up with a balanced index. We thus assume that we are in a balanced index in the beginning of each case. Notice that by the definition of $n_{1},s_{1}$, it holds that $k=1$ is balanced.

Case I: Tame growth of $f$. If:

$$\sqrt{\frac{f(3n_{k})}{6n_{k}}}\leq s_{k}\leq\frac{f(3n_{k})}{6n_{k}} \tag{1}$$

then we take $n_{k+1}=3n_{k}$ and $s_{k+1}=\lfloor\frac{f(3n_{k})}{6n_{k}}\rfloor=\lfloor\frac{f(n_{k+1})}{2n_{k+1}}\rfloor$ (notice that $k+1$ is balanced) so $s_{k+1}\geq s_{k}$ and pick, for each $\alpha\in X_{k}$, an arbitrary subset $Y(\alpha)\subseteq X_{k}$ of cardinality $|Y(\alpha)|=:r_{\alpha}\in\{\lfloor\frac{s_{k+1}}{s_{k}}\rfloor,\lceil\frac{s_{k+1}}{s_{k}}\rceil\}$, chosen such that $\sum_{\alpha\in X_{k}}r_{\alpha}=s_{k+1}$. This is indeed possible, since $\lfloor\frac{s_{k+1}}{s_{k}}\rfloor s_{k}\leq s_{k+1}\leq\lceil\frac{s_{k+1}}{s_{k}}\rceil s_{k}$, and:

$$r_{\alpha}\leq\lceil\frac{s_{k+1}}{s_{k}}\rceil\leq\lceil\frac{f(3n_{k})}{6n_{k}s_{k}}\rceil\leq\lceil\sqrt{\frac{f(3n_{k})}{6n_{k}}}\rceil\leq s_{k}=|X_{k}|.$$

Now let:

$$X_{k+1}=\{\underbrace{\alpha}_{n_{k}}\underbrace{0^{n_{k}}}_{n_{k}}\underbrace{\beta}_{n_{k}}\ |\ \alpha\in X_{k},\ \beta\in Y(\alpha)\}\subseteq\Sigma^{3n_{k}}=\Sigma^{n_{k+1}}$$

and notice that $|X_{k+1}|=\sum_{\alpha\in X_{k}}|Y(\alpha)|=\sum_{\alpha\in X_{k}}r_{\alpha}=s_{k+1}$.

We further take $\alpha_{i+1}\in Y(\alpha_{i})$ for each $1\leq i\leq s_{k}$, where $\alpha_{s_{k}+1}$ is taken to be $\alpha_{1}$ (i.e. we work modulo $s_{k}$).

For Cases II,III, whenever we reach a balanced index, we terminate the routine.

Case II: Rapid growth of $f$. If:

$$s_{k}<\sqrt{\frac{f(3n_{k})}{6n_{k}}} \tag{2}$$

then, equivalently, $f(3n_{k})>6n_{k}s_{k}^{2}$.

Preparation step. We take $n_{k+1}=8n_{k}$ and:

$$s_{k+1}=\min\Big\{\lfloor\frac{f(8n_{k})}{16n_{k}}\rfloor,\max\{s_{k},f\left(\lfloor\frac{n_{k}}{3}\rfloor\right)\}\Big\}.$$

We now explain how to construct $X_{k+1}$. Notice that, since we assume that $k$ is balanced (as an output of one of the three cases) then:

$$s_{k+1}\leq\max\{s_{k},f(\lfloor\frac{n_{k}}{3}\rfloor)\}\leq 6n_{k}s_{k}.$$

Furthermore, notice that by the case assumption and by the assumptions on $f$, we have:

$$s_{k}<\sqrt{\frac{f(3n_{k})}{6n_{k}}}\leq\sqrt{\frac{f(8n_{k})}{6n_{k}}\cdot\frac{f(8n_{k})}{48n_{k}}}\leq\frac{f(8n_{k})}{16n_{k}}$$

so $s_{k}\leq s_{k+1}$.

We can thus take $X_{k+1}$ to be an arbitrary size-$s_{k+1}$ subset of $\Sigma^{n_{k+1}}=\Sigma^{8n_{k}}$ consisting of words of the form:

$$\underbrace{\alpha}_{n_{k}}\underbrace{0^{n_{k}}}_{n_{k}}\underbrace{0^{j}\beta 0^{3n_{k}-j}}_{4n_{k}}\underbrace{0^{n_{k}}}_{n_{k}}\underbrace{\gamma}_{n_{k}}$$

where, if $\alpha=\alpha_{p}$ then $\gamma=\alpha_{p+1}$, taken cyclically over $\alpha_{1},\dots,\alpha_{s_{k}}$. Notice that, letting $j\in[0,3n_{k}]$, and $\alpha,\beta\in X_{k}$, we can arrange up to $3n_{k}s_{k}^{2}\geq 6n_{k}s_{k}$ elements in $X_{k+1}$ with prefix $\alpha$ for each $\alpha\in X_{k}$, and altogether we can indeed take $X_{k+1}$ to be of size $s_{k+1}$ as required. The resulting words are all distinct as $\beta$ does not start or end with $0$.

In the case that $s_{k+1}=\lfloor f(8n_{k})/16n_{k}\rfloor=\lfloor\frac{f(n_{k+1})}{2n_{k+1}}\rfloor$, it follows that:

$$f(n_{k+1})\geq 2n_{k+1}\lfloor\frac{f(n_{k+1})}{2n_{k+1}}\rfloor=2n_{k+1}s_{k+1}\geq f(n_{k+1})-2n_{k+1}\geq\frac{2}{3}f(n_{k+1})\geq\frac{1}{3}f(\lfloor\frac{n_{k+1}}{3}\rfloor)$$

so $k+1$ is balanced and the routine stops. We thus concentrate, for the rest of Case II, on the case that $s_{k+1}=\max\{s_{k},f(\lfloor n_{k}/3\rfloor)\}\leq\lfloor f(8n_{k})/16n_{k}\rfloor$.

For each $i\geq 1$ we define[^1]:

$$\begin{align*}g_{k+i}:=&n_{k+i}-2n_{k+i-1} \tag{3}\\ \tilde{g}_{k+i+1}:=&\max\{g_{k+i},\lceil\frac{n_{k+i}}{(k+i)^{2}}\rceil\},\\ \tilde{n}_{k+i+1}:=&2n_{k+i}+\tilde{g}_{k+i+1}.\end{align*}$$

(where $g_{k+1}=n_{k+1}-2n_{k}=8n_{k}-2n_{k}=6n_{k}$; notice it is smaller than $n_{k+1}=8n_{k}$. In addition, $\tilde{g}_{k+i+1}\leq n_{k+i+1}$ as will follow from the way we pick $n_{k+i+1}$; see below.)

Sub-Case (1): If $\frac{f(\tilde{n}_{k+i+1})}{2\tilde{n}_{k+i+1}}>s_{k+i}^{2}$, we define $s_{k+i+1}:=s_{k+i}^{2}$ and $n_{k+i+1}:=\tilde{n}_{k+i+1}$ and notice that $g_{k+i+1}=\tilde{g}_{k+i+1}$. We now define $X_{k+i+1}$ as follows:

$$X_{k+i+1}=\Big\{\underbrace{\alpha}_{n_{k+i}}\underbrace{0^{g_{k+i+1}}}_{g_{k+i+1}}\underbrace{\beta}_{n_{k+i}}\ |\ \alpha,\beta\in X_{k+i}\Big\}\subseteq\Sigma^{2n_{k+i}+g_{k+i+1}}=\Sigma^{n_{k+i+1}}$$

of cardinality $s_{k+i}^{2}=s_{k+i+1}$. We continue the routine, until (if ever) we get to Sub-Case (2).

Sub-Case (2): If $\frac{f(\tilde{n}_{k+i+1})}{2\tilde{n}_{k+i+1}}\leq s_{k+i}^{2}$, we proceed as follows:

- If $\sqrt{\frac{f(3n_{k+i})}{6n_{k+i}}}\leq s_{k+i}\leq\frac{f(3n_{k+i})}{6n_{k+i}}$, we set $n_{k+i+1}=3n_{k+i}$ and $s_{k+i+1}=\lfloor\frac{f(3n_{k+i})}{6n_{k+i}}\rfloor$, and define $X_{k+i+1}$ as in Case I. Notice that in this case, we end up with a balanced index, and so this routine has ended, and we can continue to any of Cases I,II,III.

- If $s_{k+i}^{2}<\frac{f(3n_{k+i})}{6n_{k+i}}$, take:

  $$M=\min\Big\{m\in[\tilde{n}_{k+i+1},3n_{k+i}]\ \Big|\ \frac{f(m)}{2m}>s_{k+i}^{2}\Big\}.$$

  Notice that by Sub-Case (2) assumption, $M\neq\tilde{n}_{k+i+1}=2n_{k+i}+\tilde{g}_{k+i+1}$. Notice that always $g_{k+i}\leq n_{k+i}$. Notice that $m=3n_{k+i}$ satisfies the above condition, so $M$ is well-defined.

  Now define $n_{k+i+1}:=M$ and $s_{k+i+1}=s_{k+i}^{2}$, so:

  $$\frac{f(n_{k+i+1}-1)}{2(n_{k+i+1}-1)}\leq s_{k+i+1}<\frac{f(n_{k+i+1})}{2n_{k+i+1}}$$

  (where the left inequality follows by the definition of $M$ and since $M\neq\tilde{n}_{k+i+1}=2n_{k+i}+\tilde{g}_{k+i+1}$.) We take:

  $$X_{k+i+1}=\Big\{\underbrace{\alpha}_{n_{k+i}}\underbrace{0^{M-2n_{k+i}}}_{M-2n_{k+i}}\underbrace{\beta}_{n_{k+i}}\ |\ \alpha,\beta\in X_{k+i}\Big\}\subseteq\Sigma^{M}=\Sigma^{n_{k+i+1}}$$

  of cardinality $s_{k+i}^{2}=s_{k+i+1}$.

  Also notice that $k+i+1$ is balanced, since:

  $$\begin{aligned}f(\lfloor\frac{n_{k+i+1}}{3}\rfloor)\leq f(n_{k+i+1}-1)&\leq&2n_{k+i+1}s_{k+i+1}\\ &=&2Ms_{k+i}^{2}\leq f(M)=f(n_{k+i+1}).\end{aligned}$$

  We thus end the routine and the case, and we can move on to any of Cases I,II,III.

- If $s_{k+i}>\frac{f(3n_{k+i})}{6n_{k+i}}$, we claim that $k+i$ is balanced and that we can move to Case III and define $n_{k+i+1},s_{k+i+1}$ and define $X_{k+i+1}$ accordingly.

  To see why $k+i$ is balanced, first notice that by the item’s assumption,

  $$2s_{k+i}n_{k+i}>\frac{1}{3}f(3n_{k+i})\geq\frac{1}{3}f(\lfloor\frac{n_{k+i}}{3}\rfloor).$$

  Regarding the other direction, assume first that $i=1$. Then by definition $s_{k+1}\leq\frac{f(8n_{k})}{16n_{k}}=\frac{f(n_{k+1})}{2n_{k+1}}$. If $i>1$, then we may assume that $n_{k+i},s_{k+i}$ are outputs of Sub-Case (1), as the above items of Sub-Case (2) end with the next index being balanced. By the way we define the next $n_{*},s_{*}$ in Sub-Case (1), it follows that $s_{k+i}\leq\frac{f(n_{k+i})}{2n_{k+i}}$.

Case III: Slow growth of $f$. If:

$$\frac{f(3n_{k})}{6n_{k}}<s_{k} \tag{4}$$

we proceed as follows. For each $i\geq 0$ (until a termination condition, to be specified in the sequel, is satisfied) we take:

$$n_{k+i+1}=2n_{k+i}+n_{k}=(2^{i+2}-1)n_{k},\ \ s_{k+i+1}=\lceil\frac{s_{k+i}}{2}\rceil=\lceil\frac{s_{k}}{2^{i+1}}\rceil.$$

We now construct $X_{k+i}\subseteq\Sigma^{n_{k+i}}$ for each $i\geq 1$ (until the process is terminated). Write $s_{k}=2^{i}m_{k}+j_{k}$ for some $m_{k}\in\mathbb{N}$ and $0<j_{k}\leq 2^{i}$ (so that $s_{k+i}=\lceil\frac{s_{k}}{2^{i}}\rceil=m_{k}+1$) and enumerate $X_{k}=\{\alpha_{1},\dots,\alpha_{s_{k}}\}$. We now let:

$$\beta_{j+1}=\alpha_{2^{i}j+1}0^{n_{k}}\alpha_{2^{i}j+2}0^{n_{k}}\cdots 0^{n_{k}}\alpha_{2^{i}j+2^{i}}$$

for each $0\leq j\leq m_{k}-1$, and:

$$\beta_{m_{k}+1}=\alpha_{2^{i}m_{k}+1}0^{n_{k}}\cdots 0^{n_{k}}\alpha_{s_{k}}0^{n_{k}}\alpha_{1}0^{n_{k}}\cdots 0^{n_{k}}\alpha_{2^{i}-j_{k}}$$

(if $j_{k}=2^{i}$ then $\beta_{m_{k}+1}$ ends with $\alpha_{s_{k}}$.) Observe that the length of each $\beta_{j}$ is $2^{i}n_{k}+(2^{i}-1)n_{k}=(2^{i+1}-1)n_{k}=n_{k+i}$. We finally take $X_{k+i}=\{\beta_{1},\dots,\beta_{m_{k}+1}\}\subseteq\Sigma^{n_{k+i}}$. We proceed in this manner until the first *positive* $i$ for which $s_{k+i}\leq\frac{f(n_{k+i})}{2n_{k+i}}$. We then exit the sub-routine of Case III with $n_{k+i},s_{k+i}$ defined. Indeed, this is a well-defined termination condition as the right hand side is bounded from below by a constant ($\geq 4$) and the left hand side (namely $s_{k+i}$) decreases exponentially with $i$.

Let us now explain why $s_{k+i}\geq 2$, and afterwards, why $k+i$ is indeed balanced. Notice that $s_{k}>\frac{f(3n_{k})}{6n_{k}}\geq 4$ since $f(x)\geq 8x$, so if $i=1$ then $s_{k+1}=\lceil\frac{s_{k}}{2}\rceil\geq 2$. If $i>1$, this means that $s_{k+i-1}>\frac{f(n_{k+i-1})}{2n_{k+i-1}}\geq 4$ (again, $f(x)\geq 8x$) and by the same reasoning, $s_{k+i}=\lceil\frac{s_{k+i-1}}{2}\rceil\geq 2$.

Let us now explain why $k+i$ is a balanced index. First, by the termination condition we have that $s_{k+i}\leq\frac{f(n_{k+i})}{2n_{k+i}}$ so $2n_{k+i}s_{k+i}\leq f(n_{k+i})$. Now let us prove the other side of the balanced inequality, namely, $\frac{1}{3}f(\lfloor\frac{n_{k+i}}{3}\rfloor)\leq 2n_{k+i}s_{k+i}$. First, assume that $s_{k+i-1}>\frac{f(n_{k+i-1})}{2n_{k+i-1}}$ (indeed, this must be the case if $i>1$ but not necessarily if $i=1$, as the termination condition requires $i>0$). Then:

$$\begin{aligned}2s_{k+i}n_{k+i}\geq s_{k+i-1}n_{k+i}&>&\frac{n_{k+i}}{2n_{k+i-1}}f(n_{k+i-1})\\ &>&f(n_{k+i-1})\geq f\left(\lfloor\frac{n_{k+i}}{3}\rfloor\right)\end{aligned}$$

where the last inequality follows since $n_{k+i}\leq 3n_{k+i-1}$.

The remaining case is that $i=1$ and $s_{k}\leq\frac{f(n_{k})}{2n_{k}}$. But then

$$\frac{f(n_{k+1})}{4n_{k+1}}=\frac{f(3n_{k})}{12n_{k}}<\frac{s_{k}}{2}\leq s_{k+1}\leq\frac{f(n_{k+1})}{2n_{k+1}}$$

(the first inequality follows by Case III assumption and the last inequality follows since we assume that $i=1$ satisfies the termination condition) and from this, balancedness follows:

$$\frac{1}{3}f\left(\lfloor\frac{n_{k+1}}{3}\rfloor\right)\leq\frac{f(n_{k+1})}{2}<2n_{k+1}s_{k+1}\leq f(n_{k+1}).$$

As mentioned before, balancedness is a termination condition for the routine of Case III as well.

We close this section by illustrating how the routine described above works for certain examples.

**Example 3.2.** Let $f(n)=8n+1$. Then $n_{1}=1,b=9,s_{1}=4$. We prove by induction that $n_{k}=3^{k-1},s_{k}=4$ and we are always in Case I. Indeed, $\frac{f(3n_{k})}{6n_{k}}=\frac{8\cdot 3^{k}+1}{2\cdot 3^{k}}\in(4,5)$ so $\sqrt{\frac{f(3n_{k})}{6n_{k}}}<s_{k}<\frac{f(3n_{k})}{6n_{k}}$ and we are in Case I, so $n_{k+1}=3n_{k}=3^{k}$ and $s_{k+1}=\lfloor\frac{f(3n_{k})}{6n_{k}}\rfloor=4$.

**Example 3.3.** Let $f(1)=8$ and $f(n)=8n+10$ for $n\geq 2$. Then $n_{1}=1,b=8,s_{1}=4$ so $\frac{f(3n_{1})}{6n_{1}}=\frac{f(3)}{6}=\frac{34}{6}\in(5,6)$ so $s_{1}=4$ satisfies $\sqrt{\frac{f(3n_{1})}{6n_{1}}}<s_{1}<\frac{f(3n_{1})}{6n_{1}}$ and we start in Case I. Next, $n_{2}=3,s_{2}=\lfloor\frac{f(3)}{6}\rfloor=\lfloor\frac{34}{6}\rfloor=5$ so $\frac{f(3n_{2})}{6n_{2}}=\frac{f(9)}{18}=\frac{82}{18}<5=s_{2}$ and we move to Case III. Thus (for $i=0$ in the sub-routine of Case III), $n_{3}=(2^{2}-1)n_{2}=9,s_{3}=\lceil\frac{s_{2}}{2}\rceil=3$. Moreover, $i=0$ is the first index for which $s_{2+i}\leq\frac{f(n_{2+i})}{2n_{2+i}}$ (indeed, $s_{2}=5$ and $\frac{f(n_{2})}{2n_{2}}=\frac{f(3)}{6}=\frac{34}{6}$), but we are waiting until the first $i>0$ for which $s_{2+i}\leq\frac{f(n_{2+i})}{2n_{2+i}}$. We compute that $s_{3}=3\leq\frac{f(n_{3})}{2n_{3}}=\frac{f(9)}{18}=\frac{82}{18}$ so we stop Case III procedure with $n_{3}=9,s_{3}=3$. Indeed, $k=3$ is a balanced index as $\frac{1}{3}f(\lfloor\frac{n_{3}}{3}\rfloor)=\frac{1}{3}f(3)=\frac{34}{3}<2n_{3}s_{3}=2\cdot 9\cdot 3=54<f(n_{3})=f(9)=82$.

Compute $\frac{f(3n_{3})}{6n_{3}}=\frac{f(27)}{54}=\frac{8\cdot 27+10}{54}=\frac{226}{54}\in(4,5)$ so $\sqrt{\frac{f(3n_{3})}{6n_{3}}}<s_{3}=3<\frac{f(3n_{3})}{6n_{3}}$ so we are back in Case I, and $n_{4}=3n_{3}=27,s_{4}=\lfloor\frac{226}{54}\rfloor=4$. For $k\geq 4$, $n_{k}=3^{k-1},s_{k}=4$ as shown in Example 3.2, and we remain in Case I from this point indefinitely.

**Example 3.4.** Let $f(n)=8n+100$. Then $n_{1}=1,b=108,s_{1}=54$ so $\frac{f(3n_{1})}{6n_{1}}=\frac{f(3)}{6}=\frac{124}{6}\in(20,21)$ so $s_{1}=54$ satisfies $s_{1}>\frac{f(3n_{1})}{6n_{1}}$ and we start in Case III. Notice that already for $i=0$ we have $s_{1+i}\leq\frac{f(n_{1+i})}{2n_{1+i}}$ (namely, $54\leq\frac{108}{2}$), but we are waiting until the first $i>0$ for which $s_{1+i}\leq\frac{f(n_{1+i})}{2n_{1+i}}$. According to the sub-routine of Case III, $n_{2}=(2^{2}-1)n_{1}=3n_{1}=3$ and $s_{2}=\lceil\frac{s_{1}}{2}\rceil=27$. We see that $s_{2}=27>\frac{f(n_{2})}{2n_{2}}=\frac{f(3)}{6}=\frac{124}{6}$, so we continue. Now $n_{3}=(2^{3}-1)n_{1}=7n_{1}=7$ and $s_{3}=\lceil\frac{27}{2}\rceil=14$. Again $s_{3}=14>\frac{f(7)}{14}=\frac{156}{14}$, so we continue to $n_{4}=(2^{4}-1)n_{1}=15,s_{4}=\lceil\frac{14}{2}\rceil=7$. Now $s_{4}=7<\frac{f(n_{4})}{2n_{4}}=\frac{220}{30}$, so we exit the sub-routine of Case III here. Notice that indeed $4$ is balanced. We have $\frac{f(3n_{4})}{6n_{4}}=\frac{f(45)}{90}=\frac{460}{90}<7=s_{4}$ so we enter Case III again. Compute $n_{5}=(2^{2}-1)n_{4}=3n_{4}=45,s_{5}=\lceil\frac{s_{4}}{2}\rceil=4$. We check the termination condition $s_{5}=4\leq\frac{f(n_{5})}{2n_{5}}=\frac{f(45)}{90}=\frac{460}{90}$ and see it is fulfilled, so we exit Case III again. Now $\frac{f(3n_{5})}{6n_{5}}=\frac{f(135)}{270}=\frac{1180}{270}\in(4,5)$ so $s_{5}=4$ satisfies $\sqrt{\frac{f(3n_{5})}{6n_{5}}}<s_{5}<\frac{f(3n_{5})}{6n_{5}}$ and we are in Case I. Now by induction for all $k\geq 5$ we have $n_{k}=3^{k-3}\cdot 5,s_{k}=4$ and we are in Case I indefinitely. Indeed, $\frac{f(3n_{k})}{6n_{k}}=\frac{f(3^{k-2}\cdot 5)}{3^{k-2}\cdot 10}=\frac{3^{k-2}\cdot 40+100}{3^{k-2}\cdot 10}=4+\frac{10}{3^{k-2}}\in(4,5)$ so $\sqrt{\frac{f(3n_{k})}{6n_{k}}}<s_{k}<\frac{f(3n_{k})}{6n_{k}}$ and $n_{k+1}=3n_{k}=3^{k-2}\cdot 5,s_{k+1}=\lfloor\frac{f(3n_{k})}{6n_{k}}\rfloor=4$.

**Example 3.5.** Let $f(n)=2^{n+3}$. Then $n_{1}=1,b=16,s_{1}=8$ and $\frac{f(3n_{1})}{6n_{1}}=\frac{f(3)}{6}=\frac{64}{6}\in(10,11)$ so $s_{1}=8$ satisfies $\sqrt{\frac{f(3n_{1})}{6n_{1}}}<s_{1}<\frac{f(3n_{1})}{6n_{1}}$ and we start in Case I. Then $n_{2}=3n_{1}=3,s_{2}=\lfloor\frac{f(3n_{1})}{6n_{1}}\rfloor=10$. Now $\frac{f(3n_{2})}{6n_{2}}=\frac{f(9)}{18}=\frac{2^{12}}{18}$ so $s_{2}=10<\sqrt{\frac{f(3n_{2})}{6n_{2}}}$ and we enter Case II. The preparation step gives us $n_{3}=8n_{2}=24$, and

$$s_{3}=\min\{\underbrace{\lceil\frac{f(8n_{2})}{16n_{2}}\rceil}_{=\lceil\frac{f(24)}{48}\rceil=\lceil\frac{2^{27}}{48}\rceil},\max\{\underbrace{s_{2}}_{=10},\underbrace{f(1)}_{=16}\}\}=16.$$

Moreover,

$$\frac{1}{3}f(\lfloor\frac{n_{3}}{3}\rfloor)=\frac{1}{3}\cdot 2^{11}<2n_{3}s_{3}=2\cdot 24\cdot 16=768<f(n_{3})=2^{27}$$

so $3$ is balanced and we exit Case II. But now $\frac{f(3n_{3})}{6n_{3}}=\frac{f(72)}{144}=\frac{2^{75}}{144}$ and $s_{3}=16<\sqrt{\frac{f(3n_{3})}{6n_{3}}}$, so we enter Case II again. The preparation step gives us $n_{4}=8n_{3}=192$, and

$$s_{4}=\min\{\underbrace{\lceil\frac{f(8n_{3})}{16n_{3}}\rceil}_{=\lceil\frac{f(192)}{384}\rceil=\lceil\frac{2^{195}}{384}\rceil},\max\{\underbrace{s_{3}}_{=16},\underbrace{f(8)}_{=2^{11}}\}\}=2^{11}.$$

This time $\frac{1}{3}f(\lfloor\frac{n_{4}}{3}\rfloor)=\frac{1}{3}2^{67}>2n_{4}s_{4}=2\cdot 192\cdot 2^{11}$, so $4$ is not balanced, and we need to move to either Sub-Case (1) or (2). We compute $g_{4}=n_{4}-2n_{3}=192-2\cdot 24=144,\ \tilde{g}_{5}=\max\{144,\lceil\frac{192}{4^{2}}\rceil\}=144$ and $\tilde{n}_{5}=2\cdot 192+144=528$. Now $\frac{f(\tilde{n}_{5})}{2\tilde{n}_{5}}=\frac{2^{531}}{2\cdot 528}>s_{4}^{2}=2^{22}$, so we are in Sub-Case (1) and take $n_{5}=\tilde{n}_{5}=528$ and $s_{5}=s_{4}^{2}=2^{22}$.

We claim that for all $i\geq 1$, the indices $n_{4+i},s_{4+i}$ are computed using Sub-Case (1) (we just showed this for $i=1$). Indeed, $g_{4+i}\geq g_{3+i}\geq g_{4}=144$ so $\tilde{n}_{4+i}=2n_{3+i}+\tilde{g}_{4+i}\geq 2n_{3+i}+144$ and $\tilde{n}_{4+i}\leq 3n_{3+i}$ and by the induction hypothesis $n_{3+i}=\tilde{n}_{3+i}$, so

$$\frac{f(\tilde{n}_{4+i})}{2\tilde{n}_{4+i}}=\frac{2^{\tilde{n}_{4+i}+3}}{2\tilde{n}_{4+i}}\geq\frac{2^{2\tilde{n}_{3+i}+147}}{6\tilde{n}_{3+i}}\geq\left(\frac{2^{\tilde{n}_{3+i}}}{2\tilde{n}_{3+i}}\right)^{2}>(s_{2+i}^{2})^{2}=s_{3+i}^{2}$$

(the last inequality follows from the induction hypothesis that $3+i$ falls into Sub-Case (1)) so we are indeed in Sub-Case (1), $n_{4+i}=\tilde{n}_{4+i},s_{4+i}=s_{3+i}^{2}$ and so on. Furthermore, the same inductive process shows that none of these indices is balanced. Indeed, the following computations follow by induction:

$$\begin{aligned}n_{4+i}&=&\tilde{n}_{4+i}\geq 2n_{3+i}\geq 2^{i}n_{4}=2^{i}\cdot 192\\ n_{4+i}&\leq&3n_{3+i}\leq 3^{i}n_{4}=3^{i}\cdot 192\\ s_{4+i}&=&s_{3+i}^{2}=(2^{11\cdot 2^{i-1}})^{2}=2^{11\cdot 2^{i}}\end{aligned}$$

so

$$\begin{aligned}\frac{1}{3}f(\lfloor\frac{n_{4+i}}{3}\rfloor)&\geq&\frac{1}{3}f(2^{i}\cdot 64)=\frac{1}{3}2^{2^{i}\cdot 64+3}\geq 2^{2^{i}\cdot 64}\\ 2n_{4+i}s_{4+i}&\leq&2\cdot 3^{i}\cdot 192\cdot 2^{11\cdot 2^{i}}\end{aligned}$$

so $2n_{4+i}s_{4+i}<\frac{1}{3}f(\lfloor\frac{n_{4+i}}{3}\rfloor)$ and $4+i$ is not balanced.

## 4. Properties and complexity of $\mathcal{X}$

Let $L$ be the hereditary closure of $\bigcup_{k=1}^{\infty}X_{k}$ defined above.

**Lemma 4.1.** The formal language $L$ is recurrent. In particular, there exists an infinite recurrent word $\omega\in\Sigma^{\mathbb{N}}$ such that $L$ coincides with the set of finite factors of $\omega$. Furthermore, each $X_{k}$ can be ordered such that $\omega$ is the limit of the first words in $X_{1},X_{2},\dots$ under these orders.

Using this lemma we conclude that $L=\mathcal{L}(\mathcal{X})$ for a recurrent subshift $\mathcal{X}\subseteq\Sigma^{\mathbb{N}}$, the closure of the shift orbit of $\omega$.

*Proof.* It suffices to show that for every $k\in\mathbb{N}$ and for every $\alpha,\alpha^{\prime}\in X_{k}$ there exists a word $\alpha^{\prime\prime}\in X_{r}$ (for some $r\geq k$) of the form $\alpha^{\prime\prime}=\star\alpha\star\alpha^{\prime}\star$ (where the symbols $\star$ stand for arbitrary words).

For every $k\in\mathbb{N}$, enumerate $X_{k}=\{\alpha_{1},\dots,\alpha_{s_{k}}\}$. Claim: we may assume that the first $\lceil s_{k}/2\rceil$ elements of $X_{k+1}$ are as follows if $s_{k}$ is even:

$$X_{k+1}=\{\alpha_{1}\star\alpha_{2},\ \alpha_{3}\star\alpha_{4},\ \dots,\ \alpha_{s_{k}-1}\star\alpha_{s_{k}},\ \dots\}$$

or, if $s_{k}$ is odd,

$$X_{k+1}=\{\alpha_{1}\star\alpha_{2},\ \alpha_{3}\star\alpha_{4},\ \dots,\ \alpha_{s_{k}-2}\star\alpha_{s_{k}-1},\ \alpha_{s_{k}}\star\alpha_{1},\ \dots\}.$$

This is clearly true for $k$ falling in Case I, since then $X_{k+1}$ contains $\alpha_{i}0^{n_{k}}\alpha_{i+1}$ (taken cyclically modulo $s_{k}$) for each $1\leq i\leq s_{k}$. By a similar reason this is true for $k$ falling in the preparation step (the first step) of Case II. If $k$ falls in one of the steps of Sub-Case (1) of Case II, or in the second item of Sub-Case (2), then $X_{k+1}=X_{k}0^{\star}X_{k}$, so the claim is again true (the first and third items reduce to the other cases). If $k$ falls in Case III (not necessarily the first step) then we notice that $X_{k+1}$ consists of the words $\alpha_{1}0^{\star}\alpha_{2},\ \dots,\ \alpha_{s_{k}-1}0^{\star}\alpha_{s_{k}}$ if $s_{k}$ is even and of the words $\alpha_{1}0^{\star}\alpha_{2},\ \dots,\ \alpha_{s_{k}-2}0^{\star}\alpha_{s_{k}-1},\ \alpha_{s_{k}},\ \alpha_{1}$ if $s_{k}$ is odd. A byproduct of this ordering of each $X_{k+1}$ is that we may assume that the first word in $X_{k}$ is always a prefix of the first word in $X_{k+1}$, for every $k$. Therefore the sequence of first words in $X_{k}$ as $k\rightarrow\infty$, converges to an infinite word $\omega$.

As a consequence of this claim, in $X_{k+\lceil\log_{2}{s_{k}}\rceil}=\{\beta_{1},\dots,\beta_{m}\}$ we will have that the first word is:

$$\beta_{1}=\alpha_{1}\star\alpha_{2}\star\alpha_{3}\star\alpha_{4}\star\cdots\star\alpha_{s_{k}}\star.$$

It thus suffices to show that some further index contains a word of the form $\star\beta_{1}\star\beta_{1}\star$. If this is true, then it follows that $\omega$ – the limit of the first words in the sets $X_{k}$, $k\in\mathbb{N}$ – has every word in $L$ as a factor. Notice that for each $p\geq k+\lceil\log_{2}{s_{k}}\rceil$ we have that the first word in $X_{p}$ has $\beta_{1}$ as a prefix.

We first reduce to the case where we have infinitely many balanced indices. The only scenario in which this would not happen, is if we are trapped in a loop of Sub-Case (1) of Case II (see flow diagram), but this case is readily recurrent, as $X_{k+i+1}=X_{k+i}0^{\star}X_{k+i}$. Assuming that we have infinitely many balanced indices, observe that we have infinitely many balanced indices falling into Cases I,II; indeed, whenever we enter Case III we must exit it after finitely many steps, as explained in its description. Furthermore, even if we re-enter Case III, we cannot stay there forever: each iteration necessarily decreases $s_{k}$, so eventually we will get to some $s_{k^{\prime}}<4$. If we again fall into Case III, this means that $\frac{f(3n_{k^{\prime}})}{6n_{k^{\prime}}}\leq s_{k^{\prime}}<4$, contradicting our assumption that $f(n)\geq 8n$ for all $n$.

If $l$ is balanced and belongs to Case I or II then we can assume that, if $s_{l}$ is even then $X_{l+1}$ starts with:

$$X_{l+1}=\{\alpha_{1}\star\alpha_{2},\alpha_{3}\star\alpha_{4},\dots,\alpha_{s_{l}-1}\star\alpha_{s_{l}},\alpha_{s_{l}}\star\alpha_{1},\dots\} \tag{5}$$

or, if $s_{l}$ is odd:

$$X_{l+1}=\{\alpha_{1}\star\alpha_{2},\alpha_{3}\star\alpha_{4},\dots,\alpha_{s_{l}-2}\star\alpha_{s_{l}-1},\alpha_{s_{l}}\star\alpha_{1},\dots\}. \tag{6}$$

The new element (the last element written in the above two forms) belongs to these sets since if $l$ is balanced in Cases I or II then we always have $s_{l}\star s_{1}\in X_{l+1}$.

Now fix some balanced index $l>k+\lceil\log_{2}s_{k}\rceil$ which belongs to either Case I or II. By (5) and (6) we have that:

$$X_{l+1}=\{\gamma_{1},\dots,\gamma_{i},\dots\}$$

where $\gamma_{1},\gamma_{i}$ are factored by $\beta_{1}$ ($i=\frac{s_{l}}{2}+1$ if $s_{l}$ is even and $i=\frac{s_{l}+1}{2}$ if $s_{l}$ is odd). Now by the consequence of the claim from the beginning of the proof, in $X_{m}$ – for some $m$ sufficiently larger[^2] than $l+1$ – we will have a word with (disjoint) occurrences of $\gamma_{1},\gamma_{i}$, hence factored by $\beta_{1}\star\beta_{1}$, as desired. ∎

We now discuss another property of $\mathcal{X}$, which will be useful in analyzing its complexity.

**Lemma 4.2.** Let $k$ be a balanced index. Then the subshift $\mathcal{X}$ is the closure of the shift orbit of an infinite word of the form:

$$\rho_{1}0^{m_{1}}\rho_{2}0^{m_{2}}\rho_{3}0^{m_{3}}\cdots$$

where each $\rho_{i}\in X_{k}$ and $m_{i}\geq n_{k}$.

*Proof.* If $k$ is balanced then words in $X_{k+1}$ are obtained by concatenating words from $X_{k}$ with blocks of zeros of length $\geq n_{k}$ between them. In fact, for any $k$ (not necessarily balanced) $X_{k+1}$ is a set of words obtained by concatenating words from $X_{k}$ with blocks of zeros of length at least $z_{k}$ between them, where the sequence $(z_{k})_{k=1}^{\infty}$ is non-decreasing and satisfies $z_{k}=n_{k}$ for every balanced index $k$. This is easily seen if $k$ falls in Case I or III, or in the preparation step of Case II. In Case II in the first step after the preparation step, assuming we are in Sub-Case (1), this follows since $z_{k+1}=\tilde{g}_{k+1}=6n_{k}\geq n_{k}=z_{k}$; afterwards (still in Sub-Case (1)) monotonicity follows from the choice of $\tilde{g}_{k+i+1}$. In Sub-Case (2), the first and the third items follow from Cases I,III respectively; and in the second item, $z_{k+i+1}=M-2n_{k+i}\geq g_{k+i}=z_{k+i}$.

Now fix a balanced index $k$ and let $\rho_{1}\in X_{k}$ be the first word with respect to the order given in the proof of Lemma 4.1. By Lemma 4.1, $\mathcal{X}$ has a dense shift orbit of a recurrent word $\omega$, which is the limit of the first words in $X_{k},X_{k+1},\dots$; in other words, the length-$n_{l}$ prefix of $\omega$ is the first word of $X_{l}$, for each $l$. Decomposing each such prefix for $l>k$ as a concatenation of words from $X_{k}$ and blocks of zeros, we obtain by the above arguments that these blocks of zeros must be of lengths $\geq n_{k}$. The result follows. ∎

We now turn to analyzing the complexity function $p_{\mathcal{X}}$ of $\mathcal{X}$.

**Corollary 4.3.** Let $k$ be a balanced index. Then $p_{\mathcal{X}}(2n_{k})\geq n_{k}s_{k}\geq\frac{1}{6}f\left(\lfloor\frac{n_{k}}{3}\rfloor\right)$ and $p_{\mathcal{X}}(n_{k})\leq 3n_{k}s_{k}\leq\frac{3}{2}f(n_{k})$.

*Proof.* By Lemma 4.2, we have that the words $0^{j}\alpha 0^{n_{k}-j},\ j=0,\dots,n_{k},\ \alpha\in X_{k}$ are all distinct since $\alpha$ cannot start or end with $0$. Therefore:

$$p_{\mathcal{X}}(2n_{k})\geq n_{k}s_{k}\geq\frac{1}{6}f\left(\lfloor\frac{n_{k}}{3}\rfloor\right)$$

where the last inequality follows since $k$ is balanced.

Now consider an arbitrary length-$n_{k}$ factor $\alpha$ of $\mathcal{X}$, or equivalently, of $\omega$. By Lemma 4.2, we know that $\alpha$ takes the form $0^{j}\alpha^{\prime}$ for some $0\leq j\leq n_{k}$ and $\alpha^{\prime}$ a length-$n_{k}-j$ prefix of a word from $X_{k}$, or $\alpha^{\prime\prime}0^{j}$ for some $0\leq j\leq n_{k}$ and $\alpha^{\prime\prime}$ a suffix of a word from $X_{k}$. Altogether, we have at most $(2n_{k}+1)s_{k}$ options for $\alpha$, so:

$$p_{\mathcal{X}}(n_{k})\leq(2n_{k}+1)s_{k}\leq 3n_{k}s_{k}\leq\frac{3}{2}f(n_{k})$$

where the last inequality again follows since $k$ is balanced. ∎

**Lemma 4.4.** The complexity function of $\mathcal{X}$ satisfies $p_{\mathcal{X}}\sim f$.

*Proof.* It suffices to prove that $p_{\mathcal{X}}(Cn_{k})\geq f(\lfloor cn_{k}\rfloor)$ and that $p_{\mathcal{X}}(n_{k})\leq Df(n_{k})$ for some constants $C,c,D>0$. That this suffices follows from Lemma 2.2. These inequalities hold for balanced indices by Corollary 4.3. It remains to establish such inequalities for indices in either Case II or III.

Look at $k$ balanced, which falls in Case II. We may assume that:

$$s_{k+1}=\max\{s_{k},f(\lfloor n_{k}/3\rfloor)\},$$

since otherwise we are again in a balanced position. Now for every $i\geq 1$, we may assume that we are in Sub-Case (1) (this is because Sub-Case (2) holds for at most one isolated index, and then we are in a balanced position; we may omit these sporadic indices, and the indices immediately before them again by Lemma 2.2):

$$p_{\mathcal{X}}(n_{k+i+1})\geq s_{k+i+1}=s_{k+1}^{2^{i}}\geq f(\lfloor n_{k}/3\rfloor)^{2^{i}}\geq f(2^{i}\lfloor n_{k}/3\rfloor) \tag{7}$$

We next claim that $n_{k+i+1}\leq C\cdot 2^{i}\cdot n_{k}$ for some constant $C>0$.

Recall that in Sub-Case (1) we have, by definition:

$$\frac{n_{k+i+1}}{2n_{k+i}}=1+\frac{g_{k+i+1}}{2n_{k+i}}$$

we have:

$$\frac{n_{k+i+1}}{2^{i}n_{k+1}}=\left(1+\frac{g_{k+2}}{2n_{k+1}}\right)\left(1+\frac{g_{k+3}}{2n_{k+2}}\right)\cdots\left(1+\frac{g_{k+i+1}}{2n_{k+i}}\right). \tag{8}$$

Recall that $g_{k+1}=6n_{k},\ n_{k+1}=8n_{k}$. There are two cases to consider; the first is that $g_{k+i+1}=g_{k+i}=\cdots=g_{k+1}=6n_{k}$. In this case,

$$(\ref{eqn:consecutive})\leq\left(1+\frac{6n_{k}}{16n_{k}}\right)\left(1+\frac{6n_{k}}{32n_{k}}\right)\cdots=\prod_{i=0}^{\infty}\left(1+\frac{3}{2^{i+3}}\right)\leq 2.$$

The second case is that for some $i_{0}$ we have: $6n_{k}=g_{k+1}=\cdots=g_{k+i_{0}}$ and $g_{k+i_{0}+1}=\lceil\frac{n_{k+i_{0}}}{(k+i_{0})^{2}}\rceil$. We claim that for $r\geq 1$, we have that:

$$g_{k+i_{0}+r}=\lceil\frac{n_{k+i_{0}+r-1}}{(k+i_{0}+r-1)^{2}}\rceil.$$

Indeed, once $g_{t+1}=\lceil\frac{n_{t}}{t^{2}}\rceil$, the options for $g_{t+2}$ are $g_{t}=\lceil\frac{n_{t}}{t^{2}}\rceil,\ \lceil\frac{n_{t+1}}{(t+1)^{2}}\rceil$. Recall that $n_{t}\geq 2^{t}$. The ratio of these two options is (we may assume that $t$ is sufficiently large, e.g. $t\geq 7$, so that $t^{2}<\frac{1}{2}2^{t}$ and that $\left(\frac{t}{t+1}\right)^{2}\geq\frac{3}{4}$):

$$\begin{aligned}\lceil\frac{n_{t+1}}{(t+1)^{2}}\rceil/\lceil\frac{n_{t}}{t^{2}}\rceil&\geq&\frac{n_{t+1}}{(t+1)^{2}}\cdot\frac{t^{2}}{n_{t}+t^{2}}\\ &\geq&\frac{n_{t+1}}{(t+1)^{2}}\cdot\frac{t^{2}}{\frac{3}{2}n_{t}}\\ &\geq&\frac{2n_{t}}{\frac{3}{2}n_{t}}\cdot\frac{3}{4}\geq 1\end{aligned}$$

and therefore $g_{t+1}=\lceil\frac{n_{t+1}}{(t+1)^{2}}\rceil$ for $t\geq i_{0}$. Furthermore, for such indices $g_{t+1}\leq\frac{n_{t+1}}{(t+1)^{2}}+1$ so $\frac{g_{t+1}}{2n_{t}}\leq\frac{n_{t+1}/n_{t}}{2(t+1)^{2}}+\frac{1}{2n_{t}}\leq\frac{3}{2(t+1)^{2}}+2^{-t}$. Therefore:

$$(\ref{eqn:consecutive})\leq\prod_{i=0}^{\infty}\left(1+\frac{3}{2^{i+3}}\right)\cdot\prod_{i=1}^{\infty}\left(1+\frac{3}{2(k+i+1)^{2}}+2^{-(k+i)}\right)<K<\infty \tag{9}$$

for some universal constant $K>0$. It now follows that in (7), $n_{k+i+1}\leq K\cdot 2^{i}\cdot n_{k}$ and therefore:

$$p_{\mathcal{X}}(n_{k+i+1})\geq f(2^{i}\lfloor n_{k}/3\rfloor)\geq f(\lfloor\frac{1}{6K}n_{k+i+1}\rfloor) \tag{10}$$

and so the desired lower bound applies for $k$ in Case II.

We now turn to establish an upper bound on $p_{\mathcal{X}}(n_{k+i})$. By Lemma 4.2, every length-$n_{k+i}$ factor of $\mathcal{X}$ takes one of the following forms:

$$\begin{align*}\alpha^{\prime}0^{p},&&\alpha^{\prime}\ \text{a suffix of length}\ n_{k+i}-p\ \text{of a word from}\ X_{k+i} \tag{11}\\ 0^{p}\alpha^{\prime\prime},&&\alpha^{\prime\prime}\ \text{a prefix of length}\ n_{k+i}-p\ \text{of a word from}\ X_{k+i}\\ \alpha^{\prime}0^{p}\alpha^{\prime\prime},&&\alpha^{\prime}\ \text{a suffix of length}\ q\leq n_{k+i}-p\ \text{of a word from}\ X_{k+i}\\ \alpha^{\prime\prime}\ \text{a prefix of length}\ n_{k+i}-p-q\ \text{of a word from}\ X_{k+i}.\end{align*}$$

The number $p$ of zeros in the third case of (11) block satisfies:

$$p\in\{g_{k+i},g_{k+i+1},\dots\}\cap[1,n_{k+i}].$$

We claim that this set is rather small. As mentioned before, once $g_{t+1}=\lceil\frac{n_{t}}{t^{2}}\rceil$ for $t=t_{0}$ (otherwise, there is only one option for such $p$) we will have this formula for all $t_{0}\leq t\leq k+i$. Since the numerator $n_{t}$ at least doubles itself ($n_{t+1}\geq 2n_{t}$) and the denominator is quadratic, it follows that there exists some constant $K^{\prime}>0$ such that $g_{k+i+\lfloor K^{\prime}\log_{2}(k+i)\rfloor}>n_{k+i}$, so $p$ in the third case of (11) has at most $K^{\prime}\log_{2}(k+i)$ options. Therefore:

$$\begin{aligned}p_{\mathcal{X}}(n_{k+i})&\leq&\underbrace{(2n_{k+i}+1)s_{k+i}}_{\begin{subarray}{c}\text{the first two cases}\\
\text{of (\ref{cases pre suf})}\end{subarray}}+\underbrace{(n_{k+i}+1)}_{\begin{subarray}{c}\text{options for the length}\\
\text{of $\alpha^{\prime}$ in the third case}\end{subarray}}\underbrace{K^{\prime}\log_{2}(k+i)}_{\begin{subarray}{c}\text{options for the length}\\
\text{of the gap of zeros}\end{subarray}}\underbrace{s_{k+i}^{2}}_{\begin{subarray}{c}\text{the participating}\\
\text{prefix and suffix}\end{subarray}}\\ &\leq&3n_{k+i}s_{k+i}+2K^{\prime}n_{k+i}\log_{2}(k+i)s_{k+i}^{2}\\ &\leq&(2K^{\prime}+3)n_{k+i}s_{k+i}^{4}\leq(2K^{\prime}+3)n_{k+i+1}s_{k+i+1}^{2}\\ &\leq&(2K^{\prime}+3)f(n_{k+i+2})\leq(2K^{\prime}+3)f(9n_{k+i}).\end{aligned}$$

We used the bound $\log_{2}(k+i)\leq s_{k+i}^{2}=s_{k+i+1}$, which holds since $s_{k+i+1}=s_{k+1}^{2^{i}}\geq f(\lfloor n_{k}/3\rfloor)^{2^{i}}\geq n_{k}^{2^{i}}\geq 2^{k2^{i}}\geq\log_{2}(k+i)$. We also used the assumption of Sub-Case (1) for $k+i+1$ and $k+i+2$ – we may assume this, since as we noted, we may neglect Sub-Case (2) indices in this analysis.

Finally, let us analyze the complexity for indices falling in Case III. Let $k$ be a balanced index starting Case III and let $j\geq 1$ be such that $k+j$ is still in the routine of Case III. Then $p_{\mathcal{X}}(2n_{k})\geq s_{k}n_{k}$ by Corollary 4.3. Case III cannot hold forever, so let $k+i$ be the next balanced index (with $j\leq i$). There are $s_{k+i}=\lceil\frac{s_{k}}{2^{i}}\rceil$ words in $X_{k+i}$ and $n_{k+i}=(2^{i+1}-1)n_{k}$, so $s_{k+i}n_{k+i}\leq 4s_{k}n_{k}$. Since $k+i$ is balanced, we know by Corollary 4.3 that $p_{\mathcal{X}}(n_{k+i})\leq 3n_{k+i}s_{k+i}\leq 12s_{k}n_{k}$, and so:

$$\begin{aligned}\frac{1}{24}f(\lfloor n_{k+j}/3\rfloor)&\leq&\frac{1}{24}f(\lfloor n_{k+i}/3\rfloor)\\ &\leq&\frac{1}{4}s_{k+i}n_{k+i}\leq s_{k}n_{k}\\ &\leq&p_{\mathcal{X}}(2n_{k})\leq p_{\mathcal{X}}(2n_{k+j})\end{aligned}$$

and:

$$p_{\mathcal{X}}(n_{k+j})\leq p_{\mathcal{X}}(n_{k+i})\leq 12s_{k}n_{k}\leq 6f(n_{k})\leq 6f(n_{k+j}).$$

It follows that $p_{\mathcal{X}}\sim f$. ∎

*Proof of Theorem 1.1.* Let $f$ be a function satisfying the assumptions of the theorem. We follow the construction in Section 3. By Lemma 4.1, $\mathcal{X}$ is recurrent. By Lemma 4.4, $p_{\mathcal{X}}\sim f$. ∎

**Remark 4.5.** The statement of Theorem 1.1 promises to realize any function $f$ satisfying the conditions mentioned therein as the complexity function of a subshift, up to asymptotic equivalence. In fact, the (inner and outer) constants of the asymptotic equivalence are bounded universally over all functions, as can be seen by tracing these constants along the proof.

## 5. Minimal subshifts

In this section we prove Proposition 1.2. Namely, we prove that a non-decreasing, unbounded, submultiplicative function $f\colon\mathbb{N}\rightarrow\mathbb{N}$ is asymptotically equivalent to the complexity function of a minimal subshift, up to a linear error factor. We assume that $0$ is not in the range of $f$, and indeed, the complexity function of any subshift cannot assume this value. We start by illustrating the proof strategy.

### 5.1. Proof strategy

Let $X$ be a finite alphabet, $|X|\geq 2$. Given sets $A,B$ of words over the alphabet $X$, we denote $AB=\{\alpha\beta\ |\ \alpha\in A,\beta\in B\}$. We construct, for each $n\geq 0$, sets $W(2^{n}),C(2^{n})\subseteq X^{2^{n}}$ such that $W(1)=X$ and $C(2^{n})\subseteq W(2^{n})$ and $W(2^{n+1})=W(2^{n})C(2^{n})$. This construction, introduced by Smoktunowicz and Bartholdi in [24] (modified in [10] for recurrent words and in [11] to uniformly recurrent words under additional assumptions), gives a collection of infinite words $W(1)C(1)C(2)C(2^{2})\cdots\subseteq X^{\infty}$, whose shift closure we denote by $\mathcal{X}$. Let $L$ denote the set of finite factors of $\mathcal{X}$.

The first main task is to ensure that $\mathcal{X}$ is minimal. Toward this end, we hold — throughout the construction of $W(2^{n}),C(2^{n})$ — a dynamical sequence of words, which can be thought of as ‘virtual memory’ state, and that eventually every word from $\bigcup_{n=1}^{\infty}W(2^{n})$ appears in it at some point. In selected steps (when $n\in\{\mu_{1},\mu_{2},\dots\}$, a carefully chosen sequence), we produce $C(2^{n})$ such that the first word in the current state of the memory is the prefix of all words in $C(2^{n})$. This, together with the fractal nature of the words in $\mathcal{X}$, ensures uniform recurrence. The second goal is to ensure that the complexity of $\mathcal{X}$ is bounded by $f(n)$ from below and by $nf(n)$ from above.

We start with two auxiliary lemmas: Lemma 5.2 enables to control the complexity of the resulting subshift; it is taken from [24] and brought here for completeness. Lemma 5.1 shows that we can indeed pick enough $\mu_{n}$’s as above to afford the construction. Finally, we prove Proposition 1.2.

### 5.2. Auxiliary lemmas

We start with the following auxiliary lemma on submultiplicative functions.

**Lemma 5.1.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a subexponential, non-decreasing function satisfying $\lim_{n\to\infty}f(n)=\infty$ and $f(2n)\leq f(n)^{2}$ for every $n\in\mathbb{N}$. We assume that $0$ is not in the range of $f$. Then there exists a sequence $1<\mu_{1}<\mu_{2}<\cdots$ such that for every $n$ we have $\mu_{n}>n$ and

$$\lceil\frac{f(2^{\mu_{n}+1})}{f(2^{\mu_{n}})}\rceil\leq\frac{f(2^{\mu_{n}})}{4f(2^{n})}. \tag{12}$$

*Proof.* It suffices to find a sequence $(a_{k})_{k=1}^{\infty}$ for which

$$\lim_{k\rightarrow\infty}\frac{f(2^{a_{k}+1})}{f(2^{a_{k}})^{2}}=0$$

since then, given $n$ and assuming that $1<\mu_{1}<\cdots<\mu_{n}$ have been defined, we can take some $a_{k}>\mu_{n}$ such that $\frac{f(2^{a_{k}+1})}{f(2^{a_{k}})^{2}}<\frac{1}{8f(2^{n})}$ and therefore $\lceil\frac{f(2^{a_{k}+1})}{f(2^{a_{k}})}\rceil\leq 2\frac{f(2^{a_{k}+1})}{f(2^{a_{k}})}<\frac{f(2^{a_{k}})}{4f(2^{n})}$. Thus, taking $\mu_{n+1}:=a_{k}$, Inequality (12) holds. Assume to the contrary that such a sequence does not exist; then:

$$\varepsilon:=\inf_{n\in\mathbb{N}}\frac{f(2^{n+1})}{f(2^{n})^{2}}>0.$$

Fix $n_{0}\in\mathbb{N}$ such that $f(2^{n_{0}})>1/\varepsilon$, which is possible by the assumption that $\lim_{n\rightarrow\infty}f(n)=\infty$. Then, for every $N\in\mathbb{N}$, we have that

$$f(2^{N})\geq\varepsilon f(2^{N-1})^{2}\geq\varepsilon^{3}f(2^{N-2})^{2^{2}}\geq\cdots\geq\varepsilon^{2^{N-n_{0}}-1}f(2^{n_{0}})^{2^{N-n_{0}}}.$$

Thus

$$\begin{aligned}f(2^{N})^{\frac{1}{2^{N}}}&\geq&\varepsilon^{\frac{2^{N-n_{0}}-1}{2^{N}}}f(2^{n_{0}})^{2^{-n_{0}}}\\ &=&\varepsilon^{2^{-n_{0}}-2^{-N}}f(2^{n_{0}})^{2^{-n_{0}}}\xrightarrow{N\rightarrow\infty}(\varepsilon f(2^{n_{0}}))^{2^{-n_{0}}}>1,\end{aligned}$$

contradicting the assumption that $f$ is subexponential (recall that for a subexponential function $f$ we have that $\lim_{N\rightarrow\infty}f(N)^{1/N}=1$). ∎

We now recall a result from [24] describing the finite subwords that arise from the aforementioned construction of $\mathcal{X}$ in an efficient way.

**Lemma 5.2.** \[24, Lemma 6.3\] Suppose that $W(2^{n}),C(2^{n})\subseteq X^{2^{n}}$ satisfy $W(1)=X,C(2^{n})\subseteq W(2^{n}),W(2^{n+1})=W(2^{n})C(2^{n})$ and let $L$ be the hereditary language of all finite subwords of $\bigcup_{n=1}^{\infty}W(2^{n})$. Let $w\in L$ be of length $2^{m}$. Then $w$ is a factor of a word from $W(2^{m})C(2^{m})\cup C(2^{m})W(2^{m})$.

*Proof.* For $m=0$, the statement is evident. Assume that the lemma does not hold. Let $m$ be the smallest positive integer such that there exists $w\in L$ of length $2^{m}$, not factoring any word from $W(2^{m})C(2^{m})\cup C(2^{m})W(2^{m})$. Notice that since $w\in L$, there exists some $n$ such that $w$ factors some $u\in W(2^{n})C(2^{n})\cup C(2^{n})W(2^{n})$. We may further assume that $n$ is smallest possible, and notice that by the assumption toward contradiction, $n>m$.

Recall that for each $n\geq 1$ we have $W(2^{n})=W(2^{n-1})C(2^{n-1})$ and $C(2^{n})\subseteq W(2^{n})$ by construction, so

$$W(2^{n})C(2^{n})\cup C(2^{n})W(2^{n})\subseteq W(2^{n-1})C(2^{n-1})W(2^{n-1})C(2^{n-1})$$

and we can write

$$u=u_{1}u_{2}u_{3}u_{4},\ \ \ u_{1},u_{3}\in W(2^{n-1}),\ u_{2},u_{4}\in C(2^{n-1}).$$

If $w$ factors either $u_{1}u_{2}$ or $u_{3}u_{4}$ then $w$ factors a word from $W(2^{n-1})C(2^{n-1})$, and if $w$ factors $u_{2}u_{3}$ then $w$ factors a word from $C(2^{n-1})W(2^{n-1})$; either way, we obtain a contradiction to the minimality of $n$. It follows that $w$ factors $u_{1}u_{2}u_{3}u_{4}$ but not any of $u_{1}u_{2},u_{2}u_{3},u_{3}u_{4}$, so $|w|>2^{n-1}$. By assumption, $n>m$, so $|w|>2^{m}$, contradicting the way we chose $w$. ∎

### 5.3. Proof of Proposition 1.2

*Proof of Proposition 1.2.* Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing function satisfying $\lim_{n\rightarrow\infty}f(n)=\infty$ and $f(2n)\leq f(n)^{2}$ for every $n\in\mathbb{N}$. We may assume that $f$ is subexponential, for otherwise it is equivalent to the complexity function of any minimal subshift of positive entropy (see e.g. [14]). By Lemma 5.1, there exists a sequence $1<\mu_{1}<\mu_{2}<\cdots$ such that for every $n\geq 1$, we have $\mu_{n}>n$ and

$$\lceil\frac{f(2^{\mu_{n}+1})}{f(2^{\mu_{n}})}\rceil\leq\frac{f(2^{\mu_{n}})}{4f(2^{n})}. \tag{13}$$

Let $X$ be a set of cardinality $b:=f(1)$. As in [10, Subsection 3.2], define a sequence of integers $c_{2^{n}}$ for $n\geq 0$ as follows. First, $c_{1}=\lceil\frac{f(2)}{f(1)}\rceil$. For $n\geq 1$:

$$c_{2^{n}}=\begin{cases}\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil&\text{if}\ bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}<2f(2^{n})\\
\lfloor\frac{f(2^{n+1})}{f(2^{n})}\rfloor&\text{if}\ bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\geq 2f(2^{n}).\end{cases} \tag{14}$$

As in [10, Lemma 3.3], we have

**Lemma 5.3 ([10, Lemma 3.3]).** We have $f(2^{n+1})\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n}}\leq 4f(2^{n+1})$ for all $n\geq 0$.

For the reader’s convenience, we repeat the proof.

*Proof of Lemma 5.3.* For $n=0$, we have

$$f(2)\leq f(1)\lceil\frac{f(2)}{f(1)}\rceil=bc_{1}\leq f(1)\left(\frac{f(2)}{f(1)}+1\right)=f(1)+f(2)\leq 4f(2).$$

Assume that for some $n\geq 1$ we have $f(2^{n})\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\leq 4f(2^{n})$ and let us prove $f(2^{n+1})\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n}}\leq 4f(2^{n+1})$.

*Case I: $bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}<2f(2^{n})$.* Then $c_{2^{n}}=\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil$, so:

$$f(2^{n+1})=f(2^{n})\cdot\frac{f(2^{n+1})}{f(2^{n})}\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}c_{2^{n}}$$

and

$$bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}c_{2^{n}}<2f(2^{n})\left(\frac{f(2^{n+1})}{f(2^{n})}+1\right)=2f(2^{n+1})+2f(2^{n})\leq 4f(2^{n+1}),$$

where the first inequality follows from the case assumption.

*Case II: $bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\geq 2f(2^{n})$.* Then $c_{2^{n}}=\lfloor\frac{f(2^{n+1})}{f(2^{n})}\rfloor$, so:

$$bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}c_{2^{n}}\leq 4f(2^{n})\cdot\frac{f(2^{n+1})}{f(2^{n})}=4f(2^{n+1}).$$

As for the other inequality, if furthermore $f(2^{n+1})\geq 2f(2^{n})$ then

$$\begin{aligned}bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}c_{2^{n}}&\geq&bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\left(\frac{f(2^{n+1})}{f(2^{n})}-1\right)\\ &\geq&2f(2^{n})\left(\frac{f(2^{n+1})}{f(2^{n})}-1\right)=2f(2^{n+1})-2f(2^{n})\geq f(2^{n+1})\end{aligned}$$

and if $f(2^{n+1})<2f(2^{n})$ then

$$bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}c_{2^{n}}\geq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\geq 2f(2^{n})\geq f(2^{n+1}).$$

The proof of the lemma is completed. ∎

Therefore, for all $n\geq 1$,

$$c_{2^{n}}\leq\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil\leq\lceil f(2^{n})\rceil=f(2^{n})\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}} \tag{15}$$

where the first inequality is by the definition of $c_{2^{n}}$, the second follows from the submultiplicativity assumption on $f$, and the last one follows from Lemma 5.3.

We next describe a routine constructing, for each $n\geq 0$, non-empty sets $W(2^{n}),C(2^{n}),U(2^{n})$ such that

1.  $W(1)=X$, $C(2^{n})\subseteq W(2^{n})\subseteq X^{2^{n}}$ and $W(2^{n+1})=W(2^{n})C(2^{n})$;

2.  $|C(2^{n})|=c_{2^{n}},\ |W(2^{n})|=bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}$;

3.  Each $U(2^{n})$ is a finite sequence of words (not necessarily of the same length) from $\bigcup_{i=1}^{n}W(2^{i})$.

Take $W(1)=X$ and $U(1)=W(1)$, arbitrarily ordered. Notice that $|W(1)|=b$ obeys the rule $|W(2^{n})|=bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}$ (the product of the $c$’s is empty since $n=0$).

Given $n\geq 0$, assume that $W(2^{i}),U(2^{i})$ have been defined for all $0\leq i\leq n$ and that $C(2^{i})$ has been defined for all $0\leq i<n$. Write $U(2^{n})=(u_{1},\dots,u_{r})$. We explain how to construct $C(2^{n})$ and $W(2^{n+1}),U(2^{n+1})$ in each one of the following two cases.

By assumption, $W(2^{n})=W(1)C(1)C(2)C(2^{2})\cdots C(2^{n-1})$ has already been constructed and is of cardinality $bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}$.

*Case I: $n=\mu_{m}$ for some $m$.* Denote $p:=\log_{2}|u_{1}|$, namely, $u_{1}\in W(2^{p})$, and check if $p\leq m$. Suppose that this inequality holds. Then

$$\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil=\lceil\frac{f(2^{\mu_{m}+1})}{f(2^{\mu_{m}})}\rceil\leq\frac{f(2^{\mu_{m}})}{4f(2^{m})}\leq\frac{f(2^{n})}{4f(2^{p})} \tag{16}$$

(the middle inequality follows from (13).) Consider the subset

$$Y:=u_{1}C(2^{p})C(2^{p+1})\cdots C(2^{n-1})\subseteq W(2^{n}).$$

Notice that

$$\begin{align*}|Y|=|C(2^{p})||C(2^{p+1})|\cdots|C(2^{n-1})|&=&c_{2^{p}}c_{2^{p+1}}\cdots c_{2^{n-1}} \tag{17}\\ &=&\frac{bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}}{bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{p-1}}}\\ &\overset{\text{Lemma}\ \ref{lem:3.3}}{\geq}&\frac{f(2^{n})}{4f(2^{p})}\\ &\overset{(\ref{eqn:ggg})}{\geq}&\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil\overset{(\ref{eqn:construction})}{\geq}c_{2^{n}}\end{align*}$$

so we can pick $C(2^{n})$ to be an arbitrary subset of size $c_{2^{n}}$ of $Y$.

We take $W(2^{n+1})=W(2^{n})C(2^{n})$.

Finally, $U(2^{n+1})$ is obtained from $U(2^{n})=(u_{1},\dots,u_{r})$ by (i) omitting $u_{1}$, and then (ii) appending $W(2^{n+1})$, ordered arbitrarily, to the end of $U(2^{n})$. Thus $U(2^{n+1})$ looks like $(u_{2},u_{3},\dots,u_{r},w_{1},\dots,w_{s})$, where $W(2^{n+1})=\{w_{1},\dots,w_{s}\}$.

If $p>m$, we move to Case II.

*Case II.* If either $n\notin\{\mu_{1},\mu_{2},\dots\}$ or $n=\mu_{m}$ but $u_{1}\in W(2^{p})$ for $p>m$ (this is the complement of Case I), we simply take $C(2^{n})$ to be an arbitrary subset of size $c_{2^{n}}$ of $W(2^{n})$. This is possible by (15), which ensures that $c_{2^{n}}\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}=|W(2^{n})|$.

We take $W(2^{n+1})=W(2^{n})C(2^{n})$.

Finally, $U(2^{n+1})$ is obtained from $U(2^{n})=(u_{1},\dots,u_{r})$ by appending $W(2^{n+1})$, ordered arbitrarily, to its end. Thus $U(2^{n+1})$ looks like $(u_{1},u_{2},\dots,u_{r},w_{1},w_{2},\dots,w_{s})$, where $W(2^{n+1})=\{w_{1},\dots,w_{s}\}$.

The above routine thus provides us with a system of sets $\{W(2^{n}),C(2^{n}),U(2^{n})\}_{n=0}^{\infty}$ as desired.

**Remark 5.4.** The sets $U(2^{n})$ can become arbitrarily long as $n$ grows. However, notice that the first word in $U(2^{n})$ will be omitted at some point. Indeed, if $u_{1}\in W(2^{p})$ then, for the first $m$ such that $\mu_{m}\geq n$ and $m\geq p$, at the stage of constructing $C(2^{\mu_{m}})$, we omit $u_{1}$ when defining $U(2^{\mu_{m}+1})$ — as per Case I above.

Consider the subshift $\mathcal{X}$ generated by the following set of right-infinite words:

$$W(1)C(1)C(2)C(2^{2})\cdots\subseteq X^{\infty}.$$

We aim to prove that $\mathcal{X}$ is minimal (hence defined by a single uniformly recurrent word), and that $f(n)\preceq p_{\mathcal{X}}(n)\preceq nf(n)$.

*Minimality.* We aim to prove that for every finite factor $u$ of $\mathcal{X}$ there exists some $N_{u}\geq 1$ such that every factor of $\mathcal{X}$ of length at least $N_{u}$, is factored by $u$. Evidently, it suffices to prove this claim for every $u\in\bigcup_{n=1}^{\infty}W(2^{n})$. Fix $p$ such that $u\in W(2^{p})$.

By construction, $u$ belongs to $U(2^{p})$. Furthermore, by Remark 5.4, for some $n>p$ we have that in $U(2^{n})$, the first word is $u_{1}=u$. Assume that $n$ is the minimal such index. Let $m$ be the smallest integer such that $\mu_{m}\geq n$ and $m\geq p$. Then by the above routine, Case I, we have that $C(2^{\mu_{m}})=u_{1}C(2^{p})C(2^{p+1})\cdots C(2^{\mu_{m}-1})=uC(2^{p})C(2^{p+1})\cdots C(2^{\mu_{m}-1})$.

Let $w$ be any factor of $\mathcal{X}$ of length $2^{\mu_{m}+2}$. By Lemma 5.2, $w$ factors a word from

$$\begin{align*}W(2^{\mu_{m}+2})C(2^{\mu_{m}+2})\cup C(2^{\mu_{m}+2})W(2^{\mu_{m}+2})\subseteq\\ W(2^{\mu_{m}+2})W(2^{\mu_{m}+2})\subseteq\\ W(2^{\mu_{m}+1})C(2^{\mu_{m}+1})W(2^{\mu_{m}+1})C(2^{\mu_{m}+1})\subseteq\\ W(2^{\mu_{m}+1})W(2^{\mu_{m}+1})W(2^{\mu_{m}+1})W(2^{\mu_{m}+1})\subseteq\\ W(2^{\mu_{m}})C(2^{\mu_{m}})W(2^{\mu_{m}})C(2^{\mu_{m}})W(2^{\mu_{m}})C(2^{\mu_{m}})W(2^{\mu_{m}})C(2^{\mu_{m}}) \tag{18}\end{align*}$$

and every length-$2^{\mu_{m}+2}$ factor of a word from (18) contains a factor from $C(2^{\mu_{m}})$, which in turn contains $u$ as factor.

*Complexity.* By Lemma 5.2, every length-$2^{n}$ factor of $\mathcal{X}$ is a subword of $W(2^{n})C(2^{n})\cup C(2^{n})W(2^{n})$, so:

$$\begin{aligned}p_{\mathcal{X}}(2^{n})&\leq&(2^{n}+1)\cdot|W(2^{n})C(2^{n})\cup C(2^{n})W(2^{n})|\\ &\leq&(2^{n}+1)\cdot 2|W(2^{n})||C(2^{n})|\\ &=&2(2^{n}+1)\cdot bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\cdot c_{2^{n}}\\ &\overset{\text{Lemma}\ \ref{lem:3.3}}{\leq}&2(2^{n}+1)\cdot 4f(2^{n+1}).\end{aligned}$$

For the other side of the inequality, notice that every word in $W(2^{n})$ is a $2^{n}$-factor of $\mathcal{X}$, hence

$$p_{\mathcal{X}}(2^{n})\geq|W(2^{n})|=bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\overset{\text{Lemma}\ \ref{lem:3.3}}{\geq}f(2^{n}).$$

We thus proved that

$$f(n)\preceq p_{\mathcal{X}}(n)\preceq nf(n),$$

(recall Lemma 2.2) as claimed. ∎

We conclude with the following application to the growth functions of algebras. Notice that the first examples of finitely generated simple groups of subexponential growth were constructed by Nekrashevych in [23].

Let $\Bbbk$ be a field. Given a finitely generated associative $\Bbbk$-algebra $A$, its growth function $\gamma_{A}(n)$ is defined as follows. Let $V$ be any finite-dimensional subspace of $A$ which generates it (namely, the span of a finite number of generators). Then $\gamma_{A}(n)=\dim_{\Bbbk}V^{\leq n}$, the dimension of the space spanned by all products of at most $n$ generators. This function is independent of the choice of $V$ when considered up to asymptotic equivalence. For more on growth of algebras, see [17].

**Corollary 5.5.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing submultiplicative function such that $\lim_{n\rightarrow\infty}f(n)=\infty$. Then there exists a finitely generated simple algebra $A$ over an arbitrary field, such that $nf(n)\preceq\gamma_{A}(n)\preceq n^{2}f(n)$.

*Proof.* Let $\Bbbk$ be an arbitrary base field. Consider a minimal subshift $\mathcal{X}$ over an alphabet $X$ as in Proposition 1.2, whose complexity function satisfies $f(n)\preceq p_{\mathcal{X}}(n)\preceq nf(n)$.

We can find a single bi-infinite word $\omega\in\Sigma^{\mathbb{Z}}$ sharing the same finite factors with $\mathcal{X}$ and thus, replacing $\mathcal{X}$ by the closure of the shift-orbit of $\omega$, we may regard $\mathcal{X}$ as a minimal $\mathbb{Z}$-subshift.

Nekrashevych [22] associated with every uniformly recurrent bi-infinite word $w$, a finitely generated simple algebra $A_{w}$ such that $\gamma_{A_{w}}(n)\sim np_{\mathcal{X}}(n)$. In fact, $A_{w}$ arises as the convolution algebra $A_{w}=\Bbbk[\mathfrak{G}_{\mathcal{X}}]$ of the étale groupoid $\mathfrak{G}_{\mathcal{X}}$ of the action $\mathbb{Z}\curvearrowright\mathcal{X}$, where $\mathcal{X}$ is the closure of the shift-orbit of $w$.

Now consider $w=\omega$. By [22], $A_{\omega}$ is a simple $k$-algebra with growth rate $\gamma_{A}(n)\sim np_{\omega}(n)=np_{\mathcal{X}}(n)$. It follows that

$$nf(n)\preceq\underbrace{np_{\mathcal{X}}(n)}_{\sim\gamma_{A}(n)}\preceq n^{2}f(n),$$

as claimed. ∎

## References

- [1] J.-P. Allouche, Sur la complexité des suites infinies, Bull. Belg. Math. Soc. 1, 133–143 (1994).
- [2] J. P. Bell, E. Zelmanov, On the growth of algebras, semigroups, and hereditary languages, Inventiones mathematicae, 224, 683–697 (2021).
- [3]  A. Y. Belov, V. V. Borisenko, N. Latyshev, Monomial algebras, J. Math. Sci. 87 (3), 3463–3575 (1997).
- [4]  G. M. Bergman, A note on growth functions of algebras and semigroups, University of California, Berkeley, 1978, unpublished notes.
- [5]  J. Cassaigne, Complexité et facteurs spéciaux, Bull. Belg. Math. Soc. 4 (1997), 67–88.
- [6]  J. Cassaigne, Constructing infinite words of intermediate complexity, in: Ito, M., Toyama, M. (eds) Developments in Language Theory. DLT 2002. Lecture Notes in Computer Science, vol 2450. Springer, Berlin, Heidelberg (2003).
- [7]  J. Cassaigne, Special factors of sequences with linear subword complexity, In Developments in language theory, II (Magdeburg, 1995), 25–34. Word Sci. Publishing, 1996.
- [8]  S. Ferenczi, Complexity of sequences and dynamical systems, Discrete Mathematics 206, 145–154 (1999).
- [9]  S. Ferenczi, Rank and symbolic complexity, Ergodic Theory and Dynamical Systems 16 (4), 663–682 (1996).
- [10]  B. Greenfeld, Gaps and approximations in the space of growth functions, Selecta Math. (N.S.) 29 (2023), no. 4, Paper No. 62, 34 pp.
- [11]  B. Greenfeld, Prime and primitive algebras with prescribed growth types, Israel J. Math. 220, no. 1, 161–174 (2017).
- [12]  R. I. Grigorchuk, Degrees of growth of finitely generated groups and the theory of invariant means, Izv. Akad. Nauk SSSR Ser. Mat. 48 (5), 939–985 (1984), English translation: Math. USSR-Izv. 25 (2), 259–300 (1985).
- [13] R. I. Grigorchuk, On the Hilbert-Poincaré series of graded algebras that are associated with groups, Mat. Sb., 180(2):207–225, 304, 1989.
- [14]  C. Grillenberger, *Constructions of strictly ergodic systems I. Given entropy*, Z. Wahrscheinlichkeitstheorie und Verw. Gebiete 25, 323–334 (1972/3).
- [15]  M. Gromov, Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits), Publications mathématiques de l’I.H.É.S., tome 53, 53–78 (1981).
- [16]  M. Gromov, Hyperbolic groups, Essays in Group Theory, S. Gersten ed., MSRI Publications 8, 75–265 (1987).
- [17]  G. R. Krause, T. H. Lenagan, Growth of algebras and Gelfand-Kirillov dimension, Revised edition, Graduate Studies in Mathematics, 22. American Mathematical Society, Providence, RI, 2000.
- [18]  C. Mauduit, C. Moreira, Complexity of infinite sequences with zero entropy, Acta Arith. 142, no. 4, 331–346 (2010).
- [19]  C. Mauduit, C. Moreira, Generalized Hausdorff dimensions of sets of real numbers with zero entropy expansion, Ergodic Theory Dyn. Sys. 32, no. 3, 1073–1089 (2012).
- [20]  M. Morse, G. A. Hedlund, Symbolic dynamics, Amer. J. Math., 60, 815–866 (1938).
- [21]  M. Morse, G. A. Hedlund, Symbolic dynamics II. Sturmian trajectories, Amer. J. Math. 62, 1–42 (1940).
- [22]  V. Nekrashevych, Growth of étale groupoids and simple algebras, Int. J. Alg. Comp. 26 (2), 375–397 (2016).
- [23] V. Nekrashevych, Palindromic subshifts and simple periodic groups of intermediate growth, Ann. of Math. (2) 187 3, 667–719 (2018).
- [24]  A. Smoktunowicz, L. Bartholdi, Images of Golod–Shafarevich algebras with small growth, Q. J. Math. 65(2), 421–438 (2014).
- [25]  V. I. Trofimov, The growth functions of finitely generated semigroups, 21, 351–360, (1980).

[^1]: A comment on the construction: the reason we divide by $(k+i)^{2}$ is that the series of reciprocals of square integers is convergent, and the squares grow slower than an exponential function. This will become more clear in the proof of Lemma 4.4.

[^2]: In fact, $m=l+1+\lceil\log_{2}s_{l+1}\rceil$ suffices.
