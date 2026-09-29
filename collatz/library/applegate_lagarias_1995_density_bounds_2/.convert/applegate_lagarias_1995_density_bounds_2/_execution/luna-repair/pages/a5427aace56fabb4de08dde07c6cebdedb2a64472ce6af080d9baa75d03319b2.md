## DENSITY BOUNDS FOR THE $3x+1$ PROBLEM.  
II. KRASIKOV INEQUALITIES

DAVID APPLEGATE AND JEFFREY C. LAGARIAS

*Dedicated to the memory of D. H. Lehmer*

**ABSTRACT.** The $3x+1$ function $T(x)$ takes the values $(3x+1)/2$ if $x$ is odd and $x/2$ if $x$ is even. Let $a$ be any integer with $a\not\equiv0\;(\mathrm{mod}\ 3)$. If $\pi_a(x)$ counts the number of $n$ with $|n|\le x$ which eventually reach $a$ under iteration by $T$, then for all sufficiently large $x$, $\pi_a(x)\ge x^{.81}$. The proof is based on solving nonlinear programming problems constructed using difference inequalities of Krasikov.

### 1. INTRODUCTION

The $3x+1$ problem concerns the iteration of the function $T:\mathbb{Z}\to\mathbb{Z}$ defined by

$$
(1.1)\quad
T(x)=
\begin{cases}
\dfrac{3x+1}{2} & \text{if } x\equiv1\;(\mathrm{mod}\ 2),\\
\dfrac{x}{2} & \text{if } x\equiv0\;(\mathrm{mod}\ 2).
\end{cases}
$$

The $3x+1$ conjecture asserts that, for all $n\ge1$, some iterate $T^{(k)}(n)=1$ (see [4]). This paper studies, for $a\in\mathbb{Z}$, the function

$$
(1.2)\quad
\pi_a(x)=\#\{n: |n|\le x\text{ and some }T^{(k)}(n)=a,\ k\ge0\}.
$$

It is well known that the growth of $\pi_a(x)$ depends on the residue class of $a\;(\mathrm{mod}\ 3)$. If $a\equiv0\;(\mathrm{mod}\ 3)$, then the preimages of $a$ under $T$ are exactly $\{2^ka:k\ge0\}$; hence $\pi_a(x)$ grows logarithmically with $x$. Consequently, we assume $a\not\equiv0\;(\mathrm{mod}\ 3)$, and our object is to prove lower bounds of the form

$$
(1.3)\quad
\pi_a(x)\ge x^\gamma\quad\text{for }x\ge x_0(a),
$$

for some constant $\gamma>0$. In part I we showed one can take $\gamma=.65$ using an approach initiated by Crandall [2] and extended by Sander [5].

In this paper we derive bounds (1.3) using systems of difference inequalities found by Krasikov [3]. For each $k\ge2$ there is a system $\mathcal{F}_k$ of such inequalities; Krasikov [3] used $\mathcal{F}_2$ to obtain $\gamma=.43$ in (1.3), and Wirsching [6] used $\mathcal{F}_3$ to obtain $\gamma=.48$. We extract information from the inequalities $\mathcal{F}_k$, by constructing families of auxiliary linear programs whose entries depend (non-linearly) on a parameter $\lambda:=2^\gamma$. These linear programs have the property that a nonzero feasible solution yields a proof of (1.3) for its associated value of $\gamma$. In this fashion, using a well-chosen linear program derived from $\mathcal{F}_9$, we obtain by a computer-assisted proof the following result.

Received by the editor May 3, 1993 and, in revised form, December 17, 1993.  
1991 *Mathematics Subject Classification.* Primary 11B37, 26A18; Secondary 39B12, 58F08.