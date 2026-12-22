# Residue Automata Modulo $3^{k}$, Syracuse Random Variables, and Terminal-Branch Bias in Collatz Trajectories

Sawon Pratiher<sup>∗</sup>

## Abstract

We study the residues modulo $3^{k}$ visited by trajectories of the accelerated Collatz map $T(n)=n/2$ ($n$ even), $T(n)=(3n+1)/2$ ($n$ odd), starting from the six “recurrent forms” $9n+r$, $r\in\{1,2,4,5,7,8\}$. (i) For integers drawn from a complete residue system modulo $2^{j}3^{k}$, the first $j$ residues modulo $3^{k}$ form *exactly* a Markov chain, whose stationary law is Tao’s Syracuse random variable; the form $9n+8$ receives $22/63$ of all visits. (ii) The characteristic polynomial of this chain is $(x-1)\prod_{i<k}(x^{2\cdot 3^{i}}-4^{-3^{i}})$, so every non-trivial eigenvalue has modulus exactly $\frac{1}{2}$; the same holds for the $qx+1$ analogues for every odd prime $q$. The collision constants $c_{k}=3^{k}\sum_{x}\pi_{k}(x)^{2}$ are non-decreasing and submultiplicative, which gives a mixing-time lower bound of $1.390\,k$ (computer-assisted; $0.848\,k$ by hand) against the conjectured cutoff at $k\log_{2}3\approx 1.585\,k$. (iii) The atom of the Syracuse law at $-1$ is the shadow of the fixed point $-1$ of $T$ on the negative integers. Using Winkler’s theorem that $2^{k}\pi_{k}(-1)$ converges, we show that the atom at $-\frac{1}{4}$ tends to exactly $\frac{3}{4}$ of it, and we extend Winkler’s theorem to the fixed point of every $qx+1$ map. (iv) The residue class of the first power of $2$ in a trajectory is decided by the last odd term $q_{k}=(4^{k}-1)/3$ through $k\bmod 3$; this explains why $97.6\%$ of integers terminate in the form $9n+8$. (v) We formulate an *octave law*—the mean number of orbit points in $[y,2y)$ lying in a class $r\bmod 3^{k}$ tends to $\frac{2\log 2}{\log(4/3)}$ times the Syracuse probability of $r$—and prove it for the first passage at heights $N^{\theta}$, $\theta>\log 3/\log 4$, and in band-averaged form at every height. (vi) Exact-arithmetic certificates for the Krasikov–Lagarias inequalities give at least $x^{0.8812}$ predecessors below $x$ of every $a\not\equiv 0\pmod{3}$. Finally, we explain why residue and density arguments of this kind, even combined with the strongest results announced in 2026, cannot by themselves prove the conjecture.

Keywords: Collatz conjecture; $3x+1$ problem; Syracuse random variables; Markov chains on residue classes; mixing time; cutoff; collision entropy; predecessor sets; Markov renewal theory

2020 Mathematics Subject Classification: 11B83; 11B37; 37P35; 60J10; 11K41

## 1 Introduction

The Collatz map $C:\mathbb{N}\to\mathbb{N}$ sends $n$ to $n/2$ if $n$ is even and to $3n+1$ if $n$ is odd; the Collatz conjecture asserts that every trajectory reaches $1$. We refer to Lagarias [19, 20] and Chamberland [8] for surveys. The conjecture has been verified for all $n<2^{68}$ [6]. Terras [26] and Everett [11] showed that almost every integer has a finite stopping time, Korec [16] that almost every trajectory falls below $n^{\theta}$ for each $\theta>\log 3/\log 4$, and Tao [25] that almost every trajectory (in logarithmic density) attains values below any function tending to infinity. On the side of predecessor sets, Applegate and Lagarias [3, 4] and Krasikov and Lagarias [17] obtained lower bounds for the number of integers below $x$ that reach $1$, the latter of order $x^{0.84}$, using Krasikov’s systems of difference inequalities indexed by residues modulo $3^{k}$; Wirsching [28, 29] studied predecessor densities through $3$-adic averages.

This paper starts from an elementary observation. Since $2$ is a primitive root modulo $9$, the powers of $2$ run through the six residues $1,2,4,8,7,5$ modulo $9$, and once a trajectory has made one odd step it never again meets a multiple of $3$. Every later term therefore has one of the six *recurrent forms*

$$\mathfrak{a}:\ 9n+8,\quad\mathfrak{b}:\ 9n+4,\quad\mathfrak{c}:\ 9n+2,\quad\mathfrak{d}:\ 9n+1,\quad\mathfrak{e}:\ 9n+5,\quad\mathfrak{f}:\ 9n+7,$$

which are the residues of $2^{3},2^{2},2^{1},2^{0},2^{5},2^{4}$. Two natural statistics can be attached to them: how often a trajectory *visits* each form, and in which form it *terminates*, i.e. which form contains the first power of $2$ it meets. Numerically both are far from uniform, the second spectacularly so: about $97.6\%$ of all integers terminate in form $\mathfrak{a}$. The purpose of the paper is to explain both phenomena, to place them in the framework of Tao’s Syracuse random variables, and to isolate what is provable from what is conjectural.

### Results

1.  *Exact automaton and exact Markov property* (Sections 3–4). Theorem 3.2 lists the transitions between the six forms. For general $k$ the transitions are $r\mapsto r/2$ and $r\mapsto(3r+1)/2$ on $\mathbb{Z}/3^{k}\mathbb{Z}$, and Theorem 4.1 shows that, for $n$ ranging over a complete residue system modulo $2^{j}3^{k}$, the residues modulo $3^{k}$ of $n,T(n),\dots,T^{j}(n)$ are distributed exactly as $j$ steps of the Markov chain $P_{k}$ that applies the two maps with probability $\frac{1}{2}$ each. Its stationary law $\pi_{k}$ is Tao’s Syracuse random variable (Proposition 4.2); the six forms $\mathfrak{a},\mathfrak{c},\mathfrak{b},\mathfrak{d},\mathfrak{e},\mathfrak{f}$ receive $\frac{22}{63},\frac{16}{63},\frac{11}{63},\frac{8}{63},\frac{4}{63},\frac{2}{63}$.

2.  *The atom at $-1$* (Section 4.1). The class $-1$ is the fixed point of the odd step. Its normalised mass $2^{k}\pi_{k}(-1)$ converges (Winkler [27], Theorem 4.5); the limit is the weighted size of the backward tree of the fixed point $-1$ of $T$ on the *negative* integers. The atom at $-\frac{1}{4}$ tends to exactly $\frac{3}{4}$ of the atom at $-1$ (Proposition 4.7), and numerically the runners-up are precisely the points $-1+3^{j}/2^{j+1}$.

3.  *Spectrum, collision constants and mixing* (Section 5). Theorem 5.1 gives the characteristic polynomial of $P_{k}$: all non-trivial eigenvalues have modulus $\frac{1}{2}$. The collision constants $c_{k}$ are non-decreasing and submultiplicative (Theorem 5.6), which raises the lower bound for the mixing time from $0.585k$ to $0.848k$ by hand and $1.390k$ with computer assistance (Corollary 5.9), against the conjectured cutoff at $1.585k$ (Conjecture 5.4).

4.  *Terminal forms* (Section 6). Theorem 6.2 describes the six termination classes exactly. The first power of $2$ met by a trajectory is $2^{2k-1}$, where $q_{k}=(4^{k}-1)/3$ is its last odd term, and the form is decided by $k\bmod 3$; the “bias” is the statement that the branch of the Collatz tree hanging from $5$ carries about $93.8\%$ of the integers.

5.  *The octave law* (Section 7). Conjecture 7.1 predicts the mean number of orbit points per octave in each class modulo $3^{k}$. We prove it for the first passage at heights $N^{\theta}$, $\theta>\log 3/\log 4$ (Theorem 7.2), in band-averaged form at every height and in natural density (Theorem 7.3), and conditionally at single-octave resolution in logarithmic density (Proposition 7.4). We also certify $\pi_{a}(x)\geq x^{0.8812}$ for the predecessor counts (Theorem 7.6).

6.  *Other maps* (Section 8). Winkler’s theorem and the spectral theorem extend to the $qx+1$ maps (Theorems 8.1 and 8.2); for $q\geq 5$ an entropy bound forces $c^{(q)}_{k}\geq(q/4)^{k}$ (Proposition 8.3), with the same threshold $q=4$ that separates contracting from expanding drift.

7.  *Limits of the method* (Section 9). Every statement that depends on trajectories only through parities and residues holds equally for the negative integers, where $T$ has non-trivial cycles; and density statements, even in natural density, constrain how low orbits go but not where they end.

### Relation to earlier work

The Markov description of residues modulo $3^{k}$ is implicit in much of the literature: the transition structure modulo $3^{k}$ is the forward counterpart of the backward recursions underlying the Krasikov inequalities [4, 17], and the limiting law was introduced and studied in depth by Tao [25], whose values for the modulus $9$ we recover. The elementary facts of Sections 2 and 3 are classical or routine. To our knowledge the explicit characteristic polynomial (Theorem 5.1), the mixing-time bounds and cutoff data, the exact description of the termination classes (Theorem 6.2) and the formulation and numerical test of the octave law have not appeared before; we have not, however, been able to exclude that some of them are known to specialists. The chain $P_{k}$ is an affine random walk on a cyclic group, a relative of the walks $x\mapsto ax+b$ of Chung, Diaconis and Graham [9].

Since version 8 of this preprint, Winkler [27] proved the convergence of $2^{k}\pi_{k}(-1)$ asked for in the earlier list of open problems; we state his theorem in Theorem 4.5 and use it in Proposition 4.7. Inselmann [13] extended Korec’s theorem to every exponent $\theta>0$ in natural density, which we use in Theorem 7.3. During 2026 several groups, working with AI assistance, have also announced improved Krasikov–Lagarias exponents and natural-density versions of Tao’s theorem; these announcements are not yet refereed, and we describe them, and how our results relate to them, in Sections 7.5 and 9.

### Changes in version 9

Version 9 adds Sections 4.1, 8 and 9, the material on collision constants in Section 5, the theorems on the octave law and the predecessor bounds in Section 7, and an updated list of open problems. Sections 2–6 are otherwise unchanged.

## 2 Preliminaries

Throughout, $\mathbb{N}=\{1,2,3,\dots\}$ and $T:\mathbb{N}\to\mathbb{N}$ is the accelerated map

$$T(n)=\begin{cases}n/2,&n\text{ even},\\
(3n+1)/2,&n\text{ odd}.\end{cases}$$

Following the notation of the six forms we write $E$ for a halving step and $OE$ for an odd step $n\mapsto(3n+1)/2$ (the operation $O:n\mapsto 3n+1$ followed by $E$). The *orbit* of $n$ is the set $\mathcal{O}(n)=\{T^{i}(n):i\geq 0\}$, and the *parity vector* of length $j$ is $(\varepsilon_{0}(n),\dots,\varepsilon_{j-1}(n))$ with $\varepsilon_{i}(n)=T^{i}(n)\bmod 2$.

**Lemma 2.1 (Terras [26], Everett [11]).** Let $j\geq 1$. The parity vector of length $j$ depends only on $n\bmod 2^{j}$, and $n\bmod 2^{j}\mapsto(\varepsilon_{0},\dots,\varepsilon_{j-1})$ is a bijection from $\mathbb{Z}/2^{j}\mathbb{Z}$ onto $\{0,1\}^{j}$. Moreover

$$T^{j}(n)=\frac{3^{m}n+c}{2^{j}},\qquad m=\varepsilon_{0}+\dots+\varepsilon_{j-1}, \tag{1}$$

where the integer $c\geq 0$ depends only on the parity vector.

**Lemma 2.2 (Runs of odd steps).** For all $j,m\geq 1$ we have $T^{j}(2^{j}m-1)=3^{j}m-1$.

*Proof.* Since $2^{j}m-1$ is odd, $T(2^{j}m-1)=(3\cdot 2^{j}m-2)/2=2^{j-1}(3m)-1$; iterate. ∎

The case $j=2$ reads $T^{2}(4m-1)=9m-1$: every $n\equiv 3\pmod{4}$ reaches the form $\mathfrak{a}$ in two steps, at a larger value. The other residues modulo $4$ descend: $T(n)<n$ for even $n$ and $T^{2}(4m+1)=3m+1<4m+1$ for $m\geq 1$. By strong induction one obtains the classical reduction: *the Collatz conjecture holds if and only if the trajectory of every $n\equiv 3\pmod{4}$ reaches $1$*.

For an integer $a\geq 1$ let $\Pred(a)=\{n\in\mathbb{N}:a\in\mathcal{O}(n)\}$ be its *predecessor set*. If $a$ is not periodic under $T$, then

$$\Pred(a)=\{a\}\ \sqcup\ \Pred(2a)\ \sqcup\ \begin{cases}\Pred\bigl(\tfrac{2a-1}{3}\bigr),&a\equiv 2\pmod{3},\\
\emptyset,&\text{otherwise,}\end{cases} \tag{2}$$

because the only possible $T$-preimages of $a$ are $2a$ and, when it is an odd integer, $(2a-1)/3$; note that $(2a-1)/3$ is automatically odd when it is an integer. In particular $\Pred(a)=\{2^{i}a:i\geq 0\}$ when $3\mid a$ (a multiple of $3$ is never periodic, since all its iterated preimages are even).

## 3 The residue automaton

Fix $k\geq 1$. Since $2$ is invertible modulo $3^{k}$, we may define two maps of $\mathbb{Z}/3^{k}\mathbb{Z}$ into itself,

$$\varphi_{0}(r)=2^{-1}r,\qquad\varphi_{1}(r)=2^{-1}(3r+1). \tag{3}$$

**Lemma 3.1.** For every $x\in\mathbb{N}$, $\;T(x)\bmod 3^{k}=\varphi_{x\bmod 2}(x\bmod 3^{k})$. Consequently

$$T^{j}(x)\bmod 3^{k}=\varphi_{\varepsilon_{j-1}}\circ\dots\circ\varphi_{\varepsilon_{0}}\,(x\bmod 3^{k}), \tag{4}$$

where $(\varepsilon_{0},\dots,\varepsilon_{j-1})$ is the parity vector of $x$. If the parity vector contains $m$ ones, the right-hand side depends on $x\bmod 3^{k}$ only through $x\bmod 3^{\max(k-m,0)}$.

*Proof.* The first assertion is the definition of $T$ read modulo $3^{k}$, and (4) follows by induction. A composition of the $\varphi_{\varepsilon}$ containing $m$ maps $\varphi_{1}$ has the form $r\mapsto 2^{-j}(3^{m}r+c)$, which proves the last assertion. ∎

Thus the pair (parity, residue modulo $3^{k}$) of $x$ determines the residue of $T(x)$: this is a deterministic automaton $\mathcal{A}_{k}$ with state set $\mathbb{Z}/3^{k}\mathbb{Z}$ and input alphabet $\{0,1\}$. A residue divisible by $3$ is mapped by $\varphi_{0}$ to a residue divisible by $3$ and by $\varphi_{1}$ to a unit, and units are mapped to units; hence the units $(\mathbb{Z}/3^{k}\mathbb{Z})^{\times}$ form a closed set of states and all other states are transient. For $k=2$ the closed part consists of the six recurrent forms, and the parity of $x=9n+r$ is that of $n+r$. Writing the transitions in terms of the parameter $n$ gives the following table.

**Theorem 3.2 (Automaton on the six forms).** Let $x=9n+r$ with $n\geq 0$ and $r\in\{8,4,2,1,5,7\}$. Then $T(x)=9n^{\prime}+r^{\prime}$, where the operation performed, the new form $r^{\prime}$ and the new parameter $n^{\prime}$ are given in Table 1.

**Table 1:** Transitions of the six recurrent forms under $T$. An entry “$E\to\mathfrak{b}$, $n/2$” means that $x$ is even, $T(x)=x/2$ lies in form $\mathfrak{b}$, and its parameter is $n^{\prime}=n/2$.

| Form of $x$ | Residue | $n$ even | $n$ odd |
|----|----|----|----|
| $\mathfrak{a}:\ 9n+8$ | $8\equiv 2^{3}$ | $E\to\mathfrak{b}$, $n/2$ | $OE\to\mathfrak{a}$, $(3n+1)/2$ |
| $\mathfrak{b}:\ 9n+4$ | $4\equiv 2^{2}$ | $E\to\mathfrak{c}$, $n/2$ | $OE\to\mathfrak{c}$, $(3n+1)/2$ |
| $\mathfrak{c}:\ 9n+2$ | $2\equiv 2^{1}$ | $E\to\mathfrak{d}$, $n/2$ | $OE\to\mathfrak{a}$, $(3n-1)/2$ |
| $\mathfrak{d}:\ 9n+1$ | $1\equiv 2^{0}$ | $OE\to\mathfrak{c}$, $3n/2$ | $E\to\mathfrak{e}$, $(n-1)/2$ |
| $\mathfrak{e}:\ 9n+5$ | $5\equiv 2^{5}$ | $OE\to\mathfrak{a}$, $3n/2$ | $E\to\mathfrak{f}$, $(n-1)/2$ |
| $\mathfrak{f}:\ 9n+7$ | $7\equiv 2^{4}$ | $OE\to\mathfrak{c}$, $(3n+2)/2$ | $E\to\mathfrak{a}$, $(n-1)/2$ |

*Proof.* The number $x=9n+r$ is even exactly when $n\equiv r\pmod{2}$, which gives the operation. Each entry is then a one-line verification; for instance, for $\mathfrak{f}$ with $n$ even, $x$ is odd and $T(x)=(27n+22)/2=9\cdot\frac{3n+2}{2}+2$, and for $\mathfrak{f}$ with $n$ odd, $T(x)=(9n+7)/2=9\cdot\frac{n-1}{2}+8$. The remaining ten cases are identical in nature. ∎

**Figure 1:** The automaton $\mathcal{A}_{2}$ restricted to the six recurrent forms. Solid arrows: halving steps $E$ (multiplication by $2^{-1}\equiv 5$ modulo $9$), which form a hexagon. Dashed arrows: odd steps $OE$, all of which lead into $\mathfrak{a}$ or $\mathfrak{c}$.

**Remark 3.3.** In every row of Table 1 the parameter is multiplied by $\frac{1}{2}$ (halving step) or by $\frac{3}{2}$ (odd step), up to an additive constant of modulus at most $1$. The automaton by itself therefore carries no contraction information beyond the classical one: with fair parities the mean logarithmic drift per step is $\frac{1}{2}\log\frac{3}{4}<0$.

**Remark 3.4 (Negative integers).** The map $T$ is defined on all of $\mathbb{Z}$ by the same formula, and Lemmas 3.1 and 3.2 hold verbatim for negative integers; so does Theorem 4.1 below, since a complete residue system may consist of negative integers. On the negative integers $T$ has the cycles $\{-1\}$, $\{-5,-7,-10\}$ and an $11$-term cycle through $-17$, none of which reaches a power of $2$. Their elements lie in the recurrent forms; for instance $-10,-5,-7$ lie in $\mathfrak{a},\mathfrak{b},\mathfrak{c}$. Consequently no argument that sees trajectories only through their parity vectors and residues modulo powers of $3$ can, by itself, prove the Collatz conjecture: such an argument would apply equally to the negative integers, where the conclusion is false. We return to this in Section 9.

## 4 An exact Markov chain and its stationary law

Let $P_{k}$ be the transition matrix on $\mathbb{Z}/3^{k}\mathbb{Z}$ that moves $r$ to $\varphi_{0}(r)$ or to $\varphi_{1}(r)$ with probability $\frac{1}{2}$ each:

$$P_{k}(r,r^{\prime})=\tfrac{1}{2}\mathbf{1}[r^{\prime}=\varphi_{0}(r)]+\tfrac{1}{2}\mathbf{1}[r^{\prime}=\varphi_{1}(r)].$$

**Theorem 4.1 (Exact Markov property).** Let $j\geq 0$, $k\geq 1$ and $r_{0},\dots,r_{j}\in\mathbb{Z}/3^{k}\mathbb{Z}$. The set

$$A(r_{0},\dots,r_{j})=\{n\in\mathbb{N}:\ T^{i}(n)\equiv r_{i}\!\!\pmod{3^{k}}\ \text{for }0\leq i\leq j\}$$

is a union of residue classes modulo $2^{j}3^{k}$, and its natural density equals

$$3^{-k}\,\prod_{i=0}^{j-1}P_{k}(r_{i},r_{i+1}).$$

Equivalently: if $n$ is uniformly distributed over a complete residue system modulo $2^{j}3^{k}$, then $(T^{i}(n)\bmod 3^{k})_{0\leq i\leq j}$ has exactly the law of the first $j$ steps of the Markov chain with kernel $P_{k}$ started from the uniform distribution.

*Proof.* By the Chinese remainder theorem, when $n$ is uniform modulo $2^{j}3^{k}$ the residues $n\bmod 2^{j}$ and $n\bmod 3^{k}$ are independent and uniform. By Lemma 2.1 the parity vector $(\varepsilon_{0},\dots,\varepsilon_{j-1})$ is a bijective function of $n\bmod 2^{j}$, hence is uniform on $\{0,1\}^{j}$ and independent of $n\bmod 3^{k}$. By (4), $T^{i}(n)\bmod 3^{k}=\varphi_{\varepsilon_{i-1}}(T^{i-1}(n)\bmod 3^{k})$ for $1\leq i\leq j$. This is precisely the chain $P_{k}$ driven by independent fair bits and started from a uniform state. Since membership in $A(r_{0},\dots,r_{j})$ depends only on $n\bmod 2^{j}3^{k}$, the density statement follows. ∎

**Proposition 4.2 (Stationary law).** Let $k\geq 1$.

1.  $P_{k}$ has a unique stationary distribution $\pi_{k}$, and for every initial distribution $\mu$ and every $t\geq 0$,

    $$\|\mu P_{k}^{t}-\pi_{k}\|_{\mathrm{TV}}\leq\mathbb{P}\bigl(\Bin(t,\tfrac{1}{2})<k\bigr). \tag{5}$$

2.  $\pi_{k}$ is the law of

    $$X_{k}=\sum_{i=1}^{k}3^{i-1}\,2^{-(g_{1}+\dots+g_{i})}\pmod{3^{k}}, \tag{6}$$

    where $g_{1},g_{2},\dots$ are independent with $\mathbb{P}(g_{i}=g)=2^{-g}$, $g\geq 1$. That is, $\pi_{k}$ is the law of the Syracuse random variable $\mathbf{Syrac}(\mathbb{Z}/3^{k}\mathbb{Z})$ of Tao \[25\].

3.  With $\pi_{0}\equiv 1$ on the trivial group, for every $x\in\mathbb{Z}/3^{k}\mathbb{Z}$,

    $$\pi_{k}(x)=\sum_{\begin{subarray}{c}g\geq 1\\
    2^{g}x\equiv 1\ (\mathrm{mod}\ 3)\end{subarray}}2^{-g}\,\pi_{k-1}\!\Bigl(\frac{2^{g}x-1}{3}\bmod 3^{k-1}\Bigr). \tag{7}$$

    In particular $\pi_{k}(x)>0$ if and only if $3\nmid x$.

4.  $\displaystyle\tfrac{4}{3}\,2^{-k}\leq\pi_{k}(-1)\leq\max_{x}\pi_{k}(x)\leq\bigl(\tfrac{2}{3}\bigr)^{k}$, and $2^{k}\pi_{k}(-1)$ is non-decreasing in $k$.

*Proof.* (a) Run two copies of the chain from arbitrary initial states with the same driving bits. By the last assertion of Lemma 3.1, as soon as $k$ of the bits equal $1$ the two copies coincide, and they coincide forever after. Hence the chain has at most one stationary distribution; one exists because the state space is finite. Taking the second copy stationary gives (5) by the coupling inequality.

\(b\) By (a), $\pi_{k}$ is the limit in law of $\varphi_{\varepsilon_{t}}\circ\dots\circ\varphi_{\varepsilon_{1}}(0)$ for independent fair bits $\varepsilon_{i}$. Reading the bits from the last one backwards, let $g_{1}-1$ be the number of zeros before the first one, $g_{2}-1$ the number of zeros between the first and the second one, and so on; these $g_{i}$ are independent and geometric as stated. On the event that at least $k$ ones occur, the composition is $\varphi_{0}^{g_{1}-1}\varphi_{1}\varphi_{0}^{g_{2}-1}\varphi_{1}\cdots\varphi_{0}^{g_{k}-1}\varphi_{1}$ applied to some residue $y$, and since $\varphi_{0}^{g-1}\varphi_{1}(z)=2^{-g}(3z+1)$ this equals $\sum_{i=1}^{k}3^{i-1}2^{-(g_{1}+\dots+g_{i})}+3^{k}2^{-(g_{1}+\dots+g_{k})}y\equiv X_{k}$. Letting $t\to\infty$ proves (b); the expression (6) is Tao’s definition up to reversing the order of the $g_{i}$.

\(c\) By (6), $X_{k}\equiv 2^{-g_{1}}(1+3X^{\prime})$, where $X^{\prime}=\sum_{i=2}^{k}3^{i-2}2^{-(g_{2}+\dots+g_{i})}$ is independent of $g_{1}$ and has law $\pi_{k-1}$ modulo $3^{k-1}$. For fixed $g_{1}=g$, the congruence $2^{-g}(1+3X^{\prime})\equiv x\pmod{3^{k}}$ holds if and only if $2^{g}x\equiv 1\pmod{3}$ and $X^{\prime}\equiv(2^{g}x-1)/3\pmod{3^{k-1}}$. This gives (7). If $3\mid x$ the sum is empty. If $3\nmid x$, then as $g$ runs through its admissible parity class, $2^{g}x$ runs through all residues modulo $3^{k}$ that are $\equiv 1\pmod{3}$ (because $4$ generates the group of such residues), so $(2^{g}x-1)/3$ runs through all of $\mathbb{Z}/3^{k-1}\mathbb{Z}$ and positivity follows by induction.

\(d\) In (7) the admissible $g$ are either all odd or all even, so $\sum 2^{-g}\leq\frac{2}{3}$ and $\max\pi_{k}\leq\frac{2}{3}\max\pi_{k-1}$. For $x=-1$ the admissible $g$ are odd and $g=1$ contributes $\frac{1}{2}\pi_{k-1}(-1)$, whence $2^{k}\pi_{k}(-1)\geq 2^{k-1}\pi_{k-1}(-1)$; and $\pi_{1}(-1)=\sum_{g\text{ odd}}2^{-g}=\frac{2}{3}$. ∎

For $k=1$ the recursion gives $\pi_{1}=(0,\frac{1}{3},\frac{2}{3})$ on the residues $(0,1,2)$, and for $k=2$

$$\pi_{2}(\mathfrak{a})=\tfrac{22}{63},\quad\pi_{2}(\mathfrak{c})=\tfrac{16}{63},\quad\pi_{2}(\mathfrak{b})=\tfrac{11}{63},\quad\pi_{2}(\mathfrak{d})=\tfrac{8}{63},\quad\pi_{2}(\mathfrak{e})=\tfrac{4}{63},\quad\pi_{2}(\mathfrak{f})=\tfrac{2}{63}, \tag{8}$$

in agreement with the values listed in [25, Section 1.3]. These can also be read off Figure 1: each state sends half of its mass along its solid arrow and half along its dashed arrow, so $\pi(\mathfrak{b})=\frac{1}{2}\pi(\mathfrak{a})$, $\pi(\mathfrak{d})=\frac{1}{2}\pi(\mathfrak{c})$, $\pi(\mathfrak{e})=\frac{1}{2}\pi(\mathfrak{d})$, $\pi(\mathfrak{f})=\frac{1}{2}\pi(\mathfrak{e})$ and $\pi(\mathfrak{c})=\pi(\mathfrak{b})+\frac{1}{2}\pi(\mathfrak{d})+\frac{1}{2}\pi(\mathfrak{f})$.

**Corollary 4.3 (Visit frequencies).** For every $j\geq 0$, $k\geq 1$ and $r\in\mathbb{Z}/3^{k}\mathbb{Z}$ the set $\{n:T^{j}(n)\equiv r\pmod{3^{k}}\}$ has a natural density $\mu_{j}(r)$, and

$$\sum_{r}\bigl|\mu_{j}(r)-\pi_{k}(r)\bigr|\leq 2\,\mathbb{P}\bigl(\Bin(j,\tfrac{1}{2})<k\bigr)\leq 2\exp\!\Bigl(-\frac{(j-2k)^{2}}{2j}\Bigr)\quad(j\geq 2k).$$

In particular the density of integers whose $j$th iterate has the form $9n+8$ tends to $\frac{22}{63}\approx 0.349$ as $j\to\infty$, compared with $\frac{2}{63}\approx 0.032$ for the form $9n+7$.

*Proof.* Combine Theorem 4.1, (5) and Hoeffding’s inequality. ∎

**Remark 4.4 (Why form $\mathfrak{a}$ dominates the visits).** The class $-1\bmod 3^{k}$ is the fixed point of the odd-step map $\varphi_{1}$. By Lemma 2.2, a run of $k$ consecutive odd steps always ends in this class, and it is left only by a halving step. Part (d) of Proposition 4.2 quantifies the resulting accumulation: the class $-1$ carries at least $\frac{4}{3}(\frac{3}{2})^{k}$ times the uniform mass $3^{-k}$. For $k=2$ this class is form $\mathfrak{a}$.

### 4.1 The atom at $-1$ and its neighbours

The stationarity equation $\pi_{k}=\pi_{k}P_{k}$ reads, for $y\in\mathbb{Z}/3^{k}\mathbb{Z}$,

$$\pi_{k}(y)=\tfrac{1}{2}\pi_{k}(2y)+\tfrac{1}{2}\,\mathbf{1}[2y\equiv 1\ (3)]\ \pi_{k-1}\!\Bigl(\frac{2y-1}{3}\bmod 3^{k-1}\Bigr), \tag{9}$$

because the $\varphi_{0}$-preimage of $y$ is $2y$, while the $\varphi_{1}$-preimages of $y$ are the three lifts of $(2y-1)/3$ modulo $3^{k-1}$, whose total $\pi_{k}$-mass is the $\pi_{k-1}$-mass of that residue. By Proposition 4.2(d), $a_{k}:=2^{k}\pi_{k}(-1)$ is non-decreasing and at least $\frac{4}{3}$.

**Theorem 4.5 (Winkler [27]).** $a_{k}=C_{*}+O\bigl(k(7/9)^{k}\bigr)$ for a constant $C_{*}$ with $1.46222825<C_{*}<2.7495$. Moreover $C_{*}=\sum_{n\in\mathcal{T}}2^{-d(n)}$, where $\mathcal{T}$ is the tree on the positive odd integers rooted at $1$ in which the children of $n$ are the integers $(2^{e}n+1)/3$, $e\geq 1$, the child $e=1$ being omitted at the root, and $d(n)$ is the sum of $e-1$ along the path from the root to $n$.

**Remark 4.6 (The atom at $-1$ is the shadow of a negative cycle).** The tree $\mathcal{T}$ is the backward tree of $1$ under $n\mapsto(3n-1)/2^{v_{2}(3n-1)}$, which is conjugate by $n\mapsto-n$ to the accelerated map on the negative odd integers. So $C_{*}$ is a weighted size of the basin of the negative fixed point $-1$ of $T$, and the spike of the Syracuse law at $-1$ (Remark 4.4) is the residue-class shadow of that cycle, in line with Remark 3.4. We have checked Winkler’s numerical statements independently: the tree truncated at excess $44$ has $28\,110\,641$ nodes and weight $3215473940657\cdot 2^{-41}$, and the depth-by-depth tree sums agree with $a_{k}$ computed from the chain to within $1.4\times 10^{-7}$ for every $k\leq 15$, the difference being entirely due to the truncation.

**Proposition 4.7 (The atoms at $-\frac{1}{2}$ and $-\frac{1}{4}$).** For every $k\geq 1$, $\pi_{k}(-\tfrac{1}{2})=\tfrac{1}{2}\pi_{k}(-1)$. For every $k\geq 2$,

$$\pi_{k}(-\tfrac{1}{4})=\tfrac{1}{4}\pi_{k}(-1)+\tfrac{1}{4}\pi_{k-1}(-1),\qquad\text{so}\qquad\frac{\pi_{k}(-\frac{1}{4})}{\pi_{k}(-1)}=\frac{1}{4}+\frac{1}{2}\cdot\frac{a_{k-1}}{a_{k}}\ \leq\ \frac{3}{4},\qquad\frac{\pi_{k}(-\frac{1}{4})}{\pi_{k}(-1)}\to\frac{3}{4}.$$

Consequently $\limsup_{k}\pi_{k}(-1)/\max_{x\neq-1}\pi_{k}(x)\leq\frac{4}{3}$.

*Proof.* Apply (9) with $y=-\frac{1}{2}$: since $2y-1=-2\not\equiv 0\pmod{3}$, $\pi_{k}(-\frac{1}{2})=\frac{1}{2}\pi_{k}(-1)$. With $y=-\frac{1}{4}$ (which differs from $-1$ in $\mathbb{Z}/3^{k}$ for $k\geq 2$): $2y=-\frac{1}{2}$ and $(2y-1)/3=-\frac{1}{2}$, so $\pi_{k}(-\frac{1}{4})=\frac{1}{2}\pi_{k}(-\frac{1}{2})+\frac{1}{2}\pi_{k-1}(-\frac{1}{2})$. Substitute the first identity, then use $a_{k-1}\leq a_{k}$ and Theorem 4.5. ∎

More generally, put $x_{j}=-1+3^{j}/2^{j+1}=\varphi_{1}^{j}(\varphi_{0}(-1))$. For $j\geq 1$, (9) gives

$$2^{k}\pi_{k}(x_{j})=2^{k-1}\pi_{k-1}(x_{j-1})+\tfrac{1}{2}\,2^{k}\pi_{k}\bigl(-2+(3/2)^{j}\bigr),$$

so the whole family carries mass of order $2^{-k}$. Numerically these points are exactly the runners-up: for $k=12$ and $13$ the seven largest atoms after $-1$ all lie in the family, and

$$\bigl(2^{16}\pi_{16}(x_{j})\bigr)_{j=0}^{15}=(0.7310,\ 1.0965,\ 1.0965,\ 1.0965,\ 1.0964,\ \dots,\ 1.1005,\ 1.1002,\ 1.0912),$$

against $2^{16}\pi_{16}(-1)=1.46206$. So $-1$ is the unique mode for every $k\leq 16$, with ratio $1.3286$ to the runner-up, just below the bound $\frac{4}{3}$ of Proposition 4.7.

**Conjecture 4.8 (The mode).** $\lim_{k}\max_{x\neq-1}2^{k}\pi_{k}(x)=\beta C_{*}$ with $\beta\approx 0.753<1$. In particular $-1$ is the unique mode of $\pi_{k}$ for every $k$.

A proof would need $\max_{x\neq-1}\pi_{k}(x)\leq(1-\delta)C_{*}2^{-k}$. Even $\max_{x}\pi_{k}(x)=O(2^{-k})$ is not known; the bound of Proposition 4.2(d) is $(2/3)^{k}$. Winkler’s method controls $-1$ because it is an integer fixed point; a general residue has no small integer lift.

### 4.2 Conditioning on the total valuation

Write $T_{n}=g_{1}+\dots+g_{n}$, so that $X_{n}=\sum_{i\leq n}3^{i-1}2^{-T_{i}}\bmod 3^{n}$ in (6). Upgrading Tao’s theorem from logarithmic to natural density appears to require fine-scale mixing for the full random affine map rather than for its offset alone [25, Rem. 1.16], and the approaches announced in 2026 do this by conditioning on the total valuation $T_{n}$ [1]. Two facts constrain any such argument.

**Proposition 4.9 (Entropy threshold for conditioning).** Let $\beta^{*}\approx 1.6418$ be the root of $\beta H(1/\beta)=\log 3$, where $H(p)=-p\log p-(1-p)\log(1-p)$, and let $\delta>0$. If $t\leq(\beta^{*}-\delta)n$, then conditionally on $T_{n}=t$ the variable $X_{n}$ takes at most $\binom{t-1}{n-1}=o(3^{n-1})$ values, so it cannot be equidistributed on the $2\cdot 3^{n-1}$ units. The event $T_{n}\leq\beta^{*}n$ has probability $\exp(-(0.0394+o(1))n)$.

*Proof.* $X_{n}$ is a function of the composition $(g_{1},\dots,g_{n})$ of $t$, and Stirling’s formula gives $\log\binom{t-1}{n-1}=n\beta H(1/\beta)+o(n)$ for $t=\beta n$. The probability bound is Cramér’s theorem for the geometric distribution. ∎

Secondly, by Winkler [27, Thms. 1 and 5], under the balanced conditioning of $j$ steps the law of the first $\ell$ terms is uniformly relatively close to $\pi_{\ell}$ if and only if $\ell=o(\sqrt{j})$, and close in total variation when $\ell=o(j)$. When one conditions on the valuation of the same steps whose residue is studied, $\ell$ and $j$ are comparable, and neither kind of closeness is available. So such arguments must rest on Fourier decay of the conditioned variable itself, and must exclude the lower tail $t<(\beta^{*}+\delta)n$. Exact computation over $(X_{n},T_{n})$ agrees with this: the distance to $\pi_{n}$ stays large while the unit Fourier coefficients decay, more slowly near the threshold (Table 2; note that $t=16=\lfloor\beta^{*}n\rfloor$ for $n=10$, $d=-4$).

**Table 2:** The Syracuse variable conditioned on $T_{n}=2n+d$: largest Fourier coefficient at a unit frequency, and in parentheses the total-variation distance to $\pi_{n}$.

| $n$ | unconditioned | $d=-4$ | $d=-2$ | $d=0$ | $d=2$ | $d=4$ |
|----|----|----|----|----|----|----|
| 6 | 0.0961 | 0.553 (0.76) | 0.227 (0.45) | 0.100 (0.32) | 0.052 (0.29) | 0.025 (0.29) |
| 8 | 0.0609 | 0.306 (0.65) | 0.143 (0.39) | 0.044 (0.26) | 0.026 (0.26) | 0.016 (0.28) |
| 10 | 0.0383 | 0.188 (0.57) | 0.082 (0.33) | 0.023 (0.23) | 0.011 (0.23) | 0.007 (0.26) |

## 5 Spectrum and mixing

**Theorem 5.1 (Spectrum).** For every $k\geq 1$ the characteristic polynomial of $P_{k}$ is

$$\det(xI-P_{k})=(x-1)\prod_{i=0}^{k-1}\Bigl(x^{2\cdot 3^{i}}-4^{-3^{i}}\Bigr). \tag{10}$$

The characteristic polynomial of the restriction of $P_{k}$ to the closed class $(\mathbb{Z}/3^{k}\mathbb{Z})^{\times}$ is

$$(x-1)\,\frac{x^{2\cdot 3^{k-1}}-4^{-3^{k-1}}}{x-\frac{1}{2}}.$$

In particular every eigenvalue of $P_{k}$ other than $1$ has modulus exactly $\frac{1}{2}$.

*Proof.* Let $e(u)=\exp(2\pi iu)$ and, for $\xi\in\mathbb{Z}/3^{k}\mathbb{Z}$, let $\chi_{\xi}(r)=e(\xi r/3^{k})$. Acting on functions, $(P_{k}f)(r)=\frac{1}{2}f(\varphi_{0}(r))+\frac{1}{2}f(\varphi_{1}(r))$, so by (3)

$$P_{k}\chi_{\xi}=\tfrac{1}{2}\,\chi_{2^{-1}\xi}+\tfrac{1}{2}\,e\bigl(2^{-1}\xi/3^{k}\bigr)\,\chi_{3\cdot 2^{-1}\xi}. \tag{11}$$

Let $v(\xi)\in\{0,\dots,k\}$ be the $3$-adic valuation of $\xi$ (with $v(0)=k$) and $\Xi_{v}=\{\xi:v(\xi)=v\}$. In (11) the first frequency has valuation $v(\xi)$ and the second has valuation $\min(v(\xi)+1,k)$. Ordering the basis $(\chi_{\xi})$ by increasing valuation, the matrix of $P_{k}$ is therefore block triangular, and its diagonal block on $\Xi_{v}$ is $\frac{1}{2}\Pi_{v}$, where $\Pi_{v}$ is the permutation $\xi\mapsto 2^{-1}\xi$ of $\Xi_{v}$; for $v=k$ the block is the scalar $\frac{1}{2}+\frac{1}{2}=1$. For $v<k$, $\Xi_{v}=3^{v}(\mathbb{Z}/3^{k-v}\mathbb{Z})^{\times}$ has $2\cdot 3^{k-v-1}$ elements, and since $2$ is a primitive root modulo every power of $3$, $\Pi_{v}$ is a single cycle of that length $L_{v}$. The characteristic polynomial of $\frac{1}{2}\Pi_{v}$ is $x^{L_{v}}-2^{-L_{v}}$, and (10) follows on putting $i=k-1-v$.

For the restriction, order the states as units first, then multiples of $3$. Units are mapped to units, a multiple of $3$ is mapped by $\varphi_{0}$ to a multiple of $3$ and by $\varphi_{1}$ to a unit. Hence $P_{k}$ is block triangular with diagonal blocks $P_{k}|_{\text{units}}$ and $\frac{1}{2}\Pi^{\prime}$, where $\Pi^{\prime}$ is the permutation $r\mapsto 2^{-1}r$ of $3\mathbb{Z}/3^{k}\mathbb{Z}$. Its cycles are $\{0\}$ and, for $1\leq w\leq k-1$, one cycle of length $2\cdot 3^{k-w-1}$, so $\det(xI-\frac{1}{2}\Pi^{\prime})=(x-\frac{1}{2})\prod_{i=0}^{k-2}(x^{2\cdot 3^{i}}-4^{-3^{i}})$. Dividing (10) by this polynomial gives the claim. ∎

**Remark 5.2.** For $k=2$ the six-state chain of Figure 1 has characteristic polynomial $(x-1)(x^{6}-\frac{1}{64})/(x-\frac{1}{2})$. A spectral gap of $\frac{1}{2}$ that does not depend on $k$ might suggest mixing in $O(1)$ steps, but $P_{k}$ is highly non-normal ((11) is a two-term recursion that only ever raises the valuation), and the true mixing time is of order $k$, as we show next.

Let

$$d_{k}(t)=\max_{r\in\mathbb{Z}/3^{k}\mathbb{Z}}\bigl\|P_{k}^{t}(r,\cdot)-\pi_{k}\bigr\|_{\mathrm{TV}},\qquad t_{\mathrm{mix}}^{(k)}(\varepsilon)=\min\{t:d_{k}(t)\leq\varepsilon\},$$

and let $c_{k}=3^{k}\sum_{x}\pi_{k}(x)^{2}$ be the squared $\ell^{2}$-norm of the density $3^{k}\pi_{k}$ with respect to the uniform probability measure.

**Theorem 5.3 (Mixing bounds).** For all $k\geq 1$ and $t\geq 0$,

$$1-\bigl(2^{t}\,c_{k}\,3^{-k}\bigr)^{1/2}\ \leq\ d_{k}(t)\ \leq\ \mathbb{P}\bigl(\Bin(t,\tfrac{1}{2})<k\bigr), \tag{12}$$

and $c_{k}\leq 2^{k}$. Consequently, for each fixed $\varepsilon\in(0,1)$,

$$k\log_{2}\tfrac{3}{2}-2\log_{2}\tfrac{1}{1-\varepsilon}\ \leq\ t^{(k)}_{\mathrm{mix}}(\varepsilon)\ \leq\ 2k+O_{\varepsilon}(\sqrt{k}),$$

and if $c_{k}=2^{o(k)}$ then $t^{(k)}_{\mathrm{mix}}(\varepsilon)\geq k\log_{2}3-o(k)$.

*Proof.* The upper bound is (5); the binomial tail is at most $\varepsilon$ once $t\geq 2k+\sqrt{2t\log(1/\varepsilon)}$ by Hoeffding’s inequality. For the lower bound, the support $S$ of $P_{k}^{t}(r,\cdot)$ has at most $2^{t}$ elements, so by the Cauchy–Schwarz inequality

$$d_{k}(t)\geq P_{k}^{t}(r,S)-\pi_{k}(S)=1-\pi_{k}(S)\geq 1-\Bigl(|S|\sum_{x}\pi_{k}(x)^{2}\Bigr)^{1/2}\geq 1-\bigl(2^{t}c_{k}3^{-k}\bigr)^{1/2}.$$

Finally $c_{k}\leq 3^{k}\max_{x}\pi_{k}(x)\leq 2^{k}$ by Proposition 4.2(d). ∎

Table 3 reports exact computations of the stationary laws and of the worst-case distance. The times at which $d_{k}$ crosses $\frac{1}{2}$, $\frac{1}{4}$ and $0.05$ grow at a rate consistent with $\log_{2}3\approx 1.585$ per unit of $k$ and stay well below the coupling bound, and the profiles $t\mapsto d_{k}(t)$ sharpen as $k$ grows when plotted against $t/k$ (Figure 2). The constants $c_{k}$ grow only linearly, $c_{k}\approx 0.47\,k+1.2$, so the conditional lower bound of Theorem 5.3 applies numerically.

**Table 3:** Mixing data for $P_{k}$. Columns 2–4: first $t$ with $d_{k}(t)\leq\varepsilon$. For $k\leq 8$ the maximum defining $d_{k}$ is taken over all $3^{k}$ initial states; for $9\leq k\leq 12$ it is taken over nine initial states ($1,2,4,5,7,-1,-2,\pm\frac{1}{2}$), so that those entries are lower bounds. Column 5: smallest $t$ with $\mathbb{P}(\Bin(t,\frac{1}{2})<k)\leq\frac{1}{4}$.

| $k$ | $\varepsilon=\frac{1}{2}$ | $\varepsilon=\frac{1}{4}$ | $\varepsilon=0.05$ | coupling | $k\log_{2}3$ | $2^{k}\pi_{k}(-1)$ | $c_{k}$ |
|----|----|----|----|----|----|----|----|
| 1 | 1 | 2 | 5 | 2 | 1.58 | 1.3333 | 1.6667 |
| 2 | 3 | 4 | 5 | 5 | 3.17 | 1.3968 | 2.1429 |
| 3 | 4 | 5 | 8 | 7 | 4.75 | 1.4212 | 2.6044 |
| 4 | 6 | 7 | 9 | 10 | 6.34 | 1.4358 | 3.0686 |
| 5 | 7 | 8 | 11 | 12 | 7.92 | 1.4456 | 3.5342 |
| 6 | 9 | 10 | 13 | 14 | 9.51 | 1.4509 | 4.0003 |
| 7 | 10 | 12 | 15 | 16 | 11.09 | 1.4543 | 4.4658 |
| 8 | 12 | 14 | 17 | 18 | 12.68 | 1.4567 | 4.9317 |
| 9 | 13 | 15 | 18 | 21 | 14.26 | 1.4587 | 5.3984 |
| 10 | 15 | 17 | 20 | 23 | 15.85 | 1.4598 | 5.8658 |
| 11 | 17 | 19 | 22 | 25 | 17.43 | 1.4606 | 6.3340 |
| 12 | 18 | 20 | 24 | 27 | 19.02 | 1.4613 | 6.8029 |

**Figure 2:** Worst-case total-variation distance to stationarity against $t/k$ (for $k=12$, maximum over the nine initial states of Table 3). The dashed line marks $t/k=\log_{2}3$.

**Conjecture 5.4 (Cutoff).** The chains $P_{k}$ exhibit a total-variation cutoff at $k\log_{2}3$: for every $\eta>0$, $d_{k}\bigl((1-\eta)k\log_{2}3\bigr)\to 1$ and $d_{k}\bigl((1+\eta)k\log_{2}3\bigr)\to 0$ as $k\to\infty$.

The heuristic is entropic: $t$ fair bits can select at most $2^{t}$ residues, and $\pi_{k}$ is spread over about $3^{k}$ of them. The lower half of the conjecture would follow from $c_{k}=2^{o(k)}$; the upper half is a statement of equidistribution at the finest scale, of the same nature as the fine-scale mixing estimate that is the technical heart of [25], and appears to be difficult.

**Remark 5.5 (Unbounded densities).** By Proposition 4.2(d), $\max_{x}3^{k}\pi_{k}(x)\geq\frac{4}{3}(\frac{3}{2})^{k}$: the densities of the Syracuse laws with respect to the uniform measure are unbounded, with a spike at $-1$ (and, by stationarity, smaller spikes at its images under compositions of $\varphi_{0},\varphi_{1}$). The seventh column of Table 3 shows $2^{k}\pi_{k}(-1)$ approaching its limit $C_{*}\approx 1.4622$ (Theorem 4.5); for every $k\leq 16$ the maximum of $\pi_{k}$ is attained at $-1$ (Section 4.1). The slow, apparently linear growth of $c_{k}$ raises the question whether the limiting density is square integrable; see Section 5.1.

### 5.1 Collision constants and an improved lower bound

Write $\hat{\pi}_{k}(\xi)=\mathbb{E}\,e(\xi X_{k}/3^{k})$, with $e(u)=e^{2\pi iu}$, for the Fourier transform of $\pi_{k}$, with $X_{k}$ as in (6), and $\rho_{k}=\sum_{x}\pi_{k}(x)^{2}$, so that $c_{k}=3^{k}\rho_{k}$ and $\rho_{k}=\mathbb{P}(X_{k}=X^{\prime}_{k})$ for an independent copy $X^{\prime}_{k}$.

**Theorem 5.6 (Collision constants).**

1.  $c_{k}=c_{k-1}+s_{k}$, where $s_{k}=\sum_{u\in(\mathbb{Z}/3^{k}\mathbb{Z})^{\times}}|\hat{\pi}_{k}(u)|^{2}\geq 0$ and $c_{0}=1$. In particular $(c_{k})$ is non-decreasing.

2.  $c_{a+b}\leq c_{a}\,c_{b}$ for all $a,b\geq 0$.

3.  The limit $\gamma=\lim_{k\to\infty}c_{k}^{1/k}=\inf_{k}c_{k}^{1/k}$ exists, and $1\leq\gamma\leq c_{r}^{1/r}$ for every $r\geq 1$; in particular $\gamma\leq c_{1}=\frac{5}{3}$.

*Proof.* (i) By Parseval, $c_{k}=\sum_{\xi\in\mathbb{Z}/3^{k}}|\hat{\pi}_{k}(\xi)|^{2}$. A non-unit frequency is $\xi=3\xi^{\prime}$ with $\xi^{\prime}\in\mathbb{Z}/3^{k-1}$, and $\hat{\pi}_{k}(3\xi^{\prime})=\hat{\pi}_{k-1}(\xi^{\prime})$ because $X_{k}\bmod 3^{k-1}=X_{k-1}$. Hence the non-unit frequencies contribute exactly $c_{k-1}$.

\(ii\) Let $\mathcal{F}_{a}=\sigma(g_{1},\dots,g_{a})$. Splitting the sum defining $X_{a+b}$ after $a$ terms gives $X_{a+b}\equiv L+3^{a}(c+uY)\pmod{3^{a+b}}$, where $L=X_{a}\in\mathbb{Z}/3^{a}$, the residue $c\in\mathbb{Z}/3^{b}$ and the unit $u=2^{-(g_{1}+\dots+g_{a})}$ are $\mathcal{F}_{a}$-measurable, and $Y$ is independent of $\mathcal{F}_{a}$ with law $\pi_{b}$. For an independent primed copy, conditionally on $\mathcal{F}_{a}\vee\mathcal{F}^{\prime}_{a}$,

$$\mathbb{P}(c+uY=c^{\prime}+u^{\prime}Y^{\prime})=\sum_{v}\mathbb{P}(c+uY=v)\,\mathbb{P}(c^{\prime}+u^{\prime}Y^{\prime}=v)\leq\rho_{b}$$

by Cauchy–Schwarz, since $y\mapsto c+uy$ is a bijection of $\mathbb{Z}/3^{b}$. Hence $\rho_{a+b}\leq\rho_{b}\mathbb{P}(L=L^{\prime})=\rho_{a}\rho_{b}$.

\(iii\) Fekete’s lemma applied to $\log c_{k}$; and $c_{k}\geq c_{0}=1$ by (i). ∎

Equivalently, $s_{k}=3^{k}\sum_{y}\sum_{x\equiv y}(\pi_{k}(x)-\frac{1}{3}\pi_{k-1}(y))^{2}$, with $y$ running over $\mathbb{Z}/3^{k-1}$ and $x$ over its three lifts: $s_{k}$ measures how far the top $3$-adic digit is from uniform, given the lower ones. Table 4 lists $c_{k}$ for $k\leq 16$. The values for $k\leq 5$ were computed in exact rational arithmetic, the others by iterating the identity $\pi_{k}=\frac{1}{2}R(\mu_{k}+\pi_{k})$, where $R$ is the push-forward by $x\mapsto x/2$ and $\mu_{k}$ is the law of $1+3X^{\prime}_{k-1}$; this iteration contracts at rate $\frac{1}{2}$ and was run to absolute accuracy $10^{-23}$ per atom.

**Table 4:** Collision constants of the Syracuse laws.

| $k$ | $c_{k}$ | $s_{k}$ | $\frac{1}{k}\log_{2}c_{k}$ | $k$ | $c_{k}$ | $s_{k}$ | $\frac{1}{k}\log_{2}c_{k}$ |
|----|----|----|----|----|----|----|----|
| 1 | $5/3$ | 0.66667 | 0.7370 | 9 | 5.398402 | 0.46666 | 0.2703 |
| 2 | $15/7$ | 0.47619 | 0.5498 | 10 | 5.865789 | 0.46739 | 0.2552 |
| 3 | 2.604432 | 0.46157 | 0.4603 | 11 | 6.333958 | 0.46817 | 0.2421 |
| 4 | 3.068646 | 0.46421 | 0.4044 | 12 | 6.802899 | 0.46894 | 0.2305 |
| 5 | 3.534161 | 0.46551 | 0.3643 | 13 | 7.272514 | 0.46961 | 0.2202 |
| 6 | 4.000330 | 0.46617 | 0.3334 | 14 | 7.742768 | 0.47025 | 0.2109 |
| 7 | 4.465821 | 0.46549 | 0.3084 | 15 | 8.213596 | 0.47083 | 0.2025 |
| 8 | 4.931742 | 0.46592 | 0.2878 | 16 | 8.684948 | 0.47135 | 0.1949 |

**Conjecture 5.7 (Linear growth).** $s_{k}\to\sigma$ for some $\sigma\approx 0.47$. Consequently $c_{k}\sim\sigma k$ and $\gamma=1$: the Syracuse measure on $\mathbb{Z}_{3}^{\times}$ has no square-integrable density, but its collision constants grow only linearly.

Since $s_{k}$ is not monotone ($s_{7}<s_{6}$), Theorem 5.6 alone does not decide whether $c_{k}$ is bounded.

**Theorem 5.8 (Improved lower bound).** For all $r,k\geq 1$ and $\varepsilon\in(0,1)$,

$$t^{(k)}_{\mathrm{mix}}(\varepsilon)\ \geq\ k\Bigl(\log_{2}3-\frac{\log_{2}c_{r}}{r}\Bigr)-\log_{2}c_{r-1}-2\log_{2}\frac{1}{1-\varepsilon}.$$

*Proof.* Write $k=mr+s$ with $0\leq s<r$. By Theorem 5.6, $c_{k}\leq c_{r}^{m}c_{s}\leq c_{r}^{k/r}c_{r-1}$. By Theorem 5.3, $d_{k}(t)>\varepsilon$ whenever $2^{t}c_{k}3^{-k}<(1-\varepsilon)^{2}$, which holds for every $t$ below the stated bound. ∎

**Corollary 5.9.** For every $\varepsilon\in(0,1)$, $\liminf_{k}t^{(k)}_{\mathrm{mix}}(\varepsilon)/k\geq\log_{2}3-\log_{2}\gamma$. Explicitly:

1.  with $r=1$ (by hand, $c_{1}=\frac{5}{3}$), the constant is $\log_{2}\frac{9}{5}\approx 0.8480$;

2.  with $r=5$ (exact rational arithmetic), it is at least $1.2206$;

3.  with $r=16$ (computer-assisted, $c_{16}\leq 8.6850$), it is at least $1.3900$, and $\gamma\leq 1.1447$.

These improve the constant $\log_{2}\frac{3}{2}\approx 0.585$ of Theorem 5.3 towards the conjectured $\log_{2}3\approx 1.585$; the observed mixing times in Table 3 grow at about $1.6k$–$1.75k$. Under Conjecture 5.7 the lower half of Conjecture 5.4 follows. The upper bound $2k+O(\sqrt{k})$ is unchanged; improving it requires equidistribution of the top digits under carries, which is of the same nature as Tao’s fine-scale mixing [25].

## 6 Terminal forms

We now turn to the second statistic. If the orbit of $n$ contains a power of $2$, let $\tau(n)$ be the first power of $2$ in the sequence $n,T(n),T^{2}(n),\dots$, and for a form $r\in\{\mathfrak{a},\dots,\mathfrak{f}\}$ let

$$N_{r}=\{n\in\mathbb{N}:\ \tau(n)\text{ exists and has form }r\},\qquad\Freq_{r}(N)=\frac{|N_{r}\cap[1,N]|}{N}.$$

Let $q_{k}=(4^{k}-1)/3=1+4+\dots+4^{k-1}$, so that $q_{1}=1$, $q_{2}=5$, $q_{3}=21$, $q_{4}=85$, $q_{5}=341$.

**Lemma 6.1.** Suppose $\tau(n)$ exists and $n$ is not a power of $2$. Then the term preceding $\tau(n)$ in the trajectory of $n$ is $q_{k}$ for some $k\geq 2$, and $\tau(n)=2^{2k-1}$. Moreover $q_{k}\equiv k\pmod{3}$.

*Proof.* Let $m$ be the term preceding $\tau(n)=2^{s}$. If $m$ were even we would have $m=2^{s+1}$, contradicting the minimality in the definition of $\tau(n)$. Hence $m$ is odd, $(3m+1)/2=2^{s}$, and $m=(2^{s+1}-1)/3$ is an integer only for $s+1=2k$ even; $m$ is not a power of $2$, so $k\geq 2$. Finally $q_{k}=\sum_{i<k}4^{i}\equiv k\pmod{3}$. ∎

**Theorem 6.2 (Structure of the termination classes).** The termination classes are as follows.

1.  $N_{\mathfrak{b}}=\{2^{6j+2}:j\geq 0\}$, $N_{\mathfrak{d}}=\{2^{6j}:j\geq 0\}$ and $N_{\mathfrak{f}}=\{2^{6j+4}:j\geq 0\}$.

2.  $N_{\mathfrak{e}}=\{2^{6j+5}:j\geq 0\}\cup\{2^{i}q_{3j}:i\geq 0,\ j\geq 1\}$, and consequently

    $$|N_{\mathfrak{e}}\cap[1,N]|=\#\{j\geq 0:2^{6j+5}\leq N\}+\sum_{j\geq 1,\ q_{3j}\leq N}\Bigl(\left\lfloor\log_{2}(N/q_{3j})\right\rfloor+1\Bigr)=O(\log^{2}N).$$

3.  $N_{\mathfrak{a}}=\{2^{6j+3}:j\geq 0\}\cup\bigcup_{k\equiv 2\ (3)}\Pred(q_{k})$ and $N_{\mathfrak{c}}=\{2^{6j+1}:j\geq 0\}\cup\bigcup_{k\equiv 1\ (3),\,k\geq 4}\Pred(q_{k})$, the unions being disjoint.

4.  Let $\rho(N)$ be the proportion of $n\leq N$ whose trajectory reaches $1$. Then

    $$\Freq_{\mathfrak{a}}(N)+\Freq_{\mathfrak{c}}(N)=\rho(N)-O\!\Bigl(\frac{\log^{2}N}{N}\Bigr).$$

*Proof.* If $n=2^{s}$ then $\tau(n)=n$, whose form is determined by $s\bmod 6$. Otherwise Lemma 6.1 applies: $\tau(n)=2^{2k-1}$ with $n\in\Pred(q_{k})$, $k\geq 2$, and conversely, for $k\geq 2$, no element of $\Pred(q_{k})$ is a power of $2$ (the orbit of a power of $2$ consists of powers of $2$), so every $n\in\Pred(q_{k})$ has $\tau(n)=T(q_{k})=2^{2k-1}$. Now $2k-1\bmod 6$ equals $3,5,1$ for $k\equiv 2,0,1\pmod{3}$, i.e. $2^{2k-1}$ has form $\mathfrak{a},\mathfrak{e},\mathfrak{c}$ respectively. This proves (i) and (iii); the sets $\Pred(q_{k})$ are pairwise disjoint because the term preceding $\tau(n)$ is unique. For (ii), $k\equiv 0\pmod{3}$ gives $3\mid q_{k}$ by Lemma 6.1, hence $\Pred(q_{k})=\{2^{i}q_{k}\}$ by (2); counting gives the formula. Part (iv) follows since $n$ reaches $1$ if and only if $\tau(n)$ exists. ∎

**Remark 6.3 (Dependence on the choice of map).** If the original map $C$ is used instead of $T$, the first power of $2$ met by a non-power of $2$ is $3q_{k}+1=2^{2k}$ rather than $2^{2k-1}$, and the roles of the forms are rotated: $k\equiv 2,1,0\pmod{3}$ now correspond to $\mathfrak{f},\mathfrak{b},\mathfrak{d}$. The partition of the integers according to $k\bmod 3$ is the same; only its labelling by forms changes.

**Remark 6.4 (What is and is not known about the limits).** By (iv), $\Freq_{\mathfrak{a}}(N)+\Freq_{\mathfrak{c}}(N)\to 1$ holds if and only if the set of integers whose trajectory reaches $1$ has natural density $1$. This is open: the results of [16, 25] concern the minimum of an orbit, not its eventual fate, and the best unconditional lower bound for the number of $n\leq N$ reaching $1$ is $N^{0.84}$ [17]. For $N<2^{68}$ one has $\rho(N)=1$ by [6]. The existence of the individual limits of $\Freq_{\mathfrak{a}}$ and $\Freq_{\mathfrak{c}}$ is likewise open, since it concerns the densities of the sets $\Pred(q_{k})$.

Table 5 gives the exact counts for $N\leq 4\times 10^{9}$; the counts for $\mathfrak{b},\mathfrak{d},\mathfrak{e},\mathfrak{f}$ agree with the formulas of Theorem 6.2. Table 6 splits the classes $\mathfrak{a}$ and $\mathfrak{c}$ according to the last odd term. The branch at $q_{2}=5$ alone accounts for $93.77\%$ of all integers, the branch at $q_{5}=341$ for $3.80\%$ and the branch at $q_{4}=85$ for $2.38\%$.

**Table 5:** Termination classes for $n\leq N$ (first power of $2$ in the $T$-trajectory).

| $N$ | $\Freq_{\mathfrak{a}}(N)$ | $\Freq_{\mathfrak{c}}(N)$ | $|N_{\mathfrak{b}}|$ | $|N_{\mathfrak{d}}|$ | $|N_{\mathfrak{e}}|$ | $|N_{\mathfrak{f}}|$ |
|----|----|----|----|----|----|----|
| $10$ | 0.7000 | 0.1000 | 1 | 1 | 0 | 0 |
| $10^{2}$ | 0.8900 | 0.0300 | 1 | 2 | 4 | 1 |
| $10^{3}$ | 0.9590 | 0.0290 | 2 | 2 | 7 | 1 |
| $10^{4}$ | 0.97390 | 0.02400 | 2 | 3 | 14 | 2 |
| $10^{5}$ | 0.97478 | 0.02490 | 3 | 3 | 23 | 3 |
| $10^{6}$ | 0.976082 | 0.023875 | 3 | 4 | 33 | 3 |
| $10^{7}$ | 0.976114 | 0.023881 | 4 | 4 | 44 | 4 |
| $10^{8}$ | 0.976161 | 0.023838 | 5 | 5 | 60 | 4 |
| $10^{9}$ | 0.976131 | 0.023869 | 5 | 5 | 75 | 5 |
| $2\times 10^{9}$ | 0.976129 | 0.023871 | 5 | 6 | 80 | 5 |
| $4\times 10^{9}$ | 0.976125 | 0.023875 | 5 | 6 | 85 | 5 |

**Table 6:** Empirical densities $\delta_{k}(N)=|\Pred(q_{k})\cap[1,N]|/N$ of the terminal branches, the normalised values $q_{k}\delta_{k}/\kappa$ with $\kappa=2/\log\frac{4}{3}$ at $N=4\times 10^{9}$, and the Syracuse densities $9\pi_{2}$ and $3^{6}\pi_{6}$ at $q_{k}$ (see Section 7).

| $k$ | $q_{k}$ | form | $q_{k}\bmod 9$ | $\delta_{k}(10^{9})$ | $\delta_{k}(4\times 10^{9})$ | $q_{k}\delta_{k}/\kappa$ | $9\pi_{2},\ 3^{6}\pi_{6}$ |
|----|----|----|----|----|----|----|----|
| 2 | 5 | $\mathfrak{a}$ | 5 | $9.377\times 10^{-1}$ | $9.377\times 10^{-1}$ | 0.674 | 0.571, 0.702 |
| 4 | 85 | $\mathfrak{c}$ | 4 | $2.375\times 10^{-2}$ | $2.376\times 10^{-2}$ | 0.291 | 1.571, 0.560 |
| 5 | 341 | $\mathfrak{a}$ | 8 | $3.795\times 10^{-2}$ | $3.796\times 10^{-2}$ | 1.862 | 3.143, 1.868 |
| 7 | 5461 | $\mathfrak{c}$ | 7 | $8.077\times 10^{-5}$ | $8.009\times 10^{-5}$ | 0.063 | 0.286, 0.150 |
| 8 | 21845 | $\mathfrak{a}$ | 2 | $4.860\times 10^{-4}$ | $4.853\times 10^{-4}$ | 1.525 | 2.286, 2.176 |
| 10 | 349525 | $\mathfrak{c}$ | 1 | $3.253\times 10^{-5}$ | $3.232\times 10^{-5}$ | 1.625 | 1.143, 3.569 |
| 11 | 1398101 | $\mathfrak{a}$ | 5 | $2.106\times 10^{-6}$ | $2.118\times 10^{-6}$ | 0.426 | 0.571, 0.426 |

## 7 Predecessor densities and the octave law

Theorem 6.2 reduces the termination statistics to the sizes of the predecessor sets $\Pred(q_{k})$. Table 6 shows that these sizes are far from monotone in $k$: for instance $\Pred(q_{8})$ is six times larger than $\Pred(q_{7})$ although $q_{8}\approx 4q_{7}$. We now describe a heuristic law that accounts for this and connects the two halves of the paper.

For $y\geq 1$, $k\geq 1$, $r\in\mathbb{Z}/3^{k}\mathbb{Z}$ and $N\geq 1$ let

$$V_{k,r}(y;N)=\frac{1}{N}\sum_{n\leq N}\#\bigl\{a\in\mathcal{O}(n):\ y\leq a<2y,\ a\equiv r\!\!\pmod{3^{k}}\bigr\}=\sum_{\begin{subarray}{c}y\leq a<2y\\
a\equiv r\ (3^{k})\end{subarray}}\frac{|\Pred(a)\cap[1,N]|}{N}$$

be the average number of orbit points in the octave $[y,2y)$ that lie in the class $r$.

**Conjecture 7.1 (Octave law).** For every $k\geq 1$ and $r\in\mathbb{Z}/3^{k}\mathbb{Z}$,

$$\lim_{y\to\infty}\ \liminf_{N\to\infty}V_{k,r}(y;N)=\lim_{y\to\infty}\ \limsup_{N\to\infty}V_{k,r}(y;N)=\frac{2\log 2}{\log(4/3)}\ \pi_{k}(r).$$

### 7.1 Heuristic derivation

By Lemma 2.1 and Theorem 4.1, the initial segment of the trajectory of a random integer is driven by independent fair bits: each bit multiplies the current value by $\frac{1}{2}$ or (essentially) $\frac{3}{2}$ and simultaneously moves the residue modulo $3^{k}$ by $\varphi_{0}$ or $\varphi_{1}$. The pair (residue, logarithm of the value) is thus a Markov additive process whose additive part has increments $-\log 2$ and $\log\frac{3}{2}$, with mean $-\frac{1}{2}\log\frac{4}{3}$ under the stationary law and non-lattice support. If this description remained valid down to height $y$, the Markov renewal theorem [5, Ch. VII] would give, for the expected number of visits to a window of logarithmic length $\ell$ in residue class $r$, the value $\ell\,\pi_{k}(r)/(\frac{1}{2}\log\frac{4}{3})$; with $\ell=\log 2$ this is the conjecture. Summing over $r$, the predicted number of orbit points per octave is $2\log 2/\log\frac{4}{3}\approx 4.8188$, which is the classical prediction $\kappa\log n$, $\kappa=2/\log\frac{4}{3}\approx 6.952$, for the total stopping time [21, 7, 15]. The rigorous description is only available for the first $\log_{2}N$ steps of the trajectories of $n\leq N$, during which a typical trajectory descends only to height about $N^{\log 3/\log 4}$ [16]; the conjecture asserts that the same statistics persist at every sufficiently large fixed height.

### 7.2 What can be proved

Let $\mu=\frac{1}{2}\log\frac{4}{3}$ and $\kappa_{\mathrm{oct}}=\log 2/\mu=2\log 2/\log\frac{4}{3}=1/(1-\log_{2}\sqrt{3})\approx 4.8188$.

**Theorem 7.2 (First-passage octave law).** Fix $k\geq 1$, a unit $r\in\mathbb{Z}/3^{k}\mathbb{Z}$ and $\theta\in(\log 3/\log 4,1)$. For $N\geq 3$ let $J=J(N)$ be the largest integer with $2^{J}3^{k}\leq N/(\log N)^{3}$, and put

$$V_{N}(n)=\#\{0\leq i\leq J:\ N^{\theta}\leq T^{i}(n)<2N^{\theta},\ T^{i}(n)\equiv r\!\!\pmod{3^{k}}\}.$$

Then $\displaystyle\lim_{N\to\infty}\frac{1}{N}\sum_{n\leq N}V_{N}(n)=\kappa_{\mathrm{oct}}\,\pi_{k}(r)$. Summing over $r$, the mean number of orbit points in $[N^{\theta},2N^{\theta})$ during the first $J$ steps tends to $\kappa_{\mathrm{oct}}$.

*Proof.* *Step 1 (exact model).* Let $M=2^{J}3^{k}$ and write $n=Mq+\alpha$ with $0\leq\alpha<M$. Conditionally on $q<\lfloor N/M\rfloor$, $\alpha$ is uniform. Hence, by Lemmas 2.1 and 4.1, the parity bits $\varepsilon_{0},\dots,\varepsilon_{J-1}$ of $n$ are independent fair bits, independent of $q$, and $R_{i}=T^{i}(n)\bmod 3^{k}$ is the chain $P_{k}$ driven by them from a uniform start. Put $S_{i}=\sum_{l<i}\xi_{l}$ with $\xi_{l}=\log\frac{3}{2}$ if $\varepsilon_{l}=1$ and $\xi_{l}=-\log 2$ otherwise: a random walk with i.i.d. increments of mean $-\mu$, and $(R_{i},S_{i})$ is a Markov additive process.

*Step 2 (heights).* Since $(3x+1)/2=\frac{3}{2}x(1+\frac{1}{3x})$, we have $\log T^{i}(n)=\log n+S_{i}+\Delta_{i}$ with $0\leq\Delta_{i}\leq\sum_{l<i,\ \varepsilon_{l}=1}1/(3T^{l}(n))$; in particular $T^{l}(n)\geq ne^{S_{l}}$.

*Step 3 (negligible sets).* The integers with $q<Q:=\log N$ number at most $MQ\leq N/(\log N)^{2}$; since $V_{N}\leq J+1=O(\log N)$, they contribute $o(1)$. For $q\geq Q$, $\log n=\log(Mq)+O(1/Q)$ is independent of the bits, and its distance to the window, $D=\log n-\theta\log N$, satisfies $D\geq(1-\theta)\log N-2\log\log N-O(1)\to\infty$ uniformly.

*Step 4 (renewal).* The modulating chain is finite, irreducible and aperiodic on the units ($-1$ is a fixed point of $\varphi_{1}$, and every unit is reachable). The increments are non-arithmetic: the cycle at $-1$ has increment $\log\frac{3}{2}$, the $\varphi_{0}$-cycle through all units has increment $-2\cdot 3^{k-1}\log 2$, and their ratio is irrational. By the Markov renewal theorem [14, 2], the expected number of $i\geq 0$ with $S_{i}\in[-D,-D+\log 2)$ and $R_{i}=r$ tends to $\log 2\cdot\pi_{k}(r)/\mu=\kappa_{\mathrm{oct}}\pi_{k}(r)$ as $D\to\infty$, uniformly in the starting residue; for windows of length $h$ the limit is $h\,\pi_{k}(r)/\mu$.

*Step 5 (truncation at $J$).* Since $J\mu=(1+o(1))\mu\log N/\log 2$ and $D\leq(1-\theta)\log N$, the hypothesis $\theta>\log 3/\log 4$ is exactly $J\mu\geq(1+\delta)D$ for some $\delta>0$. Hoeffding’s inequality for the walk gives $\sum_{i>J}\mathbb{P}(S_{i}\geq-D-\log 2)\leq\sum_{i>J}e^{-ci}\to 0$, so visits after time $J$ are negligible in the model.

*Step 6 (model versus orbit).* The residues $R_{i}$ are exact; the heights differ by $\Delta_{i}\leq J\,e^{-m_{i}}/(3n)$, where $m_{i}=\min_{l<i}S_{l}$. Visits at times $i$ with $\log n+m_{i}<\frac{\theta}{2}\log N$ occur only after the first time $\tau$ with $\log n+S_{\tau}<\frac{\theta}{2}\log N$, followed by a rise of at least $\frac{\theta}{2}\log N-O(1)$. By the strong Markov property at $\tau$ and the Lundberg bound $\mathbb{P}(\sup_{j}(S_{l+j}-S_{l})\geq x)\leq e^{-\gamma x}$, where $\gamma>0$ solves $\frac{1}{2}(\frac{3}{2})^{\gamma}+\frac{1}{2}2^{-\gamma}=1$, their expected number is $O(e^{-\gamma\frac{\theta}{2}\log N})\to 0$. For all other visits $\Delta_{i}\leq JN^{-\theta/2}\to 0$, so an orbit visit and a model visit can differ only when $\log n+S_{i}$ lies within $o(1)$ of an endpoint of the window; by Step 4 with $h\to 0$ the expected number of such $i$ tends to $0$. ∎

Below height $N^{\log 3/\log 4}$ the parity bits of $n$ are used up, and the later bits of the orbit are no longer independent of its past. Inselmann [13] proved that for every $\varepsilon>0$ the set of $m$ with $(\sqrt{3}/2)^{k}m^{1-\varepsilon}\leq T^{k}(m)\leq(\sqrt{3}/2)^{k}m^{1+\varepsilon}$ for all $0\leq k\leq K(m):=\log_{2}m/(1-\log_{2}\sqrt{3})$ has natural density $1$. This gives the size part of the octave law at every height, averaged over many octaves.

**Theorem 7.3 (Band-averaged octave law).** Let $0<\theta<\theta+\eta\leq 1$ and $\delta>0$. For all $m$ outside a set of natural density $0$,

$$\Bigl|\#\{0\leq k\leq K(m):\ m^{\theta}\leq T^{k}(m)<m^{\theta+\eta}\}-\kappa_{\mathrm{oct}}\,\eta\log_{2}m\Bigr|\leq\delta\log_{2}m.$$

*Proof.* Put $L=\log_{2}m$ and $c=1-\log_{2}\sqrt{3}=1/\kappa_{\mathrm{oct}}$, and apply Inselmann’s theorem with $\varepsilon<\min(\theta,c\delta/3)$. Then $\log_{2}T^{k}(m)=L-ck+O(\varepsilon L)$ uniformly for $k\leq K(m)$. The counted set contains every $k$ with $L-ck\in[\theta L+\varepsilon L,(\theta+\eta)L-\varepsilon L)$ and is contained in the set of $k$ with $L-ck\in[\theta L-\varepsilon L,(\theta+\eta)L+\varepsilon L)$. These are intervals of length $(\eta\mp 2\varepsilon)L/c$ inside $[0,K(m)]$ (because $\theta>\varepsilon$), so the count is $\eta L/c+O(\varepsilon L/c)+O(1)$. ∎

At single-octave resolution, and with residues, we can go below $N^{\log 3/\log 4}$ only conditionally. Let $\mathbf{N}_{y}$ be log-uniform on the odd integers in $[y,y^{\alpha}]$ and $\Pass_{x}$ the first point of the orbit at or below $x$, as in [25]. Tao’s Proposition 1.11 gives $d_{\rm TV}(\Pass_{x}(\mathbf{N}_{x^{\alpha}}),\Pass_{x}(\mathbf{N}_{x^{\alpha^{2}}}))\ll\log^{-c}x$, and his §3 chains such comparisons across scales. We use the chained form:

\(S\) *For $\alpha>1$ close to $1$: $d_{\rm TV}\bigl(\Pass_{x}(\mathbf{N}_{y}),\Pass_{x}(\mathbf{N}_{x^{\alpha}})\bigr)\ll\log^{-c}x$, uniformly in $y\geq x^{\alpha}$.*

**Proposition 7.4 (Logarithmic density, conditional on (S)).** Fix $k$, a unit $r$ modulo $3^{k}$ and $\theta\in(0,1)$, and put $X=y^{\theta}$. Count the orbit points of $\mathbf{N}_{y}$ in $[X,2X)$ congruent to $r$ modulo $3^{k}$, between the first passage below $X2^{M}$ and the first passage below $X2^{-M}$. The expected count tends to $\kappa_{\mathrm{oct}}\pi_{k}(r)$ as $y\to\infty$ and then $M\to\infty$.

*Sketch.* Put $x=X2^{M}$; there are no visits to $[X,2X)$ before the first passage below $x$. By (S), the law of the passage point is within $O(\log^{-c}x)$ in total variation of the one obtained from $\mathbf{N}_{x^{\alpha}}$, and the count is a function of the passage point bounded by $O(M)$. For $\mathbf{N}_{x^{\alpha}}$ the passage occurs after at most about $(\alpha^{2}-1)\kappa_{\mathrm{oct}}\log_{2}x$ steps, which is less than $(1-\delta)\alpha\log_{2}x$ for $\alpha$ close to $1$; so the parity bits up to the passage, and for $\gg\log x$ steps after it, are exactly independent fair bits (Lemmas 2.1 and 4.1), and by then the residue has mixed to $\pi_{k}$. The descent from $x$ to $X2^{-M}$ takes $O(M)$ further steps, during which the orbit is exactly the Markov additive process of Theorem 7.2, and the Markov renewal theorem gives the limit as $M\to\infty$, uniformly in the overshoot. ∎

We have not verified (S) line by line against [25, §3]. A natural-density version of Proposition 7.4 would follow in the same way from a natural-density analogue of (S), which is what a natural-density version of Tao’s theorem must supply (Section 4.2).

### 7.3 Numerical evidence

We tested Conjecture 7.1 in two ways. First, exhaustively: for every $n\leq N=4\times 10^{9}$ we recorded the first orbit point below $2^{15}$, from which $|\Pred(a)\cap[1,N]|$ is obtained for every $a<2^{15}$. Second, by simulation at larger heights: we followed the complete trajectories of $6\times 10^{4}$ random $90$-bit integers and counted orbit points in the octaves $[2^{j},2^{j+1})$, $16\leq j<60$. The results are given in Table 7. At heights $2^{27}$ and above the number of points per octave agrees with $4.8188$ to within $0.004$, and the distribution over the six forms agrees with (8) to within $6\times 10^{-4}$ in total variation (and to within $9\times 10^{-4}$ modulo $27$), which is the order of the sampling error. At small heights the statistics are visibly lumpy and converge as $y$ grows.

**Table 7:** Orbit points per octave and their distribution over the six forms. Top: exhaustive, $n\leq 4\times 10^{9}$, octave $[2^{j},2^{j+1})$. Bottom: $6\times 10^{4}$ random $90$-bit starting values, averaged over the indicated range of octaves. Last column: total-variation distance between the observed distribution and $\pi_{2}$.

| octaves | points | $\mathfrak{a}$ | $\mathfrak{c}$ | $\mathfrak{b}$ | $\mathfrak{d}$ | $\mathfrak{e}$ | $\mathfrak{f}$ | TV |
|----|----|----|----|----|----|----|----|----|
| $j=10$ | 5.610 | 0.3843 | 0.2465 | 0.1948 | 0.0877 | 0.0562 | 0.0305 | 0.0553 |
| $j=11$ | 6.017 | 0.4739 | 0.1720 | 0.1761 | 0.1014 | 0.0529 | 0.0236 | 0.1262 |
| $j=12$ | 4.736 | 0.3811 | 0.2343 | 0.1544 | 0.1338 | 0.0633 | 0.0331 | 0.0401 |
| $j=13$ | 4.655 | 0.3339 | 0.2631 | 0.1761 | 0.1257 | 0.0686 | 0.0326 | 0.0166 |
| $j=14$ | 4.722 | 0.3432 | 0.2518 | 0.1808 | 0.1279 | 0.0643 | 0.0319 | 0.0082 |
| $16\leq j<27$ | 4.773 | 0.3475 | 0.2545 | 0.1744 | 0.1279 | 0.0637 | 0.0320 | 0.0019 |
| $27\leq j<38$ | 4.816 | 0.3490 | 0.2541 | 0.1747 | 0.1271 | 0.0635 | 0.0317 | 0.0003 |
| $38\leq j<49$ | 4.822 | 0.3492 | 0.2541 | 0.1745 | 0.1271 | 0.0634 | 0.0317 | 0.0002 |
| $49\leq j<60$ | 4.822 | 0.3497 | 0.2538 | 0.1745 | 0.1268 | 0.0634 | 0.0318 | 0.0005 |
| prediction | 4.819 | 0.3492 | 0.2540 | 0.1746 | 0.1270 | 0.0635 | 0.0317 |  |

Table 8 tests the octave law in the setting of Theorems 7.2 and 7.3, with starting values drawn uniformly (natural density). In the first-passage setting the deficit at small $N$ comes from orbits that have not yet crossed the window by step $J$; it disappears as $N$ grows, more slowly as $\theta$ approaches $\log 3/\log 4\approx 0.79$, as Step 5 of the proof predicts. Below that height the law shows no change at all: the threshold is a limitation of the proofs, not of the phenomenon.

**Table 8:** Orbit points per octave, four octaves around $N^{\theta}$, and total-variation distance of their residues modulo $9$ to $\pi_{2}$. Top: only the first $J$ steps counted, $n$ uniform among $B$-bit integers. Bottom: $n$ uniform among $400$-bit integers ($3000$ samples), whole first descent. Prediction: $4.8188$ and $0$.

| $\theta$ | $N$                 | samples | points per octave | TV to $\pi_{2}$ |
|----------|---------------------|---------|-------------------|-----------------|
| 0.90     | $2^{100}$ ($J=87$)  | 20000   | 3.974             | 0.0133          |
| 0.90     | $2^{200}$ ($J=185$) | 10000   | 4.614             | 0.0028          |
| 0.90     | $2^{800}$ ($J=781$) | 2500    | 4.837             | 0.0015          |
| 0.85     | $2^{100}$ ($J=87$)  | 20000   | 2.934             | 0.0250          |
| 0.85     | $2^{800}$ ($J=781$) | 2500    | 4.662             | 0.0035          |
| 0.75     | $2^{400}$           | 3000    | 4.863             | 0.0040          |
| 0.60     | $2^{400}$           | 3000    | 4.836             | 0.0032          |
| 0.45     | $2^{400}$           | 3000    | 4.750             | 0.0027          |
| 0.30     | $2^{400}$           | 3000    | 4.865             | 0.0020          |
| 0.15     | $2^{400}$           | 3000    | 4.837             | 0.0021          |

### 7.4 Consequences for the terminal branches

Formally differentiating the octave law suggests the pointwise approximation

$$\frac{|\Pred(a)\cap[1,N]|}{N}\ \approx\ \kappa\,\frac{h(a)}{a},\qquad\kappa=\frac{2}{\log(4/3)}, \tag{13}$$

where $h$ stands for the density of the Syracuse law near $a$, approximated by $3^{m}\pi_{m}(a\bmod 3^{m})$. This cannot hold literally: by Remark 5.5 the densities $3^{m}\pi_{m}$ do not converge uniformly, and for small $a$ the additive term in $3n+1$ is not negligible. Nevertheless it captures the main variation. For $2^{12}\leq a<2^{15}$, $3\nmid a$, the correlation coefficient between the logarithms of $a\,|\Pred(a)\cap[1,N]|/(\kappa N)$ and of $3^{m}\pi_{m}(a\bmod 3^{m})$ rises steadily from $0.69$ at $m=2$ to $0.945$ at $m=10$ (from $0.27$ to $0.71$ without logarithms), and the mean of the former quantity is $1.46$, against the value $\frac{3}{2}$ predicted by the octave law (units make up two thirds of the integers and carry all the mass). The last two columns of Table 6 compare both sides of (13) for $a=q_{k}$. The residues of the $q_{k}$ modulo $9$ are periodic in $k$ with period $9$; those with $k\equiv 2\pmod{3}$ run through $5,8,2$ (forms $\mathfrak{e},\mathfrak{a},\mathfrak{c}$, of Syracuse mass $\frac{4}{63},\frac{22}{63},\frac{16}{63}$) and those with $k\equiv 1\pmod{3}$ through $1,4,7$ (forms $\mathfrak{d},\mathfrak{b},\mathfrak{f}$, of mass $\frac{8}{63},\frac{11}{63},\frac{2}{63}$). The exceptionally thin branch at $q_{7}=5461\equiv 7\pmod{9}$ sits in the lightest of the six forms, and the heavy branches at $q_{5}$ and $q_{8}$ in the two heaviest.

The picture that emerges is as follows. The partition of the integers into terminal branches is governed by two factors: the factor $1/q_{k}$, which makes the first branch $q_{2}=5$ dominant, and a $3$-adic factor given by the Syracuse density at $q_{k}$, which modulates the remaining ones. The six forms thus appear twice: as the residue of the terminal power $2^{2k-1}$, which labels the classes, and as the residue of the last odd term $q_{k}$, which governs their sizes.

**Conjecture 7.5 (Terminal constants).** For every $k\geq 2$ with $3\nmid k$ the set $\Pred(q_{k})$ has a natural density $\delta_{k}>0$, $\sum_{k}\delta_{k}=1$, and

$$\lim_{N\to\infty}\Freq_{\mathfrak{a}}(N)=\alpha=\sum_{k\equiv 2\ (3)}\delta_{k},\qquad\lim_{N\to\infty}\Freq_{\mathfrak{c}}(N)=1-\alpha=\sum_{k\equiv 1\ (3),\ k\geq 4}\delta_{k}.$$

Numerically $\delta_{2}\approx 0.9377$, $\delta_{4}\approx 0.02376$, $\delta_{5}\approx 0.03796$ and $\alpha\approx 0.9761$.

The empirical frequencies still fluctuate in the fifth decimal place at $N=4\times 10^{9}$ (Table 5), so we do not claim more digits. We know of no closed form for $\alpha$; in view of (2), the densities $w(a)$ of the sets $\Pred(a)$, if they exist, satisfy the infinite linear system $w(a)=w(2a)+\mathbf{1}[a\equiv 2\ (3)]\,w(\frac{2a-1}{3})$, of which (13) describes the expected behaviour at infinity.

### 7.5 Lower bounds for predecessor counts

Let $\pi_{a}(x)=|\Pred(a)\cap[1,x]|$. Krasikov and Lagarias [17] proved $\pi_{a}(x)\geq x^{0.84}$ for $3\nmid a$ from a system of difference inequalities indexed by residues modulo $3^{k}$, with $k=11$. In their linear program $L_{k}(\lambda)$, for $m\equiv 2\pmod{3}$ modulo $3^{k}$ and $\alpha=\log_{2}3$,

$$c_{m}\leq\lambda^{-2}c_{4m}+\begin{cases}\lambda^{\alpha-2}\min c_{(4m-2)/3},&m\equiv 2\ (9),\\
0,&m\equiv 5\ (9),\\
\lambda^{\alpha-1}\min c_{(2m-1)/3},&m\equiv 8\ (9),\end{cases}$$

with the minima over the three lifts modulo $3^{k}$, and a positive solution for $\lambda\in[1,2]$ gives $\pi_{a}(x)\geq x^{\gamma}$ for every $\gamma<\log_{2}\lambda$ [17, Thm. 2.2]. The right-hand side $F_{\lambda}(c)$ is monotone, positively homogeneous and concave, so feasibility amounts to the cone spectral radius of $F_{\lambda}$ being at least $1$, and any $c>0$ with $F_{\lambda}(c)\geq c$ is a certificate. Solving by damped power iteration and bisection in $\lambda$ reproduces all ten values of [17, Table 2] to within $10^{-6}$ (Table 9).

**Table 9:** The Krasikov–Lagarias exponents $\gamma_{k}=\log_{2}\lambda_{k}$.

| $k$ | variables | $\lambda_{k}$ (power iteration) | $\lambda_{k}$ in [17] | $\gamma_{k}$ |
|----|----|----|----|----|
| 2 | 3 | 1.3534001 | 1.3534010 | 0.43659 |
| 4 | 27 | 1.6122874 | 1.6122870 | 0.68911 |
| 6 | 243 | 1.6944520 | 1.6944520 | 0.76082 |
| 8 | 2 187 | 1.7449635 | 1.7449630 | 0.80320 |
| 10 | 19 683 | 1.7771263 | 1.7771270 | 0.82955 |
| 11 | 59 049 | 1.7922310 | 1.7922310 | 0.84176 |
| 12 | 177 147 | 1.8064236 | — | 0.85314 |
| 13 | 531 441 | 1.8188238 | — | 0.86301 |
| 14 | 1 594 323 | 1.8307724 | — | 0.87245 |
| 15 | 4 782 969 | 1.8419684 | — | 0.88125 |

**Theorem 7.6 (computer-assisted).** For every $a\geq 1$ with $3\nmid a$ and every $\gamma<0.8812$, $\pi_{a}(x)\geq x^{\gamma}$ for all sufficiently large $x$.

*Verification.* For $k=15$ and $\lambda=1.84196$ we computed $c$, scaled it to integers $C_{m}\geq 10^{15}$, and checked all $4\,782\,969$ inequalities in exact integer arithmetic, with $\lambda^{-2}$ exact and $\lambda^{\alpha-2},\lambda^{\alpha-1}$ replaced by rational lower bounds ($60$-digit evaluation, a relative margin of $10^{-40}$ subtracted, then rounded down; this is legitimate because these coefficients enter positively). The same check passes for $k=12,13,14$ with $\lambda=1.80642$, $1.81882$, $1.83077$. The theorem follows from [17, Thm. 2.2], as $\log_{2}1.84196=0.88124$. As a test of the checker, raising a single entry of the $k=12$ certificate by $0.1\%$ produces one violation, and raising $\lambda$ to $1.80650>\lambda_{12}$ produces $128\,399$. ∎

**Remark 7.7 (2026 announcements).** Theorem 7.6 is not a record; it is an independent confirmation, with a different solver and an independent exact checker, that the method beats $x^{0.84}$ as $k$ grows. Larger exponents have been announced, with AI assistance and not yet refereed: $x^{0.90}$ at $k=18$ [22] and $x^{0.914}$ at $k=20$, both with Lean-checked certificates, and $x^{0.925}$ certified at $k=22$ [24]. The defect $1-\gamma_{k}$ ($0.1276$ at $k=14$, $0.1188$ at $k=15$, and $0.097$, $0.086$, $0.075$ reported at $k=18,20,22$) is consistent with $\gamma_{k}\to 1$. But each fixed $k$ gives a bound $x^{\gamma_{k}}$ with $\gamma_{k}<1$, so this method can never give positive density. A positive lower density of every $\Pred(a)$, $3\nmid a$, has been announced by Mazur [23], with a different construction; parts of that argument, including an analytic proposition, are not formally verified.

## 8 Other maps

For odd $q\geq 3$ let $X^{(q)}_{k}=\sum_{i=1}^{k}q^{i-1}2^{-(g_{1}+\dots+g_{i})}\in\mathbb{Z}/q^{k}\mathbb{Z}$, with law $\pi^{(q)}_{k}$. By the argument of Proposition 4.2, this is the stationary law of the chain $r\mapsto r/2$, $r\mapsto(qr+1)/2$ on $\mathbb{Z}/q^{k}$. The fixed point of the odd step is $x_{q}^{*}=-1/(q-2)$, a unit because $\gcd(q-2,q)=1$; for $q=3$ it is $-1$.

**Theorem 8.1 (Winkler’s theorem for all odd $q$).** For every odd $q\geq 3$ the sequence $2^{k}\pi^{(q)}_{k}(x_{q}^{*})$ is non-decreasing and converges to a constant $C_{q}^{*}>0$, with

$$2^{k}\pi^{(q)}_{k}(x_{q}^{*})=C_{q}^{*}+O\bigl(k\,\lambda_{q}^{k}\bigr),\qquad\lambda_{q}=\max\Bigl(\frac{q+4}{3q},\ \frac{729}{1024}\Bigr)<1.$$

Moreover $C_{q}^{*}=\sum_{n\in\mathcal{T}_{q}}2^{-d(n)}$, where $\mathcal{T}_{q}$ is the tree on the positive odd integers rooted at $1$ in which the children of $n$ are the integers $(2^{e}n+q-2)/q$, $e\geq 1$, with $e=1$ omitted at the root, and $d(n)$ is the sum of $e-1$ along the path to $n$.

*Proof.* Follow [27, Thm. 3, Prop. 1]. Write $X_{h}^{(q)}=2^{-g_{1}}(1+qX^{\prime})$. With $x_{0}=x_{q}^{*}$, the condition $X_{h}^{(q)}\equiv x_{0}\pmod{q^{h}}$ is equivalent to $q\mid 2^{g_{1}}n_{0}+q-2$ together with $X^{\prime}\equiv x_{1}:=-n_{1}/(q-2)\pmod{q^{h-1}}$, where $x_{i}=-n_{i}/(q-2)$, $n_{0}=1$ and $n_{i}=(2^{g_{i}}n_{i-1}+q-2)/q$; this uses that $q-2$ is a unit modulo $q^{h}$. Iterating, $X^{(q)}_{h}\equiv x_{q}^{*}$ if and only if every $n_{i}$ is an integer.

If $g_{1}=1$ then $n_{1}=1$, which gives $2^{h}\pi^{(q)}_{h}(x^{*}_{q})=2^{h-1}\pi^{(q)}_{h-1}(x^{*}_{q})+2^{h}a_{h}$ with $a_{h}=\mathbb{P}(X^{(q)}_{h}\equiv x^{*}_{q},\ g_{1}>1)$ and proves monotonicity. Each $n_{i}$ is odd, and $n_{i}=1$ forces $g_{i}=1$ and $n_{i-1}=1$; hence on $\{g_{1}>1\}$ every $n_{i}$ with $i\geq 1$ is at least $3$. The endpoint determines the word, since $g_{i}=v_{2}(qn_{i}-q+2)$ and $n_{i-1}=(qn_{i}-q+2)/2^{g_{i}}$. Multiplying the recursions,

$$n_{h}=\frac{2^{T_{h}}}{q^{h}}\prod_{i=1}^{h}\Bigl(1+\frac{q-2}{2^{g_{i}}n_{i-1}}\Bigr)\leq\frac{2^{T_{h}}}{q^{h}}\Bigl(1+\frac{q-2}{4}\Bigr)\Bigl(\frac{q+4}{6}\Bigr)^{h-1},$$

using $g_{1}\geq 2$ for the first factor and $n_{i-1}\geq 3$ for the others. Counting endpoints as in [27], words with $T_{h}=t\leq 6h$ contribute at most $\frac{3(q+2)}{2(q+4)}\bigl(\frac{q+4}{3q}\bigr)^{h}$ to $2^{h}a_{h}$ for each $t$, and words with $T_{h}>6h$ contribute at most $(729/1024)^{h}$ by Markov’s inequality with $\mathbb{E}(4/3)^{T_{h}}=2^{h}$. Summing over $h$ gives the stated rate, and the tree identity follows as in [27, Prop. 1]. ∎

**Table 10:** The constants of Theorem 8.1.

| $q$ | $x_{q}^{*}$ | $\lambda_{q}$ | $2^{k}\pi^{(q)}_{k}(x_{q}^{*})$ at the largest $k$ computed |
|----|----|----|----|
| 3 | $-1$ | $7/9$ | $1.4620633$ ($k=16$); limit in $(1.46222825,\,2.7495)$ [27] |
| 5 | $-1/3$ | $0.712$ | $1.0861030$ ($k=10$) |
| 7 | $-1/5$ | $0.712$ | $1.1429720222$ ($k=8$, stable to $10^{-10}$) |

For $q=5$ and $7$ the depth-truncated tree sums of $\mathcal{T}_{q}$ agree with the chain computation at every $k\leq 8$, to within the excess truncation.

**Proposition 8.2 (Spectrum).** Let $q$ be an odd prime and $P^{(q)}_{k}$ the chain above. Then

$$\det\bigl(xI-P^{(q)}_{k}\bigr)=(x-1)\prod_{v=0}^{k-1}\bigl(x^{L_{v}}-2^{-L_{v}}\bigr)^{m_{v}},\qquad L_{v}=\ord_{q^{k-v}}(2),\quad m_{v}=\varphi(q^{k-v})/L_{v}.$$

In particular every eigenvalue other than $1$ has modulus $\frac{1}{2}$.

*Proof.* As for Theorem 5.1: $P\chi_{\xi}=\frac{1}{2}\chi_{\xi/2}+\frac{1}{2}e(\xi/(2q^{k}))\chi_{q\xi/2}$ is block triangular for the $q$-adic valuation of $\xi$, and on level $v$ the diagonal block is $\frac{1}{2}$ times the permutation $\xi\mapsto\xi/2$ of $q^{v}(\mathbb{Z}/q^{k-v})^{\times}$, which has $m_{v}$ cycles of length $L_{v}$. ∎

We checked this numerically for $(q,k)\in\{(5,1),(5,2),(7,1),(7,2),(11,1),(17,1)\}$, including $q=7$ and $17$, for which $2$ is not a primitive root.

**Proposition 8.3 (Entropy threshold).** For every odd $q\geq 3$, $H(\pi^{(q)}_{k})\leq 2k\log 2$, and hence $c^{(q)}_{k}:=q^{k}\sum_{x}\pi^{(q)}_{k}(x)^{2}\geq(q/4)^{k}$.

*Proof.* $X^{(q)}_{k}$ is a function of $(g_{1},\dots,g_{k})$, whose entropy is $k\,H(g_{1})=2k\log 2$; and $\log\sum_{x}\pi(x)^{2}\geq\sum_{x}\pi(x)\log\pi(x)=-H(\pi)$ by Jensen’s inequality. ∎

So for $q\geq 5$ the Syracuse-type law lives on about $4^{k}$ of the $q^{k}$ residues, and its collision constants grow exponentially: numerically $c^{(5)}_{k}\approx 2^{0.77k}$ and $c^{(7)}_{k}\approx 2^{1.28k}$. For $q=3$ there is room, since $\log 3<2\log 2$, and $c_{k}$ grows linearly (Table 4). The threshold $q=4$ is the one that separates negative from positive drift, $\frac{1}{2}\log(q/4)$, of the accelerated $qx+1$ map. This is a structural reason why equidistribution of residues, the engine of [25] and of Theorem 7.2, is special to $q=3$.

## 9 Limits of residue and density methods

The Collatz conjecture is equivalent to the statement that every $n>1$ eventually falls below itself: this excludes both a non-trivial cycle and a divergent orbit, whose least elements never fall below themselves. We record why the methods of this paper, and the density results discussed above, do not reach this statement.

*Residues.* By Remark 3.4, any argument that sees trajectories only through parities and residues modulo powers of $3$ applies equally to the negative integers, where $T$ has the cycles $\{-1\}$, $\{-5,-7,-10\}$ and the $11$-term cycle through $-17$. Remark 4.6 shows that the most visible feature of the Syracuse law, its spike at $-1$, is precisely the trace of such a cycle. More generally, Conway [10] showed that iterations of this residue-defined type can encode arbitrary computations, and the corresponding general problem is undecidable [18]; so a proof must use arithmetic specific to the pair $(2,3)$.

*Densities.* Let $G$ be the set of integers reaching $1$, $E=\mathbb{N}\setminus G$, and $N_{0}\approx 2^{71}$ the verified range.

1.  If the announced dichotomy of [23] holds, the conjecture is equivalent to $\underline{d}(E)=0$.

2.  Tao-type theorems, in logarithmic or natural density, state that almost every orbit gets below any $f(N)\to\infty$. They constrain how low an orbit gets, not where it ends: a non-trivial cycle with least element $m_{0}$, or a divergent orbit with minimum $m_{0}$, gives every point of its basin $\min\leq m_{0}<f(N)$, even if the basin has positive density.

3.  Combined with verification, a quantitative natural-density theorem gives at most $\overline{d}(E)\leq\varepsilon(N_{0})$, where $\varepsilon(N_{0})$ bounds the density of orbits that never enter $[1,N_{0}]$; for the announced bound [1] this is of order $(\log N_{0})^{-1/29}$, a fixed positive number. Making it $0$ requires $N_{0}\to\infty$, which is verification of the conjecture itself.

4.  Heuristically, the basin of a hypothetical counterexample $a>N_{0}$ has density about $\kappa h(a)/a$ by (13), and $a$ may be arbitrarily large, so no exceptional-set bound depending only on $N_{0}$ can exclude it.

What is missing is a structural argument excluding non-trivial cycles and divergent orbits directly. This requires archimedean and Diophantine information, such as lower bounds for $|K\log 2-L\log 3|$, which residue and density methods do not see; along that route the current record is that a non-trivial cycle would have more than $91$ local minima [12].

## 10 Open problems

Of the questions posed in version 8, the convergence of $2^{k}\pi_{k}(-1)$ has been settled by Winkler (Theorem 4.5), and the octave law has been proved at heights above $N^{\log 3/\log 4}$ (Theorem 7.2). The remaining questions, updated:

1.  Cutoff. Prove Conjecture 5.4. The lower constant now stands at $1.390$ (Corollary 5.9) against the conjectured $\log_{2}3\approx 1.585$; any improvement of the upper constant $2$ would be new.

2.  Growth of $c_{k}$. Prove Conjecture 5.7, or at least $\gamma=1$ (which gives the lower half of the cutoff), or that $c_{k}\to\infty$ (no square-integrable density).

3.  The mode. Prove that $-1$ is the unique mode of $\pi_{k}$ for every $k$ (Conjecture 4.8). Even $\max_{x}\pi_{k}(x)=O(2^{-k})$ is open; by Proposition 4.7 the margin cannot exceed $\frac{4}{3}$ asymptotically.

4.  Octave law at fixed heights. Prove Conjecture 7.1 at single-octave resolution below $N^{\log 3/\log 4}$: in logarithmic density by verifying (S), and in natural density by a natural-density analogue of (S).

5.  Terminal constants. Do the densities $\delta_{k}$ of $\Pred(q_{k})$ exist? Is there a description of $\alpha$ other than as the solution of an infinite linear system?

6.  Other maps. Find the constants $C_{q}^{*}$ of Theorem 8.1 in closed form, and the growth exponents of $c^{(q)}_{k}$ for $q\geq 5$; is $c^{(q)}_{k}\approx(q/4)^{k}$ up to subexponential factors?

## Computations and data availability

All computations were carried out with short C and Python programs:

- an exhaustive first-passage sieve for $n\leq 4\times 10^{9}$ (64-bit arithmetic with overflow check);

- exact iteration of $P_{k}$ for $k\leq 12$, the contraction $\pi_{k}=\frac{1}{2}R(\mu_{k}+\pi_{k})$ for $k\leq 16$ ($q=3$), $k\leq 10$ ($q=5$) and $k\leq 8$ ($q=7$), and exact rational arithmetic for $k\leq 5$;

- exact dynamic programming over $(X_{n},T_{n})$ for Table 2;

- the Krasikov–Lagarias solver and the exact integer certificate checker of Theorem 7.6, with its adversarial tests;

- enumeration of the trees of Theorems 4.5 and 8.1;

- Monte Carlo simulations with fixed seeds.

Theorem 4.1 was checked by enumeration for several $(k,j)$, and Theorem 5.1 by an exact integer verification of the block structure used in its proof for all $k\leq 8$. The programs, together with the output files from which the tables and the figure were compiled and the fixed random seed used in the Monte Carlo simulation, are publicly available in the repository https://github.com/Sawon1234/Collatz_Automata.

## Declarations

### Conflict of interest

The author declares that he has no conflict of interest, and no competing financial or non-financial interests, relevant to the content of this article.

### Funding

This work received no specific grant or financial support from any funding agency in the public, commercial, or not-for-profit sectors.

## AI Use Statement

Claude (Anthropic), a large language model, is used extensively during manuscript drafting and language editing and for literature review (e.g., finding related work). The code for validation is written and debugged with it. All reported numbers are produced by running the released code. The authors remain responsible for the technical content, verification of mathematical statements, experimental validation, and final submission.

## References

- [1] J. Allikvere, natural-density version of Tao’s theorem (AI-assisted manuscript), Zenodo (2026), doi:10.5281/zenodo.21340150; unrefereed.
- [2] G. Alsmeyer, On the Markov renewal theorem, Stochastic Process. Appl. 50 (1994), 37–56.
- [3] D. Applegate and J. C. Lagarias, Density bounds for the $3x+1$ problem. I. Tree-search method, Math. Comp. 64 (1995), no. 209, 411–426.
- [4] D. Applegate and J. C. Lagarias, Density bounds for the $3x+1$ problem. II. Krasikov inequalities, Math. Comp. 64 (1995), no. 209, 427–438.
- [5] S. Asmussen, Applied Probability and Queues, 2nd ed., Springer, New York, 2003.
- [6] D. Bařina, Convergence verification of the Collatz problem, J. Supercomput. 77 (2021), 2681–2688.
- [7] K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model, Theory Probab. Appl. 45 (2000), no. 2, 300–310.
- [8] M. Chamberland, An update on the $3x+1$ problem, Butl. Soc. Catalana Mat. 18 (2003), 19–45.
- [9] F. R. K. Chung, P. Diaconis and R. L. Graham, Random walks arising in random number generation, Ann. Probab. 15 (1987), no. 3, 1148–1165.
- [10] J. H. Conway, Unpredictable iterations, in Proceedings of the 1972 Number Theory Conference, University of Colorado, Boulder, 1972, 49–52.
- [11] C. J. Everett, Iteration of the number-theoretic function $f(2n)=n$, $f(2n+1)=3n+2$, Adv. Math. 25 (1977), no. 1, 42–45.
- [12] C. Hercher, There are no Collatz $m$-cycles with $m\leq 91$, J. Integer Seq. 26 (2023), Article 23.3.5.
- [13] M. Inselmann, An approximation of the Collatz map and a lower bound for the average total stopping time, arXiv:2402.03276 (2024).
- [14] H. Kesten, Renewal theory for functionals of a Markov chain with general state space, Ann. Probab. 2 (1974), 355–386.
- [15] A. V. Kontorovich and J. C. Lagarias, Stochastic models for the $3x+1$ and $5x+1$ problems and related problems, in [20], pp. 131–188.
- [16] I. Korec, A density estimate for the $3x+1$ problem, Math. Slovaca 44 (1994), no. 1, 85–89.
- [17] I. Krasikov and J. C. Lagarias, Bounds for the $3x+1$ problem using difference inequalities, Acta Arith. 109 (2003), no. 3, 237–258.
- [18] S. A. Kurtz and J. Simon, The undecidability of the generalized Collatz problem, in Theory and Applications of Models of Computation (TAMC 2007), Lecture Notes in Comput. Sci. 4484, Springer, 2007, 542–553.
- [19] J. C. Lagarias, The $3x+1$ problem and its generalizations, Amer. Math. Monthly 92 (1985), no. 1, 3–23.
- [20] J. C. Lagarias (ed.), The Ultimate Challenge: The $3x+1$ Problem, Amer. Math. Soc., Providence, RI, 2010.
- [21] J. C. Lagarias and A. Weiss, The $3x+1$ problem: two stochastic models, Ann. Appl. Probab. 2 (1992), no. 1, 229–261.
- [22] L. Mazur, Certified $x^{0.90}$ lower bounds for Collatz predecessor sets, ProofAtlas (2026); unrefereed.
- [23] L. Mazur, Positive lower density of Collatz predecessors, ProofAtlas (2026); unrefereed.
- [24] D. Palmqvist, kollatz: Krasikov–Lagarias predecessor bounds to $k=22$, GitHub (2026); unrefereed.
- [25] T. Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), e12.
- [26] R. Terras, A stopping time problem on the positive integers, Acta Arith. 30 (1976), no. 3, 241–252.
- [27] M. Winkler, Relative residue frequencies of balanced mixed power sums and the Syracuse distribution, Zenodo (2026), doi:10.5281/zenodo.24841172.
- [28] G. J. Wirsching, The Dynamical System Generated by the $3n+1$ Function, Lecture Notes in Math., vol. 1681, Springer, Berlin, 1998.
- [29] G. J. Wirsching, On the problem of positive predecessor density in $3N+1$ dynamics, Discrete Contin. Dyn. Syst. 9 (2003), no. 3, 771–787.

### —————————————————————————————————

This work is the culmination of research that began when the author was first introduced to algebra coursework in school.
