# Real step maps: a Terras theorem and a map whose orbits almost all diverge

Oleg Vasilyev. December 8, 2026. [arXiv:2612.13882v1](https://arxiv.org/abs/2612.13882v1).

> Reading copy adapted from the [arXiv source](https://arxiv.org/src/2612.13882v1) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Macros and references are expanded. For the two plots see the [PDF](https://arxiv.org/pdf/2612.13882v1).

## Abstract

We study maps of the positive reals that multiply $x$ by $3/2$ when $x/P$ lies, modulo $1$, in a fixed set $A$, and by $1/2$ otherwise. For every such shape we prove an exact form of Terras' theorem: when $x$ is uniform on an interval of length $2^T P$, the first $T+1$ up-or-down decisions have exactly the law of an explicit random process on the circle. Typical orbits therefore grow when this process goes up more than $\log_3 2\approx 0.631$ of the time, and shrink when it goes up less. Because the maps are purely multiplicative, a simple scale lemma carries this beyond the window: if the up-frequency exceeds $\log_3 2$ with exponential large deviations, the starts in $[L,2L)$ whose orbits do not tend to infinity have measure $O(L^{1-\delta})$. For the centered map whose up-set has width $2/3$, the decisions form a two-state Markov chain with up-frequency $3/4$. So almost all of its orbits diverge, although the interval $(0,2P/3)$ is invariant and carries only bounded orbits. For equal widths the decisions are fair coin flips at every shift, and Inselmann's theorem that almost every orbit attains bounded values holds at every shift. Exact interval computations show that no orbit of the centered map above $2P/3$ stays below $2\cdot 3^{12}P$, and that, for five equal-width maps with cells of length $1$, every orbit that stays below $10^6$ is eventually trapped.

**Keywords:** real Collatz-type maps; piecewise linear maps; Terras' theorem; Markov
chains; large deviations; divergent orbits; Mahler's $Z$-numbers.

**2020 Mathematics Subject Classification:** Primary 37E05; Secondary 11B83, 11J71,
37A50, 60J10.

## 1. Introduction

Purely multiplicative analogs of the Collatz map can be analyzed further than the map itself. Inselmann [1] studied the map $C$ that halves $x$ when the integer nearest to $x$ is even and multiplies $x$ by $3/2$ when it is odd. He proved that there is a constant $K$ with $\liminf_n C^n(x)\le K$ for almost every $x>0$.

Here we let the pattern of halving and multiplying vary. Let $\{x\}=x-\lfloor x\rfloor$ denote the fractional part of $x$. We fix a period $P>0$ and a set $A\subset[0,1)$, the *up-set*, and define

$$
\tag{1.1}
M(x)=\begin{cases} \tfrac32\, x & \text{if } \{x/P\}\in A,\\[2pt] \tfrac12\, x & \text{otherwise.}\end{cases}
$$

Every orbit satisfies $M^n(x)=3^{u_n}x/2^n$, where $u_n$ counts the multiplications by $3/2$ among the first $n$ steps. So an orbit grows or shrinks according to whether $u_n/n$ stays above or below $\log_3 2=0.6309\ldots$.

Our first result gives $u_n/n$ exactly for typical starts, in a window of about $\log_2(x/P)$ steps. Write $\varphi_n=\{x_n/P\}$ for the *phase* of the $n$-th point and $\beta_n=\lfloor x_n/P\rfloor \bmod 2$ for its *carry*. The phase moves by a rule that depends only on $A$ and on the carry. Theorem 3.1 says that for $x$ uniform on an interval of length $2^T P$, the carries $\beta_0,\dots,\beta_{T-1}$ are independent fair bits, independent of $\varphi_0$.

This is Terras' theorem [2] in exact form, for every shape. The decisions become a function of a random iteration on the circle, the *phase process* of $A$. Its up-frequency $\pi(A)$ plays the role that the expected fraction of odd steps plays for the integer map.

Two cases can be solved exactly. For equal widths the decisions are independent fair bits at every shift, as in Inselmann's Lemma 2.9 for his map. For the centered shape $A=[0,1/3)\cup[2/3,1)$ they form a two-state Markov chain in which a down-step is always followed by an up-step, with up-frequency $3/4$.

The window says nothing about later steps, and for integer Collatz maps this is where the difficulty lies. Purely multiplicative maps have a simple substitute, Lemma 2.4. The $t$-th iterate is the start multiplied by one of the $t+1$ numbers $3^u/2^t$, so the starts whose $t$-th iterate falls in a set $S$ have logarithmic measure at most $t+1$ times that of $S$. This lets us restart the window at larger and larger scales, with losses that add up to a convergent series.

The main results are these.

- **Theorem 4.1.** If the phase process goes up with frequency above $\log_3 2$, with exponential large deviations, then the starts in $[L,2L)$ whose orbits do not tend to infinity have measure $O(L^{1-\delta})$. If it goes up with frequency below $\log_3 2$, almost all orbits come down to size $(\log L)^K$.
- **Theorem 4.2.** For the centered $2/3$ map, the starts whose orbits do not tend to infinity have measure $O(L^{1-\delta})$ in each interval $[L,2L)$, so they form a set of density zero. Such a set may still have positive measure: the interval $(0,2P/3)$ is invariant and carries only bounded orbits. The interval $[2P/3,\infty)$ is invariant too, and almost every orbit starting in it diverges if and only if the orbits of a set of positive measure in $[2P/3,2P)$ do. If not, the non-divergent starts in $[2P/3,\infty)$ have positive measure, though still density zero.

- **Proposition 4.3.** No orbit of the centered $2/3$ map in $[2P/3,\infty)$ stays below $2\cdot 3^{12}P$ (exact computation).
- **Theorem 5.2 and Proposition 5.3.** For equal widths, Inselmann's theorem holds at every shift. Either almost every orbit is eventually trapped, or almost all large starts never are.
- **Proposition 6.1.** centered maps of width at most $1/3$ have only bounded orbits. Numerically, the up-frequency of centered maps crosses $\log_3 2$ at width about $0.586$. For width $2/3$, the position of the up-set decides the sign of the drift.

Real versions of the Collatz problem have been studied in other forms. Chamberland [3] extended the integer map continuously to the real line. Konstadinidis [4] kept $x$ real, decided by the parity of $\lfloor x\rfloor$, and showed that the only cycles of his map are the integer ones. The orbits of a step map that go up at every step are Mahler's $Z$-numbers and their relatives [5, 6, 7]; we return to them in Section 7. Integer maps that go up or down according to an arbitrary set are studied in [8].

Section 2 fixes notation and proves the scale lemma. Section 3 proves the window theorem and solves the two exact cases. Section 4 proves the divergence results, Section 5 treats equal widths, and Section 6 the threshold $\log_3 2$. Section 7 discusses climbing orbits and Section 8 lists open questions.

## 2. Step maps

**Definition 2.1.**
A *shape* is a pair $(P,A)$ of a period $P>0$ and a finite union $A$ of half-open subintervals of $[0,1)$. Its *step map* $M$ is the map (1.1). Along an orbit $x_n=M^n(x)$, step $n$ is an *up-step* ($\mathrm{U}$) if $\{x_n/P\}\in A$ and a *down-step* ($\mathrm{D}$) otherwise. We write $d_n=1$ for $\mathrm{U}$ and $d_n=0$ for $\mathrm{D}$, and $u_n=d_0+\dots+d_{n-1}$. The *width* of the shape is the length $|A|$.

An *arc* of width $w$ and center $c$ is the set $A=[c-w/2,\,c+w/2)$ taken modulo $1$. The *centered* maps have $c=0$, so they multiply by $3/2$ exactly on the intervals $[kP-wP/2,\,kP+wP/2)$. A shape has *equal widths* if $A+1/2=[0,1)\setminus A$ modulo $1$. Every arc of width $1/2$ has this property, and Inselmann's map is the arc of width $1/2$ and center $1/2$ with $P=2$, up to the convention at the end points. The *centered $2/3$ map* has $A=[0,1/3)\cup[2/3,1)$, so it multiplies by $3/2$ exactly on $[kP-P/3,\,kP+P/3)$.

**Lemma 2.2.**
Every step map has the following properties.

1. *(Product formula)* $x_n=3^{u_n}x/2^n$.
2. *(Scaling)* For $a>0$ the step map of $(aP,A)$ is $x\mapsto aM(x/a)$. So we may take $P=1$ whenever convenient.
3. *(Monotonicity along $\times3$)* If $y=3^k x$ with $k\ge0$, then $M^n(y)=3^{k_n}M^n(x)$ with $k_n\ge0$ for every $n$. In particular $M^n(x)\le M^n(y)$.
4. *(Rotation)* The class $\theta(x)=\log_3 x \bmod 1$ satisfies $\theta(M(x))=\theta(x)-\log_3 2 \bmod 1$. Every orbit therefore projects onto an orbit of an irrational rotation, whose only invariant probability measure is Lebesgue measure.

*Proof.*
Items (1), (2) and (4) are immediate. For item (3), $M(y)/M(x)=3^k f(y)/f(x)$, where $f(z)=M(z)/z\in\{3/2,1/2\}$ is the multiplier, so $f(y)/f(x)\in\{1/3,1,3\}$. So the exponent changes by at most one per step, and once it is zero the two orbits coincide. This is Inselmann's Lemma 2.3 [1].
□

**Lemma 2.3 (phase and carry).**
Let $\varphi_n=\{x_n/P\}$ and $\beta_n=\lfloor x_n/P\rfloor \bmod 2$. Then $\varphi_{n+1}=F_{\beta_n}(\varphi_n)$, where

$$
F_b(\varphi)=\begin{cases}\{(3\varphi+b)/2\} & \text{if } \varphi\in A,\\[2pt] (\varphi+b)/2 & \text{if } \varphi\notin A.\end{cases}
$$

*Proof.*
We have $x_n/P=m+\varphi_n$ with $m\equiv\beta_n \pmod 2$. After an up-step, $x_{n+1}/P=(3m-\beta_n)/2+(3\varphi_n+\beta_n)/2$. After a down-step, $x_{n+1}/P=(m-\beta_n)/2+(\varphi_n+\beta_n)/2$. In both cases the first term is an integer.
□

**Lemma 2.4 (scale lemma).**
Let $\mu$ be the measure $dx/x$ on $(0,\infty)$. For every step map $M$, every $t\ge0$ and every measurable $S\subset(0,\infty)$,

$$
\mu\{x : M^t(x)\in S\}\le (t+1)\,\mu(S).
$$

*Proof.*
By the product formula, $M^t(x)\in S$ implies $x\in(2^t/3^u)S$ with $u=u_t(x)\in\{0,\dots,t\}$. So the set on the left lies in the union of the $t+1$ sets $(2^t/3^u)S$, and $\mu$ is invariant under multiplication.
□

For integer maps such as $n\mapsto(3n+1)/2$ this fails: the $t$-th iterate is an affine function of $n$ whose constant term depends on the whole parity sequence, and the same argument gives only a bound exponential in $t$.

**Definition 2.5 (phase process).**
Let a random phase $\Phi_0$ be uniform on $[0,1)$, and let random carries $b_0,b_1,\dots$ be independent fair bits, independent of $\Phi_0$.
Put $\Phi_{n+1}=F_{b_n}(\Phi_n)$, let $D_n=1$ if $\Phi_n\in A$ and $D_n=0$ otherwise, and let $U_n=D_0+\dots+D_{n-1}$. The *up-frequency* of $A$ is $\pi(A)=\lim_n \mathbb{E}[U_n]/n$, when the limit exists. The phase process depends only on $A$, not on $P$.

## 3. The window theorem

**Theorem 3.1 (exact window).**
Let $T\ge0$ and $r\ge0$, and let $x$ be uniform on $[r,r+2^T P)$. Then $\varphi_0,\beta_0,\dots,\beta_{T-1}$ are independent, $\varphi_0$ is uniform on $[0,1)$, and each $\beta_n$ is a fair bit. Consequently the phases $\varphi_0,\dots,\varphi_T$ and the decisions $d_0,\dots,d_T$ have the joint law of $\Phi_0,\dots,\Phi_T$ and $D_0,\dots,D_T$.

*Proof.*
Let $P=1$ and $x=r+j+\xi$ with $j\in\{0,\dots,2^T-1\}$ and $\xi\in[0,1)$. Then $j$ and $\xi$ are independent and uniform, and $\varphi_0=\{r+\xi\}$ depends on $\xi$ alone. Fix $\xi$, and let $x'=x+2^t m$ with $m$ odd and $0\le t<T$.

We claim that the orbits of $x$ and $x'$ have the same phases and decisions up to step $t$, the same carries before step $t$, and different carries at step $t$. By induction on $k\le t$, the points $x_k$ and $x'_k$ differ by $2^{t-k}3^{u_k}m$. For $k<t$ this difference is an even integer, so the two points have the same phase, carry and decision. The common multiplier $3/2$ or $1/2$ then turns the difference into $2^{t-k-1}3^{u_{k+1}}m$. At $k=t$ the difference $3^{u_t}m$ is an odd integer, so the phases agree and the carries differ.

Now let $j\ne j'$, and let $2^t$ be the lowest binary digit in which they differ, so that $j'-j=2^t m$ with $m$ odd. By the claim, $r+j+\xi$ and $r+j'+\xi$ have different carry vectors $(\beta_0,\dots,\beta_{T-1})$. So $j\mapsto(\beta_0,\dots,\beta_{T-1})$ is injective, hence a bijection onto $\{0,1\}^T$, and the carries are uniform for every $\xi$. The last statement follows from Lemma 2.3, because $d_n=1$ exactly when $\varphi_n\in A$.
□

Terras [2] proved the analogous statement for the integer map, with the residue of $n$ modulo $2^T$ in place of $x$. Inselmann's Lemma 2.9 [1] is the case of his map. For a general shape the phase must be carried along with the parities, and Theorem 3.1 says it is the only extra information.

**Corollary 3.2 (equal widths).**
If $A+1/2=[0,1)\setminus A$ modulo $1$, then $D_0,D_1,\dots$ are independent fair bits. So for $x$ uniform on an interval of length $2^T P$, the decisions $d_0,\dots,d_T$ are independent fair bits, at every shift of the up-set.

*Proof.*
$D_0$ is fair because $|A|=1/2$. For every $\varphi$ the two values $F_0(\varphi)$ and $F_1(\varphi)$ differ by $1/2$ modulo $1$, so exactly one of them lies in $A$. Hence $D_{n+1}=1$ for exactly one value of the bit $b_n$, which is fair and independent of $\Phi_0,b_0,\dots,b_{n-1}$.
□

**Corollary 3.3 (the centered $2/3$ map).**
Let $A=[0,1/3)\cup[2/3,1)$.

1. No orbit of $M$ has two consecutive down-steps.
2. The decisions $D_0,D_1,\dots$ of the phase process form a concatenation of independent blocks, each equal to $\mathrm{U}$ with probability $2/3$ and to $\mathrm{D}\mathrm{U}$ with probability $1/3$. Equivalently, they form a Markov chain with transitions $\mathrm{U}\to\mathrm{U}$ with probability $2/3$, $\mathrm{U}\to\mathrm{D}$ with probability $1/3$ and $\mathrm{D}\to\mathrm{U}$ with probability $1$, started from $\mathrm{U}$ with probability $2/3$. In particular $\pi(A)=3/4$.

*Proof.*
Let $P=1$. A down-step starts in $[k+1/3,\,k+2/3)$ and ends in $[k/2+1/6,\,k/2+1/3)$. For even $k$ this lies in the up-cell $[k/2-1/3,\,k/2+1/3)$, and for odd $k$ in the up-cell $[(k+1)/2-1/3,\,(k+1)/2+1/3)$. This proves (1).

For (2), note that $F_b(\varphi)=(\tau(\varphi)+b)/2$ for $\varphi\in A$, where $\tau(\varphi)=\{3\varphi\}$. We show by induction that, given $D_0,\dots,D_{n-1}$, the phase $\Phi_n$ is uniform on $[0,1)$ if $n=0$ or $D_{n-1}=1$, and uniform on $S=[1/6,1/3)\cup[2/3,5/6)$ if $D_{n-1}=0$. Suppose $\Phi_n$ is uniform on $[0,1)$; then $D_n=1$ with probability $2/3$. Given $D_n=1$ the phase is uniform on $A$, so $\tau(\Phi_n)$ and then $\Phi_{n+1}$ are uniform on $[0,1)$. Given $D_n=0$ the phase is uniform on $[1/3,2/3)$, so $\Phi_{n+1}=(\Phi_n+b_n)/2$ is uniform on $S$.

Suppose instead that $\Phi_n$ is uniform on $S$. Then $D_n=1$, because $S\subset A$. The map $\tau$ sends the two halves of $S$ linearly onto $[1/2,1)$ and $[0,1/2)$, so $\Phi_{n+1}$ is again uniform on $[0,1)$. So the next decision depends on the past only through the last one, with the stated probabilities.
□

**Lemma 3.4 (large deviations).**
For the centered $2/3$ map, for every $\eta\in(0,3/4)$ and every $T\ge2/\eta$,

$$
\Pr\bigl(U_T<(\tfrac34-\eta)T\bigr)\le\exp\bigl(-\tfrac89\,\eta^2T\bigr).
$$

*Proof.*
Each block contains exactly one up-step, so $U_T$ is at least the number of complete blocks among the first $T$ decisions. Let $m=\lceil(3/4-\eta)T\rceil$. If fewer than $m$ blocks are complete, then the first $m$ blocks have total length $m+B_m>T$, where $B_m$ counts the blocks $\mathrm{D}\mathrm{U}$ among them.
The blocks are independent, so $B_m$ is a sum of $m$ independent indicators, each equal to $1$ with probability $1/3$; thus $\mathbb{E}[B_m]=m/3$. Moreover $T-m-m/3\ge(4/3)(\eta T-1)\ge(2/3)\eta T$.

Hoeffding's inequality [10] gives $\Pr(B_m-m/3\ge(2/3)\eta T)\le\exp(-8\eta^2T^2/(9m))$, which is at most the bound because $m\le T$.
□

## 4. Divergence

Let $\lambda=\log_3 2$ denote the threshold, and $\operatorname{Leb}$ denote Lebesgue measure. By Lemma 2.2(1), $x_T=3^{u_T}x/2^T$, so an orbit grows over $T$ steps exactly when more than $\lambda T$ of them are up-steps. For a start uniform on an interval $[r,r+2^TP)$, Theorem 3.1 says that $u_T$ has the law of $U_T=D_0+\dots+D_{T-1}$, the number of up-steps among the first $T$ decisions of the phase process. The next theorem turns exponential bounds on the tails of $U_T$, which concern only the phase process, into statements about almost all large starts. If the phase process goes up more often than a fraction $\lambda$ of the time, apart from exponentially rare exceptions, almost all large starts diverge; if it goes up less often, almost all come down to size about $(\log L)^K$. Since a window controls only $T+1$ steps, the proof restarts it along the orbit and uses Lemma 2.4 to bound the starts lost at the restarts.

**Theorem 4.1.**
Let $M$ be a step map with up-set $A$, and let $U_T$ be as in Definition 2.5.

1. Suppose there are $\eta,\kappa,C>0$ with $\Pr(U_T<(\lambda+\eta)T)\le Ce^{-\kappa T}$ for all $T\ge1$. Then there are $C'$ and $\delta>0$ such that, for all $L\ge P$, the starts $x\in[L,2L)$ whose orbits do not tend to infinity have $\operatorname{Leb}$-measure at most $C'L^{1-\delta}$.
2. Suppose there are $\eta,\kappa,C>0$ with $\Pr(U_T>(\lambda-\eta)T)\le Ce^{-\kappa T}$ for all $T\ge1$. Then there are $C'$ and $K$ such that, for all $L\ge4P$, the starts $x\in[L,2L)$ whose orbits stay above $P(\log_2(L/P))^K$ have $\operatorname{Leb}$-measure at most $C'L/\log_2(L/P)$.

*Proof of (1).*
By scaling we take $P=1$. For $y\ge4$ let $s(y)=\lfloor\log_2 y\rfloor$ and $T(y)=\lfloor s(y)/2\rfloor\ge1$. Call $y$ *good* if at least $(\lambda+\eta)T(y)$ of the first $T(y)$ steps of its orbit are up-steps. By the product formula, with $\eta'=\eta\log_2 3$, a good $y$ satisfies

$$
\log_2 M^{T(y)}(y)\ge\log_2 y+\eta'\,T(y).
$$

Whether $y$ is good or not, $M^k(y)\ge2^{-k}y\ge y^{1/2}$ for every $k\le T(y)$.

Bad points are rare at every scale. Let $B_s$ be the set of $y\in[2^s,2^{s+1})$ that are not good, and $T=\lfloor s/2\rfloor$. The interval $[2^s,2^{s+1})$ is the union of $2^{s-T}$ intervals of length $2^T$. On each of them Theorem 3.1 gives the first $T$ decisions the law of $D_0,\dots,D_{T-1}$, so $\operatorname{Leb}(B_s)\le Ce^{-\kappa T}2^s$ and $\mu(B_s)\le Ce^{\kappa}e^{-\kappa s/2}$.

Now we can restart the window. Given $x\ge4$, put $y_0=x$, $y_{j+1}=M^{T(y_j)}(y_j)$ and $t_j=T(y_0)+\dots+T(y_{j-1})$. If $y_0,\dots,y_{j-1}$ are good, then $\log_2 y_j\ge\log_2 x+\eta't_j$. If all $y_j$ are good, each stage adds at least $\eta'$ to $\log_2 y_j$, so $y_j\to\infty$, and $M^n(x)\ge y_j^{1/2}$ for $t_j\le n\le t_{j+1}$. So $M^n(x)\to\infty$.

Otherwise let $y_j$ be the first bad point. Then $M^{t_j}(x)=y_j$ lies in $B_s$ for some $s\ge s(x)+\eta't_j-1$. So for $x\in[2^{s_0},2^{s_0+1})$ the exceptional starts lie in the union over $t\ge0$ of the sets of $x$ with $M^t(x)$ in the union of the $B_s$ with $s\ge s_0+\eta't-1$. By Lemma 2.4 their $\mu$-measure is at most

$$
\sum_{t\ge0}(t+1)\sum_{s\ge s_0+\eta't-1}Ce^{\kappa}e^{-\kappa s/2}\le C''e^{-\kappa s_0/2},
$$

with $C''$ depending only on $C$, $\kappa$ and $\eta'$. On $[2^{s_0},2^{s_0+1})$ Lebesgue measure is at most $2^{s_0+1}$ times $\mu$. This gives the bound with $\delta=\min(1,\kappa/(2\ln 2))$, after splitting $[L,2L)$ into two dyadic pieces.
□

*Proof of (2).*
We can use the same stages, with good meaning at most $(\lambda-\eta)T(y)$ up-steps. Good stages lower $\log_2$ by at least $\eta'T(y)$. So, from $x\in[2^{s_0},2^{s_0+1})$ the stages that start at scales $s\ge\sigma\ge4/\eta'$ all start before time $2(s_0+1)/\eta'$, since each good stage lowers the scale by at least $1$. If they are all good, the orbit reaches a point below $2^\sigma$. Otherwise some $M^t(x)$ with $t\le2(s_0+1)/\eta'$ lies in the set $B_s$ of bad points of some scale $s\ge\sigma$, and Lemma 2.4 bounds the $\mu$-measure of such $x$ by a constant times $s_0^2e^{-\kappa\sigma/2}$. Choosing $\sigma=\lceil(6/\kappa)\ln s_0\rceil$ gives the statement with $K=6\ln 2/\kappa+1$.
□

**Theorem 4.2 (the centered $2/3$ map).**
Let $M$ be the centered $2/3$ map with period $P$.

1. The intervals $(0,2P/3)$ and $[2P/3,\infty)$ are both invariant. Every orbit in $(0,2P/3)$ enters $J=[P/6,P/2)$ and stays there. On $J$ the map is an irrational rotation in the coordinate $\log_3 x$, so these orbits are bounded and do not converge.
2. There are $C,\delta>0$ such that, for all $L\ge P$, the starts $x\in[L,2L)$ whose orbits do not tend to infinity have $\operatorname{Leb}$-measure at most $CL^{1-\delta}$. The starts whose orbits tend to infinity form a set of density one.
3. $M^n(x)\to\infty$ for almost every $x\ge2P/3$ if and only if the orbits of a set of positive measure in $[2P/3,2P)$ tend to infinity.

*Proof.*
Let $P=1$, so the up-cells are $[k-1/3,\,k+1/3)$ and the down-cells $[k+1/3,\,k+2/3)$. On $(0,1/3)$ the map multiplies by $3/2$ and lands in $(0,1/2)$, and on $[1/3,2/3)$ it halves and lands in $[1/6,1/3)$. A down-step from $x\ge4/3$ lands at $x/2\ge2/3$, and up-steps increase $x$. So both intervals are invariant.

In $(0,2/3)$, points below $1/6$ climb by factors $3/2$ into $[1/6,1/4)$, and $[1/2,2/3)$ is halved into $[1/4,1/3)$. On $J$ the map is $x\mapsto3x/2$ on $[1/6,1/3)$ and $x\mapsto x/2$ on $[1/3,1/2)$. In the coordinate $u=\log_3(6x)$ this is $u\mapsto u+\log_3(3/2)$ modulo $1$, an irrational rotation. This proves (1).

Item (2) follows from Theorem 4.1(1). By Corollary 3.3 and Lemma 3.4 with $\eta=0.1$, $\Pr(U_T<0.65\,T)\le\exp(-T/113)$ for $T\ge20$, and $0.65>\lambda+0.019$.

For item (3), each class $\theta$ of Lemma 2.2(4) has exactly one representative $m(\theta)$ in $[2/3,2)$. Call $\theta$ *bad* if some $x\ge2/3$ in the class $\theta$ has an orbit that does not tend to infinity. By Lemma 2.2(3), $\theta$ is bad exactly when the orbit of $m(\theta)$ does not tend to infinity. If $x\ge2/3$ does not diverge, neither does $M(x)\ge2/3$, which lies in the class $\theta-\lambda$. So the rotation maps the set of bad classes into itself.
That set is then invariant up to a null set, so its measure is $0$ or $1$ by ergodicity. If the orbits of a set of positive measure in $[2/3,2)$ tend to infinity, their classes are good and form a set of positive measure. So the bad classes form a null set, and almost every $x\ge2/3$ lies in a good class. The converse holds because $[2/3,2)$ itself has positive measure.

□

Item (2) is a statement about density and item (3) about measure. Density one cannot be strengthened to almost every $x>0$, because of item (1). At the other extreme, Section 7 recalls that some orbits go up at every step. Item (3) is a $0$–$1$ law for the set $N$ of $x\ge2P/3$ whose orbits do not tend to infinity: either $N$ is a null set, or $N$ contains almost every point of $[2P/3,2P)$. In the second case $N$ is not confined to $[2P/3,2P)$: since $M(N)\subset N$, it also contains almost every point of $M([5P/3,2P))=[5P/2,3P)$. By item (2), $N$ has density zero in either case, which is possible because a set of density zero may have positive, even infinite, measure.

**Proposition 4.3 (exact computation).**
Let $P=1$ and $X_k=2\cdot3^k$. For $k=0,1,\dots,12$, every orbit that starts in $[2/3,X_k)$ leaves this interval within $N_k$ steps, where

$$
(N_0,\dots,N_{12})=(8,21,30,54,73,103,127,143,162,192,260,271,281).
$$

So every orbit that starts at $x\ge2/3$ exceeds $X_{12}=1\,062\,882$ at some time.

*Method.* Put $I_0=[2/3,X)$ and $I_{n+1}=M(I_n)\cap[2/3,X)$. Each $I_n$ is a finite union of intervals whose end points have the form $a/(3\cdot2^n)$ with $a$ an integer, so the computation is exact. The set $I_n$ holds the $n$-th points of the orbits that stay in $[2/3,X)$ for $n$ steps, and it becomes empty after $N_k$ steps. For $k=12$ the largest $I_n$ has $1\,783\,863$ intervals.

**Conjecture 4.4.**
Every orbit of the centered $2/3$ map that starts at $x\ge2P/3$ tends to infinity.

By Theorem 4.2(3), the almost-everywhere form of the conjecture follows once a set of positive measure in $[2P/3,2P)$ is shown to diverge. Numerically, $120\,000$ random starts in six dyadic ranges between $2P$ and $2^{25}P$ all reached $2^{60}$ times the lower end of their range within $587$ steps. Over $3\,000$ steps, beyond the window, $300$ orbits had mean up-frequency $0.7500$, between $0.734$ and $0.763$.

## 5. Equal widths at every shift

In this section $A$ is an arc of width $1/2$ and any center $c$. By Corollary 3.2 its decisions are fair coin flips in the window, whatever $c$ is. We take $P=1$ and let $b\in(0,1]$ be the smallest positive right end point of an up-cell.

**Proposition 5.1 (the trap).**
On $J=[b/2,3b/2)$ the map multiplies by $3/2$ on $[b/2,b)$ and halves on $[b,3b/2)$. In the coordinate $\log_3(2x/b)$ it is an irrational rotation. The interval $D=(0,3b/2)$ is invariant, and every orbit in $D$ either enters $J$ or tends to $0$.

*Proof.*
The up-cell $[b-1/2,b)$ contains $[b/2,b)$, and the down-cell $[b,b+1/2)$ contains $[b,3b/2)$, both because $b\le1$. In the coordinate $u=\log_3(2x/b)\in[0,1)$ the map is $u\mapsto u+\log_3(3/2)$ modulo $1$. Points of $(0,b/2)$ either go up, to below $3b/4$, or are halved, so $D$ is invariant. If $b\le1/2$ the whole of $(0,b/2)$ is up, and its points climb into $J$. If $b>1/2$, the points of $[b-1/2,b/2)$ climb into $J$, and the points of $(0,b-1/2)$ lie in a down-cell and are halved forever.
□

For Inselmann's map, measured with cells of length $1$, $J$ is the interval $(3/4,9/4]$ of his Proposition 2.1 and $D=(0,9/4]$, up to end points.

**Theorem 5.2.**
For every arc of width $1/2$ there is a constant $K$ such that $\liminf_n M^n(x)\le K$ for almost every $x>0$.

For $c=1/2$ this is Inselmann's Theorem 1.2 [1]. His proof uses the following properties of his map: the product formula and monotonicity along $\times3$ (Lemma 2.2); fair independent parity vectors on intervals of length $2^N$ (his Lemma 2.9) and Hoeffding's inequality for them; and the rotation of the classes, read on the fundamental domain $(3/4,9/4]$ for multiplication by $3$ (his Proposition 2.1 and Lemma 2.12). Corollary 3.2 gives the parity vectors at every shift, Lemma 2.2(4) gives the rotation for every shape, and the interval $J$ of Proposition 5.1 serves as the fundamental domain. With these substitutions the proof applies at every shift; the constant $K$ may depend on $c$.

**Proposition 5.3 (a $0$–$1$ law).**
Either almost every orbit enters $D$, or for almost every class $\theta$ all sufficiently large points of $\theta$ have orbits that never enter $D$. In the second case, the starts whose orbits never enter $D$ have density one.

*Proof.*
Since $D$ is an initial interval, Lemma 2.2(3) shows that if $3^k x$ enters $D$ at some time, and so does $x$. Let's call $\theta$ *bad* if some point of $\theta$ never enters $D$; then all larger points of $\theta$ never enter $D$ either. If $x$ never enters $D$, neither does $M(x)$, which lies in the class $\theta-\lambda$. So the rotation maps the bad classes into themselves, and they have measure $0$ or $1$. In the second case almost every $\theta$ has a smallest $k(\theta)$ from which on its points $3^k m(\theta)$ never enter $D$, where $m(\theta)$ is the point of $\theta$ in $J$. The classes with $k(\theta)>k$ have measure tending to $0$ as $k$ grows, which gives density one.
□

Combined with Theorem 5.2, the second case would mean that almost all large starts visit $[3b/2,K]$ infinitely often without ever entering $D$. The following computation excludes such orbits when they are bounded.

**Proposition 5.4 (exact computation).**
Let $P=2$, so that the cells have length $1$ as in [1]. For the centers $c=0$, $1/8$, $1/4$, $1/2$ and $3/4$ the trap bounds $3b/2$ are $3/4$, $9/8$, $3/2$, $9/4$ and $3$. For each of these maps, every orbit that starts in $[3b/2,10^6)$ leaves this interval within $334$, $281$, $293$, $290$ and $306$ steps respectively, either into $D$ or above $10^6$. So for these five maps every orbit that stays below $10^6$ is eventually trapped.

The same method as in Proposition 4.3, with $I_0=[3b/2,10^6)$ and $I_{n+1}=M(I_n)\cap[3b/2,10^6)$.

**Conjecture 5.5.**
For every arc of width $1/2$, almost every orbit enters the trap $D$. For $c=1/2$ this is equivalent to Inselmann's conjecture that one may take $K=3/4$ [1].

## 6. The threshold $\log_3 2$

By Theorem 4.1, the typical behavior of a step map is decided by the up-frequency $\pi(A)$ of its phase process, compared with $\lambda=\log_3 2$. Equal widths give $\pi=1/2<\lambda$, and the centered $2/3$ map gives $\pi=3/4>\lambda$. For narrow up-sets the decay holds for every orbit, not only for typical ones.

**Proposition 6.1 (narrow centered maps).**
Let $A$ be the centered arc of width $w\le1/3$. For real $t$ let $\operatorname{dist}(t,\mathbb{Z})=\min_{k\in\mathbb{Z}}|t-k|\in[0,1/2]$ be the distance from $t$ to the nearest integer, and put $Q(x)=x/\operatorname{dist}(x/P,\mathbb{Z})$ for $x/P\notin\mathbb{Z}$.

Then $M(x)/P\notin\mathbb{Z}$ and $Q(M(x))\le Q(x)$. Consequently every orbit is bounded, and $\sup_n M^n(x)\le x/(2\operatorname{dist}(x/P,\mathbb{Z}))$ when $x/P\notin\mathbb{Z}$.

*Proof.*
Take $P=1$ and write $x=k+\varepsilon$ with $k$ an integer, $\varepsilon\in[-1/2,1/2)$, $\varepsilon\ne0$, and $d=|\varepsilon|=\operatorname{dist}(x,\mathbb{Z})$.

An up-step has $d\le w/2\le1/6$. If $k$ is even, $M(x)=3k/2+3\varepsilon/2$ lies at distance $3d/2$ from $\mathbb{Z}$, and $Q$ is unchanged. If $k$ is odd, the distance is $1/2-3d/2\ge1/4$, so $Q(M(x))\le6x\le x/d$.

A down-step halves $x$. If $k$ is even the distance halves and $Q$ is unchanged. If $k$ is odd the distance becomes $1/2-d/2\ge1/4$, so $Q(M(x))\le2x\le x/d$. In no case is $M(x)$ an integer. Finally $x_n\le Q(x_n)/2\le Q(x)/2$, since the distance is at most $1/2$. An integer start $kP$ becomes a non-integer multiple of $P$ after at most $v+1$ up-steps, where $2^v$ is the largest power of $2$ dividing $k$.
□

The bound on the width is sharp for this potential: for $w>1/3$, an up-step from a point at distance slightly above $P/6$ from an odd multiple of $P$ increases $Q$. Figure 1 shows how the up-frequency of the centered maps grows with the width. It rises from $0.27$ at width $1/3$, through $1/2$ at width $1/2$, to $3/4$ at width $2/3$, and crosses $\lambda$ at width about $0.586$.
So we expect item (1) of Theorem 4.1 to apply to every centered map of width above $0.586$. The hypothesis of that item, an exponential bound on $\Pr(U_T<(\lambda+\eta)T)$, is proved only at width $2/3$ (Lemma 3.4).

**Figure 1.** Up-frequency $\pi$ of the phase process of the centered arc of width $w$, estimated by the mean of $U_{300}/300$ over $200\,000$ runs of the phase process (sampling error below $0.001$). The dashed line is $\log_3 2$. [Plot in the PDF.]

**Figure 2.** Up-frequency $\pi$ of the phase process for arcs of width $2/3$, against the center $c$; the curve is symmetric about $c=1/2$. Same method as Figure 1. The marked centers, from $c=1/3$ to about $0.40$, have $\pi<\log_3 2$, so their typical orbits shrink. [Plot in the PDF.]

Width alone does not decide. Figure 2 shows the arcs of width $2/3$ with varying center. The centered one has $\pi=3/4$. The arc $[0,2/3)$, whose up-cells start at the multiples of $P$, has $\pi\approx0.610<\lambda$, so its typical orbits shrink.
A finer scan shows more structure than Figure 2: with centers $0.0025$ apart and $200\,000$ independent runs for each (standard error $0.0001$), the up-frequency stays between $0.6095$ and $0.6099$ for centers from about $0.335$ to $0.36$, flat to within the sampling error. Just beyond, it is not monotone: it has a local maximum $0.6161$ at $c=0.375$ and a local minimum $0.6143$ at $c=0.39$. The scan also places the centers with $\pi<\lambda$ between about $0.32$ and $0.415$, and symmetrically between about $0.585$ and $0.68$.
This contrasts with equal widths, where Corollary 3.2 makes every shift alike. In Lemma 2.3 the two branches $F_0$ and $F_1$ differ by $1/2$, and only for equal widths does a shift by $1/2$ exchange $A$ with its complement.

## 7. Climbing orbits and Mahler's $3/2$ problem

An orbit *climbs* if every step is an up-step. With $\xi=x/P$, the orbit of $x$ climbs exactly when $\{\xi(3/2)^n\}\in A$ for every $n\ge0$. Mahler [5] asked whether some $\xi>0$ has all $\{\xi(3/2)^n\}$ in $[0,1/2)$. In our language, he asked whether the equal-width map with $A=[0,1/2)$ has a climbing orbit. Known results translate as follows:

- Flatto, Lagarias and Pollington [6] proved that $\limsup_n\{\xi(3/2)^n\}-\liminf_n\{\xi(3/2)^n\}\ge1/3$ for every $\xi>0$, and Dubickas [9] extended this to $\{\xi(3/2)^n+\eta\}$ for every real $\eta$. So no step map whose up-set lies in an arc of length less than $1/3$ has a climbing orbit. Dubickas [11] showed that the same holds for intervals of length exactly $1/3$.
For arcs centered at $0$, Proposition 6.1 recovers this by an elementary argument: every orbit is bounded, so none climbs.
- Akiyama, Frougny and Sakarovitch [7, Corollary 4] showed that the set of $z>0$ with $\{z(3/2)^n\}\in[0,1/3)\cup[2/3,1)$ for all $n\ge0$ is countably infinite. The starts $x=zP$ are then infinitely many orbits of the centered $2/3$ map that climb at every step.

- For equal widths, a climbing orbit is a solution of Mahler's problem at a shifted position: some $\xi>0$ with all $\{\xi(3/2)^n\}$ in an arc of length $1/2$. As far as we know this is open at every position. Dubickas [12] excluded a union of two intervals of total length $20/39>1/2$.

A climbing orbit tends to infinity, so it never enters the trap $D$ of Proposition 5.1, which is bounded and invariant. Hence if every orbit of an equal-width map were eventually trapped, no $\xi>0$ would have all $\{\xi(3/2)^n\}$ in its up-set; for $A=[0,1/2)$ this would answer Mahler's question in the negative. This is one reason why Conjecture 5.5 is stated for almost every orbit.

For the centered $2/3$ map, Theorem 4.2 shows that climbing is far from the only way to infinity. Typical orbits go up three steps in four, and the climbing starts form a set of measure zero. By Theorem 3.1, they fill at most a fraction $2(2/3)^{T+1}$ of $[L,2L)$, where $T=\lfloor\log_2(L/P)\rfloor$. Since multiplying a climbing start by $3/2$ gives a climbing start, a set of climbing starts of positive measure in some $[a,2a)$ would fill a fixed positive fraction of $[(3/2)^na,\,2(3/2)^na)$ for every $n$.

## 8. Open questions

1. Does every orbit of the centered $2/3$ map above $2P/3$ tend to infinity (Conjecture 4.4)? By Theorem 4.2(3), the almost-everywhere form needs only a set of positive measure in $[2P/3,2P)$ whose orbits diverge. Proposition 4.3 proves the weaker statement that every such orbit exceeds $2\cdot3^{12}P$; a proof of it for every bound would already be new.
2. Does almost every orbit of an equal-width map enter the trap (Conjecture 5.5)? Proposition 5.4 suggests the stronger statement that every bounded orbit is eventually trapped; for all orbits it would contain Mahler's problem (Section 7).
3. For which shapes does the phase process satisfy the large-deviation hypotheses of Theorem 4.1? Figure 1 suggests that every centered map of width above about $0.586$ satisfies item (1), and every centered map of width below it satisfies item (2). Corollaries 3.2 and 3.3 are the only cases we can prove.
4. How does $\pi$ depend on the shape? Is it continuous in the width and the center? As a function of the center it is not monotone and appears to have a flat piece (Section 6). If $\pi$ is continuous in the width, the centered family contains a width with $\pi=\log_3 2$ exactly, to which neither item of Theorem 4.1 applies; what do the orbits of such a map do?

## Acknowledgments

This work was prepared with the assistance of the AI tool Claude Opus 5.5 (Anthropic), which helped with the literature search, the derivations and computations, and the drafting of the text. All results, auxiliary and final, were checked by the author, who takes full responsibility for the content of this paper.

## References

[1] M. Inselmann, *Almost all orbits of an analogue of the Collatz map on the reals attain bounded values*, preprint, 2024, [arXiv:2401.17241](https://arxiv.org/abs/2401.17241).

[2] R. Terras, *A stopping time problem on the positive integers*, Acta Arith. **30** (1976), 241–252.

[3] M. Chamberland, *A continuous extension of the $3x+1$ problem to the real line*, Dynam. Contin. Discrete Impuls. Systems **2** (1996), no. 4, 495–509.

[4] P. B. Konstadinidis, *The real $3x+1$ problem*, Acta Arith. **122** (2006), 35–44.

[5] K. Mahler, *An unsolved problem on the powers of $3/2$*, J. Austral. Math. Soc. **8** (1968), 313–321.

[6] L. Flatto, J. C. Lagarias and A. D. Pollington, *On the range of fractional parts $\{\xi(p/q)^n\*$}, Acta Arith. **70** (1995), 125–147.

[7] S. Akiyama, C. Frougny and J. Sakarovitch, *Powers of rationals modulo $1$ and rational base number systems*, Israel J. Math. **168** (2008), 53–91.

[8] O. Vasilyev, *Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph*, preprint, 2026, [arXiv:2611.20344](https://arxiv.org/abs/2611.20344).

[9] A. Dubickas, *Arithmetical properties of powers of algebraic numbers*, Bull. London Math. Soc. **38** (2006), 70–80.

[10] W. Hoeffding, *Probability inequalities for sums of bounded random variables*, J. Amer. Statist. Assoc. **58** (1963), 13–30.

[11] A. Dubickas, *Powers of a rational number modulo $1$ cannot lie in a small interval*, Acta Arith. **137** (2009), 233–239.

[12] A. Dubickas, *On the powers of $3/2$ and other rational numbers*, Math. Nachr. **281** (2008), 951–958.
