# Sums of reciprocals and the three distance theorem

Victor Beresnevich  Nicol Leong

## Abstract

In this paper we investigate the sums of reciprocals to an arithmetic progression taken modulo one, that is sums of $\{n\alpha-\gamma\}^{-1}$, where $\alpha$ and $\gamma$ are real parameters and $\{\,\cdot\,\}$ is the fractional part of a real number. Bounds for these sums have been studied for a long while in connection with various applications. In this paper we develop an alternative technique for obtaining upper bounds for the sums and obtain new efficient and fully explicit results. The technique uses the so-called three distance theorem.

## 1 Introduction

Throughout, given an $x\in\mathbb{R}$, we write $[x]$ for its integer part, $\{x\}=x-[x]$ for its fractional part and $\|x\|$ for the distance of $x$ from the nearest integer. Throughout $\alpha,\gamma\in\mathbb{R}$ and $\alpha$ is irrational. The key object of interest of this paper is the following sum

$$T_{N}(\alpha,\gamma):=\sum_{\begin{subarray}{c}0\leq n\leq N\\
n\neq n^{\prime}\end{subarray}}\frac{1}{\{n\alpha-\gamma\}} \tag{1}$$

where $N\in\mathbb{N}$ and $0\leq n^{\prime}\leq N$ is an integer such that

$$\{n^{\prime}\alpha-\gamma\}=\min_{0\leq n\leq N}\{n\alpha-\gamma\}\,. \tag{2}$$

Note that $n^{\prime}$ depends on $\alpha$, $\gamma$ and $N$ and, since $\alpha$ is irrational, $n^{\prime}$ is unique. One obvious reason for imposing the condition $n\neq n^{\prime}$ in (1) is to avoid a vanishing denominator. However, even if $\{n^{\prime}\alpha-\gamma\}$ does not vanish the term $\{n^{\prime}\alpha-\gamma\}^{-1}$ cannot be bounded by a function of $N$ and $\alpha$. This is because, for any given $N$ and $\alpha$, the parameter $\gamma$ can be arbitrarily close to one of the points $\{n\alpha\}$ with $0\leq n\leq N$. Also in this paper, we shall consider the sums with $\{n\alpha-\gamma\}$ replaced by $\|n\alpha-\gamma\|$ and the more general expression $n^{a}\{n\alpha-\gamma\}^{b}$ – see the last section.

There are various applications of bounds on $T_{N}(\alpha,\gamma)$, e.g. for counting lattice points in polygons, in the theory of uniform distribution, metric theory of Diophantine approximation and so on. The above sums have therefore been studied in depth for a long while and also recently, see, for example, [3], [4], [5], [6], [10], [12], [13], [14], [16, pp. 108-110], [17], [18], [20], [25], [27], [33], [34].

The purpose of this paper is to introduce yet another technique for studying the above sums and obtain new results as well as recover known bounds in a more precise form. A detailed overview of previously obtained bounds for the sums of reciprocals can be found in the recent paper [6]. The technique we propose makes use of the so-called Three Distance Theorem, see §2. This theorem relies on the theory of continued fractions. The facts from the theory of continued fractions we use in this paper can be found in any textbook on the topic, for example, [15], [19] or [24].

From now on, unless otherwise stated, $[a_{0};a_{1},a_{2},\dots]$ will denote the simple continued fraction expansion of a fixed real irrational number $\alpha$, where the $a_{k}$ are partial quotients. Thus, $a_{0}\in\mathbb{Z}$, $a_{1},a_{2},\dots\in\mathbb{N}$ are the unique integers such that

$$\alpha=a_{0}+\dfrac{1}{a_{1}+\dfrac{1}{a_{2}+\raisebox{-8.61108pt}{$\ddots$}}}\,.$$

Further, $p_{k}/q_{k}=[a_{0};a_{1},a_{2},\dots,a_{k}]$ will denote the $k$th convergent to $\alpha$. Recall that the numbers $p_{k}$ and $q_{k}$ are coprime integers that satisfy the following recurrence relations:

$$q_{k+1}=a_{k+1}q_{k}+q_{k-1},\qquad p_{k+1}=a_{k+1}p_{k}+p_{k-1}\qquad(k\geq 0) \tag{3}$$

with $p_{0}=a_{0}$, $p_{-1}=1$, $q_{0}=1$, $q_{-1}=0$, and

$$q_{k+1}p_{k}-q_{k}p_{k+1}=(-1)^{k+1}\quad(k\geq-1). \tag{4}$$

Our key result concerting $T_{N}(\alpha,\gamma)$ is the following.

**Theorem 1.** Let $N\in\mathbb{N}$, $\alpha\in\mathbb{R}\backslash\mathbb{Q}$, $p_{k}/q_{k}$ denote the convergents to $\alpha$ and $K=K(N,\alpha)$ be the largest integer satisfying $q_{K}\leq N$. Further, let $\gamma\in\mathbb{R}$ and $n^{\prime}\in[0,N]$ be an integer given by (2). Then

$$T_{N}(\alpha,\gamma)~<~4N\left(\log q_{K}+1\right)~+~2q_{K+1}\left(\log\left(\frac{N}{q_{K}}\right)+1\right) \tag{5}$$

and furthermore

$$\sum_{\begin{subarray}{c}0\leq n\leq N\\
n\not\equiv n^{\prime}\pmod{q_{K}}\end{subarray}}\frac{1}{\{n\alpha-\gamma\}}<4N\left(\log q_{K}+1\right)\,. \tag{6}$$

**Remark 1.** The sequence $(q_{k})_{k\geq 1}$ of the denominators of the convergents to $\alpha$ is the unique largest increasing sequence of positive integers such that $\|q_{1}\alpha\|>\|q_{2}\alpha\|>\|q_{3}\alpha\|>\dots$. Since for any positive integer $q$ we have that $\|q(-\alpha)\|=\|q\alpha\|$, we have that $q_{k}(-\alpha)=q_{k}(\alpha)$ for all $\alpha$. Therefore Theorem 1 is applicable to $-\alpha$, resulting in the same bounds. Further for any real number $x$ note that $\|x\|=\min(\{x\},\{-x\})$ and furthermore that $\tfrac{1}{2}\leq\max(\{x\},\{-x\})\leq 1$. Hence

$$1<\frac{1}{\{x\}}+\frac{1}{\{-x\}}-\frac{1}{\lVert x\rVert}\leq 2\,. \tag{7}$$

We shall use the above observations to prove the following

**Corollary 1.** Let $N$, $\alpha$, $p_{k}/q_{k}$ and $K$ be the same as in Theorem 1. Further, let $\gamma\in\mathbb{R}$ and $n^{*}\in[0,N]$ be an integer such that

$$\|n^{*}\alpha-\gamma\|=\min_{0\leq n\leq N}\big\|n\alpha-\gamma\|.$$

Then

$$\sum_{\begin{subarray}{c}0\leq n\leq N\\
n\neq n^{*}\end{subarray}}\frac{1}{\|n\alpha-\gamma\|}~ \leq~8N(\log q_{K}+1)+4q_{K+1}\left(\log\left(\frac{N}{q_{K}}\right)+2\right). \tag{8}$$

*Proof.* Let $n^{\prime}$ be the same as in Theorem 1 and similarly let $n^{\prime\prime}$ be the unique integer in $[0,N]$ such that $\{n^{\prime\prime}(-\alpha)+\gamma\}=\min_{0\leq n\leq N}\{n(-\alpha)+\gamma\}$. Then, by Theorem 1 and inequalities (7), we have that

$$\begin{align*}\sum_{\begin{subarray}{c}0\leq n\leq N\\[0.90417pt]
n\neq n^{\prime},n^{\prime\prime}\end{subarray}}\frac{1}{\|n\alpha-\gamma\|}&\leq\sum_{\begin{subarray}{c}0\leq n\leq N\\[0.90417pt]
n\neq n^{\prime}\end{subarray}}\frac{1}{\{n\alpha-\gamma\}}+\sum_{\begin{subarray}{c}0\leq n\leq N\\[0.90417pt]
n\neq n^{\prime\prime}\end{subarray}}\frac{1}{\{-(n\alpha-\gamma)\}}\\ &\leq 8N\left(\log q_{K}+1\right)~+~4q_{K+1}\left(\log\left(\frac{N}{q_{K}}\right)+1\right)\,. \tag{9}\end{align*}$$

Note that $n^{*}$ is either $n^{\prime}$ or $n^{\prime\prime}$. If $n^{\prime}\neq n^{\prime\prime}$ then we also have that $\|n^{\prime}\alpha-n^{\prime\prime}\alpha\|\geq\|q_{K}\alpha\|$ since $q_{K}$ is the largest best approximation $\leq N$ and $1\leq|n^{\prime}-n^{\prime\prime}|\leq N$. Therefore, the $\max\{\|n^{\prime}\alpha-\gamma\|,\|n^{\prime\prime}\alpha-\gamma\|\}\geq\tfrac{1}{2}\|q_{K}\alpha\|\geq 1/(4q_{K+1})$. Hence

$$\min\left\{\frac{1}{\|n^{\prime}\alpha-\gamma\|},\frac{1}{\|n^{\prime\prime}\alpha-\gamma\|}\right\}\leq 4q_{K+1}$$

and combining this with (9) completes the proof. ∎

## 2 The Three Distance Theorem

The main question we discuss in this section is the following: *given an $N\in\mathbb{N}$ and $\alpha\in\mathbb{R}$, what can we say about the distribution of the points*

$$\{\alpha\},\{2\alpha\},\dots,\{N\alpha\} \tag{10}$$

*in the unit interval $[0,1)$?* Equivalently this question can be posed using circle rotations on identifying $[0,1)$ with the unit circle in the usual way via the map $\alpha\mapsto e^{2\pi i\alpha}$. The following statement conjectured by Hugo Steinhaus is widely known as the three distance theorem or three gaps theorem.

**Theorem 2 (The Three Distance Theorem).** For any $\alpha\in\mathbb{R}\setminus\mathbb{Q}$ and any integer $N\geq 1$ the points (10) partition $[0,1]$ into $N+1$ intervals which lengths take at most 3 different values $\delta_{A}$, $\delta_{B}$ and $\delta_{C}$ with $\delta_{C}=\delta_{A}+\delta_{B}$.

There are various generalisations of the above fact and several independent proofs, in particular in [11, 21, 22, 28, 29, 30, 31, 32]. Remarkably, the length of the gaps as well as the number of gaps of every length can be exactly specified using the continued fraction expansion of $\alpha$. Within this paper we will use an even more refined statement which in addition specifies the order in which the intervals of each length appear. The theorem will require the theory of continued fractions. Some basic notation and facts of this theory have already been recalled in the introduction above. In addition, for $k\geq 0$, we define the following quantities, which measure how the $k$th convergent approximates $\alpha$:

$$D_{k}=q_{k}\alpha-p_{k}. \tag{11}$$

By (3) and the definition of $D_{k}$, we clearly have that

$$a_{k+1}D_{k}=D_{k+1}-D_{k-1}\qquad(k\geq 1). \tag{12}$$

The following well known statement, that can be found in [19], reveals the approximation properties of the convergents to $\alpha$:

**Lemma 1.** The sequence of even convergents $p_{2k}/q_{2k}$ is strictly increasing, the sequence of odd convergents $p_{2k+1}/q_{2k+1}$ is strictly decreasing. Both converge to $\alpha$ and furthermore we have that

$$\frac{1}{2q_{k+1}}<\frac{1}{q_{k+1}+q_{k}}<\lvert D_{k}\rvert<\frac{1}{q_{k+1}}\,. \tag{13}$$

Since $q_{k}\geq 2$ for $k\geq 2$, we have from the above lemma that $D_{k}=(-1)^{k}\|q_{k}\alpha\|$ for all $k\geq 1$. Also we have that $D_{k}$ alternates the sign, that is

$$D_{k}D_{k+1}<0\qquad(k\geq 0). \tag{14}$$

In particular, in view of (12) and (14) we have that

$$a_{k+1}\lvert D_{k}\rvert+\lvert D_{k+1}\rvert=\lvert D_{k-1}\rvert\qquad(k\geq 1). \tag{15}$$

We are now ready to state the full version of the three distance theorem that we will use in this paper.

**Theorem 3.** Let $\alpha\in\mathbb{R}\setminus\mathbb{Q}$, $[a_{0};a_{1},a_{2},\dots]$ be the continued fraction expansion of $\alpha$, $p_{k}/q_{k}$ be the convergents to $\alpha$ and $D_{k}=q_{k}\alpha-p_{k}$. Then for any $N\in\mathbb{N}$ there exists a unique integer $k\geq 0$ such that

$$q_{k}+q_{k-1}\leq N<q_{k+1}+q_{k} \tag{16}$$

and unique integers $r$ and $s$ satisfying

$$N=rq_{k}+q_{k-1}+s,\qquad\kern 5.0pt1\leq r\leq a_{k+1},\qquad\kern 5.0pt0\leq s\leq q_{k}-1, \tag{17}$$

such that the points $\{\alpha\},\{2\alpha\},\ldots,\{N\alpha\}$ split $[0,1]$ into $N+1$ intervals, namely

$$J_{0}:=\big[0,\{n_{1}\alpha\}\big],\quad J_{1}:=\big[\{n_{1}\alpha\},\{n_{2}\alpha\}\big],~.~.~.~,\quad J_{N}:=\big[\{n_{N}\alpha\},1\big]\,, \tag{18}$$

of which

$$\begin{align*}&N_{A}:=N+1-q_{k} \text{    are of length } \delta_{A}:=|D_{k}|, \tag{19}\\ &N_{B}:=s+1 \text{           are of length } \delta_{B}:=|D_{k+1}|+(a_{k+1}-r)|D_{k}|, \tag{20}\\ &N_{C}:=q_{k}-s-1 \text{     are of length } \delta_{C}:=\delta_{A}+\delta_{B} \text{.} \tag{21}\end{align*}$$

Furthermore, the unique permutation $(n_{1},\dots,n_{N})$ of $(1,\dots,N)$ such that

$$0<\{n_{1}\alpha\}<\{n_{2}\alpha\}<\ldots<\{n_{N-1}\alpha\}<\{n_{N}\alpha\}<1 \tag{22}$$

can be found by setting $n_{0}:=0$ and then defining

$$n_{i+1}:=n_{i}+\Delta_{i}\qquad\text{for $i=0,\dots,N-1$,} \tag{23}$$

where\

$$\Delta_{i}:=\left\{\begin{array}[]{lcl}(-1)^{k}q_{k}&&\text{if }~n_{i}\in A\,,\\[2.15277pt]
(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)&&\text{if }~n_{i}\in B\,,\\[2.15277pt]
(-1)^{k-1}\big(q_{k-1}+(r-1)q_{k}\big)&&\text{if }~n_{i}\in C\end{array}\right.$$

and

$$\begin{array}[]{l}A:=\big\{n\in\mathbb{Z}\cap[0,N]~:~0\leq n+(-1)^{k}q_{k}\leq N\big\}\,,\\[4.30554pt]
B:=\big\{n\in\mathbb{Z}\cap[0,N]~:~0\leq n+(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)\leq N\big\}\,,\\[4.30554pt]
C:=\big\{n\in\mathbb{Z}\cap[0,N]~:~n\notin(A\cup B)\big\}\end{array}$$

are disjoint subsets of integers; the length of the intervals (18) is given by

$$|J_{i}|=\left\{\begin{array}[]{ll}\delta_{A}&\text{if }n_{i}\in A,\\[0.0pt]
\delta_{B}&\text{if }n_{i}\in B,\\[0.0pt]
\delta_{C}&\text{if }n_{i}\in C.\end{array}\right. \tag{30}$$

**Remark 2.** Strictly speaking Theorem 3 is not new and can be assembled from published results. The closest versions can be found in [2]. However, given that Theorem 3 underpins our approach, in §2.1 we present a complete yet short proof of the result, which also makes this paper self-contained.

**Remark 3.** Throughout this paper the length of the interval $J_{i}$ will be referred to as the $i$th gap. It is clear from (13) that $|D_{k+1}\rvert<\lvert D_{k}\rvert$. Hence, $\delta_{B}<\delta_{A}$ if and only if $r=a_{k+1}$, and if $r\not=a_{k+1}$, $\delta_{A}$ will be the smallest (of $\delta_{A}$, $\delta_{B}$ and $\delta_{C}$) gap.

**Remark 4.** As $\alpha$ is irrational, $\delta_{A}$, $\delta_{B}$ and $\delta_{C}$ are distinct. In fact, while the two gaps $\delta_{A}$ and $\delta_{B}$ always appear, $\delta_{C}$-gaps exist if and only if $s<q_{k}-1$. There are infinitely many integers $N$ for which there are only two gaps. The structure and the transformation rules for partitioning intervals are studied in details in [22]. Other in-depth studies involving the two-gaps case can be found in [7, 8, 9, 23, 26].

### 2.1 Proof of Theorem 3

Observe that $(q_{k}+q_{k-1})_{k\geq 0}$ is a strictly increasing sequence of integers starting from $q_{0}+q_{-1}=1$, whence the existence of $k$ satisfying (16) readily follows. Next, observe that $q_{k}\leq N-q_{k-1}<q_{k+1}+q_{k}-q_{k-1}=(a_{k+1}+1)q_{k}$. Therefore, by division with remainder, $r$ and $s$ satisfying (17) exist and are unique.

Now we verify that $A\cap B=\varnothing$. Indeed, if there existed $n\in A\cap B$, then for even $k$ we would have that

$$rq_{k}+q_{k-1}~\stackrel{{\scriptstyle n\in B}}{{\rule{0.0pt}{8.61108pt}\leq}}~n~\stackrel{{\scriptstyle n\in A}}{{\rule{0.0pt}{8.61108pt}\leq}}~N-q_{k}~=~rq_{k}+q_{k-1}+s-q_{k}\stackrel{{\scriptstyle s<q_{k}}}{{\rule{0.0pt}{8.61108pt}<}}~rq_{k}+q_{k-1}\,,$$

while for odd $k$ we would have that

$$q_{k}~\stackrel{{\scriptstyle n\in A}}{{\rule{0.0pt}{8.61108pt}\leq}}~n~\stackrel{{\scriptstyle n\in B}}{{\rule{0.0pt}{8.61108pt}\leq}}~N-(rq_{k}+q_{k-1})~=~s~<~q_{k}.$$

In both instances we would get a contradiction. In addition, note that $C$ is disjoint from $A$ and from $B$ simply by its definition.

Now we show that

$$0\leq n_{i}\leq N\qquad\text{for all }\kern 5.0pt0\leq i\leq N\,. \tag{31}$$

We use induction on $i$. Clearly, $n_{0}=0$ satisfies the inequalities. Now assuming that $i<N$ and $0\leq n_{i}\leq N$ we shall verify that $0\leq n_{i+1}\leq N$. Indeed, if $n_{i}\in A\cup B$ this claim follows immediately from the definitions of $A$ and $B$ and (23). Thus we only need to consider $n_{i}\in C$. First assume that $k$ is even. Then, since $n_{i}\not\in A$, we have that $n_{i}>N-q_{k}$ and therefore

$$\begin{aligned}n_{i+1}&\stackrel{{\scriptstyle\eqref{n_i}}}{{=}}n_{i}-\big(q_{k-1}+(r-1)q_{k}\big)\geq N-q_{k}-\big(q_{k-1}+(r-1)q_{k}\big)\\ &\stackrel{{\scriptstyle\eqref{vb2}}}{{=}}rq_{k}+q_{k-1}+s-q_{k}-\big(q_{k-1}+(r-1)q_{k}\big)=s\geq 0\end{aligned}$$

while clearly $n_{i+1}<n_{i}\leq N$ as required. Now assume that $k$ is odd. Then, since $n_{i}\not\in A$, we have that $n_{i}<q_{k}$ and therefore

$$n_{i+1}\stackrel{{\scriptstyle\eqref{n_i}}}{{=}}n_{i}+\big(q_{k-1}+(r-1)q_{k}\big)<q_{k}+\big(q_{k-1}+(r-1)q_{k}\big)\stackrel{{\scriptstyle\eqref{vb2}}}{{=}}N-s\leq N$$

while clearly $0\leq n_{i}<n_{i+1}$. This completes the proof of (31). The disjointness of $A$, $B$ and $C$ together with (31) imply that $n_{i}$ given by (23) is well defined.

Next, by (19), (20), (21) and (3), we have that

$$N_{A}=\#A,\quad N_{B}=\#B,\quad N_{C}=\#C\quad\text{and}\quad N_{A}+N_{B}+N_{C}=N+1. \tag{32}$$

Furthermore,

$$\begin{align*}N_{A}\delta_{A}+N_{B}\delta_{B}&+N_{C}\delta_{C}\ =\ (N-s)\delta_{A}+q_{k}\delta_{B}\\ &=\ (rq_{k}+q_{k-1})|D_{k}|+q_{k}(|D_{k+1}|+(a_{k+1}-r)|D_{k}|)\\ &=\ \big(a_{k+1}q_{k}+q_{k-1}\big)|D_{k}|+q_{k}|D_{k+1}|\ \stackrel{{\scriptstyle\eqref{q_k}}}{{=}}\ q_{k+1}|D_{k}|+q_{k}|D_{k+1}|\\ &\stackrel{{\scriptstyle\eqref{s}}}{{=}}\ |q_{k+1}D_{k}-q_{k}D_{k+1}|\ \stackrel{{\scriptstyle\eqref{D_k}}}{{=}}\ |-q_{k+1}p_{k}+q_{k}p_{k+1}|\stackrel{{\scriptstyle\eqref{vb100}}}{{=}}1\,. \tag{33}\end{align*}$$

In particular, it means that $\delta_{A}$, $\delta_{B}$ and $\delta_{C}$ are all strictly less than $1$, except when $N=1$ in which case $N_{C}=0$ and $\delta_{C}=1$.

Next we will show that for $0\leq i<N$

$$\{(n_{i+1}-n_{i})\alpha\}=\left\{\begin{array}[]{ll}\delta_{A}&\text{if }n_{i}\in A,\\[0.0pt]
\delta_{B}&\text{if }n_{i}\in B,\\[0.0pt]
\delta_{C}&\text{if }n_{i}\in C.\end{array}\right. \tag{34}$$

We shall use (23) and (3). In the case $n_{i}\in A$ we have that

$$\{(n_{i+1}-n_{i})\alpha\}=\{(-1)^{k}q_{k}\alpha\}=\{(-1)^{k}(q_{k}\alpha-p_{k})\}=\{|D_{k}|\}=\{\delta_{A}\}=\delta_{A}\,,$$

since $0<\delta_{A}<1$. In the case $n_{i}\in B$ we have that

$$\begin{aligned}\{(n_{i+1}-n_{i})\alpha\}&=\{(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)\alpha\}\stackrel{{\scriptstyle\eqref{q_k}}}{{=}}\{(-1)^{k-1}\big(q_{k+1}-(a_{k+1}-r)q_{k}\big)\alpha\}\\ &=\{(-1)^{k-1}\big(q_{k+1}\alpha-p_{k+1}-(a_{k+1}-r)(q_{k}\alpha-p_{k})\big)\}\\ &=\{|D_{k+1}|+(a_{k+1}-r)|D_{k}|\}=\{\delta_{B}\}=\delta_{B}\,,\end{aligned}$$

since $0<\delta_{B}<1$. Finally, in the case $n_{i}\in C$ we have that

$$\begin{aligned}\{(n_{i+1}-n_{i})\alpha\}&=\{(-1)^{k-1}\big(q_{k-1}+(r-1)q_{k}\big)\alpha\}\\ &\stackrel{{\scriptstyle\eqref{q_k}}}{{=}}\{(-1)^{k-1}\big(q_{k+1}-(a_{k+1}+1-r)q_{k}\big)\alpha\}\\ &=\{(-1)^{k-1}\big(q_{k+1}\alpha-p_{k+1}-(a_{k+1}+1-r)(q_{k}\alpha-p_{k})\big)\}\\ &=\{|D_{k+1}|+(a_{k+1}+1-r)|D_{k}|\}=\{\delta_{C}\}=\delta_{C}\,,\end{aligned}$$

since in this case $N_{C}\neq 0$ and so $0<\delta_{C}<1$.

Now, we prove (22). First of all note that $0<\{n_{1}\alpha\}$ since $\alpha$ is irrational. The proof continues by induction. Suppose that $1\leq i<N$ and that $0<\{n_{1}\alpha\}<\dots<\{n_{i}\alpha\}\,.$ This means that $n_{0},n_{1},\dots,n_{i}$ are all different. Therefore, by (34) and the disjointness of $A$, $B$ and $C$, we get that

$$\sum_{j=0}^{i}\{(n_{j+1}-n_{j})\alpha\}<N_{A}\delta_{A}+N_{B}\delta_{B}+N_{C}\delta_{C}\stackrel{{\scriptstyle\eqref{one}}}{{=}}1\,. \tag{35}$$

Therefore,

$$\textstyle\sum_{j=0}^{i}\{(n_{j+1}-n_{j})\alpha\}=\{\sum_{j=0}^{i}(n_{j+1}-n_{j})\alpha\}=\{(n_{i+1}-n_{0})\alpha\}=\{n_{i+1}\alpha\}\,.$$

Similarly, $\sum_{j=0}^{i-1}\{(n_{j+1}-n_{j})\alpha\}=\{n_{i}\alpha\}$ and thus

$$\{n_{i+1}\alpha\}=\{(n_{i+1}-n_{i})\alpha\}+\{n_{i}\alpha\}>\{n_{i}\alpha\}. \tag{36}$$

This completes the proof of (22). Furthermore, since $n_{0}=0$, by (22) and(31), we have that $(n_{1},\dots,n_{N})$ is the required permutation of $(1,\dots,N)$.

Finally, (34) and (36) verify (30) for $0\leq i\leq N-1$, while the facts that $n_{0},\dots,n_{N}$ are all different and lie in the disjoint sets $A$, $B$ and $C$ put together with (33) implies (30) for $i=N$. In turn, (19), (20) and (21) are a consequence of (30) and (32), namely that $N_{A}=\#A$, $N_{B}=\#B$, $N_{C}=\#C$. The proof of Theorem 3 is thus complete.\
$\boxtimes$

**Remark 5.** Since $0\leq n_{N}\leq N$, one can formally define $n_{N+1}$ using (23) and (3). This number is easy to compute since amongst $\Delta_{0},\dots,\Delta_{N}$ there are clearly $N_{A}$ values of $(-1)^{k}q_{k}$, $N_{B}$ values of $(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)$ and $N_{C}$ values of $(-1)^{k-1}\big(q_{k-1}+(r-1)q_{k}\big)$. Hence, $n_{N+1}$ is exactly

$$(-1)^{k}q_{k}N_{A}+(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)N_{B}+(-1)^{k-1}\big(q_{k-1}+(r-1)q_{k}\big)N_{C}\,.$$

Substituting the values for $N_{A}$, $N_{B}$ and $N_{C}$ into the above expression and also taking into account that $N=rq_{k}+q_{k-1}+s$ one readily verifies that

$$n_{N+1}=0\,.$$

This means that the sequence $n_{i}$ can be continued for $i$ beyond $N$ and that it will always be well defined and cyclic. Furthermore it will satisfy the property that

$$n_{i}=n_{j}\iff i\equiv j\pmod{N+1}\,.$$

## 3 Proof of Theorem 1

### 3.1 Semi-homogeneous case

We begin by establishing Theorem 1 in the case $\{n^{\prime}\alpha-\gamma\}=0$. Without loss of generality we may assume that $\gamma=n^{\prime}\alpha$. In what follows we will use the following basic estimate

$$\sum_{t=1}^{T}\frac{1}{t}\leq 1+\int_{1}^{T}\frac{dt}{t}=\log T+1\,. \tag{37}$$

Let $(n_{i})_{i\geq 0}$ be the sequence defined by (23) and (3) extended to all $i$ as described in Remark 5. Then, there exists a unique integer $\ell\in[0,N]$ such that $n_{\ell}=n^{\prime}$. By Theorem 3 and Remark 5, $(n_{\ell},\dots,n_{\ell+N})$ is the permutation of integers $(0,\dots,N)$ such that

$$0=\{(n_{\ell}-n^{\prime})\alpha\}<\{(n_{\ell+1}-n^{\prime})\alpha\}<\dots<\{(n_{\ell+N}-n^{\prime})\alpha\}<1\,. \tag{38}$$

Hence

$$\sum_{\begin{subarray}{c}0\leq n\leq N\\
n\neq n^{\prime}\end{subarray}}\frac{1}{\{(n-n^{\prime})\alpha\}}=\sum_{j=1}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}}\,, \tag{39}$$

where the sum on the right of (39) is of decreasing terms. We shall be considering two cases depending on the relative size of $\delta_{A}$ and $\delta_{B}$.

Case (i): $\delta_{A}<\delta_{B}$. Note that this means that $r\neq a_{k+1}$ and that $K=k$, where $k$ is as in Theorem 3 and $K$ is as in Theorem 1. Given an index $j$ with $\ell\leq j\leq\ell+N$, let $h_{j}$ denote the largest integer such that $0\leq h_{j}\leq\max\{0,\ell+N-j\}$ and

$$\{(n_{j+i}-n^{\prime})\alpha\}-\{(n_{j+i-1}-n^{\prime})\alpha\}=\delta_{A}\quad\text{for all $i$ with $1\leq i\leq h_{j}$.} \tag{40}$$

By (23) and (3), we have that $\{(n_{j+i}-n^{\prime})\alpha\}-\{(n_{j+i-1}-n^{\prime})\alpha\}=\delta_{A}$ if and only if $n_{j+i}-n_{j+i-1}=(-1)^{k}q_{k}$. Hence $n_{j+h_{j}}=n_{j}+h_{j}(-1)^{k}q_{k}$. Now, since $0\leq n_{j+h_{j}},n_{j}\leq N$, we must have that

$$h_{j} =\frac{(-1)^{k}(n_{j+h_{j}}-n_{j})}{q_{k}}=\frac{|n_{j+h_{j}}-n_{j}|}{q_{k}}\leq\left[\frac{N}{q_{k}}\right]=:H\,. \tag{41}$$

Hence, by (37) and the fact that $\delta_{A}=|D_{k}|$, we have that the first $H$ terms on the right of (39) in total give us at most

$$\sum_{j=1}^{H}\frac{1}{j\delta_{A}}~\stackrel{{\scriptstyle}}{{<}}~\frac{1}{\lvert D_{k}\rvert}\left(\log H+1\right)~\stackrel{{\scriptstyle\eqref{cf1}}}{{<}}~2q_{k+1}\left(\log\left(\frac{N}{q_{k}}\right)+1\right) \tag{42}$$

which is the right most term in (5), since $k=K$.

Now consider the remaining terms of (39): $\sum_{j=H+1}^{N}\{(n_{\ell+j}-n^{\prime})\alpha\}^{-1}$. By (41), amongst any $H+1$ consecutive gaps in (38), there will be at least one of length $\delta_{B}$ or $\delta_{C}$. Therefore, writing $j$ by division with remainder as $t(H+1)+u$ with $0\leq u\leq H$ we get that

$$\{(n_{\ell+j}-n^{\prime})\alpha\}=\sum_{i=1}^{j}\underbrace{\Big(\{(n_{\ell+i}-n^{\prime})\alpha\}-\{(n_{\ell+i-1}-n^{\prime})\alpha\}\Big)}_{\mbox{gaps}}\geq t(\delta_{B}+H\delta_{A}).$$

Observe that

$$t=\left[\frac{j}{H+1}\right]\leq\left[\frac{N}{[N/q_{k}]+1}\right]\leq q_{k}$$

and that $t\geq 1$ if and only if $j\geq H+1$. Then

$$\sum_{j=H+1}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}} \leq\sum_{t=1}^{q_{k}}\sum_{u=0}^{H}\frac{1}{t(\delta_{B}+H\delta_{A})}\leq\frac{H+1}{\delta_{B}+H\delta_{A}}\sum_{t=1}^{q_{k}}\frac{1}{t}\,. \tag{43}$$

Note that $r=[(N-q_{k-1})/q_{k}]\leq H$. Then, using the explicit values for $\delta_{A}$ and $\delta_{B}$ given in Theorem 3 and inequalities (13), we get that

$$\frac{H+1}{\delta_{B}+H\delta_{A}}\leq\frac{H+1}{(a_{k+1}+H-r)|D_{k}|}\leq\frac{H+1}{a_{k+1}|D_{k}|}\leq\frac{(q_{k+1}+q_{k})(H+1)}{a_{k+1}}. \tag{44}$$

By (3), we have that

$$\frac{q_{k+1}+q_{k}}{a_{k+1}}=q_{k}+\frac{1}{a_{k+1}}(q_{k}+q_{k-1})\,. \tag{45}$$

Since $r\neq a_{k+1}$ we must have that $a_{k+1}\geq 2$ and since $q_{k-1}<q_{k}$ we then conclude that (45) is bounded above by $2q_{k}$. Putting this together with (44) and the facts that $H\leq N/q_{k}$ and $q_{k}\leq N$ we get that

$$\frac{H+1}{\delta_{B}+H\delta_{A}}\leq 2q_{k}(N/q_{k}+1)\leq 4N\,. \tag{46}$$

This together with (43) and (37) gives the left most term on the right of (5) and thus completes the proof of (5).

Case (ii): $\delta_{A}>\delta_{B}$. Note that this means that $r=a_{k+1}$ and that $K=k+1$. Since in this case $\delta_{B}=|D_{k+1}|$ is the smallest gap, we have that

$$\frac{1}{\{(n_{\ell+1}-n^{\prime})\alpha\}}\leq\frac{1}{\delta_{B}}\stackrel{{\scriptstyle\eqref{cf1}}}{{\leq}}2q_{k+2}=2q_{K+1}\leq 2q_{K+1}\left(\log\left(\frac{N}{q_{K}}\right)+1\right)\,, \tag{47}$$

which gives the right most term in (5). Now consider the remaining terms of (39), namely $\sum_{j=2}^{N}\{(n_{\ell+j}-n^{\prime})\alpha\}^{-1}$.

Given an index $j$ with $\ell\leq j\leq\ell+N$, let $h_{j}$ denote the largest integer such that $0\leq h_{j}\leq\max\{0,\ell+N-j\}$ and

$$\{(n_{j+i}-n^{\prime})\alpha\}-\{(n_{j+i-1}-n^{\prime})\alpha\}=\delta_{B}\quad\text{for all $i$ with $1\leq i\leq h_{j}$.} \tag{48}$$

By (23) and (3), we have that $\{(n_{j+i}-n^{\prime})\alpha\}-\{(n_{j+i-1}-n^{\prime})\alpha\}=\delta_{B}$ if and only if $n_{j+i}-n_{j+i-1}=(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)$. Hence $n_{j+h_{j}}=n_{j}+h_{j}(-1)^{k-1}\big(q_{k-1}+rq_{k}\big)$. Now, since $0\leq n_{j+h_{j}},n_{j}\leq N$, we must have that

$$h_{j} =\frac{(-1)^{k}(n_{j+h_{j}}-n_{j})}{q_{k-1}+rq_{k}}=\frac{|n_{j+h_{j}}-n_{j}|}{q_{k-1}+rq_{k}}\leq\left[\frac{N}{q_{k-1}+rq_{k}}\right]\stackrel{{\scriptstyle\eqref{vb2}}}{{=}}1\,. \tag{49}$$

Hence, there may not be two consecutive $\delta_{B}$-gaps in (38) and every other gap in there is of length at least $\delta_{A}$. Therefore, writing $j$ by division with remainder as $2t+u$ with $0\leq u\leq 1$ we get that

$$\{(n_{\ell+j}-n^{\prime})\alpha\}=\sum_{i=1}^{j}\underbrace{\Big(\{(n_{\ell+i}-n^{\prime})\alpha\}-\{(n_{\ell+i-1}-n^{\prime})\alpha\}\Big)}_{\mbox{gaps}}\geq t(\delta_{B}+\delta_{A}).$$

Observe that

$$t=\left[\frac{j}{2}\right]\leq\left[\frac{N}{2}\right]\leq\left[\frac{q_{k+1}+q_{k}}{2}\right]<q_{k+1}=q_{K}$$

and that $t\geq 1$ if and only if $j\geq 2$. Then

$$\sum_{j=2}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}} \leq\sum_{t=1}^{q_{K}}\sum_{u=0}^{1}\frac{1}{t(\delta_{B}+\delta_{A})}\leq\frac{2}{\delta_{B}+\delta_{A}}\sum_{t=1}^{q_{K}}\frac{1}{t}\,. \tag{50}$$

Then, using the explicit values for $\delta_{A}$ and $\delta_{B}$ given in Theorem 3 and inequalities (13), we get that

$$\frac{2}{\delta_{B}+\delta_{A}}\leq\frac{2}{|D_{k}|+|D_{k+1}|}\leq\frac{2}{|D_{k}|}\stackrel{{\scriptstyle\eqref{cf1}}}{{\leq}}2(q_{k+1}+q_{k}). \tag{51}$$

Since $r=a_{k+1}$ we must have that $N=rq_{k}+q_{k-1}+s\geq q_{k+1}$. Putting this together with (51) we get that

$$\frac{2}{\delta_{B}+\delta_{A}}\leq 4N\,. \tag{52}$$

This together with (50) and (37) gives the left most term on the right of (5) and thus completes the proof of (5) in Case (ii).

Finally, note that the condition $n\equiv n^{\prime}\pmod{q_{K}}$ excludes the terms contributing to the right most term of (5). Hence (6) follows and the proof of Theorem 1 is complete in the semi-homogeneous case.

### 3.2 The case of arbitrary $\gamma$

Without loss of generality assume that $0<\gamma<1$ (the case when $\gamma=0$ is covered by the semi-homogeneous case). Then,

$$\{n\alpha-\gamma\}=\left\{\begin{array}[]{ll}\{n\alpha\}-\gamma&\text{if }\{n\alpha\}\geq\gamma\,,\\[4.30554pt]
\{n\alpha\}-\gamma+1&\text{if }\{n\alpha\}<\gamma\,.\end{array}\right. \tag{53}$$

Let $\ell$ be the largest integer in the range $0\leq\ell\leq N$ such that $\{n_{\ell}\alpha\}<\gamma$. Since $\{0\alpha\}=0<\gamma$, $\ell$ does exist. First assume that $\ell<N$. Set $n^{\prime}=n_{\ell+1}$. Then, if $\ell+1\leq i\leq N$ we get that

$$\{n_{i}\alpha-\gamma\}\stackrel{{\scriptstyle\eqref{g}}}{{=}}\{n_{i}\alpha\}-\gamma\geq\{n_{i}\alpha\}-\{n_{\ell+1}\alpha\}=\{(n_{i}-n^{\prime})\alpha\}\,,$$

while if $0\leq i\leq\ell$ we get that

$$\{n_{i}\alpha-\gamma\}\stackrel{{\scriptstyle\eqref{g}}}{{=}}\{n_{i}\alpha\}-\gamma+1\geq\{n_{i}\alpha\}-\{n_{\ell+1}\alpha\}+1=\{(n_{i}-n^{\prime})\alpha\}\,.$$

Now assume that $\ell=N$. Define $n^{\prime}=0$. Then for all $0\leq i\leq N$

$$\{n_{i}\alpha-\gamma\}\stackrel{{\scriptstyle\eqref{g}}}{{=}}\{n_{i}\alpha\}-\gamma+1\geq\{n_{i}\alpha\}=\{(n_{i}-n^{\prime})\alpha\}\,.$$

In either case we have that $T_{N}(\alpha,\gamma)\leq T_{N}(\alpha,\{n^{\prime}\alpha\})$ with appropriately defined $n^{\prime}$ and therefore we finish the proof of the general case of Theorem 1 by appealing to the semi-homogeneous case that we have already considered in §3.1.

## 4 Generalisations

The proof of Theorem 1 given above can be easily generalised to give a bound on the following more general sum:

$$T^{b}_{N}(\alpha,\gamma):=\sum_{\begin{subarray}{c}0\leq n\leq N\\
n\neq n^{\prime}\end{subarray}}\frac{1}{\{n\alpha-\gamma\}^{b}}\,.$$

**Theorem 4.** Let $N\in\mathbb{N}$, $\alpha\in\mathbb{R}\backslash\mathbb{Q}$, $p_{k}/q_{k}$ denote the convergents to $\alpha$ and $K=K(N,\alpha)$ be the largest integer satisfying $q_{K}\leq N$. Further, let $\gamma\in\mathbb{R}$ and $n^{\prime}\in[0,N]$ be an integer given by (2). Then

$$T^{b}_{N}(\alpha,\gamma)~\leq~\left\{\begin{array}[]{ll}2^{1+b}\zeta(b)N^{b}+2^{b}\zeta(b)q_{K+1}^{b}&\text{if }b>1\\[12.91663pt]
\frac{2^{1+b}}{1-b}N+\frac{2^{b}}{1-b}q_{K+1}^{b}(N/q_{K})^{1-b}&\text{if }b<1\,,\end{array}\right.$$

where $\zeta(b)=\sum_{j=1}^{\infty}j^{-b}$.

*Proof.* The arguments are similar to the proof of Theorem 1. We therefore only describe the relevant changes in the calculations made in the proof of Theorem 1. To begin with, note that the general case is again reduced to the semi-homogeneous case. First, assume that $b>1$. Then, in Case (i), inequalities (42) will be replaced by

$$\sum_{j=1}^{H}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}^{b}}\leq\sum_{j=1}^{H}\frac{1}{(j\delta_{A})^{b}}~\stackrel{{\scriptstyle}}{{<}}~\frac{1}{|D_{k}|^{b}}\sum_{j=1}^{H}j^{-b}<\zeta(b)(2q_{K+1})^{b}=2^{b}\zeta(b)q_{K+1}^{b}\,,$$

while (43) will be replaced by

$$\begin{aligned}\sum_{j=H+1}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}^{b}}&\leq\sum_{t=1}^{q_{k}}\sum_{u=0}^{H}\frac{1}{(t(\delta_{B}+H\delta_{A}))^{b}}\leq\zeta(b)\frac{H+1}{(\delta_{B}+H\delta_{A})^{b}}\\ &=\zeta(b)\left(\frac{H+1}{(\delta_{B}+H\delta_{A})}\right)^{b}(H+1)^{1-b}\\ &\stackrel{{\scriptstyle\eqref{g1}}}{{\leq}}\zeta(b)(4N)^{b}(H+1)^{1-b}\\ &\stackrel{{\scriptstyle(*)}}{{\leq}}\zeta(b)(4N)^{b}(N/q_{K})^{1-b}\\ &=4^{b}\zeta(b)Nq_{K}^{b-1}~\stackrel{{\scriptstyle q_{K}\leq N}}{{\leq}}~4^{b}\zeta(b)N^{b}\,,\end{aligned}$$

where $(*)$ is due to the inequalities $b>1$ and $H+1=[N/q_{K}]+1\geq N/q_{K}$.

In Case (ii), (47) will be replaced by

$$\frac{1}{\{(n_{\ell+1}-n^{\prime})\alpha\}^{b}}\leq(2q_{K+1})^{b}\leq 2^{b}\zeta(b)q_{K+1}^{b}\,,$$

since $\zeta(b)>1$, while (50) will be replaced by

$$\begin{aligned}\sum_{j=2}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}}&\leq\sum_{t=1}^{q_{K}}\sum_{u=0}^{1}\frac{1}{(t(\delta_{B}+\delta_{A}))^{b}}\leq\zeta(b)\frac{2}{(\delta_{B}+\delta_{A})^{b}}\\ &=2^{1-b}\zeta(b)\left(\frac{2}{\delta_{B}+\delta_{A}}\right)^{b}~\stackrel{{\scriptstyle\eqref{g2}}}{{\leq}}~2^{1-b}\zeta(b)\left(4N\right)^{b}=2^{1+b}\zeta(b)N^{b}\,.\end{aligned}$$

Now assume that $b<1$. In this case we will use the following inequality instead of (37)

$$\sum_{t=1}^{T}\frac{1}{t^{b}}\leq 1+\int_{1}^{T}\frac{dt}{t^{b}}=\frac{T^{1-b}-b}{1-b}\leq\frac{T^{1-b}}{1-b}\,.$$

Then, in Case (i), (42) will be replaced by

$$\sum_{j=1}^{H}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}^{b}}\leq\sum_{j=1}^{H}\frac{1}{(j\delta_{A})^{b}}~\stackrel{{\scriptstyle}}{{=}}~\frac{1}{|D_{k}|^{b}}\sum_{j=1}^{H}j^{-b}<\frac{1}{1-b}(2q_{K+1})^{b}(N/q_{K})^{1-b}\,,$$

while (43) will be replaced by

$$\begin{aligned}\sum_{j=H+1}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}^{b}}&\leq\sum_{t=1}^{q_{k}}\sum_{u=0}^{H}\frac{1}{(t(\delta_{B}+H\delta_{A}))^{b}}\\ &\leq\left(\frac{H+1}{(\delta_{B}+H\delta_{A})}\right)^{b}(H+1)^{1-b}\frac{q_{K}^{1-b}}{1-b}\\ &\leq(4N)^{b}(2N/q_{K})^{1-b}\frac{q_{K}^{1-b}}{1-b}~=~\frac{2^{1+b}}{1-b}N\,.\end{aligned}$$

In Case (ii), (47) will be replaced by

$$\frac{1}{\{(n_{\ell+1}-n^{\prime})\alpha\}^{b}}\leq(2q_{K+1})^{b}\leq\frac{1}{1-b}(2q_{K+1})^{b}(N/q_{K})^{1-b}\,,$$

while (50) will be replaced by

$$\begin{aligned}\sum_{j=2}^{N}\frac{1}{\{(n_{\ell+j}-n^{\prime})\alpha\}}&\leq\sum_{t=1}^{q_{K}}\sum_{u=0}^{1}\frac{1}{(t(\delta_{B}+\delta_{A}))^{b}}\leq 2^{1-b}\left(\frac{2}{\delta_{B}+\delta_{A}}\right)^{b}\frac{q_{K}^{1-b}}{1-b}\\ &\leq 2^{1-b}(4N)^{b}\frac{q_{K}^{1-b}}{1-b}=\frac{2^{1+b}}{1-b}N^{b}q_{K}^{1-b}\leq\frac{2^{1+b}}{1-b}N\,.\end{aligned}$$

∎

**Remark 6.** Using the same argument as in Corollary 1 one can easily get an analogue of Theorem 4 for sums that involve the distance to the nearest integer. Finally, note that using the partial summation formula (see for example [6]) an interested reader can readily deduce upper bounds for the even more general sums of the form

$$\sum\frac{1}{n^{a}\{n\alpha-\gamma\}^{b}}\qquad\text{and}\qquad\sum\frac{1}{n^{a}\|n\alpha-\gamma\|^{b}}\,,$$

where $a\geq 0$ and $b>0$.

## References

- [2]  P. Alessandri, V. Berthé, Three distance theorems and combinatorics on words, Enseignement Mathématique 44 (1998), 103-132.
- [3] J. Beck, Probabilistic Diophantine approximation I: Kronecker sequences, Ann. of Math. (2) 140 (1994), no. 2, 449–502.
- [4] J. Beck, Probabilistic Diophantine approximation: Randomness in Lattice Point Counting, Springer Monographs in Mathematics, 2014.
- [5]  H. Behnke, Zur theorie der diophantischen approximationen, Abh. Math. Sem. Univ. Hamburg 3 (1924), no. 1, 261–318.
- [6]  V. Beresnevich, A. Haynes, S. Velani, Sums of reciprocals of fractional parts and multiplicative Diophantine approximation, Mem. Amer. Math. Soc. (to appear), arXiv:1511.06862.
- [7]  N. Chevallier, Distances dans la suite des multiples d’un point du tore à deux dimensions, Acta Arith. 74 (1996), 47-59.
- [8]  N. Chevallier, Meilleures approximations d’un élément du tore $\mathbb{T}^{2}$ et géométrie de la suite des multiples de cet élément, Acta Arith. 78 (1996), 19-35.
- [9]  N. Chevallier, Géométrie des suites de Kronecker, Manuscripta Mathematica 94, no. 1 (1997), 231-241.
- [10]  S. D. Chowla, Some problems of diophantine approximation (I), Math. Z., 33 (1931), no. 1, 544-563.
- [11]  J. H. Halton, The distribution of the sequence $\{n\xi\}\,\,(n=0,1,2,\ldots)$, Proc. Cambridge Phil. Soc. 71 (1965), 665-670.
- [12] G. Hardy, J. Littlewood, Some problems of diophantine approximation: The lattice-points of a right-angled triangle, Proc. London Math. Soc. (2) 20 (1922), 15-36.
- [13] G. Hardy, J. Littlewood, Some problems of diophantine approximation: The lattice-points of a right-angled triangle (second memoir), Abhandlungen aus dem Mathematischen Seminar der Hamburgischen Universität 9 (1922), 212-249.
- [14] G. Hardy, J. Littlewood, Some problems of diophantine approximation: a series of cosecants, Bull. Calcutta Math. Soc. 20 (1930), 251-266.
- [15] A. Y. Khintchine, Continued fractions. Dover Publications, 1997.
- [16]  J. F. Koksma, Diophantische Approximationen. (German) Reprint. Springer-Verlag, Berlin-New York, 1974.
- [17] L. Kuipers, H. Niederreiter, Uniform distribution of sequences. Wiley-Interscience, John Wiley & Sons, New York-London-Sydney, 1974.
- [18]  A. H. Kruse, Estimates of $\sum^{N}_{k=1}\,k^{-s}\,\langle kx\rangle^{-t}$. Acta Arith. 12 (1966/1967), 229-261.
- [19]  S. Lang, Introduction to Diophantine Approximations, Springer Science & Business Media, 1995.
- [20]  T. H. Lê, J. D. Vaaler, Sums of products of fractional parts. Proc. Lond. Math. Soc. (3) 111 (2015), no. 3, 561-590.
- [21]  M. Mayero, The three gap theorem (Steinhaus Conjecture), Types for Proofs and Programs, Springer Berlin Heidelberg, 2000, 162-173.
- [22]  T. Ravenstein, The three gap theorem (Steinhaus Conjecture), J. Australian Math. Soc. (Series A) 45 (1988), no. 3, 360-370.
- [23]  T. Ravenstein, G. Winley, K. Tognetti, Characteristics and the three gap theorem, Fibonacci Quarterly 28 (1990), no. 3, 204-214.
- [24]  A. Rockett, P. Szüsz, Continued Fractions, World Scientific, Singapore, 1992.
- [25] W. M. Schmidt, Metrical theorems on fractional parts of sequences, Trans. Amer. Math. Soc. 110 (1964), 493-518.
- [26]  A. Siegel, Théorème des trois longueurs et suites sturmiennes: mots d’agencement des longueurs, Acta Arith 97 (2001), no. 3, 195-210.
- [27] Y. Sinai, and C. Ulcigrai, Estimates from above of certain double trigonometric sums. J. Fixed Point Theory Appl. 6 (2009), no. 1, 93-113.
- [28]  N. B. Slater, Gaps and steps for the sequence $n\theta$ mod $1$, Proc. Cambridge Phil. Soc. 73 (1967), 1115-1122.
- [29]  V. T. Sós, On the theory of diophantine approximations. I, Acta Math. Acad. Sci. Hungar. 8 (1957), 461-472.
- [30]  V. T. Sós, On the distribution mod $1$ of the sequence $n\alpha$, Ann. Univ. Sci. Budapest. Eötvös Sect. Math. 1 (1958), 127-134.
- [31]  J. Surányi, Über die Anordnung der Vielfachen einer reelen Zahl mod $1$, Ann. Univ. Sci. Budapest. Eötvös Sect. Math. 1 (1958), 107-111.
- [32]  S. Świerckowski, On successive settings of an arc on the circumference of a circle, Fund. Math. 46 (1958), 187-189.
- [33]  A. Walfisz, Über einige trigonometrische Summen. (German) Math. Z. 33 (1931), no. 1, 564-601.
- [34]  A. Walfisz, Über einige trigonometrische Summen II. (German) Math. Z. 35 (1932), no. 1, 774-788.
