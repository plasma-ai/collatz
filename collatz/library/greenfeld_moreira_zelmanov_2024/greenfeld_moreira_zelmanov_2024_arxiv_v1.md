# On the complexity of subshifts and infinite words

Be’eri Greenfeld, Carlos Gustavo Moreira and Efim Zelmanov

## Abstract.

We characterize the complexity functions of subshifts up to asymptotic equivalence. The complexity function of every aperiodic function is non-decreasing, submultiplicative and grows at least linearly. We prove that conversely, every function satisfying these conditions is asymptotically equivalent to the complexity function of a recurrent subshift, equivalently, a recurrent infinite word. Our construction is explicit, algorithmic in nature and is philosophically based on constructing certain ‘Cantor sets of integers’, whose ‘gaps’ correspond to blocks of zeros.

We also prove that every non-decreasing submultiplicative function is asymptotically equivalent, up a linear error term, to the complexity function of a minimal subshift.

## 1. Introduction

Let $\Sigma$ be a finite alphabet. A subshift $\mathcal{X}$ is a non-empty, closed, shift-invariant subspace of $\Sigma^{\mathbb{N}}$. The complexity function of $\mathcal{X}$ counts finite factors, that is, finite words which occur as subwords of $\mathcal{X}$:

$$p_{\mathcal{X}}(n)=\#\{\text{Factors of}\ \mathcal{X}\ \text{of length}\ n\}=\#\{u\in\Sigma^{n}\ |\ \exists w\in\mathcal{X}\ \text{s.t.}\ w=\cdots u\cdots\}.$$

An important special case if when $\mathcal{X}$ is a transitive subshift, that is, the closure of the shift-orbit of a single infinite word:

$$w=w_{0}w_{1}w_{2}\cdots\in\Sigma^{\mathbb{N}}.$$

In this case, the complexity function counts the finite factors of $w$, and is denoted:

$$p_{w}(n)=\#\{\text{Factors of}\ w\ \text{of length}\ n\}=\#\{w_{i}\cdots w_{i+n-1}\ |\ i=0,1,2,\dots\}.$$

It has been a long-standing open question to characterize the complexity functions of subshifts and specifically of infinite words [6, 8, 9] (Cassaigne [6] describes this problem as “challenging and probably very difficult” problem), or even only the possible orders of magnitudes of complexity functions of infinite words [17].

The complexity function of every subshift is:

1.  Non-decreasing: $p_{\mathcal{X}}(n)\leq p_{\mathcal{X}}(n+1)$

2.  Submultiplicative: $p_{\mathcal{X}}(n+m)\leq p_{\mathcal{X}}(n)p_{\mathcal{X}}(m)$

3.  Either bounded ($p_{\mathcal{X}}(n)\leq C$) or at least linear ($p_{\mathcal{X}}(n)\geq n+1$), by the Morse-Hedlund theorem [19].

Many partial results have been proven in the converse direction, namely, realizing functions satisfying the above conditions as complexity functions of infinite words, see [1, 5, 6, 7, 8, 9] and references therein. Notice that the above conditions are not sufficient for a function to be realizable as the complexity function of an infinite word (see [7]).

Our main result shows that the three aforementioned conditions are in fact sufficient for a function to be asymptotically equivalent as the complexity function of a subshift. Let $f,g\colon\mathbb{N}\rightarrow\mathbb{N}$ be non-decreasing functions. We write $f\preceq g$ if $f(n)\leq Cg(Dn)$ for some constants $C,D>0$, and $f\sim g$ (asymptotically equivalent) if both $f\preceq g$ and $g\preceq f$. The notion of asymptotic equivalence is fundamental in large scale geometry, geometric group theory and combinatorial algebra. In particular, growth functions of groups, semigroups, associative algebras, and Lie algebras are independent of the choice of generating set only up to asymptotic equivalence. For related results, see [2, 13, 14, 15, 23, 24]. In the context of complexity functions, asymptotic equivalence identifies ‘weighted’ complexity functions within the same subshift, allowing for assigning arbitrary positive real weights to each alphabet letter.

**Theorem 1.1.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing function, satisfying $f(n)\geq n+1$ and $f(2n)\leq f(n)^{2}$ for every $n\in\mathbb{N}$. Then there exists an infinite word $w$ such that $f\sim p_{\mathcal{X}}$. Moreover, $w$ can be taken to be a recurrent word.

Notice that non-trivial outcomes of Theorem 1.1 is that the complexity function of every subshift is asymptotically equivalent to the complexity function of a single infinite word, and furthermore of a recurrent word – that is, an infinite word in which every finite factor appears infinitely many times – which is of high importance in symbolic dynamics.

The proof of this theorem depends on an explicit algorithmic construction, which is philosophically based on constructing certain ‘Cantor sets of integers’, whose ‘gaps’ correspond to blocks of zeros; the structure of these ‘Cantor sets’ may oscillate, some times resembling the usual middle-third Cantor set, and some times resembling a positive measure Cantor set, depending on the desired growth of the complexity function. Constructions of infinite words based on ‘positive measure Cantor sets of integers’ were used by Mauduit and by the second named author in [17, 18] to study sets of infinite words with complexity functions bounded by a given function.

A wider framework for complexity functions is given by formal languages. The growth function of a formal language is counts words in it of length at most $n$, for each $n\in\mathbb{N}$. The set of finite factors of any subshift is a formal language which is hereditary (that is, closed under taking subwords). However, there exist hereditary languages whose growth functions are not asymptotically equivalent to those of any subshift. Growth functions of hereditary languages coincide with the growth functions of associative algebras and semigroups. Interesting realization theorems of different functions as growth functions of hereditary languages (equivalently, algebras or semigroups) were found in [3, 23, 24]; a complete characterization of growth functions of hereditary languages, to which Theorem 1.1 is analogous, was finally done by Bell and by the third named author in [2]. Interesting examples of hereditary languages with highly oscillating (in the strongest possible sense) growth functions were constructed by Belov, Borisenko and Latyshev in [3]; we refer the reader to their book for more on the connection between infinite words and associative algebras.

A subshift is minimal if it admits no proper subshifts. Every infinite word in any minimal subshift has a dense shift-orbit inside it, and in combinatorial terms, is uniformly recurrent – that is, every finite factor of it appears within every other sufficiently large factor of it; this is a stronger property than recurrence. We prove an approximate realization result for complexity function of minimal subshifts:

**Proposition 1.2.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing submultiplicative function. Then there exists a minimal subshift $\mathcal{X}$ such that $f(n)\preceq p_{\mathcal{X}}(n)\preceq nf(n)$.

Finally, we derive some applications to the growth of algebras.

## 2. Complexity functions of subshifts, words and algebras

Let $\Sigma$ be a finite alphabet. A hereditary language over $\Sigma$ is a non-empty collection of finite words $\mathcal{L}\subseteq\Sigma^{*}=\bigcup_{n=0}^{\infty}\Sigma^{n}$, closed under taking subwords. A hereditary language $\mathcal{L}$ is (right) extendable if for every $\alpha\in\mathcal{L}$ there exists some non-empty word $\alpha^{\prime}$ such that $\alpha\alpha^{\prime}\in\mathcal{L}$. A subshift over $\Sigma$ is a non-empty, closed subset of $\mathcal{X}\subseteq\Sigma^{\mathbb{N}}$ with respect to the product topology, which is invariant under the shift operator:

$$\begin{aligned}T\colon\Sigma^{\mathbb{N}}&\longrightarrow&\Sigma^{\mathbb{N}}\\ w_{0}w_{1}w_{2}\cdots&\mapsto&w_{1}w_{2}w_{3}\cdots\end{aligned}$$

The set of finite factors of every subshift $\mathcal{X}$, denoted $\mathcal{L}(\mathcal{X})$ is an extendable hereditary language; conversely, every extendable hereditary language is the language of finite factors of a uniquely determined subshift.

The notion of complexity readily extends to formal languages which are not necessarily extendable. If $L\subseteq\Sigma^{*}$ is a (hereditary) language, let $p_{L}(n)=\#\left(L\cap\Sigma^{n}\right)$. Clearly, any function $f\colon\mathbb{N}\rightarrow\mathbb{N}$ occurs as the complexity functions of some formal language; the case of hereditary languages is much more restricted and interesting. Since complexity functions of non-extendable languages are not necessarily non-decreasing, it is useful to introduce the notions of growth functions of hereditary languages as the global counting function of the complexity function: $P_{L}(n)=\sum_{i=0}^{n}p_{L}(i)=\#\left(L\cap\Sigma^{\leq n}\right)$. Similarly, one can define the growth function of a subshift by $P_{\mathcal{X}}=P_{\mathcal{L}(\mathcal{X})}$. The class of growth functions of hereditary languages coincides with the class of growth functions of associative algebras and of semigroups (for more on this, see [4, 16]). The discrete derivative of a function $f\colon\mathbb{N}\rightarrow\mathbb{N}$ is given by $f^{\prime}(n)=f(n)-f(n-1)$ for $n>1$, and $f^{\prime}(0)=f(0)$. Thus, $p_{L}=P^{\prime}_{L}$.

A hereditary language $L$ is recurrent (or irreducible) if for every $\alpha_{1},\alpha_{2}\in L$ there exists some $\beta\in L$ such that $\alpha_{1}\beta\alpha_{2}\in L$. Recurrent hereditary languages are extendable and correspond to recurrent subshifts and to recurrent infinite words. In fact, our strategy to construct the prescribed infinite words in Theorem 1.1 is to construct a hereditary language of desired complexity and then show that it is recurrent. Algebraically, recurrent hereditary languages define precisely those monomial algebras which are prime.

For the reader’s convenience, we repeat the basic necessary properties satisfied by any complexity function of a subshift.

**Proposition 2.1.** Let $\mathcal{X}$ be a subshift over a finite alphabet $\Sigma$. Then: (i) $p_{\mathcal{X}}$ is non-decreasing; (ii) $p_{\mathcal{X}}(n+m)\leq p_{\mathcal{X}}(n)p_{\mathcal{X}}(m)$ for every $n,m\in\mathbb{N}$, and (iii) either $p_{\mathcal{X}}$ is bounded or $p_{\mathcal{X}}(n)\geq n+1$ for every $n$.

*Proof.* Let $\mathcal{L}$ be the hereditary language of finite factors of $\mathcal{X}$. For each $w\in\mathcal{L}\cap\Sigma^{n}$, fix some (any) word $w^{\prime}\in\mathcal{L}\cap\Sigma^{n+1}$ whose length-$n$ prefix is $w$; this is possible since $w$ factors an infinite word from $\mathcal{X}$. The function $w\mapsto w^{\prime}$ is an injective function $\mathcal{L}\cap\Sigma^{n}\rightarrow\mathcal{L}\cap\Sigma^{n+1}$, proving (i). Furthermore, every length-$n+m$ factor of $\mathcal{X}$ is uniquely determined by its length-$n$ prefix and its length-$m$ suffix, both of which are still factors of $\mathcal{X}$, proving (ii). Finally, (iii) is the Morse-Hedlund theorem [20]. ∎

We freely use the following standard asymptotic properties of functions throughout.

**Lemma 2.2.** Let $f,g\colon\mathbb{N}\rightarrow\mathbb{N}$ be non-decreasing functions and let $(n_{k})_{k=1}^{\infty}$ be a sequence of positive integers satisfying $n_{k}<n_{k+1}\leq Cn_{k}$ for some constant $C>1$. If $f(n_{k})\leq Dg(Dn_{k})$ for some constant $D>0$ then $f\preceq g$.

*Proof.* Let $n\in\mathbb{N}$ be arbitrary. Fix $k$ such that $n_{k}\leq n\leq n_{k+1}$. Then $f(n)\leq f(n_{k+1})\leq Dg(Dn_{k+1})\leq Dg(CDn_{k})\leq Cg(CDn)$. ∎

**Lemma 2.3.** Let $f,g\colon\mathbb{N}\rightarrow\mathbb{N}$ be non-decreasing functions with non-decreasing discrete derivatives. If $f^{\prime}(n)\leq Cg^{\prime}(Cn)$ for some $C>0$ then $f(n)\leq g(Dn)$ for some $D>0$.

*Proof.* $f(n)=\sum_{i=0}^{n}f^{\prime}(i)\leq C\sum_{i=0}^{n}g^{\prime}(Ci)\leq\sum_{i=0}^{2C^{2}n}g^{\prime}(i)=g(2C^{2}n)$. ∎

Theorem 1.1 can be reformulated to characterize the growth functions of subshifts and infinite words:

**Theorem 2.4 (A reformulation of Theorem 1.1).** Let $F\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing function, such that $F^{\prime}$ is non-decreasing, $F^{\prime}(n)\geq n+1$ and $F^{\prime}(2n)\leq F^{\prime}(n)^{2}$ for every $n\in\mathbb{N}$. Then there exists a recurrent infinite word $w$ such that $F\sim P_{w}$.

By the above lemma, in this reformulation the asymptotic equivalence notion does not require the outer constant. This version of Theorem 1.1 is analogous to the main result in [2], which characterizes growth functions of hereditary languages. The assumptions in Theorem 1.1 are stronger than those in [2], which is necessary to realize given functions as complexity or growth functions of infinite words and not just hereditary languages. Indeed, there exist hereditary languages whose growth functions are not asymptotically equivalent to the growth function of any extendable language (e.g. [11, Theorem 1.4]). Alternatively, this follows from the following.

**Example 2.5.** Let $F\colon\mathbb{N}\rightarrow\mathbb{N}$ be given by $F(0)=1$ and, for every integer $n\geq 1$,

$$F^{\prime}(n)=F(n)-F(n-1)=\left\{\begin{array}[]{ll}(2k+2)!&\ \text{if}\ (2k-1)!\leq n<(2k)!\\
(2k+1)!^{2}&\ \text{if}\ (2k)!\leq n<(2k+1)!\\
\end{array}\right.$$

We have $F^{\prime}(n)\geq n+1$ and $F^{\prime}(m)\leq F^{\prime}(n)^{2}$ for every $n\geq 1$ and $m\in\{n,n+1,\dots,2n\}$, but $F^{\prime}$ is not a non-decreasing function, and indeed $F$ is not asymptotically equivalent to the growth function of any extendable language. In order to see this, notice that if there is a constant $C>1$ such that $F(n/C)<G(n)<F(Cn)$ for some growth function $G$ of an extendable language, we should have $G^{\prime}$ non-decreasing, but for $k$ large, we would have the following estimates:

$$\begin{aligned}G\left(\frac{1}{C}(2k+2)!\right)-G(C(2k+1)!)&\leq&F((2k+2)!)-F((2k+1)!)\\ &=&(2k+1)(2k+1)!(2k+4)!\,\end{aligned}$$

and:

$$\begin{aligned}G(C(2k+1)!)-G\left(\frac{1}{C}(2k)!\right)&\geq&F((2k+1)!)-F((2k)!)\\ &=&(2k)(2k)!(2k+1)!^{2},\end{aligned}$$

from which we conclude that the average of the discrete derivative $G^{\prime}$ of $G$ in the interval $[C(2k+1)!,\frac{1}{C}(2k+2)!)]$ is $\leq(1+o(1))C(2k+4)!$, while the the average of $G^{\prime}$ in the interval $[\frac{1}{C}(2k)!,C(2k+1)!)]$ is $\geq\frac{1+o(1)}{C}(2k+1)!^{2}$, which is much greater than $(1+o(1))C(2k+4)!$, a contradiction, since $G^{\prime}$ is non-decreasing.

## 3. Construction

Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be as in the assumption of Theorem 1.1. Since $f(n)\geq n+1$ then $f(Cn)\geq Cn+1$ and so, up to equivalence, we may assume that $f(n)\geq 8n$ (notice that the submultiplicativity condition is also stable under equivalence). We may further assume that $f(0)=1$. Let $b=f(1)$, which we may assume to be $\geq 4$. Let $\Sigma=\{0,1,\dots,\lfloor\frac{b}{2}\rfloor\}$ be our alphabet. Define two sequences of positive integers, $(n_{k})_{k=1}^{\infty}$ and $(s_{k})_{k=1}^{\infty}$. For each $k\geq 1$ we will define $X_{k}\subseteq\Sigma^{n_{k}}\setminus\left(0\Sigma^{*}\cup\Sigma^{*}0\right)$, namely, a set of length-$n_{k}$ words over the alphabet $\Sigma$ not starting or ending with $0$, of cardinality $|X_{k}|=s_{k}$. We think of each $X_{k}$ as an ordered set. Furthermore, for every $k\geq 1$ we will have $2n_{k}<n_{k+1}\leq 8n_{k}$. Eventually, we will take $L$ to be the set of all finite factors of $\bigcup_{k=1}^{\infty}X_{k}$, namely, its hereditary closure. Then, it will be shown that $L$ coincides with the set of finite factors of a certain infinite recurrent word, whose shift orbit closure is the desired subshift $\mathcal{X}$. To start, we let $n_{1}=1$, $s_{1}=\lfloor\frac{b}{2}\rfloor$ and $X_{1}=\{1,2,\dots,\lfloor\frac{b}{2}\rfloor\}$. We proceed by induction, assuming $n_{1},\dots,n_{k},s_{1},\dots,s_{k},X_{1},\dots,X_{k}$ have been defined.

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

$$f(n_{k})\geq 2n_{k}\lfloor\frac{f(n_{k})}{2n_{k}}\rfloor=2n_{k}s_{k}\geq f(n_{k})-2n_{k}\geq\frac{2}{3}f(n_{k})\geq\frac{1}{3}f(\lfloor\frac{n_{k}}{3}\rfloor)$$

so $k+1$ is balanced. We thus concentrate, for the rest of Case II, on the case that $s_{k+1}=\max\{s_{k},f(\lfloor n_{k}/3\rfloor)\}\leq\lfloor f(8n_{k})/16n_{k}\rfloor$.

For each $i\geq 1$ we define[^1]:

$$\begin{align*}\tilde{g}_{k+i+1}=&\max\{g_{k+i},\lceil\frac{n_{k+i}}{(k+i)^{2}}\rceil\}, \tag{3}\\ \tilde{n}_{k+i+1}=&2n_{k+i}+\tilde{g}_{k+i+1}.\end{align*}$$

(where $g_{k+1}$ is taken to be $6n_{k}$; notice it is smaller than $n_{k+1}=8n_{k}$. In addition, $\tilde{g}_{k+i+1}\leq n_{k+i+1}$.)

Sub-Case (1): If $\frac{f(\tilde{n}_{k+i+1})}{2\tilde{n}_{k+i+1}}\geq s_{k+i}^{2}$, we define $s_{k+i+1}:=s_{k+i}^{2}$, $g_{k+i+1}:=\tilde{g}_{k+i+1}$ and $n_{k+i+1}:=\tilde{n}_{k+i+1}$ and we now define $X_{k+i+1}$ as follows:

$$X_{k+i+1}=\Big\{\underbrace{\alpha}_{n_{k+i}}\underbrace{0^{g_{k+i+1}}}_{g_{k+i+1}}\underbrace{\beta}_{n_{k+i}}\ |\ \alpha,\beta\in X_{k+i}\Big\}\subseteq\Sigma^{2n_{k+i}+g_{k+i+1}}=\Sigma^{n_{k+i+1}}$$

of cardinality $s_{k+i}^{2}=s_{k+i+1}$. We continue the routine, until (if ever) we get to Sub-Case (2).

Sub-Case (2): If $\frac{f(\tilde{n}_{k+i+1})}{2\tilde{n}_{k+i+1}}<s_{k+i}^{2}$, we proceed as follows:

- If $\sqrt{\frac{f(3n_{k+i})}{6n_{k+i}}}\leq s_{k+i}\leq\frac{f(3n_{k+i})}{6n_{k+i}}$, we set $n_{k+i+1}=3n_{k+i}$ and $s_{k+i+1}=\lfloor\frac{f(3n_{k+i})}{6n_{k+i}}\rfloor$, and define $X_{k+i+1}$ as in Case I. Notice that in this case, we end up with a balanced index, and so this routine has ended, and we can continue to any of Cases I,II,III.

- If $s_{k+i}^{2}<\frac{f(3n_{k+i})}{6n_{k+i}}$, take:

  $$M=\min\{m\in[2n_{k+i}+\tilde{g}_{k+i+1},3n_{k+i}]\ \Big|\ \frac{f(M)}{2M}\geq s_{k+i}^{2}\}.$$

  Notice that by Sub-Case (2) assumption, $M\neq\tilde{n}_{k+i+1}=2n_{k+i}+\tilde{g}_{k+i}$. Notice that always $g_{k+i}\leq n_{k+i}$. Notice that $M=3n_{k+i}$ satisfies the above condition this, but might not be the minimal, and so $M$ is well-defined.

  Now define $n_{k+i+1}:=M$ and $s_{k+i+1}=s_{k+i}^{2}$, so:

  $$\frac{f(n_{k+i+1}-1)}{2(n_{k+i+1}-1)}<s_{k+i+1}\leq\frac{f(n_{k+i+1})}{2n_{k+i+1}}$$

  (where the left inequality follows by the definition of $M$ and since $M\neq 2n_{k+i}+\tilde{g}_{k+i+1}$.) We take:

  $$X_{k+i+1}=\Big\{\underbrace{\alpha}_{n_{k+i}}\underbrace{0^{M-2n_{k+i}}}_{M-2n_{k+i}}\underbrace{\beta}_{n_{k+i}}\ |\ \alpha,\beta\in X_{k+i}\Big\}\subseteq\Sigma^{M}=\Sigma^{n_{k+i+1}}$$

  of cardinality $s_{k+i}^{2}=s_{k+i+1}$.

  Also notice that $k+i+1$ is balanced, since:

  $$\begin{aligned}f(\lfloor\frac{n_{k+i+1}}{3}\rfloor)\leq f(n_{k+i+1}-1)&\leq&2n_{k+i+1}s_{k+i+1}\\ &=&2Ms_{k+i}^{2}\leq f(M)=f(n_{k+i+1}).\end{aligned}$$

  We thus end the routine and the case, and we can move on to any of Cases I,II,III.

- If $s_{k+i}>\frac{f(3n_{k+i})}{6n_{k+i}}$, we claim that $k+i$ is balanced and that we can move to Case III and re-define $n_{k+i+1},s_{k+i+1}$ and define $X_{k+i+1}$ accordingly.

  To see why $k+i$ is balanced, first notice that by the item’s assumption,

  $$2s_{k+i}n_{k+i}>\frac{1}{3}f(3n_{k+i})\geq\frac{1}{3}f(\lfloor\frac{n_{k+i}}{3}\rfloor).$$

  Regarding the other direction, assume first that $i=1$. Then by definition $s_{k+1}\leq\frac{f(8n_{k})}{16n_{k}}=\frac{f(n_{k+1})}{2n_{k+1}}$. If $i>1$, then this means that $n_{k+i},s_{k+i}$ are outputs of Sub-Case (1), as we assume that $k+i+1$ is the first index not falling into Sub-Case (1). By the way we define the next $n_{*},s_{*}$ in Sub-Case (1), it follows that $s_{k+i}\leq\frac{f(n_{k+i})}{2n_{k+i}}$.

Case III: Slow growth of $f$. If:

$$\frac{f(3n_{k})}{6n_{k}}<s_{k} \tag{4}$$

we proceed as follows. For each $i\geq 0$ (until a termination condition, to be specified in the sequel, is satisfied) we take:

$$n_{k+i+1}=2n_{k+i}+n_{k}=(2^{i+2}-1)n_{k},\ \ s_{k+i+1}=\lceil\frac{s_{k+i}}{2}\rceil=\lceil\frac{s_{k}}{2^{i+1}}\rceil.$$

We now construct $X_{k+i}\subseteq\Sigma^{n_{k+i}}$ for each $i\geq 1$ (until the process is terminated). Write $s_{k}=2^{i}m_{k}+j_{k}$ for some $m_{k}\in\mathbb{N}$ and $0<j_{k}\leq 2^{i}$ (so that $s_{k+i}=\lceil\frac{s_{k}}{2^{i}}\rceil=m_{k}+1$) and enumerate $X_{k}=\{\alpha_{1},\dots,\alpha_{s_{k}}\}$. We now let:

$$\beta_{j+1}=\alpha_{2^{i}j+1}0^{n_{k}}\alpha_{2^{i}j+2}0^{n_{k}}\cdots 0^{n_{k}}\alpha_{2^{i}j+2^{i}}$$

for each $0\leq j\leq m_{k}-1$, and:

$$\beta_{m_{k}+1}=\alpha_{2^{i}m_{k}+1}0^{n_{k}}\cdots 0^{n_{k}}\alpha_{s_{k}}0^{n_{k}}\alpha_{1}0^{n_{k}}\cdots 0^{n_{k}}\alpha_{2^{i}-j_{k}}$$

(if $j_{k}=2^{i}$ then $\beta_{m_{k}+1}$ ends with $\alpha_{s_{k}}$.) Observe that the length of each $\beta_{j}$ is $2^{i}n_{k}+(2^{i}-1)n_{k}=(2^{i+1}-1)n_{k}=n_{k+i}$. We finally take $X_{k+i}=\{\beta_{1},\dots,\beta_{m_{k}+1}\}\subseteq\Sigma^{n_{k+i}}$. We proceed in this manner until the last $i$ for which $s_{k+i}>\frac{f(n_{k+i})}{2n_{k+i}}$, and produce another step, so we finish the procedure at $k+i+1$. Indeed, this is a well-defined termination condition as the right hand side is bounded from below by a constant ($\geq 4$) and the left hand side (namely $s_{k+i}$) decreases exponentially with $i$. (Notice that $s_{k+i}\geq 4$ always, since we assume that $f(x)\geq 8x$ and otherwise we would have terminated. Hence $s_{k+i+1}\geq 2$.)

Let us now explain why $k+i+1$ is a balanced index. First, by the termination condition we have that $s_{k+i+1}\leq\frac{f(n_{k+i+1})}{2n_{k+i+1}}$. For the other side of the balanced inequality, assume first that the process terminated at $i\geq 1$. Then:

$$\begin{aligned}2s_{k+i+1}n_{k+i+1}\geq s_{k+i}n_{k+i+1}&>&\frac{n_{k+i+1}}{2n_{k+i}}f(n_{k+i})\\ &>&f(n_{k+i})\geq f\left(\lfloor\frac{n_{k+i+1}}{3}\rfloor\right)\end{aligned}$$

where the last inequality follows since $n_{k+i+1}\leq 3n_{k+i}$. If $i=0$ is the last index for which $s_{k+i}>\frac{f(n_{k+i})}{2n_{k+i}}$ then:

$$\frac{f(n_{k+1})}{4n_{k+1}}=\frac{f(3n_{k})}{12n_{k}}<\frac{s_{k}}{2}\leq s_{k+1}\leq\frac{f(n_{k+1})}{2n_{k+1}}$$

(the first inequality follows by Case III assumption and the last inequality follows since we assume that we are in the first index for which this inequality holds) and from this, balancedness holds:

$$\frac{1}{3}f\left(\lfloor\frac{n_{k+1}}{3}\rfloor\right)\leq\frac{f(n_{k+1})}{2}<2n_{k+1}s_{k+1}\leq f(n_{k+1}).$$

## 4. Properties and complexity of $\mathcal{X}$

Let $L$ be the hereditary closure of $\bigcup_{k=1}^{\infty}X_{k}$ defined above.

**Lemma 4.1.** The formal language $L$ is recurrent. In particular, there exists an infinite recurrent word $\omega\in\Sigma^{\mathbb{N}}$ such that $L$ coincides with the set of finite factors of $\omega$. Furthermore, each $X_{k}$ can be ordered such that $\omega$ is the limit of the first words in $X_{1},X_{2},\dots$ under these orders.

Using this lemma we conclude that $L=\mathcal{L}(\mathcal{X})$ for a recurrent subshift $\mathcal{X}\subseteq\Sigma^{\mathbb{N}}$, the closure of the shift orbit of $\omega$.

*Proof.* It suffices to show that for every $k\in\mathbb{N}$ and for every $\alpha,\alpha^{\prime}\in X_{k}$ there exists a word $\alpha^{\prime\prime}\in X_{r}$ (for some $r\geq k$) of the form $\alpha^{\prime\prime}=\star\alpha\star\alpha^{\prime}\star$ (where the symbols $\star$ stand for arbitrary words).

For every $k\in\mathbb{N}$, enumerate $X_{k}=\{\alpha_{1},\dots,\alpha_{s_{k}}\}$. Claim: we may assume that the first $\lceil s_{k}/2\rceil$ elements of $X_{k+1}$ are as follows if $s_{k}$ is even:

$$X_{k+1}=\{\alpha_{1}\star\alpha_{2},\alpha_{3}\star\alpha_{4},\dots,\alpha_{s_{k}-1}\star\alpha_{s_{k}},\dots\}$$

or, if $s_{k}$ is odd,

$$X_{k+1}=\{\alpha_{1}\star\alpha_{2},\alpha_{3}\star\alpha_{4},\dots,\alpha_{s_{k}-2}\star\alpha_{s_{k}-1},\alpha_{s_{k}}\star\alpha_{1}\dots\}.$$

This is clearly true for $k$ falling in Case I, since then $X_{k+1}$ contains $\alpha_{i}0^{n_{k}}\alpha_{i+1}$ (taken cyclically modulo $s_{k}$) for each $1\leq i\leq s_{k}$. By a similar reason this is true for $k$ falling in the preparation step (the first step) of Case II. If $k$ falls in one of the steps of Sub-Case (1) of Case II, or in the second item of Sub-Case (2), then $X_{k+1}=X_{k}0^{\star}X_{k}$, so the claim is again true (the first and third items reduce to the other cases). If $k$ falls in Case III (not necessarily the first step) then we notice that $X_{k+1}$ consists of the words $\alpha_{1}0^{\star}\alpha_{2},\dots,\alpha_{s_{k}-1}0^{\star}\alpha_{s_{k}}$ if $s_{k}$ is even and of the words $\alpha_{1}0^{\star}\alpha_{2},\dots,\alpha_{s_{k}-2}0^{\star}\alpha_{s_{k}-1},\alpha_{s_{k}},\alpha_{1}$ if $s_{k}$ is odd. A byproduct of this ordering of each $X_{k+1}$ is that we may assume that the first word in $X_{k}$ is always a prefix of the first word in $X_{k+1}$, for every $k$. Therefore the seuence of first words in $X_{k}$ as $k\rightarrow\infty$, converges to an infinite word $\omega$.

As a consequence of this claim, in $X_{k+\lceil\log_{2}{s_{k}}\rceil}=\{\beta_{1},\dots,\beta_{m}\}$ we will have that the first word is:

$$\beta_{1}=\alpha_{1}\star\alpha_{2}\star\alpha_{3}\star\alpha_{4}\star\cdots\star\alpha_{s_{k}}\star.$$

It thus suffices to show that some further index contains a word of the form $\star\beta_{1}\star\beta_{1}\star$. If this is true, then it follows that $\omega$ – the limit of the first words in the sets $X_{k}$, $k\in\mathbb{N}$ – has every word in $L$ as a factor. Notice that for each $p\geq k+\lceil\log_{2}{s_{k}}\rceil$ we have that the first word in $X_{p}$ has $\beta_{1}$ as a prefix.

We first reduce to the case where we have infinitely many balanced indices. The only scenario in which this would not happen, is if we are trapped in a loop of Sub-Case (1) of Case II (see flow diagram), but this case is readily recurrent, as $X_{k+i+1}=X_{k+i}0^{\star}X_{k+i}$. Assuming that we have infinitely many balanced indices, observe that we have infinitely many balanced indices falling into Cases I,II; indeed, whenever we enter Case III we must exit it after finitely many steps, as explained in its description. If $l$ is balanced and belongs to Case I or II then we can assume that, if $s_{l}$ is even then $X_{l+1}$ starts with:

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

*Proof.* By Lemma 4.2, we have that the words $0^{j}\alpha 0^{n_{k}-j},\ j=0,\dots,n_{k},\ \alpha\in X_{k}$ factor $\mathcal{X}$, and they are all distinct since $\alpha$ cannot start or end with $0$. Therefore:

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

and therefore $g_{t+1}=\lceil\frac{n_{t+1}}{(t+1)^{2}}\rceil$ for $t\geq i_{0}$. Furthermore, for such indices $\frac{g_{t+1}}{2n_{t}}\leq\frac{2}{(t+1)^{2}}$. Therefore:

$$(\ref{eqn:consecutive})\leq\prod_{i=0}^{\infty}\left(1+\frac{3}{2^{i+3}}\right)\cdot\prod_{i=1}^{\infty}\left(1+\frac{2}{(k+i)^{2}}\right)<K<\infty \tag{9}$$

for some universal constant $K>0$. It now follows that in (7), $n_{k+i+1}\leq K\cdot 2^{i}\cdot n_{k}$ and therefore:

$$p_{\mathcal{X}}(n_{k+i+1})\geq f(2^{i}\lfloor n_{k}/3\rfloor)\geq f(\lfloor\frac{1}{6K}n_{k+i+1}\rfloor) \tag{10}$$

and so the desired lower bound applies for $k$ in Case II.

We now turn to establish an upper bound on $p_{\mathcal{X}}(n_{k+i})$. By Lemma 4.2, every length-$n_{k+i}$ factor of $\mathcal{X}$ takes one of the following forms:

$$\begin{align*}\alpha^{\prime}0^{p},&&\alpha^{\prime}\ \text{a suffix of length}\ n_{k+i}-p\ \text{of a word from}\ X_{k+i} \tag{11}\\ 0^{p}\alpha^{\prime\prime},&&\alpha^{\prime\prime}\ \text{a prefix of length}\ n_{k+i}-p\ \text{of a word from}\ X_{k+i}\\ \alpha^{\prime}0^{p}\alpha^{\prime\prime},&&\alpha^{\prime}\ \text{a suffix of length}\ q\leq n_{k+i}-p\ \text{of a word from}\ X_{k+i}\\ \alpha^{\prime\prime}\ \text{a prefix of length}\ n_{k+i}-p-q\ \text{of a word from}\ X_{k+i}.\end{align*}$$

The number $p$ of zeros in the third case of (11) block satisfies:

$$p\in\{g_{k+i},g_{k+i+1},\dots\}\cap[1,n_{k+i}].$$

We claim that this set is rather small. As mentioned before, once $g_{t+1}=\lceil\frac{n_{t}}{t^{2}}\rceil$ for $t=t_{0}$ (otherwise, there is only one option for such $p$) we will have this formula for all $t_{0}\leq t\leq k+i$. Since the numerator $n_{t}$ at least doubles itself ($n_{t+1}\geq 2n_{t}$) and the denominator is quadratic, it follows that there exists some constant $K^{\prime}>0$ such that $g_{k+i+K^{\prime}\log_{2}(k+i)}>n_{k+i}$, so $p$ in the third case of (11) has at most $K^{\prime}\log_{2}(k+i)$ options. Therefore:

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

In this section we prove Proposition 1.2, that a non-decreasing submultiplicative function is asymptotically equivalent to the complexity function of a minimal subshift, up to a linear error factor. Since Proposition1.2 does not assume the Morse-Hedlund dichotomy, it is best possible in its form brought above. The construction relies on earlier ideas of Smoktunowicz and Bartholdi from [23], later modified in [10] and in [11] to recurrent words, and brought here in an optimal version.

**Lemma 5.1.** Let Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a subexponential, non-decreasing function satisfying $f(2n)\leq f(n)^{2}$ for every $n\in\mathbb{N}$. Let $b=f(1)$. Then there exists a sequence $1<\mu_{1}<\mu_{2}<\cdots$ such that for every $n$ there exists some $N_{0}$ such that for every $N\geq N_{0}$ it holds that:

$$\lceil\frac{f(2^{\mu_{N}+1})}{f(2^{\mu_{N}})}\rceil\leq\frac{f(2^{\mu_{N}})}{4f(2^{n})}. \tag{12}$$

*Proof.* It is equivalent to find a sub-sequence $(\mu_{n})_{n=1}^{\infty}$ for which:

$$\lim_{n\rightarrow\infty}\frac{f(2^{\mu_{n}+1})}{f(2^{\mu_{n}})^{2}}=0.$$

Assume to the contrary that such a sub-sequence does not exist; then:

$$\varepsilon:=\inf_{n\in\mathbb{N}}\frac{f(2^{\mu_{n}+1})}{f(2^{\mu_{n}})}>0$$

and for every $N\in\mathbb{N}$,

$$f(2^{N})>\varepsilon f(2^{N-1})^{2}>\varepsilon^{2}f(2^{N-2})^{2^{2}}>\cdots>\varepsilon^{N}b^{2^{N}}.$$

Thus:

$$f(2^{N})^{1/2^{N}}>\varepsilon^{N/2^{N}}b\xrightarrow{N\rightarrow\infty}b>1,$$

contradicting the assumption that $f$ is subexponential. ∎

*Proof of Proposition 1.2.* Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing function satisfying $f(2^{n+1})\leq f(2^{n})^{2}$ for every $n\in\mathbb{N}$. We may assume that $f$ is subexponential, for otherwise it is equivalent to the complexity function of any minimal subshift of positive entropy. Let $X$ be a set of cardinality $b:=f(1)$. As in [11, Subsection 3.2], define a sequence of integers $c_{2^{n}}$ for $n\geq 0$ as follows. First, $c_{1}=\lceil\frac{f(2)}{f(1)}\rceil$. For $n\geq 1$:

$$c_{2^{n}}=\left\{\begin{array}[]{ll}\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil&\text{if}\ bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}<2f(2^{n})\\
\lfloor\frac{f(2^{n+1})}{f(2^{n})}\rfloor&\text{if}\ bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}\geq 2f(2^{n})\end{array}\right.$$

As in [11, Lemma 3.3], we have that

$$f(2^{n+1})\leq bc_{1}\cdots c_{2^{n}}\leq 4f(2^{n+1}) \tag{13}$$

for all $n$.

Define a sequence of non-empty sets $\{W(2^{n}),C(2^{n})\}_{n=0}^{\infty}$ of finite words over $X$ where $C(2^{n})\subseteq W(2^{n})\subseteq X^{2^{n}}$ and $|C(2^{n})|=c_{2^{n}},|W(2^{n})|=bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}$, and a sequence $\{U(2^{n})\}_{n=0}^{\infty}$ of ordered sequences of words (of varying lengths) over $X$ as follows:

1.  $W(1)=X$ and $U(1)=W(1)$, arbitrarily ordered

2.  For each $n\geq 0$, take $C(2^{n})\subseteq W(2^{n})$ of size $c_{2^{n}}$; if $n=\mu_{m}$ for some $m$ then check if $p:=|u_{1}|$ (where $u_{1}$ is the first element in $U(2^{n})$) satisfies that $p<n$ and that $\lceil\frac{f(2^{n+1})}{f(2^{n})}\rceil\leq\frac{f(2^{n})}{4f(2^{p})}$.

    1.  If it does, we pick $C(2^{n})$ as a subset of

        $$Y:=u_{1}C(2^{p})C(2^{p+1})\cdots C(2^{n})\subseteq W(2^{n})$$

        (here we use the notation $AB=\{\alpha\beta,\alpha\in A,\beta\in B\}$, for $A$, $B$ sets of finite words).

        This is indeed possible since:

        $$|Y|=c_{2^{p}}c_{2^{p+1}}\cdots c_{2^{n}}\geq\frac{f(2^{n+1})}{4f(2^{p})}$$

        by (13). In this case we omit $u_{1}$ from $U(2^{n})$ and denote this set by $U^{\prime}(2^{n})$.

    2.  Otherwise, we pick $C(2^{n})$ as an arbitrary subset of $W(2^{n})$; this is possible since (by (13)):

        $$c_{2^{n}}\leq\left\lceil\frac{f(2^{n+1})}{f(2^{n})}\right\rceil\leq f(2^{n})\leq bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n-1}}=|W(2^{n})|$$

        and take $U^{\prime}(2^{n})=U(2^{n})$.

3.  We take $W(2^{n+1})=W(2^{n})C(2^{n})$ and $U(2^{n+1})$ is obtained by appending $W(2^{n+1})$, ordered arbitrarily, to the end of $U^{\prime}(2^{n})$; thus $U(2^{n+1})$ looks like $(u_{1},u_{2},\dots,u_{l},w_{1},w_{2},\dots,w_{r})$, where $U^{\prime}(2^{n})=(u_{1},u_{2},\dots,u_{l})$ and $W(2^{n})=\{w_{1},w_{2},\dots,w_{r}\}$.

Consider the subshift $\mathcal{X}$ generated by the following set of right-infinite words:

$$W(1)C(1)C(2)C(2^{2})\cdots\subseteq\Sigma^{\infty}.$$

By [23, Lemma 6.3], every length-$2^{n}$ word which factors $\mathcal{X}$ is a subword of $W(2^{n})C(2^{n})\cup C(2^{n})W(2^{n})$, so:

$$\begin{aligned}p_{\mathcal{X}}(n)&\leq&(2^{n}+1)\cdot|W(2^{n})C(2^{n})\cup C(2^{n})W(2^{n})|\\ &\leq&2^{n+2}bc_{1}c_{2}c_{2^{2}}\cdots c_{2^{n}}\\ &\leq&2^{n+4}f(2^{n+1}),\end{aligned}$$

the last inequality following from (13). Since $p_{\mathcal{X}}(2^{n})\geq|W(2^{n})|\geq f(2^{n})$ (again by (13)), it follows that $f(n)\preceq p_{\mathcal{X}}(n)\preceq nf(n)$.

Furthermore, $\mathcal{X}$ is minimal. Every word which factors $\mathcal{X}$ also factors some $w\in W(2^{p})$ for some $p$, and that $w$ will be appended to $U(2^{p})$. Every word in each $U(2^{*})$ will be omitted eventually as per case (2)(a) above, by Lemma 5.1. Therefore, there exists some $M$ such that every word in $C(2^{M})$ is factored by $w$. Again by [23, Lemma 6.3], every length-$2^{M}$ word which factors $\mathcal{X}$ is a subword of $W(2^{M})C(2^{M})\cup C(2^{M})W(2^{M})$ and thus factored by $w$. It follows that $W(1)C(1)C(2)C(2^{2})\cdots$ is a uniformly recurrent collection of right-infinite words, hence $\mathcal{X}$ is a minimal subshift. ∎

We conclude with the following application to the growth functions of algebras. Notice that the first examples of finitely generated simple groups of subexponential growth were constructed by Nekrashevych in [22].

**Corollary 5.2.** Let $f\colon\mathbb{N}\rightarrow\mathbb{N}$ be a non-decreasing submultiplicative function. Then there exists a finitely generated simple algebra $A$ over an arbitrary field whose growth function satisfies $nf(n)\preceq\gamma_{A}(n)\preceq n^{2}f(n)$.

*Proof.* Let $k$ be an arbitrary base field. Consider a minimal subshift $\mathcal{X}$ over an alphabet $X$ as in Proposition 1.2; we can find a single bi-infinite word $\mathcal{W}\in\Sigma^{\mathbb{Z}}$ sharing the same finite factors with $\mathcal{X}$ and thus, replacing $\mathcal{X}$ by the closure of the shift-orbit of $\mathcal{W}$, we may regard $\mathcal{X}$ as a minimal $\mathbb{Z}$-subshift. Let $\mathfrak{G}_{\mathcal{X}}$ be the associated étale groupoid of the action $\mathbb{Z}\curvearrowright\mathcal{X}$ and let $A=k[\mathfrak{G}_{\mathcal{X}}]$ be its convolution algebra. Then by [21], $A$ is a simple $k$-algebra and has growth rate $\gamma_{A}(n)\sim nf(n)$. The claim follows. ∎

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
- [10]  B. Greenfeld, Prime and primitive algebras with prescribed growth types, Israel J. Math. 220, no. 1, 161–174 (2017).
- [11]  B. Greenfeld, Gaps and approximations in the space of growth functions, Selecta Math. (N.S.) 29 (2023), no. 4, Paper No. 62, 34 pp.
- [12]  R. I. Grigorchuk, Degrees of growth of finitely generated groups and the theory of invariant means, Izv. Akad. Nauk SSSR Ser. Mat. 48 (5), 939–985 (1984), English translation: Math. USSR-Izv. 25 (2), 259–300 (1985).
- [13] R. I. Grigorchuk, On the Hilbert-Poincaré series of graded algebras that are associated with groups, Mat. Sb., 180(2):207–225, 304, 1989.
- [14]  M. Gromov, Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits), Publications mathématiques de l’I.H.É.S., tome 53, 53–78 (1981).
- [15]  M. Gromov, Hyperbolic groups, Essays in Group Theory, S. Gersten ed., MSRI Publications 8, 75–265 (1987).
- [16]  G. R. Krause, T. H. Lenagan, Growth of algebras and Gelfand-Kirillov dimension, Revised edition, Graduate Studies in Mathematics, 22. American Mathematical Society, Providence, RI, 2000.
- [17]  C. Mauduit, C. Moreira, Complexity of infinite sequences with zero entropy, Acta Arith. 142, no. 4, 331–346 (2010).
- [18]  C. Mauduit, C. Moreira, Generalized Hausdorff dimensions of sets of real numbers with zero entropy expansion, Ergodic Theory Dyn. Sys. 32, no. 3, 1073–1089 (2012).
- [19]  M. Morse, G. A. Hedlund, Symbolic dynamics, Amer. J. Math., 60, 815–866 (1938).
- [20]  M. Morse, G. A. Hedlund, Symbolic dynamics II. Sturmian trajectories, Amer. J. Math. 62, 1–42 (1940).
- [21]  V. Nekrashevych, Growth of étale groupoids and simple algebras, Int. J. Alg. Comp. 26 (2), 375–397 (2016).
- [22] V. Nekrashevych, Palindromic subshifts and simple periodic groups of intermediate growth, Ann. of Math. (2) 187 3, 667–719 (2018).
- [23]  A. Smoktunowicz, L. Bartholdi, Images of Golod–Shafarevich algebras with small growth, Q. J. Math. 65(2), 421–438 (2014).
- [24]  V. I. Trofimov, The growth functions of finitely generated semigroups, 21, 351–360, (1980).

[^1]: A comment on the construction: the reason we divide by $(k+i)^{2}$ is that the series of reciprocals of square integers is convergent, and the squares grow slower than an exponential function. This will become more clear in the proof of Lemma 4.4.

[^2]: In fact, $m=l+1+\lceil\log_{2}s_{l+1}\rceil$ suffices.
