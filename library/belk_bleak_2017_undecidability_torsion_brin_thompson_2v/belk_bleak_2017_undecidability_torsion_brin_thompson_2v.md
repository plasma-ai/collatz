# Some Undecidability Results for Asynchronous Transducers and the Brin-Thompson Group $2V$

James Belk; Collin Bleak

## Abstract

Using a result of Kari and Ollinger, we prove that the torsion problem for elements of the Brin-Thompson group $2V$ is undecidable. As a result, we show that there does not exist an algorithm to determine whether an element of the rational group $\mathcal{R}$ of Grigorchuk, Nekrashevich, and Sushchanskii has finite order. A modification of the construction gives other undecidability results about the dynamics of the action of elements of $2V$ on Cantor Space. Arzhantseva, Lafont, and Minasyanin prove in 2012 that there exists a finitely presented group with solvable word problem and unsolvable torsion problem. To our knowledge, $2V$ furnishes the first concrete example of such a group, and gives an example of a direct undecidability result in the extended family of R. Thompson type groups.

## Introduction

If $G$ is a finitely presented group, the *torsion problem* for $G$ is the problem of deciding whether a given word in the generators represents an element of finite order in $G$. Like the word and conjugacy problems, the torsion problem is not solvable in general [6]. Perhaps more surprising is the fact that there exist finitely presented groups with solvable word problem and unsolvable torsion problem. This result was proven by Arzhantseva, Lafont, and Minasyanin in 2012 [4], but they did not give a specific example of such a group.

In the 1960’s, Richard J. Thompson introduced a family of three groups $F$, $T$, and $V$, which act by homeomorphisms on an interval, a circle, and a Cantor set, respectively. These groups have a remarkable array of properties: for example, $T$ and $V$ were among the first known examples of finitely presented infinite simple groups. Though Thompson and McKenzie used $F$ to construct new examples of groups with unsolvable word problem [26], the groups $F$, $T$, and $V$ themselves have solvable word problem, solvable conjugacy problem, and solvable torsion problem (see [5]).

In 2004, Matt Brin introduced a family $\{nV\}_{n=1}^\infty$ of Thompson like groups, where $1V=V$ [10]. Each group $nV$ acts by piecewise-affine homeomorphisms on the direct product of $n$ copies of the middle-thirds Cantor set. These groups are all simple [12] and finitely presented [11, 20], and indeed they have type $F_\infty$ [24, 14]. It follows from Brin’s work that they all have solvable word problems. Our first main result is the following.

**Theorem 1.1**. *For $n\geq 2$, the Brin-Thompson group $nV$ has unsolvable torsion problem.*

It is easy to show that $mV$ embeds in $nV$ for $m\leq n$, so it suffices to prove this theorem in the case where $n=2$. Our strategy is to use elements of $2V$ to simulate the operation of certain Turing machines. In 2008, Kari and Ollinger proved [21] that there does not exist an algorithm to determine whether a given complete, reversible Turing machine has uniformly periodic dynamics on its configuration space. We show that every such machine is topologically conjugate to an (effectively constructible) element of $2V$, and therefore there does not exist an algorithm to determine whether a given element of $2V$ has finite order.

Our second main result concerns the periodicity problem for asynchronous transducers. Roughly speaking, a *asynchronous transducer* is a finite-state automaton that converts an input string of arbitrary length to an output string. The transducer reads one symbol at a time, changing its internal state and outputting a finite sequence of symbols at each step. Asynchronous transducers are a natural generalization of *synchronous transducers*, which are required to output exactly one symbol for every symbol read.

Every transducer defines a *rational function*, which maps the space of infinite strings to itself. A transducer is *invertible* if this function is a homeomorphism. The group of all rational functions defined by invertible transducers is the *rational group* $\mathcal{R}$ defined by Grigorchuk, Nekrashevych, and Sushchanskii [19]. Subgroups of $\mathcal{R}$ are known as *automata groups*.

The idea of groups of homeomorphisms defined by transducers has a long history. Alěsin [2] uses such a group to provide a counterexample to the unbounded Burnside conjecture. Later, Grigorchuk uses automata groups to provide a 2-group counterexample to the Burnside conjecture [17], and to construct a group of intermediate growth, settling a well-known question of Milnor [18]. In the last decade, the work of Bartholdi, Grigorchuk, Nekrashevich, Sidki, Sǔníc, and many others have advanced the theory of automata groups considerably, and have brought these groups to bear on problems in geometric group theory, complex dynamics, and fractal geometry.

A transducer is *periodic* if some iterate of the corresponding rational function is equal to the identity. Our second main theorem is the following.

**Theorem 1.2**. *There does not exist an algorithm to determine whether a given asynchronous transducer is periodic.*

We prove this result by showing that every element of the group $2V$ is topologically conjugate to a rational function defined by a transducer. Since the torsion problem in $2V$ is undecidable, Theorem 1.2 follows.

One important problem in the theory of automata groups is the *finiteness problem*: given a finite collection of invertible transducers, is it possible to determine whether the corresponding rational homeomorphisms generate a finite group? This question was posed by Grigorchuk, Nekrashevych, and Sushchanskii in [19], and has since received significant attention in the literature. Gillibert [15] proved that it is undecidable whether the semigroup of rational functions generated by a given collection of (not necessarily invertible) transducers is finite, which our result implies as well. Akhvai, Klimann, Lombardy, Mairesse and Picantin [1], Klimann [22], and Bondarenko, Bondarenko, Sidke, and Zapata [9] have also obtained partial decidability or undecidability results in various contexts. Our result settles the question for asynchronous transducers.

**Theorem 1.3**. *The finiteness problem for groups generated by asynchronous automata is unsolvable.*

This follows immediately from Theorem 1.2, which states that no such algorithm exists for the cyclic group generated by a single asynchronous automaton. Note that the finiteness problem is still open for groups generated by synchronous automata, which includes all Grigorchuk groups, branch groups, iterated monodromy groups, and self-similar groups.

In the last section, we show how to simulate arbitrary Turing machines using elements of $2V$, and we use the construction to prove some further undecidability results for the dynamics of elements. For example, we prove that there exists an element of $f\in2V$ with an attracting fixed points such that the basin of the fixed point is a noncomputable set.

It is an open question whether the group $2V$ has a solvable conjugacy problem, and our result does not settle the issue. However, it does seem clear that the conjugacy problem in $2V$ must be considerably harder than in Thompson’s group $V$. In particular, there can be no conjugacy invariant for $2V$ that gives a complete description of the dynamics, for it is not even possible to detect whether the dynamics are periodic! This contrasts sharply with Thompson’s group $V$, in which such an invariant is easy to compute (see [5]).

Based on this result, it seems likely that the conjugacy problem in $2V$ is undecidable. If this is indeed the case, the group $2V$ may be useful for public-key cryptography [3, 23].

## Turing Machines

In this section we define Turing machines, reversible Turing machines, and complete reversible Turing machines. Our treatment here is very similar to the one in [21], which is in turn based on the treatments in [25] and [27].

For the following definition, we fix two symbols $\mathsf{L}$ (for *left*) and $\mathsf{R}$ (for *right*), representing the two types of movement instructions for a Turing machine.

**Definition 2.1**. A *Turing machine* is an ordered triple $(\mathcal{S},\mathcal{A},T)$, where

- $\mathcal{S}$ is a finite set of *states*,

- $\mathcal{A}$ is a finite alphabet of *tape symbols*, and

- $T\subseteq (\mathcal{S}\times\{\mathsf{L},\mathsf{R}\}\times \mathcal{S}) \cup (\mathcal{S}\times\mathcal{A}\times \mathcal{S}\times\mathcal{A})$ is the *transition table*.

A *tape* for a Turing machine $\mathcal{T}=(\mathcal{S},\mathcal{A},T)$ is any function $\tau\colon\mathbb{Z}\to\mathcal{A}$, i.e. any element of $\mathcal{A}^\mathbb{Z}$. A *configuration* of a Turing machine is a pair $(s,\tau)$, where $s$ is a state and $\tau$ is a tape. The set $\mathcal{S}\times\mathcal{A}^\mathbb{Z}$ of all configurations is called the *configuration space* for $\mathcal{T}$.

Each element of the transition table $T$ is called an *instruction*. There are two types of instructions:

1.  An instruction $(s,\delta,s')\in \mathcal{S}\times\{\mathsf{L},\mathsf{R}\}\times\mathcal{S}$ is called a *move instruction*, with *initial state* $s$, *direction* $\delta$, and *final state* $s'$.

2.  An instruction $(s,a,s',a')\in \mathcal{S}\times\mathcal{A}\times\mathcal{S}\times\mathcal{A}$ is called a *write instruction*, with *initial state* $s$, *read symbol* $a$, *final state* $s'$, and *write symbol* $a'$.

Together, the instructions of $T$ define a *transition relation* $\to$ on the configuration space $\mathcal{S}\times\mathcal{A}^\mathbb{Z}$.

Specifically, let $W\colon\mathcal{A}^\mathbb{Z}\times\mathcal{A}\to \mathcal{A}^\mathbb{Z}$ and $M \colon \mathcal{A}^\mathbb{Z}\times\{\mathsf{L},\mathsf{R}\}\to\mathcal{A}^\mathbb{Z}$ be the functions defined by $$W(\tau,a)(n) \;=\; \begin{cases}a& \text{if }n = 0, \\ \tau(n) & \text{if }n \ne 0,\end{cases}
\quad\text{and}\quad
M(\tau,\delta)(n) \;=\; \begin{cases}\tau(n-1) & \text{if }\delta = \mathsf{L}, \\ \tau(n+1) & \text{if }\delta = \mathsf{R},\end{cases}$$ for all $n\in\mathbb{Z}$. That is, $W$ is the function that writes a symbol on the tape at position $0$, while $M$ is the function that moves the head left or right by one step. Using these functions, we can define the transition relation $\to$ for configurations:

1.  Each move instruction $(s,\delta,s')\in T$ specifies that $$(s,\tau) \;\to\; \bigl(s',M(\tau,\delta)\bigr)$$ for every tape $\tau\in\mathcal{A}^\mathbb{Z}$.

2.  Each write instruction $(s,a,s',a')\in T$ specifies that $$(s,\tau) \;\to\; \bigl(s',W(\tau,a')\bigr)$$ for every tape $\tau\in\mathcal{A}^\mathbb{Z}$ for which $\tau(0) = a$.

This completes the definition of $\to$, as well as the all of the basic definitions for general Turing machines.

We are interested in certain kinds of Turing machines:

**Definition 2.2**. Let $\mathcal{T}=(\mathcal{S},\mathcal{A},T)$ be a Turing machine.

1.  We say that $\mathcal{T}$ is *deterministic* if for every configuration $(s,\tau)$, there is at most one configuration $(s',\tau')$ so that $(s,\tau)\to(s',\tau')$.

2.  We say that $\mathcal{T}$ is *reversible* if $\mathcal{T}$ is deterministic and for every configuration $(s',\tau')$, there is at most one configuration $(s,\tau)$ such that $(s,\tau)\to(s',\tau')$.

3.  We say that $\mathcal{T}$ is *complete* if for every configuration $(s,\tau)$, there is at least one configuration $(s',\tau')$ such that $(s,\tau)\to(s',\tau')$. (That is, $\mathcal{T}$ is complete if it has no halting configurations.)

Though we have defined these conditions using the configuration space $\mathcal{S}\times\mathcal{A}^\mathbb{Z}$, they can be checked directly from the transition table $T$ (see [21]).

**Proposition 2.3**. *If $\mathcal{T}$ is a complete, reversible Turing machine, then the transition relation $\to$ is a bijective function on the configuration space $\mathcal{S}\times\mathcal{A}^\mathbb{Z}$.*

*Proof.* It is clear that $\to$ defines an injective function. The surjectivity follows from a simple counting argument on the transitions between states (see [25]). ◻

If $\mathcal{T}$ is a complete, reversible Turing machine, the bijection $F\colon \mathcal{S}\times\mathcal{A}^\mathbb{Z}\to \mathcal{S}\times\mathcal{A}^\mathbb{Z}$ defined by the transition relation is called the *transition function* for $\mathcal{T}$. We say that $\mathcal{T}$ is *uniformly periodic* if there exists an $n\in\mathbb{N}$ such that $F^n$ is the identity function. In [21], Kari and Ollinger prove the following theorem:

**Theorem 2.4** (Kari-Ollinger). *It is undecidable whether a given complete, reversible Turing machine is uniformly periodic.*

We shall use this theorem to prove the undecidability of the torsion problem for elements of $2V$.

## The Group $2V$

In this section we define the Brin-Thompson group $2V$ and establish conventions for describing its elements. Because we wish to view the Cantor set as the infinite product space $\{0,1\}^\infty$, our notation and terminology is slightly different from that of [10].

Let $C$ be the Cantor set, which we identify with the infinite product space $\{0,1\}^\infty$, and let $\{0,1\}^*$ denote the set of all finite sequences of $0$’s and $1$’s. Given a finite sequence $\alpha\in\{0,1\}^*$, the corresponding *dyadic interval* in $C$ is the set $$I(\alpha) \;=\; \bigl\{ \alpha\omega \;\bigr|\; \omega\in \{0,1\}^\infty \bigr\}.$$ where $\alpha\omega$ denotes the concatenation of the finite sequence $\alpha$ with the infinite sequence $\omega$. Note that the Cantor set $C$ is itself a dyadic interval, namely the interval $I(-)$ corresponding to the empty sequence. A *dyadic subdivision* of the Cantor set $C$ is any partition of $C$ into finitely many dyadic intervals.

Let $C^2$ denote the Cartesian product $C\times C$. A *dyadic rectangle* in $C^2$ is any set of the form $R(\alpha,\beta) = I(\alpha)\times I(\beta)$, where $I(\alpha)$ and $I(\beta)$ are dyadic intervals. A *dyadic subdivision* of $C^2$ is any partition of $C^2$ into finitely many dyadic rectangles. As discussed in [10], every dyadic subdivision of $C^2$ has an associated *pattern*, which is a subdivision of the unit square into rectangles. For example, Figure 1(a) shows a dyadic subdivision of $C^2$ and the corresponding pattern.

**Figure 1:** (a) A dyadic subdivision of $C^2$, and the corresponding pattern in the unit square. (b) A numbered pattern pair for an element of $2V$.

If $R(\alpha,\beta)$ and $R(\gamma,\delta)$ are dyadic rectangles, the *prefix replacement function* $f\colon R(\alpha,\beta) \to R(\gamma,\delta)$ is the function defined by $$f(\alpha\psi,\beta\omega) \;=\; (\gamma\psi,\delta\omega),$$ for all $\psi,\omega \in\{0,1\}^\infty$. Note that this is a bijection between $R(\alpha,\beta)$ and $R(\gamma,\delta)$.

**Definition 3.1**. The *Brin-Thompson group $\boldsymbol{2V}$* is the group of all homeomorphisms $f\colon C^2\to C^2$ with the following property: there exists a dyadic subdivision $\mathcal{D}$ of $C^2$ such that $f$ acts as a prefix replacement on each dyadic rectangle of $\mathcal{D}$.

Note that the images $\{f(R) \mid R\in\mathcal{D}\}$ of the rectangles of the dyadic subdivision $\mathcal{D}$ are again a dyadic subdivision of $C^2$. Since there is only one prefix replacement mapping any dyadic rectangle to any other, an element of $2V$ is entirely determined by a pair of dyadic subdivisions, together with a one-to-one correspondence between the rectangles. This lets us represent any element $f\in 2V$ by a pair of numbered patterns, as shown in Figure 1(b).

Note that the numbered pattern pair for an element $f\in 2V$ is not unique. In particular, given any numbered pattern pair for $f$, we can horizontally or vertically bisect a corresponding pair of rectangles in the domain and range to obtain another numbered pattern pair for $f$.

Nonetheless, it is possible to compute effectively using numbered pattern pairs. In [10], Brin describes an effective procedure to compute a numbered pattern pair for a composition $fg$ of two elements of $2V$, given a numbered pattern pair for each element. Note that we can also effectively find a numbered pattern pair for the inverse of an element, simply by switching the numbered patterns for the domain and range.

**Proposition 3.2**. *Given numbered pattern pairs for two elements of $2V$, there is an effective procedure to determine whether the two elements are equal.*

*Proof.* Let $f$ and $g$ be the two elements. Using Brin’s procedure, we can find a numbered pattern pair for $f^{-1} g$. Then $f=g$ if and only if $f^{-1}g$ is the identity element, which occurs if and only if the numbered domain and range patterns for $f^{-1} g$ are identical. ◻

It is shown in [11] that the group $2V$ is finitely presented, with $8$ generators and $70$ relations. The following proposition is implicit in [10] and [11].

**Proposition 3.3**. *The word problem is solvable in $2V$.*

*Proof.* Given any two words, we can use Brin’s procedure to construct numbered pattern pairs for the corresponding elements. By Proposition 3.2, we can use these to determine whether the elements are equal. ◻

We will also need the following result.

**Proposition 3.4**. *Given a numbered pattern pair for an element $f\in 2V$, there is an effective procedure to find a word for $f$.*

*Proof.* Given a word $w$, we can determine whether $w$ represents $f$ by computing a numbered pattern pair for $w$, and then comparing with $f$ using Proposition 3.2. Therefore, we need only search through all possible words $w$ until we find one that agrees with $f$. ◻

See [13] for explicit bounds relating the word lengths of elements to the number of rectangles in a numbered pattern pair.

## Turing Machines in $2V$

The goal of this section is to prove Theorem 1.1. That is, we wish to encode any complete, reversible Turing machine as an element of $2V$, in such a way that the Turing machine is uniformly periodic if and only if the element has finite order.

Let $\mathcal{T}= (\mathcal{S},\mathcal{A},T)$ be a complete, reversible Turing machine. Let $\{s_1,\ldots,s_m\}$ denote the states of $\mathcal{T}$, and let $\{I(\sigma_1),\ldots,I(\sigma_m)\}$ be a corresponding dyadic subdivision of $C$, where $\sigma_1,\ldots,\sigma_m\in\{0,1\}^*$. Similarly let $\{a_1,\ldots,a_n\}$ denote the tape symbols for $\mathcal{T}$, and let $\{I(\alpha_1),\ldots,I(\alpha_n)\}$ be a corresponding dyadic subdivision of $C$, where $\alpha_1,\ldots,\alpha_n\in\{0,1\}^*$.

Given any infinite sequence $\omega\in\mathcal{A}^\infty$ of symbols, we can encode it to obtain an infinite sequence $\epsilon(\omega) \in \{0,1\}^\infty$ of $0$’s and $1$’s as follows: $$\epsilon(a_{i_1},a_{i_2},a_{i_3},\ldots) \;=\; \alpha_{i_1}\alpha_{i_2}\alpha_{i_3} \cdots,$$ That is, $\epsilon(\omega)$ is the infinite concatenation of the corresponding sequence of $\alpha$’s.

**Proposition 4.1**. *The function $\epsilon\colon \mathcal{A}^\infty\to\{0,1\}^\infty$ defined above is a bijection.*

*Proof.* Let $\psi_0\in \{0,1\}^\infty$. Since $\{I(\alpha_1),\ldots,I(\alpha_n)\}$ is a dyadic subdivision of $C$, there exists a unique $i_1\in\{1,\ldots,n\}$ so that $\alpha_{i_1}$ is a prefix of $\psi_0$. Then $\psi_0 = \alpha_{i_1}\psi_1$ for some $\psi_1\in\{0,1\}^\infty$. Then $\psi_1$ itself has some uniquely determined $\alpha_{i_2}$ as a prefix, and hence $\psi_1=\alpha_{i_2}\psi_2$ for some $\psi_2\in\{0,1\}^\infty$. Continuing in this way, we can express $\psi_0$ uniquely as an infinite concatenation $\alpha_{i_1}\alpha_{i_2}\alpha_{i_3} \cdots$. Then $$\epsilon^{-1}(\psi_0) \;=\; (a_{i_1},a_{i_2},a_{i_3},\ldots),$$ which proves that $\epsilon$ is invertible. ◻

Now let $\Phi\colon \mathcal{S}\times\mathcal{A}^\mathbb{Z}\to C^2$ be the *configuration encoding* defined by $$\Phi(s_i,\tau) \;=\; \bigl(\,\sigma_i\,\epsilon(\tau_L),\;\epsilon(\tau_R)\,\bigr)$$ for every configuration $(s_i,\tau)$, where $$\tau_L = \bigl(\tau(-1),\tau(-2),\tau(-3),\ldots\bigr)
\qquad\text{and}\qquad
\tau_R = \bigl(\tau(0),\tau(1),\tau(2),\ldots\bigr).$$ That is, the first component of $\Phi(s_i,\tau)$ encodes the state $s_i$ as well as the left half of the tape $\tau$, while the second component of $\Phi(s_i,\tau)$ encodes the right half of the tape $\tau$. Clearly $\Phi$ is a bijection from the configuration space $\mathcal{S}\times\mathcal{A}^\mathbb{Z}$ to $C^2$.

**Theorem 4.2**. *Let $F\colon \mathcal{S}\times\mathcal{A}^\mathbb{Z}\to\mathcal{S}\times\mathcal{A}^\mathbb{Z}$ be the transition function for $\mathcal{T}$. Then $f_{\scriptscriptstyle\mathcal{T}}= \Phi\circ F\circ\Phi^{-1}$ is an element of $2V$.*

*Proof.* Since $\mathcal{T}$ is complete and reversible, we know that $F$ is bijective, and therefore $f_{\scriptscriptstyle\mathcal{T}}$ is bijective as well. To show that $f_{\scriptscriptstyle\mathcal{T}}\in 2V$, we need only demonstrate a dyadic subdivision $\mathcal{D}$ of $C^2$ such that $f_{\scriptscriptstyle\mathcal{T}}$ acts by a prefix replacement on each rectangle of the subdivision.

The subdivision $\mathcal{D}$ consists of the following dyadic rectangles:

1.  For each state $s_i$ that is the initial state of a left move instruction, $\mathcal{D}$ includes the rectangles $\bigl\{R(\sigma_i\alpha_k,-)\bigr\}_{k=1}^n$

2.  For each state $s_i$ that is the initial state of a right move instruction, $\mathcal{D}$ includes the rectangles $\bigl\{R(\sigma_i,\alpha_k)\bigr\}_{k=1}^n$.

3.  For each state $s_i$ that is the initial state of write instructions, $\mathcal{D}$ includes the rectangles $\bigl\{R(\sigma_i,\alpha_k)\bigr\}_{k=1}^n$.

Note that, in each of the three cases, the given rectangles are a subdivision of $R(\sigma_i,-)$. It follows that $\mathcal{D}$ is a dyadic subdivision of $C^2$. Moreover, it is easy to check that $f_{\scriptscriptstyle\mathcal{T}}$ has the right form on each rectangle of $\mathcal{D}$. In particular:

1.  For a left move instruction $(s_i,\mathsf{L},s_j)$, the formula for $f_{\scriptscriptstyle\mathcal{T}}$ on each rectangle $R(\sigma_i\alpha_k,-)$ is $$f_{\scriptscriptstyle\mathcal{T}}(\sigma_i\alpha_k\psi,\omega) \;=\; (\sigma_j\psi,\alpha_k\omega)$$ for all $\psi,\omega\in \{0,1\}^\infty$. That is, $f_{\scriptscriptstyle\mathcal{T}}$ maps each $R(\sigma_i\alpha_k,-)$ to $R(\sigma_j,\alpha_k)$.

2.  For a right move instruction $(s_i,\mathsf{R},s_j)$, the formula for $f_{\scriptscriptstyle\mathcal{T}}$ on each rectangle $R(\sigma_i,\alpha_k)$ is $$f_{\scriptscriptstyle\mathcal{T}}(\sigma_i\psi,\alpha_k\omega) \;=\; (\sigma_j\alpha_k\psi,\omega)$$ for all $\psi,\omega\in \{0,1\}^\infty$. That is, $f_{\scriptscriptstyle\mathcal{T}}$ maps each $R(\sigma_i,\alpha_k)$ to $R(\sigma_j\alpha_k,-)$.

3.  For a write instruction $(s_i,a_j,s_k,a_\ell)$, the formula for $f_{\scriptscriptstyle\mathcal{T}}$ on the rectangle $R(\sigma_i,\alpha_k)$ is $$f_{\scriptscriptstyle\mathcal{T}}(\sigma_i\psi,\alpha_k\omega) \;=\; (\sigma_j\psi,\alpha_\ell \omega)$$ for all $\psi,\omega\in \{0,1\}^\infty$. That is, $f_{\scriptscriptstyle\mathcal{T}}$ maps each $R(\sigma_i,\alpha_k)$ to $R(\sigma_j,\alpha_\ell)$.

We conclude that $f_{\scriptscriptstyle\mathcal{T}}\in 2V$. ◻

**Proposition 4.3**. *Given a complete, reversible Turing machine $\mathcal{T}= (\mathcal{S},\mathcal{A},T)$, there exists an effective procedure for choosing an element $f_{\scriptscriptstyle\mathcal{T}}$ as defined above, and expressing it as a word in the generators of $2V$.*

*Proof.* Note first that it is easy to choose the dyadic subdivisions $\{I(\sigma_1),\ldots,I(\sigma_m)\}$ and $\{I(\alpha_1),\ldots,I(\alpha_n)\}$. For example, $(\sigma_1,\ldots,\sigma_m)$ could be the $m$’th term of the sequence $$(-),\quad (0,1),\quad (0,10,11),\quad (0,10,110,111),\quad (0,10,110,1110,1111),\quad \ldots,$$ and $(\alpha_1,\ldots,\alpha_n)$ could be the $n$’th term of this sequence.

Once the subdivisions are chosen, we can use the formulas given in the proof of Theorem 4.2 to construct a numbered pattern pair for the element $f_{\scriptscriptstyle\mathcal{T}}$. Finally, we can use Proposition 3.4 to compute a word for $f_{\scriptscriptstyle\mathcal{T}}$. ◻

**Proposition 4.4**. *The element $f_{\scriptscriptstyle\mathcal{T}}$ has finite order if and only if $\mathcal{T}$ is uniformly periodic.*

*Proof.* Since $f_{\scriptscriptstyle\mathcal{T}}= \Phi\circ F\circ\Phi^{-1}$, it follows that $(f_{\scriptscriptstyle\mathcal{T}})^p = \Phi\circ F^p\circ\Phi^{-1}$ for each $p$, so $(f_{\scriptscriptstyle\mathcal{T}})^p$ is the identity if and only if $F^p$ is the identity function. ◻

This completes the proof of Theorem 1.1. Combining this with the result of Kari and Ollinger (Theorem 2.4 above), we conclude that the torsion problem in $2V$ is undecidable. The following theorem may shed some light on the nature of this result:

**Theorem 4.5**. *For each $n\in\mathbb{N}$, let $\Omega(n)$ be the maximum possible order of a torsion element of $2V$ having at most $n$ rectangles in its numbered pattern pair. Then $\Omega$ is not bounded above by any computable function $\mathbb{N}\to\mathbb{N}$.*

*Proof.* Suppose to the contrary that $\Omega$ were bounded above by a computable function $\gamma\colon\mathbb{N}\to\mathbb{N}$. Then, given any element $f\in 2V$ with $n$ rectangles in its numbered pattern pair, it would be a simple matter to determine whether $f$ has finite order. Specifically, we could first compute $\gamma(n)$, and then compute the powers $f,f^2,f^3,\ldots,f^{\gamma(n)}$, and finally check to see if any of these is the identity. Since the torsion problem in $2V$ is undecidable, it follows that no such function $\gamma$ exists. ◻

Thus the function $\Omega(n)$ must grow very quickly, e.g. on the order of the busy beaver function (see [29]).

We end this section with an example that illustrates the construction of $f_{\scriptscriptstyle\mathcal{T}}$.

**Example 4.6**. Consider the Turing machine $\mathcal{T}$ with four states $\{s_1,s_2,s_3,s_4\}$ and three symbols $\{a_1,a_2,a_3\}$, which obeys the following rules:

1.  From state $s_1$, move the head right and go to state $s_2$.

2.  From state $s_2$, read the input symbol $\tau(0)$:

    1.  If $\tau(0) = a_1$, then write $a_1$ and go back to state $s_1$.

    2.  If $\tau(0) = a_2$, then write $a_3$ and go back to state $s_1$.

    3.  If $\tau(0) = a_3$, then write $a_2$ and go to state $s_3$.

3.  From state $s_3$, move the head left and go to state $s_4$.

4.  From state $s_4$, read the input symbol $\tau(0)$:

    1.  If $\tau(0) = a_1$, then write $a_1$ and go back to state $s_3$.

    2.  If $\tau(0) = a_2$, then write $a_2$ and go to state $s_1$.

    3.  If $\tau(0) = a_3$, then write $a_3$ and go back to state $s_3$.

That is, the transition table for $\mathcal{T}$ is the set $$\begin{multline*}
\qquad \{(s_1,\mathsf{R},s_2),(s_2,a_1,s_1,a_1),(s_2,a_2,s_1,a_3),
(s_2,a_3,s_3,a_2), \\
(s_3,\mathsf{L},s_4),(s_4,a_1,s_3,a_1),(s_4,a_2,s_1,a_2),
(s_4,a_3,s_3,a_3)\}\qquad
\end{multline*}$$ It is easy to check that $\mathcal{T}$ is complete and reversible.

**Figure 2:** The element of $2V$ corresponding to the Turing machine in Example 4.6. The four main vertical rectangles correspond to the four states $\{s_1,s_2,s_3,s_4\}$.

 To make a corresponding element of $2V$, let $(\sigma_1,\sigma_2,\sigma_3,\sigma_4)=(00,01,10,11)$, and let $(\alpha_1,\alpha_2,\alpha_3)=(0,10,11)$. Then the resulting element $f_{\scriptscriptstyle\mathcal{T}}\in 2V$ is shown in Figure 2.

## Transducers

In this section we show that it is undecidable whether the rational function defined by a given asynchronous transducer has finite order (Theorem 1.2). This settles the finiteness problem for asynchronous automata groups (Theorem 1.3).

We begin by briefly reviewing the relevant facts about transducers. See [16] for a thorough introduction to transducers, and [19] for a discussion of transducers in the context of group theory.

**Definition 5.1**. An asynchronous *transducer* is an ordered quadruple $(\mathcal{A},\mathcal{S},s_0,\tau)$, where

- $\mathcal{A}$ is a finite alphabet,

- $\mathcal{S}$ is a finite set of states,

- $s_0 \in \mathcal{S}$ is the *initial state*, and

- $\tau\colon \mathcal{S}\times \mathcal{A}\to \mathcal{S}\times \mathcal{A}^*$ is the *transition function*, where $\mathcal{A}^*$ denotes the set of all finite strings over $\mathcal{A}$.

Given a transducer $(\mathcal{A},\mathcal{S},s_0,\tau)$ and an infinite *input string* $\alpha_1\alpha_2\alpha_3\cdots\in\mathcal{A}^\infty$, the corresponding *state sequence* $\{s_i\}$ and *output sequence* $\{\beta_i\}$ are defined recursively by $$(s_i,\beta_i) \;=\; \tau(s_{i-1},\alpha_i).$$ The concatenation $\beta_1\beta_2\cdots$ of the output sequence is called the *output string*. This string is usually infinite, but will be finite if only finitely many $\beta_i$’s are nonempty.

We say that the transducer is *nondegenerate* if every infinite input string results in an infinite output string. In this case, the function $f\colon \mathcal{A}^\infty \to \mathcal{A}^\infty$ mapping each input string to the corresponding output string is called the *rational function* defined by the given transducer. Rational functions are always continuous, and any invertible rational function is a homeomorphism.

For a given finite alphabet $\mathcal{A}$, the *rational group* $\mathcal{R}$ is the group consisting of all invertible rational homeomorphisms of $\mathcal{A}^\infty$. It is proven in [19] that $\mathcal{R}$ forms a group, and that the isomorphism type of $\mathcal{R}$ does not depend on the size of $\mathcal{A}$, as long as $\mathcal{A}$ has at least two letters.

Our goal in this section is to prove the following theorem.

**Theorem 5.2**. *The rational group $\mathcal{R}$ has a subgroup isomorphic to $2V$.*

Since $2V$ has unsolvable torsion problem, Theorems 1.2 and 1.3 will follow immediately.

We begin with the following proposition, which will help us to combine rational functions together.

**Proposition 5.3**. *Let $\mathcal{A}$ be a finite alphabet, let $\{\alpha_1,\ldots,\alpha_n\}$ be a complete prefix code over $\mathcal{A}$, and let $f_1,\ldots,f_n\colon \mathcal{A}^*\to\mathcal{A}^*$ be rational functions. Define a function $f\colon\mathcal{A}^*\to\mathcal{A}^*$ by $$f(\alpha_i\omega) = f_i(\omega)$$ for all $i\in\{1,\ldots,n\}$ and $\omega\in\mathcal{A}^*$. Then $f$ is a rational function.*

*Proof.* Let $\{\beta_1,\ldots,\beta_m\}$ be the set of all proper prefixes of strings in $\{\alpha_1,\ldots,\alpha_n\}$, where $\beta_1$ is the empty string. For each $i\in\{1,\ldots,n\}$, let $(\mathcal{A},\mathcal{S}_i,s_{0i},\tau_i)$ be a transducer for $f_i$. Define a transducer $(\mathcal{A},\mathcal{S},s_0,\tau)$ as follows:

- The state set $\mathcal{S}$ is the disjoint union $\{\beta_1,\ldots,\beta_m\} \uplus \mathcal{S}_1 \uplus \cdots \uplus \mathcal{S}_n$.

- The initial state $s_0$ is the empty string $\beta_1$.

- The transition function $\tau\colon \mathcal{S}\times \mathcal{A}\to \mathcal{S}$ is defined by $$\tau(s,a) \;=\;
  \begin{cases}
  (\beta_j,-) & \text{if }s= \beta_i\text{ and }\beta_ia=\beta_j, \\
  (s_{0j},-) & \text{if }s= \beta_i\text{ and }\beta_ia=\alpha_j, \\
  \tau_i(s,a) & \text{if }s\in\mathcal{S}_i.
  \end{cases}$$

It is easy to check that the the rational function defined by this transducer is the desired function $f$. ◻

Now consider the four-element alphabet $\mathcal{A}=\{00,01,10,11\}$. Let $\pi\colon \mathcal{A}^\infty \to C^2$ be the function defined by $$\pi(\epsilon_1\delta_1,\epsilon_2\delta_2,\epsilon_3\delta_3,\ldots) \;=\; (\epsilon_1\epsilon_2\epsilon_3\cdots,\delta_1\delta_2\delta_3\cdots).$$ Given any function $f\colon C^2\to C^2$, let $f^\pi = \pi^{-1}\circ f\circ \pi$ denote the corresponding function $\mathcal{A}^\infty \to \mathcal{A}^\infty$. We shall prove that the mapping $f\mapsto f^{\pi}$ defines a monomorphism from $2V$ to $\mathcal{R}$.

**Proposition 5.4**. *Let $\alpha,\beta\in \{0,1\}^*$, and let $\mu_{\alpha,\beta}\colon C^2\to C^2$ be the function $$\mu_{\alpha,\beta}(\psi,\omega) \;=\; (\alpha\psi,\beta\omega).$$ Then $\mu_{\alpha,\beta}^\pi$ is a rational function.*

*Proof.* Suppose that $\alpha \in \{0,1\}$ has length $m$ and $\beta$ has length $n$. Consider the transducer $(\mathcal{A},\mathcal{S},s_0,\tau)$ defined as follows:

- The alphabet $\mathcal{A}$ is $\{00,01,10,11\}$.

- The state set $\mathcal{S}$ is $\{0,1\}^m\times \{0,1\}^n$.

- The initial state $s_0$ is $(\alpha,\beta)$.

- The transition function $\tau\colon \mathcal{S}\times \mathcal{A}\to \mathcal{S}\times \mathcal{A}^*$ is defined by $$\tau\bigl((\delta_1\cdots\delta_m,\epsilon_1\cdots\epsilon_n),\delta_{m+1}\epsilon_{n+1}\bigr) = \bigl((\delta_2\cdots\delta_{m+1},\epsilon_2\cdots\epsilon_{n+1}),\delta_1\epsilon_1\bigr).$$

It is easy to check that the rational function defined by this transducer is $\mu_{\alpha,\beta}^\pi$. ◻

**Proposition 5.5**. *If $f\in 2V$, then $f^\pi$ is a rational function.*

*Proof.* Let $\{R(\alpha_1,\beta_1),\ldots,R(\alpha_n,\beta_n)\}$ be a dyadic partition of $C^2$ so that $f$ is linear on each $R(\alpha_i,\beta_i)$. By subdividing if necessary, we may assume that all of the strings $\alpha_1,\ldots,\alpha_n$ and $\beta_1,\ldots,\beta_n$ have the same length. Let $R(\gamma_i,\delta_i) = f\bigl(R(\alpha_i,\beta_i)\bigr)$ for each $i$, and let $\epsilon_i$ be the common initial prefix of $\pi\bigl(R(\alpha_i,\beta_i)\bigr)$. Then $f^\pi$ is given by the formula $$f^\pi(\epsilon_i\omega) \;=\; \mu_{\gamma_i,\delta_i}^\pi(\omega)$$ for each $i\in\{1,\ldots,n\}$ and each $\omega\in\{00,01,10,11\}^*$. By Proposition 5.4, each of the functions $\mu_{\gamma_i,\delta_i}^\pi$ is rational. By Proposition 5.3, it follows that $f^\pi$ is rational as well. ◻

This completes the proof of Theorem 5.2, and hence Theorems 1.2 and 1.3.

## Allowing Halting

In this section, we briefly discuss how to simulate incomplete Turing machines using elements of $2V$, and we sketch the proofs of some further undecidability results. Similar results for general piecewise-affine functions can be found in [8].

**Definition 6.1**. Let $\mathcal{T}$ be a reversible Turing machine, and let $(s,\tau)$ be a configuration for $\mathcal{T}$.

1.  We say that $(s,\tau)$ is a *halting configuration* if there does not exist any configuration $(s',\tau')$ such that $(s,\tau) \to (s',\tau')$.

2.  We say that $(s,\tau)$ is an *inverse halting configuration* if there does not exist any configuration $(s',\tau')$ such that $(s',\tau') \to (s,\tau)$.

A Turing machine that reaches a halting configuration is said to *halt*.

If $\mathcal{T}$ is incomplete, then the transition function $F\colon \mathcal{S}\times\mathcal{A}^\mathbb{Z}\to \mathcal{S}\times\mathcal{A}^\mathbb{Z}$ on the configuration space is only partially defined, and is injective but not surjective. Specifically, if $\mathcal{H}$ is the set of halting configurations and $\overline{\mathcal{H}}\rule{0pt}{0pt}$ is the set of inverse halting configurations, then $F$ restricts to a bijection $\mathcal{H}^c \to \overline{\mathcal{H}}\rule{0pt}{0pt}^c$, where $\mathcal{H}^c$ and $\overline{\mathcal{H}}\rule{0pt}{0pt}^c$ denote the complements of $\mathcal{H}$ and $\overline{\mathcal{H}}\rule{0pt}{0pt}$ in the configuration space.

Our construction of the corresponding element $f_{\scriptscriptstyle\mathcal{T}}\in 2V$ is only a slight modification of the construction from Section 4. To start, we subdivide $C^2$ into three dyadic rectangles $$R_\zeta = R(0,0),\qquad R_\mathcal{T}= R(-,1),\qquad R_\eta = R(1,0),$$ We will use $R_\eta$ and $R_\zeta$ for halting and inverse halting, respectively, while $R_\mathcal{T}$ will be used for configurations of the Turing machine.

Now, let $\{s_1,\ldots,s_m\}$ denote the states of $\mathcal{T}$, and let $\{I(\sigma_1),\ldots,I(\sigma_m)\}$ be a corresponding subdivision of $C$, where $\sigma_1,\ldots,\sigma_m\in\{0,1\}^*$. Similarly, let $\{a_1,\ldots,a_n\}$ denote the tape symbols for $\mathcal{T}$, and let $\{I(\alpha_1),\ldots,I(\alpha_n)\}$ be a corresponding a dyadic subdivision of $C$, where $\alpha_1,\ldots,\alpha_n\in\{0,1\}^*$

Let $\epsilon\colon \mathcal{A}^\infty\to \{0,1\}^\infty$ be encoding function derived from $(\alpha_1,\ldots,\alpha_n)$, and let $\Phi\colon \mathcal{S}\times\mathcal{A}^\mathbb{Z}\to C^2$ be the configuration encoding defined by $$\Phi(s_i,\tau) \;=\; \bigl(\,\sigma_i\,\epsilon(\tau_L),\;1\,\epsilon(\tau_R)\,\bigr)$$ Note that $\Phi$ is no longer surjective—its image is the rectangle $R_\mathcal{T}$. Moreover, note that $\Phi(\mathcal{H})$ and $\Phi(\overline{\mathcal{H}}\rule{0pt}{0pt})$ are each the union of finitely many dyadic rectangles.

Let $f_{\scriptscriptstyle\mathcal{T}}$ be any element of $2V$ that satisfies the following conditions:

1.  $f_{\scriptscriptstyle\mathcal{T}}$ agrees with $\Phi\circ F\circ \Phi^{-1}$ on $\Phi(\mathcal{H}^c)$.

2.  $f_{\scriptscriptstyle\mathcal{T}}$ maps $R_\zeta$ bijectively onto $R_\zeta \cup \Phi(\overline{\mathcal{H}}\rule{0pt}{0pt})$.

3.  $f_{\scriptscriptstyle\mathcal{T}}$ maps $\Phi(\mathcal{H})\cup R_\eta$ bijectively onto $R_\eta$.

Such an element can be constructed effectively. For example, to construct the portion of $f_{\scriptscriptstyle\mathcal{T}}$ on $R_\zeta$, we need only enumerate the dyadic rectangles $R_1,\ldots,R_k$ of $\Phi(\overline{\mathcal{H}}\rule{0pt}{0pt})$, then choose a dyadic subdivision $\mathcal{D}$ of $R_\zeta$ into $k+1$ rectangles, and finally choose a one-to-one correspondence between the rectangles of $\mathcal{D}$ and $\{R_1,\ldots,R_k,R_\zeta\}$.

The element $f_{\scriptscriptstyle\mathcal{T}}$ constructed above simulates the Turing machine $\mathcal{T}$, in the sense that the following diagram commutes: $$\xymatrix@R=0.4in@C=0.2in@M=0.5em{
    \mathcal{H}^c\ar[r]^F\ar[d]_\Phi & \overline{\mathcal{H}}\rule{0pt}{0pt}^c\ar[d]^\Phi \\
    \Phi(\mathcal{H}^c) \ar[r]_{f_{\scriptscriptstyle\mathcal{T}}} & \Phi(\overline{\mathcal{H}}\rule{0pt}{0pt}^c)
    }$$ Whenever a configuration halts, $f_{\scriptscriptstyle\mathcal{T}}$ maps the corresponding point to $R_\eta$. Similarly, $f_{\scriptscriptstyle\mathcal{T}}$ maps points from $R_\zeta$ onto inverse halting configurations to “fill in” the bijection.

**Example 6.2**. Consider the incomplete Turing machine $\mathcal{T}$ with two states $\{s_1,s_2\}$ and two symbols $\{a_1,a_2\}$, which obeys the following rules:

1.  From state $s_1$, move the head right and go to state $s_2$.

2.  From state $s_2$, read the input symbol $\tau(0)$:

    1.  If $\tau(0) = a_1$, then write $a_2$ and go back to state $s_1$.

    2.  If $\tau(0) = a_2$, then halt.

That is, the transition table for $\mathcal{T}$ is the set $$\{(s_1,\mathsf{R},s_2),(s_2,a_1,s_1,a_2)\}$$ It is easy to check that $\mathcal{T}$ is reversible. The halting configurations for $\mathcal{T}$ are $$\mathcal{H}= \{ (s_2,\tau) \mid \tau\in\mathcal{A}^\mathbb{Z}\text{ and }\tau(0) = a_2 \},$$ and the inverse halting configurations are $$\overline{\mathcal{H}}\rule{0pt}{0pt}= \{ (s_1,\tau) \mid \tau\in\mathcal{A}^\mathbb{Z}\text{ and }\tau(0) = a_1 \}.$$ To make a corresponding element of $2V$, let $(\sigma_1,\sigma_2)=(0,1)$ and $(\alpha_1,\alpha_2)=(0,1)$. Then one possible choice for $f_{\scriptscriptstyle\mathcal{T}}$ is shown in Figure 3.

**Figure 3:** The element of $2V$ corresponding to the Turing machine in Example 6.2. The subrectangles $R_\zeta$ and $R_\eta$ are shown in gray, while $R_\mathcal{T}$ is shown in white.

For our purposes, incomplete Turing machines are useful primarily because of their relation to the halting problem. Before we can discuss this, we must restrict ourselves to a class of configurations that can be specified with a finite amount of information. First, we fix a *blank symbol* $a_1$ from $\mathcal{A}$, and we define a configuration $(s_i,\tau)$ to be *finite* if the tape $\tau$ has the blank symbol in all but finitely many locations. Then any finite configuration $(s_i,\tau)$ can be specified using only the state $s_i$ and some finite subsequence $\bigl(\tau(-n),\ldots,\tau(n)\bigr)$ of the tape whose complement consists entirely of blank symbols.

**Theorem 6.3**. *Any Turing machine can be effectively simulated by a reversible Turing machine.*

*Proof.* This was proven in [7] for a $3$-tape reversible Turing machine, and improved to a 1-tape, 2-symbol machine in [28]. ◻

**Corollary 6.4**. *It is not decidable, given a reversible Turing machine and a finite starting configuration, whether the machine will halt.*

*Proof.* This follows immediately from Theorem 6.3 and Turing’s Theorem on the unsolvability of the halting problem for general Turing machines. ◻

We wish to interpret this result in the context of $2V$. We begin by defining points in $C^2$ that correspond to finite configurations.

**Definition 6.5**. A point $(\psi,\omega)\in C^2$ is *dyadic* if $\psi$ and $\omega$ have only finitely many $1$’s.

Note that a dyadic point in $C^2$ can be specified with a finite amount of information, namely the initial nonzero subsequences of $\psi$ and $\omega$. Assuming the sequence $\alpha_1$ corresponding to the blank symbol $a_1$ is a string of finitely many $0$’s, the dyadic points in $R_\mathcal{T}$ are precisely the points that correspond to finite configurations of $\mathcal{T}$.

**Theorem 6.6**. *It is not decidable, given an element $f\in 2V$, a dyadic point $p\in C^2$, and a dyadic rectangle $R\subseteq C^2$, whether the orbit of $p$ under $f$ contains a point in $R$.*

*Proof.* Let $\mathcal{T}$ be a reversible Turing machine, let $(s_i,\tau)$ be a starting configuration for $\mathcal{T}$, and let $f_{\scriptscriptstyle\mathcal{T}}$ be the element constructed above. Then $\mathcal{T}$ eventually halts starting at $(s_i,\tau)$ if and only if the point $\Phi(s_i,\tau)$ eventually maps into the rectangle $R_\eta$ under $f_{\scriptscriptstyle\mathcal{T}}$. By Theorem 6.4, we cannot decide whether $\mathcal{T}$ will halt, so the given problem must be undecidable as well. ◻

**Theorem 6.7**. *It is not decidable, given an element $f\in 2V$ and two dyadic points $p,q\in C^2$, whether the orbit of $p$ under $f$ converges to $q$.*

*Proof.* Let $\mathcal{T}$ be a reversible Turing machine, and let $(s_i,\tau)$ be a starting configuration for $\mathcal{T}$. Let $f_{\scriptscriptstyle\mathcal{T}}$ be the element constructed above, with the function $f_{\scriptscriptstyle\mathcal{T}}$ chosen so that $f_{\scriptscriptstyle\mathcal{T}}(1\psi,0\omega) = f_{\scriptscriptstyle\mathcal{T}}(10\psi,00\omega)$ for $(1\psi,0\omega)\in R_\eta$. Note then that the orbit of every point in $R_\eta$ converges to $(1\overline{0},\overline{0})$. Therefore, $\mathcal{T}$ eventually halts starting at $(s_i,\tau)$ if and only if the orbit of $\Phi(s_i,\tau)$ converges to $(1\overline{0},\overline{0})$. By Theorem 6.4, we cannot decide whether $\mathcal{T}$ will halt, so the given problem must be undecidable as well. ◻

**Theorem 6.8**. *There exists an element $f\in 2V$ with an attracting dyadic fixed point $p\in C^2$ such that $B(p)\cap D$ is a non-computable set, where $B(p)$ is the basin of attraction of $p$ and $D$ is the set of dyadic points in $C^2$.*

*Proof.* It follows from Theorem 6.3 that there exists a reversible Turing machine $\mathcal{T}$ that is computation universal, meaning that it can be used to simulate the operation any other Turing machine. Such a machine has the property that, given a starting configuration $(s_i,\tau)$, there does not exist an algorithm to determine whether $\mathcal{T}$ halts. (That is, the halting problem is undecidable in the context of this one machine.) If we use this machine to construct an element $f_{\scriptscriptstyle\mathcal{T}}\in 2V$ as in the proof of Theorem 6.7, then $f_{\scriptscriptstyle\mathcal{T}}$ will have the desired property. ◻

## Acknowledgments

We would like to thank Matthew Brin, Rostislav Grigorchuk, Conchita Martinez-Perez, Francesco Matucci, Volodia Nekrashevich, and Brita Nucinkis for helpful conversations.

## References

**[1]** A. Akhavi, I. Klimann, S. Lombardy, J. Mairesse, and M. Picantin, *On the finiteness problem for automaton (semi)groups*, Internat. J. Algebra Comput. **22** (2012), no. 6, 1250052, 26. MR2974106

**[2]** S. V. Alešin, *Finite automata and the Burnside problem for periodic groups*, Mat. Zametki **11** (1972), 319–328. MR0301107 (46 \#265)

**[3]** I. Anshel, M. Anshel, and D. Goldfeld, *An algebraic method for public-key crytpography*. Math. Res. Lett. **6** (1999), 287–291.

**[4]** G. Arzhantseva, J.F. Lafont, and A. Minasyan, *Isomorphism versus commensurability for a class of finitely presented groups*. Preprint (2012), [arXiv:1109.2225v2](http://www.arxiv.org/abs/1109.2225v2).

**[5]** J. Belk and F. Matucci, *Conjugacy and dynamics in Thompson’s groups*. Preprint (2013), to appear in Geom. Dedicata, [arXiv:0708.4250v4](http://www.arxiv.org/abs/0708.4250v4).

**[6]** G. Baumslag, W. Boone, and B. Neumann, *Some unsolvable problems about elements and subgroups of groups*. Math. Scand. **7** (1959), 191–201.

**[7]** C. H. Bennett, *Logical Reversibility of Computation*, IBM J. Res. Dev., **17**, (1973), no. 6, 525–532.

**[8]** V. Blondel, O. Bournez, P. Koiran, C. Papadimitriou, and J. Tsitsiklis, *Deciding stability and mortality of piecewise affine dynamical systems*. Theoret. Comput. Sci. **255** (2001), 687–696.

**[9]** I. V. Bondarenko, N. V. Bondarenko, S. N. Sidki, and F. R. Zapata, *On the conjugacy problem for Þnite-state automorphisms of regular rooted trees (With an appendix by Raphaël M. Jungers)*, Groups Geom. Dyn. (2013), no. 7, 1–33, to appear.

**[10]** M. Brin, *Higher dimensional Thompson groups*. Geom. Dedicata **108** (2004), 163–192, [arXiv:math/0406046](http://www.arxiv.org/abs/math/0406046).

**[11]** to3em, *Presentations of higher dimensional Thompson groups*, J. Algebra **284** (2005), no. 2, 520–558. MR2114568 (2007e:20062)

**[12]** to3em, *On the baker’s map and the simplicity of the higher dimensional Thompson groups $nV$*, Publ. Mat. **54** (2010), no. 2, 433–439. MR2675931 (2011g:20038)

**[13]** J. Burillo and S. Cleary, *Metric properties of higher-dimensional Thompson’s groups*, Pacific J. Math., **248** (2010), no. 1, 49–62.

**[14]** M. G. Fluch, M. Marschler, S. Witzel and M. C. B. Zaremsky, *The Brin-Thompson groups $sV$ are type ${F}_\infty$*, Pacific J. Math., **266**, (2013), no. 2, 283–295.

**[15]** P. Gillibert, *The finiteness problem for automaton semigroups is undecidable*, Preprint (2013), 1–7.

**[16]** V. M. Gluškov, *The abstract theory of automata. I*, Magyar Tud. Akad. Mat. Fiz. Oszt. Közl. **13** (1963), 287–309. MR0158807 (28 \#2030)

**[17]** R. I. Grigorčuk, *On Burnside’s problem on periodic groups*, Funktsional. Anal. i Prilozhen. **14** (1980), no. 1, 53–54. MR565099 (81m:20045)

**[18]** to3em, *On the Milnor problem of group growth*, Dokl. Akad. Nauk SSSR **271** (1983), no. 1, 30–33. MR712546 (85g:20042)

**[19]** R. I. Grigorchuk, V. V. Nekrashevich, and V. I. Sushchanskiı̆, *Automata, dynamical systems, and groups*, Proc. Steklov Inst. Math **231** (2000), 128–203.

**[20]** J. Hennig and F. Matucci, *Presentations for the higher-dimensional Thompson groups $nV$*, Pacific J. Math. **257** (2012), no. 1, 53–74. MR2948458

**[21]** J. Kari and N. Ollinger, *Periodicity and immortality in reversible computing*. Mathematical Foundations of Computer Science (2008), 419–430, Springer, Berlin, Heidelberg, 2008.

**[22]** I. Klimann, *The finiteness of a group generated by a 2-letter invertible-reversible Mealy automaton is decidable*, Preprint (2012), 1–15.

**[23]** K. Ko, S. Lee, J. Cheon, J. Han, J. Kang, and C. Park, *New public-key cryptosystem using braid groups*. Advances in cryptology–CRYPTO 2000 (Santa Barbara, CA), 166–183, Lecture Notes in Comput. Sci., 1880, Springer, Berlin, 2000.

**[24]** D. H. Kochloukova, C. Martinez-Perez, and B. E. A. Nucinkis, *Cohomological finiteness properties of the Brin-Thompson-Higman groups $2V$ and $3V$*, Proc. Edinburgh Math. Soc., (to appear).

**[25]** P. Kůrka, *On topological dynamics of Turing machines*. Theoret. Comput. Sci. **174** (1997), 203–216.

**[26]** R. McKenzie and R. J. Thompson. “An elementary construction of unsolvable word problems in group theory.” *Word problems: decision problems and the Burnside problem in group theory* (2000): 457–478.

**[27]** K. Morita, *Universality of a reversible two-counter machine*. Theoret. Comput. Sci. **168** (1996), 303–320.

**[28]** K. Morita, A. Shirasaki, and Y. Gono. *A 1-tape 2-symbol reversible Turing machine*. Trans. IEICE **72** (1989), 223–228.

**[29]** T. Rado. *On non-computable functions*. Bell System Tech. J. **41** (1962), 877–884.
