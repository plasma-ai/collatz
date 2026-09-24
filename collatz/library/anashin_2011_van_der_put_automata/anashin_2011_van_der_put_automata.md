# Automata finiteness criterion in terms of van der Put series of automata functions

Vladimir Anashin

## Abstract.

In the paper we develop the $p$-adic theory of discrete automata. Every automaton $\mathfrak{A}$ (transducer) whose input/output alphabets consist of $p$ symbols can be associated to a continuous (in fact, 1-Lipschitz) map from $p$-adic integers to $p$ integers, the automaton function $f_{\mathfrak{A}}$. The $p$-adic theory (in particular, the $p$-adic ergodic theory) turned out to be very efficient in a study of properties of automata expressed via properties of automata functions. In the paper we prove a criterion for finiteness of the number of states of automaton in terms of van der Put series of the automaton function. The criterion displays connections between $p$-adic analysis and the theory of automata sequences.

*Key words and phrases:* Automaton, finiteness conditions, $p$-adic numbers, van der Put series, automata sequences

*2000 Mathematics Subject Classification* Primary 11E95; Secondary 11B85, 68Q70

## 1. Introduction

The $p$-adic numbers, which appeared more than a century ago in Kurt Hensel’s works as a pure mathematical construction, see e.g. [7], at the end of XX century were recognized as a base for adequate descriptions of physical, biological, cognitive and information processing phenomena. The pioneer papers in these studies were works of Vladimirov and Volovich [12], [13], [15] followed by monograph [14]. Although the papers (and the monograph) are focused on application of the $p$-adic theory to mathematical physics, the impact of these works was much wider than physical models only: Inspired by these works, many scientists started applying $p$-adic methods to their own areas of research. Now the $p$-adic theory, and wider, ultrametric analysis and ultrametric dynamics, is a rapidly developing area that finds applications to various sciences (physics, biology, genetics, cognitive sciences, information sciences, computer science, cryptology, numerical methods, etc.). On the contemporary state-of-the art, the interested reader is referred to the monograph [2] and references therein. The current paper concerns application of $p$-adic methods to automata theory, the both mathematical and applied science which has numerous applications in engineering sciences, linguistics, computer science, etc. The paper displays tight connections between the $p$-adic theory and the theory of automata sequences. Note also that automata may be regarded as a mathematical model of the ‘causality law’, [18]; so the present paper may have some relations to physics as well.

By the definition, the (non-initial) automaton is 5-tuple $\mathfrak{A}=\langle\mathcal{I},\mathcal{S},\mathcal{O},S,O\rangle$ where $\mathcal{I}$ is a finite set, the *input alphabet*; $\mathcal{O}$ is a finite set, the *output alphabet*; $\mathcal{S}$ is a non-empty (possibly, infinite) set of *states*; $S\colon\mathcal{I}\times\mathcal{S}\to\mathcal{S}$ is a *state transition function*; $O\colon\mathcal{I}\times\mathcal{S}\to\mathcal{O}$ is an *output function*. The automaton where both input alphabet $\mathcal{I}$ and output alphabet $\mathcal{O}$ are non-empty is called the *transducer*, see e.g. [1]; the automaton where the input alphabet is empty whereas the output alphabet is not empty is called the *generator*. The *initial automaton* $\mathfrak{A}(s_{0})=\langle\mathcal{I},\mathcal{S},\mathcal{O},S,O,s_{0}\rangle$ is an automaton $\mathfrak{A}$ where one state $s_{0}\in\mathcal{S}$ is fixed; it is called the *initial state*. We stress that the definition of the initial automaton $\mathfrak{A}(s_{0})$ is nearly the same as the one of *Mealy automaton* (see e.g. [4]) with the only important difference: the set of states $\mathcal{S}$ of $\mathfrak{A}(s_{0})$ is *not necessarily finite*.

Given a non-empty alphabet $\mathcal{A}$, its elements are called *symbols*, or *letters*. By the definition, a *word of length $n$ over alphabet $\mathcal{A}$* is a finite sequence (stretching from right to left) $\alpha_{n-1}\cdots\alpha_{1}\alpha_{0}$, where $\alpha_{n-1},\ldots,\alpha_{1},\alpha_{0}\in\mathcal{A}$. The *empty word* is a sequence of length 0, that is, the one that contains no symbols. Hereinafter the length of the word $w$ is denoted via $|w|$. Given a word $w=\alpha_{n-1}\cdots\alpha_{1}\alpha_{0}$, any word $v=\alpha_{k-1}\cdots\alpha_{1}\alpha_{0}$, $k\leq n$, is called a *prefix* of the word $w$; whereas any word $u=\alpha_{n-1}\cdots\alpha_{i+1}\alpha_{i}$, $0\leq i\leq n-1$ is called a *suffix* of the word $w$. Given words $a=\alpha_{n-1}\cdots\alpha_{1}\alpha_{0}$ and $b=\beta_{k-1}\cdots\beta_{1}\beta_{0}$, the *concatenation* $a\circ b$ is the following word (of length $n+k$):

$$a\circ b=\alpha_{n-1}\cdots\alpha_{1}\alpha_{0}\beta_{k-1}\cdots\beta_{1}\beta_{0}.$$

Given an input word $w=\chi_{n-1}\cdots\chi_{1}\chi_{0}$ over the alphabet $\mathcal{I}$, an initial transducer $\mathfrak{A}(s_{0})=\langle\mathcal{I},\mathcal{S},\mathcal{O},S,O,s_{0}\rangle$ transforms $w$ to output word $w^{\prime}=\xi_{n-1}\cdots\xi_{1}\xi_{0}$ over the output alphabet $\mathcal{O}$ as follows (cf. Figure 1): Initially the transducer $\mathfrak{A}(s_{0})$ is at the state $s_{0}$; accepting the input symbol $\chi_{0}\in\mathcal{I}$, the transducer outputs the symbol $\xi_{0}=O(\chi_{0},s_{o})\in\mathcal{O}$ and reaches the state $s_{1}=S(\chi_{0},s_{0})\in\mathcal{S}$; then the transducer accepts the next input symbol $\chi_{1}\in\mathcal{I}$, reaches the state $s_{2}=S(\chi_{1},s_{1})\in\mathcal{S}$, outputs $\xi_{1}=O(\chi_{1},s_{1})\in\mathcal{O}$, and the routine repeats.

**Figure 1.** Initial transducer, schematically

> 1,2.5)(24,13)

Throughout the paper, ‘automaton’ mostly stands for ‘initial automaton’; we make corresponding remarks if not. Further in the paper we mostly consider transducers. Furthermore, throughout the paper we consider only *reachable transducers*; that is, we assume that all the states of an initial transducer $\mathfrak{A}(s_{0})$ are *reachable* from $s_{0}$: Given $s\in\mathcal{S}$, there exists input word $w$ over alphabet $\mathcal{I}$ such that after the word $w$ has been feeded to the automaton $\mathfrak{A}(s_{0})$, the automaton reaches the state $s$. A reachable transducer is called *finite* if its set $\mathcal{S}$ of states is finite, and is called *infinite* if otherwise.

To the initial automaton $\mathfrak{A}(s_{0})$ we put into a correspondence a family $\mathcal{F}(\mathfrak{A})$ of all *subautomata* $\mathfrak{A}(s)=\langle\mathcal{I},\tilde{\mathcal{S}},\mathcal{O},\tilde{S},\tilde{O},s\rangle$, $s\in\mathcal{S}$, where $\tilde{\mathcal{S}}=\tilde{\mathcal{S}}(s)\subset\mathcal{S}$ is the set of all states that are reachable from the state $s$ and $\tilde{S},\tilde{O}$ are respective restrictions of the state transition and output functions $S,O$ on $\mathcal{I}\times\tilde{\mathcal{S}}$.

Hereinafter in the paper the word ‘automaton’ stands for an initial transducer whose input and output alphabet consists of $p$ symbols. We mostly assume that $p$ is a prime although many of further results (for instance, the following Theorem 2.2) are true without this restriction and so we identify input/output symbols with the $p$-element field $\mathbb{F}_{p}=\{0,1,\ldots,p-1\}$. Thus, for every $n=1,2,3,\ldots$ the automaton $\mathfrak{A}(s_{0})=\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s_{0}\rangle$ maps $n$-letter words over $\mathbb{F}_{p}$ to $n$-letter words over $\mathbb{F}_{p}$ according to the procedure described above, cf. Figure 1.

We identify $n$-letter words over $\mathbb{F}_{p}$ with non-negative integers in a natural way: Given an $n$-letter word $w=\chi_{n-1}\chi_{n-2}\cdots\chi_{0}$ (i.e., $\chi_{i}\in\mathbb{F}_{p}$ for $i=0,1,2,\ldots,n-1$), we consider $w$ as a base-$p$ expansion of the number $\chi_{0}+\chi_{1}\cdot p+\cdots+\chi_{n-1}\cdot p^{n-1}$. In turn, the latter number can be considered as an element of the residue ring $\mathbb{Z}/p^{n}\mathbb{Z}$ modulo $p^{n}$. Thus, to *every automaton $\mathfrak{A}$ there corresponds a map $f_{n,\mathfrak{A}}$ from $\mathbb{Z}/p^{n}\mathbb{Z}$ to $\mathbb{Z}/p^{n}\mathbb{Z}$*, for every $n=1,2,3,\ldots$.

Note that when necessary we may also identify $n$-letter words over $\mathbb{F}_{p}$ with elements of $\mathbb{F}_{p}^{n}$, the $n$-th Cartesian power of $\mathbb{F}_{p}$; so further we use these one-to-one correspondences between $n$-letter words and residues modulo $p^{n}$ (as well as between the words and elements from $\mathbb{F}_{p}^{n}$) without extra comments.

In a similar manner, *every automaton $\mathfrak{A}=\mathfrak{A}(s_{0})$ defines a map $f_{\mathfrak{A}}$ from $\mathbb{Z}_{p}$ to $\mathbb{Z}_{p}$*: Given an infinite word $w=\ldots\chi_{n-1}\chi_{n-2}\cdots\chi_{0}$ (that is, an infinite sequence) over $\mathbb{F}_{p}$ we consider a $p$-adic integer whose $p$-adic canonical expansion is $z=z(w)=\chi_{0}+\chi_{1}\cdot p+\cdots+\chi_{n-1}\cdot p^{n-1}+\cdots$; so, by the definition, for every $z\in\mathbb{Z}_{p}$ we put

$$\delta_{i}(f_{\mathfrak{A}}(z))=O(\delta_{i}(z),s_{i})\qquad(i=0,1,2,\ldots), \tag{1.1}$$

where $s_{i}=S(\delta_{i-1}(z),s_{i-1})$, $i=1,2,\ldots$, and $\delta_{i}(z)$ is the $i$-th ‘$p$-adic digit’ of $z$; that is, the $i$-th term coefficient in the $p$-adic canonical representation of $z$: $\delta_{i}(z)=\chi_{i}\in\mathbb{F}_{p}$, $i=0,1,2,\ldots$. The so defined map $f_{\mathfrak{A}}$ is called the *automaton function* (or, the automaton map) of the automaton $\mathfrak{A}$.

The point is that the class of all automata functions that correspond to automata with $p$-letter input/output alphabets coincides with the class of all maps from $\mathbb{Z}_{p}$ to $\mathbb{Z}_{p}$ that satisfy $p$-adic Lipschitz condition with a constant 1 (1-Lipschitz maps, for brevity), see further Theorem 2.2. The claim of the theorem is not a completely new result: Actually the claim can be derived from a more general result on asynchronous automata [6, Proposition 3.7]; also, in a special case $p=2$ the claim was proved in [16]. Nonetheless, as we consider only synchronous automata, however, for arbitrary $p$, further in Section 2 we present a direct ‘$p$-adic’ proof of Theorem 2.2. Thus, to study automata functions one can apply various techniques of $p$-adic analysis.

We note that the $p$-adic approach (and wider the non-Archimedean one) has already been successfully applied to automata theory. Seemingly the paper [8] is the first one where the $p$-adic techniques is applied to study automata functions; the paper deals with linearity conditions of automata maps. For application of the non-Archimedean methods to automata and formal languages see expository paper [10] and references therein; for applications to automata and group theory see [6, 5]. In [16, 18, 17] the 2-adic methods are used to study binary automata (the ones whose input/output alphabet is $\mathbb{F}_{2}$), in particular, to obtain the finiteness criterion for these automata. In monograph [2] the $p$-adic ergodic theory is studied (see numerous references therein) aiming at applications to computer science and cryptography (in particular, to automata theory, to pseudorandom number generation and to stream cipher design) as well as to applications in other areas like quantum theory, cognitive sciences and genetics.

The central result of the paper is the finiteness criterion for automata in terms van der Put series of automata function, Theorem 4.2. Compared to the finiteness criterion from [17], our’s criterion

- is more general ($p$ is arbitrary prime, and not only $p=2$ as in [17]);

- is more convenient, as the criterion from [17] is in terms of values of functions $\delta_{i}(f_{\mathfrak{A}})$, $i=0,1,2,\ldots$, which are difficult (or even impossible) to obtain from standard $p$-adic representations of functions; whereas our’s directly uses one of these standard representations, the van der Put series.

The paper is organized as follows:

- In Section 2 we show that the class of all automata functions of automata with $p$-letter input/output alphabets coincides with the class of all 1-Lipschitz functions defined on $\mathbb{Z}_{p}$ and valuated in $\mathbb{Z}_{p}$.

- In Section 3 we remind basic facts about van der Put series; for instance, the criterion if a function is 1-Lipschitz, in terms of its van der Put series.

- In Section 4 we prove main result of the paper, the automaton finiteness criterion in terms of van der Put series of the automaton function.

- We conclude in Section 5.

## 2. Automata functions = 1-Lipschitz functions

In the section, we prove that automata functions constitutes the class of all 1-Lipschitz functions. We first remind a characterization of 1-Lipschitz functions $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ via properties of *coordinate functions*; the latter are functions $\delta_{i}(f(x))$ defined on $\mathbb{Z}_{p}$ and valuated in $\mathbb{F}_{p}=\{0,1,\ldots,p-1\}$. The $i$-th coordinate function is merely a value of coefficient of the $i$-th term in a canonical $p$-adic expansion of $f(x)$.

**Proposition 2.1 (cf. [2, Proposition 3.35]).** A function $f\colon{\mathbb{Z}}_{p}\rightarrow{\mathbb{Z}}_{p}$ is 1-Lipschitz if and only if for every $i=1,2,\ldots$ the $i$-th coordinate function $\delta_{i}(f(x))$ does not depend on $\delta_{i+k}(x)$, for all $k=1,2,\ldots$ .

**Theorem 2.2.** The automaton function $f_{\mathfrak{A}(s_{0})}\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ of the automaton $\mathfrak{A}(s_{0})=\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s_{0}\rangle$ is 1-Lipschitz. Conversely, for every 1-Lipschitz function $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ there exists an automaton $\mathfrak{A}(s_{0})=\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s_{0}\rangle$ such that $f=f_{\mathfrak{A}(s_{0})}$.

*Proof.* As $s_{i}=S(\delta_{i-1}(z)),s_{i-1})$ for every $i=1,2\ldots$, the $i$-th output symbol $\xi_{i}=\delta_{i}(f_{\mathfrak{A}}(z))$ depends only on input symbols $\chi_{0},\chi_{1},\ldots,\chi_{i}$; that is

$$\delta_{i}(f_{\mathfrak{A}}(z))=\psi_{i}(\delta_{0}(z),\delta_{1}(z),\ldots,\delta_{i}(z))$$

for all $i=0,1,2,\ldots$ and for suitable maps $\psi_{i}\colon\mathbb{F}_{p}^{i+1}\rightarrow\mathbb{F}_{p}$. That is, $f=f_{\mathfrak{A}(s_{0})}\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ is of the form

$$f\colon x=\sum_{i=0}^{\infty}\chi_{i}p^{i}\mapsto f(x)=\sum_{i=0}^{\infty}\psi_{i}(\chi_{0},\ldots,\chi_{i})p^{i}. \tag{2.2}$$

By Proposition 2.1 this means that the function $f_{\mathfrak{A}(s_{0})}$ is 1-Lipschitz.

Conversely, let $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ be a 1-Lipschitz map; the by Proposition 2.1 $f$ may be represented in the form (2.2) for suitable maps $\psi_{i}\colon\mathbb{F}_{p}^{i+1}\rightarrow\mathbb{F}_{p}$. We now construct an automaton $\mathfrak{A}(s_{0})=\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s_{0}\rangle$ such that $f_{\mathfrak{A}(s_{0})}=f$.

Let $\mathbb{F}_{p}^{\star}$ be a set of all non-empty words over the alphabet $\mathbb{F}_{p}$. We consider these words as base-$p$ expansions of numbers from $\mathbb{N}=\{1,2,3,\ldots\}$ and enumerate all these words by integers $1,2,3,\ldots$ in lexicographical order in accordance with the natural order on $\mathbb{F}_{p}$: $0<1<2<\cdots<p-1$. This way we establish a one-to-one correspondence between the words $w\in\mathbb{F}_{P}^{\star}$ and integers $i\in\mathbb{N}$: $w\leftrightarrow\nu(w)$, $i\leftrightarrow\omega(i)$ ($\nu(w)\in\mathbb{N}$, $\omega(i)\in\mathbb{F}_{p}^{\star}$). Note that $\nu(\omega(i))=i$, $\omega(\nu(w))=w$ for all $i\in\mathbb{N}$ and all non-empty words from $w\in\mathbb{F}_{p}^{\star}$. Assume that $\omega(0)$ is empty word.

Now put $\mathcal{S}=\mathbb{N}_{0}=\{0,1,2,3,\ldots\}$, the set of all states of the automaton $\mathfrak{A}$ under construction, and take the initial state $s_{0}=0$. The state transition function $S$ is defined as follows:

$$S(r,i)=\nu(r\circ\omega(i)), \tag{2.3}$$

where $i=0,1,2,\ldots$ and $r\in\mathbb{F}_{p}$. That is, $S(r,i)$ is the number of the word $r\circ\omega(i)$ that is a concatenation of the word $\omega(i)$ (the word that has number $i$), the prefix, with the single-letter word $r$, the suffix.

Now consider a one-to-one map $\theta_{n}(\chi_{n-1}\cdots\chi_{1}\chi_{0})=(\chi_{0},\chi_{1},\ldots,\chi_{n-1})$ from the $n$-letter words onto $\mathbb{F}_{p}^{n}$ and define the output function of the automaton $\mathfrak{A}$ as follows:

$$O(r,i)=\psi_{|\omega(i)|}(\theta_{|\omega(i)|+1}(r\circ\omega(i))), \tag{2.4}$$

where $i=0,1,2,\ldots$ and $r\in\mathbb{F}_{p}$.

As both $f$ and $f_{\mathfrak{A}(s_{0})}$ are 1-Lipschitz, thus continuous with respect to $p$-adic metric, and as $\mathbb{N}_{0}$ is dense in $\mathbb{Z}_{p}$, to prove that $f=f_{\mathfrak{A}(s_{0})}$ is suffices to show that

$$f_{\mathfrak{A}(s_{0})}(\tilde{w})\equiv f(\tilde{w})\pmod{p^{|w|)}} \tag{2.5}$$

for all finite non-empty words $w\in\mathbb{F}_{p}^{\star}$, where $\tilde{w}\in\mathbb{N}_{0}$ stands for a integer whose base-$p$ expansion is $w$. We prove that (2.5) holds for all $w\in\mathbb{F}_{p}^{\star}$ once $|w|=n>0$ by induction on $n$.

If $n=1$ then $\tilde{w}\in\mathbb{F}_{p}$; so once $w$ is feeded to $\mathfrak{A}$, the automaton reaches the state $S(w,0)=\nu(w)$ (cf. (2.3)) and outputs $O(w,0)=\psi_{0}(\theta_{1}(w))=f(\tilde{w})\mathbin{\mathsf{mod}}p$ (cf. (2.4)), see (2.2). Thus, (2.5) holds in this case.

Now assume that (2.5) holds for all $w\in\mathbb{F}_{p}^{\star}$ such that $|w|=n<k$ and prove that (2.5) holds also when $|w|=n=k$. Represent $w=r\circ v$, where $r\in\mathbb{F}_{p}$ and $|v|=n-1$. By the induction hypothesis, after the word $v$ has been feeded to $\mathfrak{A}$, the automaton reaches the state $\nu(v)$ and outputs the word $v_{1}$ of length $n-1$ such that $\tilde{v}_{1}\equiv f(\tilde{v})\mathbin{\mathsf{mod}}p^{n-1}$. Next, being feeded by the letter $r$, the automaton (which is in the state $\nu(v)$ now) outputs the letter $O(r,\nu(v))=\psi_{|\omega(\nu(v))|}(\theta_{|\omega(\nu(v))|+1}(r\circ\omega(\nu(v))))=\psi_{|v|}(\theta_{|v|+1}(r\circ v))$. This means that once feeded by $w$, the automaton $\mathfrak{A}(s_{0})$ outputs the word $v_{2}=(\psi_{|v|}(\theta_{|v|+1}(r\circ v)))\circ v_{1}$. However, $\tilde{v}_{2}\equiv f(\tilde{w})\pmod{p^{n}}$, cf. (2.2). ∎

**Note 2.3.** From the proof of Theorem 2.2 it is clear that the mapping

$$f_{n,\mathfrak{A}(s_{0})}\colon\mathbb{Z}/p^{n}\mathbb{Z}\rightarrow\mathbb{Z}/p^{n}\mathbb{Z}$$

is just a reduction modulo $p^{n}$ of the automaton function $f_{\mathfrak{A}(s_{0})}$: $f_{n,\mathfrak{A}(s_{0})}=f_{\mathfrak{A}(s_{0})}\mathbin{\mathsf{mod}}p^{n}$ for all $n=1,2,3,\ldots$.

We remind that the *reduction map* modulo $p^{n}$ is the map $\mathbin{\mathsf{mod}}p^{n}\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}/p^{n}\mathbb{Z}$ such that $x\mathbin{\mathsf{mod}}p^{n}=\sum_{i=0}^{n-1}\delta_{i}(x)p^{i}$; that is, the map $\mathbin{\mathsf{mod}}p^{n}$ just deletes all terms starting with the $n$-th one in the canonical $p$-adic expansion of $x$. Note that $\mathbin{\mathsf{mod}}p^{n}$ is a continuous ring epimorphism of $\mathbb{Z}_{p}$ onto the residue ring $\mathbb{Z}/p^{n}\mathbb{Z}$. Thus, given a 1-Lipschitz map $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$, the *reduction modulo $p^{n}$* $f\mathbin{\mathsf{mod}}p^{n}:\mathbb{Z}/p^{n}\mathbb{Z}\rightarrow\mathbb{Z}/p^{n}\mathbb{Z}$ such that $(f\mathbin{\mathsf{mod}}p^{n})(x)=f(x)\mathbin{\mathsf{mod}}p^{n}$ is well defined by Proposition 2.1; that is, the so defined map $f\mathbin{\mathsf{mod}}p^{n}$ does not depend on the choice of representatives in co-sets with respect to the ideal $p^{n}\mathbb{Z}_{p}$.

Further, given a 1-Lipschitz function $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ via $\mathfrak{A}_{f}$ we denote an initial transducer $\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s_{o}\rangle$ whose automaton function is $f$; that is, $f_{\mathfrak{A}_{f}}=f$. Note that the automaton $\mathfrak{A}_{f}$ is *not* unique: There are many automata that has the same automaton function. However, this non-uniqueness will not cause misunderstanding since in the paper we are mostly interested with automata functions rather than with ‘internal structure’ (e.g., with state sets, state transition and output functions, etc.) of automata themselves.

## 3. Van der Put series of 1-Lipschitz functions

Now we remind definition and some properties of van der Put series, see e.g. [9, 11] for details. Given a continuous function $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$, there exists a unique sequence $B_{0},B_{1},B_{2},\ldots$ of $p$-adic integers such that

$$f(x)=\sum_{m=0}^{\infty}B_{m}\chi(m,x) \tag{3.6}$$

for all $x\in\mathbb{Z}_{p}$, where

$$\chi(m,x)=\left\{\begin{array}[]{cl}1,&\text{if}\ \left|x-m\right|_{p}\leq p^{-n}\\
0,&\text{otherwise}\end{array}\right.$$

and $n=1$ if $m=0$; $n$ is uniquely defined by the inequality $p^{n-1}\leq m\leq p^{n}-1$ otherwise. The right side series in (3.6) is called the *van der Put series* of the function $f$. Note that the sequence $B_{0},B_{1},\ldots,B_{m},\ldots$ of *van der Put coefficients* of the function $f$ tends $p$-adically to $0$ as $m\to\infty$, and the series converges uniformly on $\mathbb{Z}_{p}$. Vice versa, if a sequence $B_{0},B_{1},\ldots,B_{m},\ldots$ of $p$-adic integers tends $p$-adically to $0$ as $m\to\infty$, then the the series in the right part of (3.6) converges uniformly on $\mathbb{Z}_{p}$ and thus define a continuous function $f\colon\mathbb{Z}_{p}\to\mathbb{Z}_{p}$.

The number $n$ in the definition of $\chi(m,x)$ has a very natural meaning; it is just the number of digits in a base-$p$ expansion of $m\in\mathbb{N}_{0}$:

$$\left\lfloor\log_{p}m\right\rfloor=\left(\text{the number of digits in a base-}p\;\text{expansion for}\;m\right)-1;$$

therefore $n=\left\lfloor\log_{p}m\right\rfloor+1$ for all $m\in\mathbb{N}_{0}$ (that is why we assume $\left\lfloor\log_{p}0\right\rfloor=0$).

Note that coefficients $B_{m}$ are related to the values of the function $f$ in the following way: Let $m=m_{0}+\ldots+m_{n-2}p^{n-2}+m_{n-1}p^{n-1}$ be a base-$p$ expansion for $m$, i.e., $m_{j}\in\left\{0,\ldots,p-1\right\}$, $j=0,1,\ldots,n-1$ and $m_{n-1}\neq 0$, then

$$B_{m}=\begin{cases}f(m)-f(m-m_{n-1}p^{n-1}),\ &\text{if}\ m\geq p;\\
f(m),\ &\text{if otherwise}.\par\end{cases} \tag{3.7}$$

It worth noticing also that $\chi(m,x)$ is merely a characteristic function of the ball $\mathbf{B}_{p^{-\left\lfloor\log_{p}m\right\rfloor-1}}(m)=m+p^{\left\lfloor\log_{p}m\right\rfloor-1}\mathbb{Z}_{p}$ of radius $p^{-\left\lfloor\log_{p}m\right\rfloor-1}$ centered at $m\in\mathbb{N}_{0}$:

$$\chi(m,x)=\begin{cases}1,\ &\text{if}\ x\equiv m\pmod{p^{\left\lfloor\log_{p}m\right\rfloor+1}};\\
0,\ &\text{if otherwise}\par\end{cases}=\begin{cases}1,\ &\text{if}\ x\in\mathbf{B}_{p^{-\left\lfloor\log_{p}m\right\rfloor-1}}(m);\\
0,\ &\text{if otherwise}\par\end{cases} \tag{3.8}$$

**Theorem 3.1 (Anashin-Khrennikov-Yurova, [3]).** The function $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ is 1-Lipschitz if and only if it can be represented as

$$f(x)=\sum_{m=0}^{\infty}b_{m}p^{\left\lfloor\log_{p}m\right\rfloor}\chi(m,x), \tag{3.9}$$

where $b_{m}\in\mathbb{Z}_{p}$ for $m=0,1,2,\ldots$

## 4. Main theorem

We first remind some notions and facts from the theory of automata sequences following [1].

An infinite sequence $\mathbf{a}=(a_{i})_{i=0}^{\infty}$ over a finite alphabet $\mathcal{A}$, $\#\mathcal{A}=L<\infty$, is called *$p$-automatic* if there exists a finite transducer $\mathfrak{T}=\langle\mathbb{F}_{p},\mathcal{S},\mathcal{A},S,O,s_{0}\rangle$ such that for all $n=0,1,2,\ldots$, if $\mathfrak{T}$ is feeded by the word $\chi_{k}\chi_{k-1}\cdots\chi_{0}$ which is a base-$p$ expansion of $n=\chi_{0}+\chi_{1}p+\cdots\chi_{k}p^{k}$, $\chi_{k}\neq 0$ if $n\neq 0$, then the $k$-th output symbol of $\mathfrak{T}$ is $a_{n}$; or, in other words, such that $\delta_{k}^{\mathcal{A}}(f_{\mathfrak{T}}(n))=a_{n}$ for all $n\in\mathbb{N}_{0}$, where $k=\lfloor\log_{p}n\rfloor$ and $\delta_{k}^{\mathcal{A}}(r)$ stands for the $k$-th digit in the base-$L$ expansion of $r$.

The *$p$-kernel* of the sequence $\mathbf{a}$ is the set $\ker_{p}(\mathbf{a})$ of all subsequences $(a_{jp^{m}+t})_{j=0}^{\infty}$, $m=0,1,2,\ldots$, $0\leq t<p^{m}$.

**Theorem 4.1 (Automaticity criterion, cf. [1, Theorem 6.6.2]).** Let $p\geq 2$; then the sequence $\mathbf{a}$ is $p$-automatic if and only if its $p$-kernel is finite.

Now we are able to state the main result of the paper:

**Theorem 4.2 (Automata finiteness criterion).** Given a 1-Lipschitz function $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ represented by van der Put series (3.9),

$$f(x)=\sum_{m=0}^{\infty}b_{m}p^{\left\lfloor\log_{p}m\right\rfloor}\chi(m,x),$$

the function $f$ is the automaton function of a finite automaton if and only if the following conditions hold simultaneously:

1.  all coefficients $b_{m}$, $m=0,1,2,\ldots$, constitute a finite subset $B_{f}\subset\mathbb{Q}\cap\mathbb{Z}_{p}$, and

2.  the $p$-kernel of the sequence $(b_{m})_{m=0}^{\infty}$ is finite.

**Note 4.3.** Condition (ii) of the theorem is equivalent to the condition that the sequence $(b_{m})_{m=0}^{\infty}$ is $p$-automatic, cf. Theorem 4.1.

Now we are going to present equivalent statement of Theorem 4.2, in terms of formal power series.

Given a $q$-element field $\mathbb{F}_{q}$, denote via $\mathbb{F}_{q}[[X]]$ the ring of formal power series in variable $X$ over $\mathbb{F}_{q}$:

$$\mathbb{F}_{q}[[X]]=\left\{\sum_{i=0}^{\infty}a_{i}X^{i}\colon a_{i}\in\mathbb{F}_{q}\right\};$$

denote via $\mathbb{F}_{q}((X))$ the ring of formal Laurent series over $\mathbb{F}_{q}$:

$$\mathbb{F}_{q}((X))=\left\{\sum_{i=-n_{0}}^{\infty}a_{i}X^{i}\colon n_{0}\in\mathbb{N}_{0},a_{i}\in\mathbb{F}_{q}\right\}.$$

Denote via $F_{q}(X)$ the field of (univariate) rational functions over $\mathbb{F}_{q}$:

$$\mathbb{F}_{q}(X)=\left\{\frac{u(X)}{v(X)}\colon u(X),v(X)\in\mathbb{F}_{p}[X],u(X)\neq 0\right\},$$

where $\mathbb{F}_{p}[X]$ is the ring of polynomials in variable $X$ over $\mathbb{F}_{q}$. As the field $\mathbb{F}_{q}((X))$ contains a subfield $\mathbb{F}_{q}(X)$, it is possible to define algebraicity over $\mathbb{F}_{q}(X)$: A formal Laurent series $F(X)=\sum_{i=-n_{0}}^{\infty}a_{i}X^{i}$ is *algebraic* over $\mathbb{F}_{p}(X)$ if and only if there exist $d\in\mathbb{N}$ and polynomials $u_{0}(X),\ldots,u_{d}(X)\in\mathbb{F}_{p}[X]$, not all zero, such that in the field $\mathbb{F}_{q}((X))$ the following identity holds:

$$u_{0}(X)+u_{1}(X)\cdot F(X)+\cdots+u_{d}(X)\cdot(F(X))^{d}=0.$$

Now we remind Christol’s theorem, [1, Theorem 12.2.5]:

**Theorem 4.4 (Christol).** Let $p$ be a prime, and let $\mathbf{a}=(a_{i})_{i=0}^{\infty}$ be infinite sequence over a finite non-empty alphabet $\mathcal{A}$. The sequence $\mathbf{a}$ is $p$-automatic if and only if there exists an integer $\ell\in\mathbb{N}$ and an injection $\tau:\mathcal{A}\rightarrow\mathbb{F}_{p^{\ell}}$ such that the formal power series $\sum_{i=0}^{\infty}\tau(a_{i})X^{i}$ is algebraic over $\mathbb{F}_{p^{\ell}}(X)$.

By Christol’s theorem, we now may replace condition (ii) from the statement of Theorem 4.2 by equivalent one, thus getting an equivalent finiteness criterion:

**Theorem 4.5 (Automata finiteness criterion, equivalent).** Given a 1-Lipschitz function $f\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ represented by van der Put series (3.9), the function $f$ is the automaton function of a finite automaton if and only if the following conditions hold simultaneously:

1.  all coefficients $b_{m}$, $m=0,1,2,\ldots$, constitute a finite subset $B_{f}\subset\mathbb{Q}\cap\mathbb{Z}_{p}$, and

2.  under a suitable injection $\tau\colon B_{f}\to\mathbb{F}_{p^{\ell}}$, the formal power series

    $$\sum_{m=0}^{\infty}\tau(b_{m})X^{m}$$

    over $\mathbb{F}_{p^{\ell}}$ is algebraic over $\mathbb{F}_{p^{\ell}}(X)$.

*Proof of Theorem 4.2.* Given a 1-Lipschitz function $f$, for $n\in\mathbb{N}_{0}$, $k\geq\lfloor\log_{p}n\rfloor+1$ consider functions $f_{n,k}\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$ defined as follows:

$$f_{n,k}(z)=\frac{1}{p^{k}}\left(f(n+p^{k}z)-(f(n)\bmod p^{k})\right);\ z\in\mathbb{Z}_{p}.$$

The function $f$ is an automaton function of a finite automaton if and only if in the collection $\mathcal{F}$ of functions $f_{n,k}$ ($n\in\mathbb{N}_{0}$, $k\in\mathbb{N}$, $k\geq\lfloor\log_{p}n\rfloor+1$) contains only finitely many pairwise distinct functions: Note that $f_{n,k}$ is the automaton function that corresponds to the automaton $\mathfrak{A}(s(n_{k}))=\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s(n_{k})\rangle$, where $s(n_{k})\in\mathcal{S}$ is the state the automaton $\mathfrak{A}=\mathfrak{A}_{f}=\langle\mathbb{F}_{p},\mathcal{S},\mathbb{F}_{p},S,O,s_{0}\rangle$ reaches after it has been feeded with the input word $n_{k}$ (of length $p^{k}$) that corresponds to a base-$p$ expansion of $n$ (so the word $n_{k}$ may contain some leading zeros that correspond to higher order digits of the expansion).

Note that by Theorem 3.1, $b_{n+p^{k}s}=\frac{1}{p^{k}}(f(n+p^{k}s)-f(n))=\frac{1}{p^{k}}(f(n+p^{k}s)-(f(n)\bmod p^{k}))-\frac{1}{p^{k}}(f(n)-(f(n)\bmod p^{k}))=f_{n,k}(s)-f_{n,k}(0)$ if $n\leq p^{k}-1$ and $s\in\{1,2,\ldots,p-1\}$, cf. (3.7); so the finiteness of $\mathcal{F}$ implies that in the sequence $(b_{m})_{m=0}^{\infty}$ there are only finitely many pairwise distinct terms. We proceed with this in mind.

Take $n\in\mathbb{N}_{0}$ and $k\geq\lfloor\log_{p}n\rfloor+1$. By (3.9), the value $f(n+p^{k}z)$ can be represented as $f(n+p^{k}z)=A_{n,k}(z)+B_{n,k}(z)$, where

$$\begin{align*}A_{n,k}(z)=&\sum_{m=0}^{p^{k}-1}b_{m}p^{\lfloor\log_{p}m\rfloor}\chi(m,n+p^{k}z); \tag{4.10}\\ B_{n,k}(z)=&\sum_{m=p^{k}}^{\infty}b_{m}p^{\lfloor\log_{p}m\rfloor}\chi(m,n+p^{k}z). \tag{4.11}\end{align*}$$

By (3.8), once $m\leq p^{k}-1$, the equality $\chi(m,n+p^{k}z)=0$ holds if and only if $m\not\equiv n\pmod{p^{\lfloor\log_{p}m\rfloor+1}}$; and once $m\geq p^{k}$, the equality $\chi(m,n+p^{k}z)=0$ holds if and only if $m\not\equiv n\pmod{p^{\lfloor\log_{p}m\rfloor+1}}$ (note that $\lfloor\log_{p}m\rfloor+1\geq k+1$ under conditions of the latter case); thus

$$\begin{align*}A_{n,k}(z)=&\sum_{m=0}^{p^{k}-1}b_{m}p^{\lfloor\log_{p}m\rfloor}\chi(m,n); \tag{4.12}\\ B_{n,k}(z)=&\sum_{t=1}^{\infty}b_{n+p^{k}t}p^{k+\lfloor\log_{p}t\rfloor}\chi(n+p^{k}t,n+p^{k}z)=\sum_{t=1}^{\infty}b_{n+p^{k}t}p^{k+\lfloor\log_{p}t\rfloor}\chi(t,z). \tag{4.13}\end{align*}$$

From here in particular it follows that $A_{n,k}(z)$ does not depend on $z$ and that $B_{n,k}(z)\equiv 0\pmod{p^{k}}$ for all $z\in\mathbb{Z}_{p}$; consequently,

$$f_{n,k}(z)=\frac{1}{p^{k}}\left(A_{n,k}(0)+B_{n,k}(z)-(A_{n,k}(0)\bmod p^{k})\right)=C_{n,k}+D_{n,k}(z), \tag{4.14}$$

where

$$\begin{align*}C_{n,k}=&\frac{1}{p^{k}}\left(A_{n,k}(0)-(A_{n,k}(0)\bmod p^{k})\right); \tag{4.15}\\ D_{n,k}(z)=&\sum_{t=1}^{\infty}b_{n+p^{k}t}p^{\lfloor\log_{p}t\rfloor}\chi(t,z). \tag{4.16}\end{align*}$$

Note that from (4.16) it follows that $D_{n,k}(0)=0$ (cf. (3.8)), so from (4.14) we deduce that $f_{n,k}(0)=C_{n,k}$.

Thus, we have obtained the following criterion of the finiteness of the number of distinct functions in the collection $\mathcal{F}$: There are only finite number of pairwise distinct functions $f_{n,k}\in\mathcal{F}$, $n\in\mathbb{N}_{0}$, $k\geq\lfloor\log_{p}n\rfloor+1$, if and only if the following two conditions hold simultaneously:

1.  There are only finitely many pairwise distinct constants $C_{n,k}\in\mathbb{Z}_{p}$, $n\in\mathbb{N}_{0}$, $k\geq\lfloor\log_{p}n\rfloor+1$.

2.  There are only finitely many pairwise distinct functions $D_{n,k}\colon\mathbb{Z}_{p}\rightarrow\mathbb{Z}_{p}$, $n\in\mathbb{N}_{0}$, $k\geq\lfloor\log_{p}n\rfloor+1$.

However, since representation (4.16) is a (unique) van der Put expansion of the function $D_{n,k}$, condition 2 is equivalent to the condition that in the sequence $(b_{n})_{n=0}^{\infty}$ there are only finitely many pairwise distinct subsequences $(b_{n+p^{k}t})_{t=1}^{\infty}$, where $k\geq\lfloor\log_{p}n\rfloor+1$, $n\in\mathbb{N}_{0}$. In turn, the latter condition is equivalent to the condition that there are only finitely many pairwise distinct subsequences $(b_{n+p^{k}t})_{t=0}^{\infty}$, $n\in\mathbb{N}_{0}$, $k\in\mathbb{N}$. Note that if the condition holds, there are only finitely many pairwise distinct terms $b_{m}$ in the sequence $(b_{m})_{m=0}^{\infty}$.

Consider condition 1. Note that for $k\geq\lfloor\log_{p}n\rfloor+1$ we have that

$$\sum_{m=0}^{p^{k}-1}b_{m}p^{\lfloor\log_{p}m\rfloor}\chi(m,n)=\sum_{m=0}^{p^{\lfloor\log_{p}n\rfloor+1}-1}b_{m}p^{\lfloor\log_{p}m\rfloor}\chi(m,n) \tag{4.17}$$

since $\chi(m,n)=0$ once $\lfloor\log_{p}m\rfloor>\lfloor\log_{p}n\rfloor$, cf. (3.8). Thus, $A_{n,k}(z)$ does not depend on $k$ (and on $z$ as we have already shown); so denoting the right hand side in (4.17) via $A(n)$, we have that $C_{n,k}=p^{-k}(A(n)-((A(n))\bmod p^{k}))$, cf. (4.15) and (4.12).

From here by (3.8) we get that $C_{n,k}=p^{-k}(b_{n}-(b_{n}\bmod p^{k}))$ once $n$ is such that $\lfloor\log_{p}n\rfloor=0$. Consequently, given $n\in\{0,1,\ldots,p-1\}$, the finiteness of the number of pairwise distinct $C_{n,k}$, where $k\geq\lfloor\log_{p}0\rfloor+1=1$, is equivalent to the condition that the sequence $(\delta_{i}(b_{n}))_{i=0}^{\infty}$ is eventually periodic, that is, to the condition that $b_{n}\in\mathbb{Q}\cap\mathbb{Z}_{p}$. Using this as a base for induction on $\lfloor\log_{p}n\rfloor$, assuming that all $b_{n}\in\mathbb{Q}\cap\mathbb{Z}_{p}$ for $n$ such that $\lfloor\log_{p}n\rfloor<N$, we see that, given $n$ such that $\lfloor\log_{p}n\rfloor=N$, the finiteness of the number of pairwise distinct $C_{n,k}=p^{-k}(A(n)-((A(n))\bmod p^{k}))$ for $k\geq\lfloor\log_{p}n\rfloor+1=N+1$ is equivalent to the condition that $A(n)\in\mathbb{Q}\cap\mathbb{Z}_{p}$. However, in view of (3.8) from the definition of $A(n)$ it follows that

$$A(n)=b_{n}p^{\lfloor\log_{p}n\rfloor}+\sum_{m=0}^{p^{\lfloor\log_{p}n\rfloor}-1}b_{m}p^{\lfloor\log_{p}m\rfloor}\chi(m,n).$$

The left side sum is in $\mathbb{Q}\cap\mathbb{Z}_{p}$ by induction hypothesis; so $b_{n}p^{\lfloor\log_{p}n\rfloor}\in\mathbb{Q}\cap\mathbb{Z}_{p}$ and whence $b_{n}\in\mathbb{Q}\cap\mathbb{Z}_{p}$ since $b_{n}\in\mathbb{Z}_{p}$.

We finally have prowed that conditions 1–2 hold simultaneously if and only if the following conditions hold simultaneously:

1.  All coefficients $b_{m}$, $m=0,1,2,\ldots$, constitute a non-empty finite subset (denoted as $B_{f}$) in $\mathbb{Q}\cap\mathbb{Z}_{p}$.

2.  There are only finitely many pairwise distinct subsequences $(b_{n+p^{k}t})_{t=0}^{\infty}$, $n\in\mathbb{N}_{0}$, $k\in\mathbb{N}$, $k\geq\lfloor\log_{p}n\rfloor+1$; that is, the $p$-kernel of the sequence $(b_{m})_{m=0}^{\infty}$ is finite.

This ends the proof. ∎

## 5. Discussion

In the paper, we found finiteness conditions for an automaton in terms of van der Put series of the automaton function. Any automaton function of a transducer with $p$-letter input/output alphabets can be considered as a continuous (with respect to the $p$-adic distance) map from $p$-adic integers to $p$-adic integers. The van der Put series is a standard representation for continuous $p$-adic maps. The paper discloses relations between the $p$-adic theory and the theory of automata sequences.

## References

- [1] J.-P. Allouche and J. Shallit. Automatic Sequences. Theory, Applications, Generalizations. Cambridge Univ. Press, 2003.
- [2] V. Anashin and A. Khrennikov. Applied Algebraic Dynamics, volume 49 of de Gruyter Expositions in Mathematics. Walter de Gruyter GmbH & Co., Berlin—N.Y., 2009.
- [3] V. S. Anashin, A. Yu. Khrennikov, and E. I. Yurova. Characterization of ergodicity of $p$-adic dynamical systems by using van der Put basis. Doklady Mathematics, 83(3):306–308, 2011.
- [4] W. Brauer. Automatentheorie. B. G. Teubner, Stuttgart, 1984.
- [5] R. I. Grigorchuk. Some topics in the dynamics of group actions on rooted trees. Proc. Steklov Institute of Mathematics, 273:64–175, 2011.
- [6] R. I. Grigorchuk, V. V. Nekrashevich, and V. I. Sushchanskii. Automata, dynamical systems, and groups. Proc. Steklov Institute Math., 231:128–203, 2000.
- [7] K. Hensel. Über eine neue Begründung der Theorie der algebraischen Zahlen. Jahresbericht der Deutschen Mathematiker-Vereinigung, 6(3):83–88, 1897.
- [8] A. G. Lunts. The $p$-adic apparatus in the theory of finite automata. Problemy Kibernetiki, 14:17–30, 1965. In Russian.
- [9] K. Mahler. $p$-adic numbers and their functions. Cambridge Univ. Press, 1981. (2nd edition).
- [10] J.-E. Pin. Profinite methods in automata theory. In Symposium on Theoretical Aspects of Computer Science — STACS 2009, pages 31–50, Freiburg, 2009.
- [11] W. H. Schikhof. Ultrametric calculus. Cambridge University Press, 1984.
- [12] V. S. Vladimirov and I. V. Volovich. Superanalysis 1. Differential calculus. Teoret. Mat. Fiz., 59:3–27, 1984.
- [13] V. S. Vladimirov and I. V. Volovich. Superanalysis 2. Integral calculus. Teoret. Mat. Fiz., 60:169–198, 1984.
- [14] V. S. Vladimirov, I. V. Volovich, and E. I. Zelenov. $p$-adic Analysis and Mathematical Physics. Scientific, Singapore, 1994.
- [15] I. V. Volovich. $p$-adic string. Class. Quant. Grav., 4:83–87, 1987.
- [16] J. Vuillemin. On circuits and numbers. IEEE Trans. on Computers, 43(8):868–879, 1994.
- [17] J. Vuillemin. Finite digital synchronous circuits are characterized by 2-algebraic truth tables. In Advances in computing science - ASIAN 2000, volume 1961 of Lecture Notes in Computer Science, pages 1–7, 2000.
- [18] J. Vuillemin. Digital algebra and circuits. In Verification:Theory and Practice, volume 2772 of Lecture Notes in Computer Science, pages 733–746, 2003.
