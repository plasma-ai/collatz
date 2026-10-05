We begin by stating Vojta’s conjecture (i.e., the “Main Conjecture” from [42, Conj. 3.4.3]; see also [5, Conj. 15.6]). We will have nothing to say about the more difficult “General Conjecture” of Vojta for algebraic points [5, Conj. 25.1].

**Conjecture 1.12** (Vojta’s Main Conjecture) *Let $X$ be a nonsingular complete variety with canonical divisor $K$. Let $D$ be a normal crossings divisor on $X$, and let $A$ be a big divisor on $X$. Let $k$ be a number field over which $X$ and $D$ are both defined, and let $S$ be a finite set of places of $k$. Let $\epsilon > 0$. Then there exists a proper Zariski closed subset $Z$ of $X$ such that*

$$
m_{D,S}(P) + h_K(P) \leq \epsilon h_A(P) + O(1)
$$

*for all points $P \in X(k)\setminus Z$.*

We will also find it useful to formulate a version of Vojta’s conjecture for nonsingular varieties $V$ (not necessarily complete). More precisely, we consider $V$ embedded in a nonsingular complete variety $X$ such that $D_0 = X\setminus V$ is a normal crossings divisor (with both $X$ and $D$ defined over some number field). In this case, we call $(X,V)$ an *admissible pair*. Note that by a theorem of Nagata, every variety can be embedded as an open subvariety of a complete variety, and then using Hironaka’s theorem on resolution of singularities (we always assume characteristic 0), it follows that for any such nonsingular variety $V$ we can always find a nonsingular complete variety $X$ such that $X\setminus V$ is a normal crossings divisor. The variety $X$ is, of course, not unique (except when $V$ is a curve).

If $(X,V)$ is an admissible pair and $D_0 = X\setminus V$, then we define $K_{(X,V)} = K_X + D_0$. We will say that $D$ is a normal crossings divisor on $(X,V)$ if $D$ is an effective divisor on $X$ such that $D + D_0$ is a normal crossings divisor on $X$. With this terminology, we state the following version of Vojta’s conjecture for the pair $(X,V)$, where $h_{K_X}$ is replaced by $h_{K_{(X,V)}}$ and the inequality holds for a set of integral points on $V$ (equivalently, a set of $D_0$-integral points) instead of the full set of all rational points:

**Conjecture 1.13** *Let $(X,V)$ be an admissible pair and let $D$ be a normal crossings divisor on $(X,V)$. Let $A$ be a big divisor on $X$. Let $k$ be a number field over which $X$, $V$, and $D$ are all defined and let $S$ be a finite set of places of $k$ containing the archimedean places. Let $\epsilon > 0$. Then there exists a proper Zariski closed subset $Z$ of $X$ such that for any set $R$ of $S$-integral points on $V$ we have*

$$
m_{D,S}(P) + h_{K_{(X,V)}}(P) \leq \epsilon h_A(P) + O(1)
$$

*for all points $P \in R\setminus Z$.*