# Linear equations with unknowns from a multiplicative group whose solutions lie in a small number of subspaces

Jan-Hendrik EVERTSE

## Abstract.

Let $K$ be a field of characteristic $0$ and let $(K^{*})^{n}$ denote the $n$-fold cartesian product of $K^{*}$, endowed with coordinatewise multiplication. Let $\Gamma$ be a subgroup of $(K^{*})^{n}$ of finite rank. We consider equations (\*) $a_{1}x_{1}+\cdots+a_{n}x_{n}=1$ in ${\bf x}=(x_{1},\ldots,x_{n})\in\Gamma$, where ${\bf a}=(a_{1},\ldots,a_{n})\in(K^{*})^{n}$. Two tuples ${\bf a},{\bf b}\in(K^{*})^{n}$ are called $\Gamma$-equivalent if there is a ${\bf u}\in\Gamma$ such that ${\bf b}={\bf u}\cdot{\bf a}$. Győry and the author [4] showed that for all but finitely many $\Gamma$-equivalence classes of tuples ${\bf a}\in(K^{*})^{n}$, the set of solutions of (\*) is contained in the union of not more than $2^{(n+1)!}$ proper linear subspaces of $K^{n}$. Later, this was improved by the author [3] to $(n!)^{2n+2}$. In the present paper we will show that for all but finitely many $\Gamma$-equivalence classes of tuples of coefficients, the set of non-degenerate solutions of (\*) (i.e., with non-vanishing subsums) is contained in the union of not more than $2^{n}$ proper linear subspaces of $K^{n}$. Further we give an example showing that $2^{n}$ cannot be replaced by a quantity smaller than $n$.\
*2000 Mathematics Subject Classification:* 11D61.\
*Key words and phrases:* Exponential equations, linear equations with unknowns from a multiplicative group.\

## 1. Introduction

Let $K$ be a field of characteristic $0$. Denote by $(K^{*})^{n}$ the $n$-fold direct product of the multiplicative group $K^{*}$. The group operation of $(K^{*})^{n}$ is coordinatewise multiplication, i.e., if ${\bf x}=(x_{1},\ldots,x_{n})$, ${\bf y}=(y_{1},\ldots,y_{n})\in(K^{*})^{n}$, then ${\bf x}\cdot{\bf y}=(x_{1}y_{1},\ldots,x_{n}y_{n})$. A subgroup $\Gamma$ of $(K^{*})^{n}$ is said to be of finite rank if there are ${\bf u}_{1},\ldots,{\bf u}_{r}\in\Gamma$ with the property that for every ${\bf x}\in\Gamma$ there are $z\in{\mathbb{Z}}_{>0}$ and $z_{1},\ldots,z_{r}\in{\mathbb{Z}}$ such that ${\bf x}^{z}={\bf u}_{1}^{z_{1}}\cdots{\bf u}_{r}^{z_{r}}$. The smallest $r$ for which such ${\bf u}_{1},\ldots,{\bf u}_{r}$ exist is called the rank of $\Gamma$; the rank of $\Gamma$ is equal to $0$ if all elements of $\Gamma$ have finite order.

For the moment, let $n=2$. We consider the equation

$$a_{1}x_{1}+a_{2}x_{2}=1\quad\mbox{in ${\bf x}=(x_{1},x_{2})\in\Gamma$,} \tag{1.1}$$

where ${\bf a}=(a_{1},a_{2})\in(K^{*})^{2}$ and where $\Gamma$ is a subgroup of $(K^{*})^{2}$ of finite rank $r$. In 1996, Beukers and Schlickewei [2] showed that (1.1) has at most $2^{8(r+2)}$ solutions.

Two pairs ${\bf a}=(a_{1},a_{2})$, ${\bf b}=(b_{1},b_{2})$ are called $\Gamma$-equivalent if there is an ${\bf u}\in\Gamma$ such that ${\bf b}={\bf u}\cdot{\bf a}$. Clearly, two equations (1.1) with $\Gamma$-equivalent pairs of coefficients ${\bf a}$ have the same number of solutions. In 1988, Győry, Stewart, Tijdeman and the author [5] showed that there is a finite number of $\Gamma$-equivalence classes, such that for all tuples ${\bf a}=(a_{1},a_{2})$ outside the union of these classes, equation (1.1) has at most *two* solutions. (In fact they considered only groups $\Gamma=U_{S}\times U_{S}$ where $U_{S}$ is the group of $S$-units in a number field, but their argument works in precisely the same way for the general case.) The upper bound $2$ is best possible. We mention that this result is ineffective in that the method of proof does not allow to determine the exceptional equivalence classes. Bérczes [1, Lemma 3] calculated the upper bound $2e^{30^{20}(r+2)}$ for the number of exceptional equivalence classes.

Now let $n\geqslant 3$. We deal with equations

$$a_{1}x_{1}+\cdots+a_{n}x_{n}=1\quad\mbox{in ${\bf x}=(x_{1},\ldots,x_{n})\in\Gamma$,} \tag{1.2}$$

where ${\bf a}=(a_{1},\ldots,a_{n})\in(K^{*})^{n}$ and where $\Gamma$ is a subgroup of $(K^{*})^{n}$ of finite rank $r$. A solution ${\bf x}$ of (1.2) is called non-degenerate if

$$\sum_{i\in I}a_{i}x_{i}\not=0\quad\mbox{for each
non-empty subset $I$ of $\{1,\ldots,r\}$.} \tag{1.3}$$

It is easy to show that there are groups $\Gamma$ such that any degenerate solution of (1.2) gives rise to an infinite set of solutions. Schlickewei, Schmidt and the author [6] showed that equation (1.2) has at most $e^{(6n)^{3n}(r+1)}$ non-degenerate solutions. Their proof was based on a version of the quantitative Subspace Theorem, i.e., on the Thue-Siegel-Roth-Schmidt method. Recently, by a very different approach based on a method of Vojta and Faltings, Rémond [8] proved a general quantitative result for subvarieties of tori, which includes as a special case that for $n\geqslant 3$ equation (1.2) has at most $2^{n^{4n^{2}}(r+1)}$ non-degenerate solutions.

Two tuples ${\bf a},{\bf b}\in(K^{*})^{n}$ are called $\Gamma$-equivalent if ${\bf b}={\bf u}\cdot{\bf a}$ for some ${\bf u}\in\Gamma$. Győry, Stewart, Tijdeman and the author [5] showed that for every sufficiently large $r$, there are a subgroup $\Gamma$ of $({\mathbb{Q}}^{*})^{n}$ of rank $r$, and infinitely many $\Gamma$-equivalence classes of tuples ${\bf a}=(a_{1},\ldots,a_{n})\in({\mathbb{Q}}^{*})^{n}$, such that equation (1.2) has at least $e^{2r^{1/2}(\log r)^{-1/2}}$ non-degenerate solutions. This shows that in contrast to the case $n=2$, for $n\geqslant 3$ there is no uniform bound $C$ independent of $\Gamma$ such that for all tuples ${\bf a}$ outside finitely many $\Gamma$-equivalence classes the number of non-degenerate solutions of (1.2) is at most $C$.

It turned out to be more natural to consider the minimal number $m$ such that the set of solutions of (1.2) can be contained in the union of $m$ proper linear subspaces of $K^{n}$. Notice that this minimal number $m$ does not change if ${\bf a}$ is replaced by a $\Gamma$-equivalent tuple. In 1988 Győry and the author [4] showed that if $K$ is a number field and $\Gamma=U_{S}^{n}$, i.e., the $n$-fold direct product of the group of $S$-units in $K$, then there are finitely many $\Gamma$-equivalence classes $C_{1},\ldots,C_{t}$ such that for every tuple ${\bf a}\in(K^{*})^{n}\backslash(C_{1}\cup\cdots\cup C_{t})$ the set of solutions of (1.2) is contained in the union of not more than $2^{(n+1)!}$ proper linear subspaces of $K^{n}$. This was improved by the author [3, Thm. 8] to $(n!)^{2n+2}$. Both the proofs of Győry and the author and that of the author can be extended easily to arbitrary fields $K$ of characteristic $0$ and arbitrary subgroups $\Gamma$ of $(K^{*})^{n}$ of finite rank.

For certain special groups $\Gamma$, Schlickewei and Viola [9, Corollary 2] improved the author’s bound to ${2n+1\choose n}-n^{2}-n-2$. In fact, their result is valid for rank one groups $\Gamma=\{(\alpha_{1}^{z},\ldots,\alpha_{n}^{z}):\,z\in{\mathbb{Z}}\}$, where $\alpha_{1},\ldots,\alpha_{n}$ are non-zero elements of a field $K$ of characteristic $0$ such that neither $\alpha_{1},\ldots,\alpha_{n}$, nor any of the quotients $\alpha_{i}/\alpha_{j}$ $(0\leqslant i<j\leqslant n)$ is a root of unity.

In the present paper we deduce a further improvement for the general equation (1.2).\
Theorem. *Let $K$ be a field of characteristic $0$, let $n\geqslant 3$, and let $\Gamma$ be a subgroup of $(K^{*})^{n}$ of finite rank. Then there are finitely many $\Gamma$-equivalence classes $C_{1},\ldots,C_{t}$ of tuples in $(K^{*})^{n}$, such that for every ${\bf a}=(a_{1},\ldots,a_{n})\in(K^{*})^{n}\backslash(C_{1}\cup\cdots\cup C_{t})$, the set of non-degenerate solutions of*\
(1.2)        $a_{1}x_{1}+\cdots+a_{n}x_{n}=1\quad\mbox{\emph{in} ${\bf x}=(x_{1},\ldots,x_{n})\in\Gamma$}$\
*is contained in the union of not more than $2^{n}$ proper linear subspaces of $K^{n}$.*\
We mention that the set of degenerate solutions of (1.2) is contained in the union of at most $2^{n}-n-2$ proper linear subspaces of $K^{n}$, each defined by a vanishing subsum $\sum_{i\in I}a_{i}x_{i}=0$ where $I$ is a subset of $\{1,\ldots,n\}$ of cardinality $\not=0,1,n$. So for ${\bf a}\not\in C_{1}\cup\cdots\cup C_{t}$, the set of (either degenerate or non-degenerate) solutions of (1.2) is contained in the union of at most $2^{n+1}-n-2$ proper linear subspaces of $K^{n}$.

Our main tool is a qualitative finiteness result due to Laurent [7] for the number of non-degenerate solutions in $\Gamma$ of a system of polynomial equations (or rather for the number of non-degenerate points in $X\cap\Gamma$ where $X$ is an algebraic subvariety of the $n$-dimensional linear torus). Recently, Rémond [8] established for $K=\overline{{\mathbb{Q}}}$ an explicit upper bound for the number of these non-degenerate solutions. Using the latter, it is possible to compute a (very large) explicit upper bound for the number $t$ of exceptional equivalence classes, depending on $n$ and the rank $r$ of $\Gamma$. We have not worked this out.

In Section 2 we recall Laurent’s result. In Section 3 we prove our Theorem. In Section 4 we give an example showing that our bound $2^{n}$ cannot be improved to a quantity smaller than $n$.\

## 2. Polynomial equations

Let as before $K$ be a field of characteristic $0$, let $n\geqslant 2$, and let $f_{1},\ldots,f_{R}\in K[X_{1},\ldots,X_{n}]$ be non-zero polynomials. Further, let $\Gamma$ be a subgroup of $(K^{*})^{n}$ of finite rank. We consider the system of equations

$$f_{i}(x_{1},\ldots,x_{n})=0\quad(i=1,\ldots,R)\quad\mbox{in ${\bf x}=(x_{1},\ldots,x_{n})\in\Gamma$.} \tag{2.1}$$

Let $\lambda$ be an auxiliary variable. A solution ${\bf x}=(x_{1},\ldots,x_{n})$ of system (2.1) is called *degenerate* if there are integers $c_{1},\ldots,c_{n}$ with $\mbox{$\mathrm{gcd}$}(c_{1},\ldots,c_{n})=1$ such that

$$f_{i}(\lambda^{c_{1}}x_{1},\ldots,\lambda^{c_{n}}x_{n})=0\,\,\mbox{identically in $\lambda$ for $i=1,\ldots,R$} \tag{2.2}$$

(meaning that by expanding the expressions, we get linear combinations of different powers of $\lambda$, all of whose coefficients are $0$). Otherwise, the solution ${\bf x}$ is called *non-degenerate.*\
Proposition 2.1. *System (2.1) has only finitely many non-degenerate solutions.*\
Proof. Without loss of generality we may assume that $K$ is algebraically closed. Let $X$ denote the set of points ${\bf x}\in(K^{*})^{n}$ with $f_{i}({\bf x})=0$ for $i=1,\ldots,R$. By a result of Laurent [7, Théorème 2], the set of solutions ${\bf x}\in\Gamma$ of (2.1) is contained in the union of finitely many “families” ${\bf x}H=\{{\bf x}\cdot{\bf y}:\,{\bf y}\in H\}$, where ${\bf x}\in\Gamma$ and where $H$ is an irreducible algebraic subgroup of $(K^{*})^{n}$ such that ${\bf x}H\subset X$. [^1]

Consider a family ${\bf x}H$ with ${\bf x}\in\Gamma$, ${\bf x}H\subset X$, $\dim H>0$. Pick a one-dimensional irreducible algebraic group $H_{0}\subset H$. There are integers $c_{1},\ldots,c_{n}$ with $\mbox{$\mathrm{gcd}$}(c_{1},\ldots,c_{n})\\
=1$ such that $H_{0}=\{(\lambda^{c_{1}},\ldots,\lambda^{c_{n}}):\,\lambda\in K^{*}\}$. Then ${\bf x}H_{0}=\{(x_{0}\lambda^{c_{0}},\ldots,x_{n}\lambda^{c_{n}}):\,\lambda\in K^{*}\}\subset{\bf x}H\subset X$, and the latter implies (2.2). Conversely, if ${\bf x}$ satisfies (2.2) then ${\bf x}H_{0}\subset X$. Therefore, the solutions of (2.1) contained in families ${\bf x}H$ with $\dim H>0$ are precisely the degenerate solutions of (2.1). Each of the remaining families ${\bf x}H$, i.e., with $\dim H=0$ consists of a single solution ${\bf x}$ since $H=\{(1,\ldots,1)\}$. It follows that system (2.1) has at most finitely many non-degenerate solutions.∎\

## 3. Proof of the Theorem

Let again $K$ be a field of characteristic $0$, let $n\geqslant 3$, and let $\Gamma$ a subgroup of $(K^{*})^{n}$ of finite rank. Further, let ${\bf a}=(a_{1},\ldots,a_{n})\in(K^{*})^{n}$. We deal with\
(1.2)        $a_{1}x_{1}+\cdots+a_{n}x_{n}=1\quad\mbox{in ${\bf x}=(x_{1},\ldots,x_{n})\in\Gamma$.}$\
Assume that (1.2) has a non-degenerate solution. By replacing ${\bf a}$ by a $\Gamma$-equivalent tuple we may assume that ${\bf 1}=(1,\ldots,1)$ is a non-degenerate solution of (1.2). This means that

$$\left\{\begin{array}[]{l}a_{1}+\cdots+a_{n}=1,\\
\sum_{i\in I}a_{i}\not=0\,\,\mbox{for each non-empty subset $I$ of $\{1,\ldots,n\}$.}\end{array}\right. \tag{3.1}$$

We will show that there is a finite set of tuples ${\bf a}$ with (3.1) such that for each ${\bf a}\in(K^{*})^{n}$ outside this set, the set of non-degenerate solutions of (1.2) is contained in the union of not more than $2^{n}$ proper linear subspaces of $K^{n}$. This clearly suffices to prove our Theorem.

By the result of Schlickewei, Schmidt and the author or that of Rémond mentioned in Section 1, there is a finite bound $N$ independent of ${\bf a}$ such that equation (1.2) has at most $N$ non-degenerate solutions. (In fact, already Győry and the author [4] proved the existence of such a bound but their method did not allow to compute it explicitly).

For every tuple ${\bf a}$ with (3.1), we make a sequence ${\bf x}_{1}={\bf 1}$, ${\bf x}_{2}=(x_{21},\ldots,x_{2n}),\ldots,$\
${\bf x}_{N}=(x_{N1},\ldots,x_{Nn})$ such that each term ${\bf x}_{i}$ is a non-degenerate solution of (1.2) and such that each non-degenerate solution of (1.2) occurs at least once in the sequence. Then\

$$\mbox{$\mathrm{rank}\,$}\left(\begin{array}[]{cccc}1&\cdots&1&1\\
x_{21}&\cdots&x_{2n}&1\\
\vdots&&\vdots&\vdots\\
\vdots&&\vdots&\vdots\\
x_{N,1}&\cdots&x_{N,n}&1\end{array}\right)\,\leqslant\,n \tag{3.2}$$

since the matrix has $n+1$ linearly dependent columns. Relation (3.2) means that the determinants of all $(n+1)\times(n+1)$-submatrices of the matrix on the left-hand side are $0$. Thus, we may view (3.2) as a system of polynomial equations of the shape (2.1), to be solved in $({\bf x}_{2},\ldots,{\bf x}_{N})\in\Gamma^{N-1}$. It is important to notice that this system is independent of ${\bf a}$.

The tuples ${\bf a}$ with (3.1) are now divided into three classes:

*Class I* consists of those tuples ${\bf a}$ such that $\mbox{$\mathrm{rank}\,$}\{{\bf 1},{\bf x}_{2},\ldots,,{\bf x}_{N}\}=n$ and such that $({\bf x}_{2},\ldots,{\bf x}_{N})$ is a non-degenerate solution in $\Gamma^{N-1}$ of system (3.2).

*Class II* consists of those tuples ${\bf a}$ such that $\mbox{$\mathrm{rank}\,$}\{{\bf 1},{\bf x}_{2},\ldots,,{\bf x}_{N}\}<n$.

*Class III* consists of those tuples ${\bf a}$ such that $({\bf x}_{2},\ldots,{\bf x}_{N})$ is a degenerate solution in $\Gamma^{N-1}$ of system (3.2).

First let ${\bf a}$ be a tuple of Class I. By Proposition 2.1, $({\bf x}_{2},\ldots,{\bf x}_{N})$ belongs to a finite set which is independent of ${\bf a}$. Now ${\bf a}=(a_{1},\ldots,a_{n})$ is a solution of the system of linear equations $a_{1}+\cdots+a_{n}=1$, $x_{i1}a_{1}+\cdots+x_{in}a_{n}=1$ $(i=2,\ldots,N)$. Since by assumption, $\mbox{$\mathrm{rank}\,$}\{{\bf 1},{\bf x}_{2},\ldots,{\bf x}_{N}\}=n$, the tuple ${\bf a}$ is uniquely determined by ${\bf x}_{2},\ldots,{\bf x}_{N}$. So Class I is finite.

For tuples ${\bf a}$ from Class II, all non-degenerate solutions of (1.2) lie in a single proper subspace of $K^{n}$.

Now let ${\bf a}$ be from Class III. In view of (2.2) this means that there are integers $c_{ij}$ ($i=2,\ldots,N$, $j=1,\ldots,n$), with $\mbox{$\mathrm{gcd}$}(c_{ij}:\,i=2,\ldots,N,\,j=1,\ldots,n)=1$, such that\

$$\mbox{$\mathrm{rank}\,$}\left(\begin{array}[]{cccc}1&\cdots&1&1\\
\lambda^{c_{21}}x_{21}&\cdots&\lambda^{c_{2n}}x_{2n}&1\\
\vdots&&\vdots&\vdots\\
\vdots&&\vdots&\vdots\\
\lambda^{c_{N,1}}x_{N,1}&\cdots&\lambda^{c_{N,n}}x_{N,n}&1\end{array}\right)\,\leqslant\,n$$

identically in $\lambda$, meaning that the determinants of the $(n+1)\times(n+1)$-submatrices of the left-hand side are identically zero in $\lambda$.

This implies that there are rational functions $b_{j}(\lambda)\in K(\lambda)$ $(j=0,\ldots,n)$, not all equal to $0$, such that

$$\sum_{j=1}^{n}b_{j}(\lambda)=b_{0}(\lambda),\quad\sum_{j=1}^{n}b_{j}(\lambda)\lambda^{c_{ij}}x_{ij}=b_{0}(\lambda)\,\,\,(i=2,\ldots,N)\,. \tag{3.3}$$

By clearing denominators, we may assume that $b_{0}(\lambda),\ldots,b_{n}(\lambda)$ are polynomials in $K[\lambda]$ without a common zero.

We substitute $\lambda=-1$. Put $b_{j}:=b_{j}(-1)$ $(j=0,\ldots,n)$ and $\varepsilon_{ij}:=(-1)^{c_{ij}}$ ($i=2,\ldots,N$, $j=1,\ldots,n$). Then $(b_{0},\ldots,b_{n})\not=(0,\ldots,0)$, and the numbers $\varepsilon_{ij}$ are not all equal to $1$ since the integers $c_{ij}$ are not all even. Further, by (3.3) we have

$$\left\{\begin{array}[]{l}b_{1}+\cdots+b_{n}=b_{0}\,,\\
b_{1}\varepsilon_{i1}x_{i1}+\cdots+b_{n}\varepsilon_{in}x_{in}=b_{0}\quad\mbox{for $i=2,\ldots,N$.}\end{array}\right. \tag{3.4}$$

We claim that for each tuple $(\varepsilon_{1},\ldots,\varepsilon_{n})\in\{-1,1\}^{n}$, the tuple $(b_{1}\varepsilon_{1},\ldots,b_{n}\varepsilon_{n},b_{0})$ is not proportional to $(a_{1},\ldots,a_{n},1)$. Assuming this to be true, it follows from (3.4) that the set of non-degenerate solutions of (1.2) is contained in the union of at most $2^{n}$ proper linear subspaces of $K^{n}$, each given by

$$b_{0}\big(\sum_{j=1}^{n}a_{j}x_{j}\big)-\sum_{j=1}^{n}b_{j}\varepsilon_{j}x_{j}=0$$

for certain $\varepsilon_{j}\in\{-1,1\}$ ($j=1,\ldots,n$).

We prove our claim. First suppose that the tuple $(b_{1},\ldots,b_{n},b_{0})$ is proportional to $(a_{1},\ldots,a_{n},1)$. There are $i\in\{2,\ldots,N\}$, $j\in\{1,\ldots,n\}$ such that $\varepsilon_{ij}=-1$. Now ${\bf x}_{i}$ satisfies both $\sum_{j=1}^{n}a_{j}x_{ij}=1$ (since it is a solution of (1.2)) and $\sum_{j=1}^{n}a_{j}\varepsilon_{ij}x_{ij}=1$ (by (3.4)). But then by subtracting we obtain $\sum_{j\in J}a_{j}x_{ij}=0$, where $J$ is the set of indices $j$ with $\varepsilon_{ij}=-1$. This is impossible since ${\bf x}_{i}$ is a non-degenerate solution of (1.2).

Now suppose that $(b_{1}\varepsilon_{1},\ldots,b_{n}\varepsilon_{n},b_{0})$ is proportional to $(a_{1},\ldots,a_{n},1)$ for certain $\varepsilon_{j}\in\{-1,1\}$, not all equal to $1$. Then by (3.1) and (3.4) we have $\sum_{j=1}^{n}a_{j}=1$, $\sum_{j=1}^{n}a_{j}\varepsilon_{j}=1$. Again by subtracting, we obtain $\sum_{j\in J}a_{j}=0$ where $J$ is the set of indices $j$ with $\varepsilon_{j}=-1$ and this is contradictory to (3.1). This proves our claim.

Summarizing, we have proved that Class I is finite, that for every ${\bf a}$ in Class II, all solutions of (1.2) lie in a single proper linear subspace of $K^{n}$, and that for every ${\bf a}$ in Class III, the solutions of (1.2) lie in the union of $2^{n}$ proper linear subspaces of $K^{n}$. Our Theorem follows.∎\

## 4. Equations whose solutions lie in many subspaces

We give an example of a group $\Gamma$ with the property that there are infinitely many $\Gamma$-equivalence classes of tuples ${\bf a}=(a_{1},\ldots,a_{n})\in(K^{*})^{n}$ such that the set of non-degenerate solutions of (1.2) cannot be covered by fewer than $n$ proper linear subspaces of $K^{n}$.

Let $K$ be a field of characteristic $0$, let $n\geqslant 2$, and let $\Gamma_{1}$ be an infinite subgroup of $K^{*}$ of finite rank. Take $\Gamma:=\Gamma_{1}^{n}=\{{\bf x}=(x_{1},\ldots,x_{n}):x_{i}\in\Gamma_{1}$ for $i=1,\ldots,n\}$. Then $\Gamma$ is a subgroup of $(K^{*})^{n}$ of finite rank.

Pick ${\bf u}=(u_{1},\ldots,u_{n})\in\Gamma$ with $b:=u_{1}+\cdots+u_{n}\not=0$ and with $\sum_{i\in I}u_{i}\not=0$ for each non-empty subset $I$ of $\{1,\ldots,n\}$. Let $S_{n}$ denote the group of permutations of $\{1,\ldots,n\}$. For $\sigma\in S_{n}$ write ${\bf u}_{\sigma}:=(u_{\sigma(1)},\ldots,u_{\sigma(n)})$. Then ${\bf u}_{\sigma}$ ($\sigma\in S_{n}$) are non-degenerate solutions of

$$b^{-1}x_{1}+\cdots+b^{-1}x_{n}=1\quad\mbox{in ${\bf x}\in\Gamma$.} \tag{4.1}$$

For $i=1,\ldots,n$, the points ${\bf u}_{\sigma}$ with $\sigma(n)=i$ lie in the subspace given by

$$u_{i}(x_{1}+\cdots+x_{n-1})-(b-u_{i})x_{n}=0.$$

Therefore, for fixed ${\bf u}$, the set $\{{\bf u}_{\sigma}:\sigma\in S_{n}\}$ can be covered by $n$ subspaces. We show that for “sufficiently general” ${\bf u}$, this set cannot be covered by fewer than $n$ subspaces.

We need some auxiliary results.\
Lemma 4.1. *Let $n\geqslant 2$ and let $S$ be a subset of $S_{n}$ of cardinality $>(n-1)!$. Then there are $\sigma_{1},\ldots,\sigma_{n}\in S$ such that the polynomial*

$$F_{\sigma_{1},\ldots,\sigma_{n}}(X_{1},\ldots,X_{n}):=\left|\begin{array}[]{ccc}X_{\sigma_{1}(1)}&\cdots&X_{\sigma_{1}(n)}\\
X_{\sigma_{2}(1)}&\cdots&X_{\sigma_{2}(n)}\\
\vdots&&\vdots\\
X_{\sigma_{n}(1)}&\cdots&X_{\sigma_{n}(n)}\end{array}\right| \tag{4.2}$$

*is not identically zero.*\
Proof. We proceed by induction on $n$. For $n=2$ the lemma is trivial. Assume that $n\geqslant 3$.

First assume there are $i,j\in\{1,\ldots,n\}$ such that the set $S_{ij}=\{\sigma\in S:\,\sigma(i)=j\}$ has cardinality $>(n-2)!$. Then after a suitable permutation of the columns of the determinant of (4.2) and a permutation of the variables $X_{1},\ldots,X_{n}$, we obtain that $S_{nn}$ has cardinality $>(n-2)!$. The elements of $S_{nn}$ permute $1,\ldots,n-1$. Therefore, by the induction hypothesis, there are $\sigma_{1},\ldots,\sigma_{n-1}\in S_{nn}$ such that the polynomial

$$G(X_{1},\ldots,X_{n-1}):=\,\left|\begin{array}[]{ccc}X_{\sigma_{1}(1)}&\cdots&X_{\sigma_{1}(n-1)}\\
\vdots&&\vdots\\
X_{\sigma_{n-1}(1)}&\cdots&X_{\sigma_{n-1}(n-1)}\end{array}\right|$$

is not identically zero. Since $S_{nn}$ has cardinality $\leqslant(n-1)!$, there is a $\sigma_{n}\in S$ with $\sigma_{n}(n)=k\not=n$. Therefore,

$$F_{\sigma_{1},\ldots,\sigma_{n}}(X_{1},\ldots,X_{n-1},0)=\pm X_{k}\cdot G(X_{1},\ldots,X_{n-1})\not=0.$$

So in particular, $F_{\sigma_{1},\ldots,\sigma_{n}}$ is not identically zero.

Now suppose that for each pair $i,j\in\{1,\ldots,n\}$ the set $S_{ij}$ has cardinality $\leqslant(n-2)!$. Together with our assumption that $S$ has cardinality $>(n-1)!$, this implies that $S_{ij}\not=\emptyset$ for $i,j\in\{1,\ldots,n\}$. Thus, we may pick $\sigma_{1}\in S$ with $\sigma_{1}(1)=1$, $\sigma_{2}\in S$ with $\sigma_{2}(2)=1$$,\ldots,\sigma_{n}\in S$ with $\sigma_{n}(n)=1$. Then $F_{\sigma_{1},\ldots,\sigma_{n}}(1,0,\ldots,0)=1$, hence $F_{\sigma_{1},\ldots,\sigma_{n}}$ is not identically zero.∎\

Let $T$ denote the collection of tuples $(\sigma_{1},\ldots,\sigma_{n})$ in $S_{n}$ for which $F_{\sigma_{1},\ldots,\sigma_{n}}$ is not identically $0$. Let $B$ be the set of numbers of the shape $u_{1}+\cdots+u_{n}$ where ${\bf u}=(u_{1},\ldots,u_{n})$ runs through all tuples in $\Gamma=\Gamma_{1}^{n}$ with

$$\left\{\begin{array}[]{l}\displaystyle{\sum_{i\in I}u_{i}\not=0\quad\mbox{for each $I\subseteq\{1,\ldots,n\}$ with $I\not=\emptyset$;}}\\
\displaystyle{F_{\sigma_{1},\ldots,\sigma_{n}}(u_{1},\ldots,u_{n})\not=0\quad\mbox{for each $(\sigma_{1},\ldots,\sigma_{n})\in T$.}}\end{array}\right. \tag{4.3}$$

In particular (taking $I=\{1,\ldots,n\}$), each $b\in B$ is non-zero.

Two numbers $b_{1},b_{2}\in K^{*}$ are called $\Gamma_{1}$-equivalent if $b_{1}/b_{2}\in\Gamma_{1}$.\
Lemma 4.2. *The set $B$ is not contained in the union of finitely many $\Gamma_{1}$-equivalence classes.*\
Proof. First suppose that $B\not=\emptyset$. Assume that $B$ is contained in the union of finitely many $\Gamma_{1}$-equivalence classes. Let $b_{1},\ldots,b_{t}$ be representatives for these classes. Then for every ${\bf u}=(u_{1},\ldots,u_{n})\in\Gamma$ with (4.3) there are $b_{i}\in\{b_{1},\ldots,b_{t}\}$ and $u\in\Gamma_{1}$ such that

$$u_{1}+\cdots+u_{n}=b_{i}u.$$

Hence for given $b_{i}$, $(u_{1}/u,\ldots,u_{n}/u)$ is a non-degenerate solution of

$$x_{1}+\cdots+x_{n}=b_{i}\quad\mbox{in ${\bf x}=(x_{1},\ldots,x_{n})\in\Gamma$.}$$

Each such equation has only finitely many non-degenerate solutions. Therefore, for each $b_{i}$ there are only finitely many possibilities for $(u_{1}/u,\ldots,u_{n}/u)$, hence only finitely many possibilities for $u_{1}/u_{2}$. So if $(u_{1},\ldots,u_{n})$ runs through all tuples in $\Gamma$ with (4.3), then $u_{1}/u_{2}$ runs through a finite set, $U$, say.

Now let $F$ be the product of the polynomials $F_{\sigma_{1},\ldots,\sigma_{n}}$ $((\sigma_{1},\ldots,\sigma_{n})\in T)$,\
$\sum_{i\in I}X_{i}$ $(I\subseteq\{1,\ldots,n\},\,I\not=\emptyset)$ and $X_{1}-uX_{2}$ $(u\in U)$. Then $F(u_{1},\ldots,u_{n})=0$ for every $u_{1},\ldots,u_{n}\in\Gamma_{1}$. But since $\Gamma_{1}$ is infinite, this implies that $F$ is identically zero. Thus, if we assume that $B\not=\emptyset$ and that Lemma 4.2 is false we obtain a contradiction. The assumption $B=\emptyset$ leads to a contradiction in a similar manner, taking for $F$ the product of the polynomials $F_{\sigma_{1},\ldots,\sigma_{n}}$ $((\sigma_{1},\ldots,\sigma_{n})\in T)$, $\sum_{i\in I}X_{i}$ $(I\subseteq\{1,\ldots,n\},\,I\not=\emptyset)$.∎\

Lemma 4.2 implies that the collection of tuples $(b^{-1},\ldots,b^{-1})$ ($n$ times) with $b\in B$ is not contained in the union of finitely many $\Gamma$-equivalence classes. We show that for every $b\in B$, the set of non-degenerate solutions of (4.1) cannot be covered by fewer than $n$ proper linear subspaces of $K^{n}$.

Choose $b\in B$, and choose ${\bf u}=(u_{1},\ldots,u_{n})\in\Gamma$ with $u_{1}+\cdots+u_{n}=b$ and with (4.3). Then each vector ${\bf u}_{\sigma}$ $(\sigma\in S_{n})$ is a non-degenerate solution of (4.1).

We claim that a proper linear subspace of $K^{n}$ cannot contain more than $(n-1)!$ vectors ${\bf u}_{\sigma}$ ($\sigma\in S_{n}$). For suppose some subspace $L$ of $K^{n}$ contains more than $(n-1)!$ vectors ${\bf u}_{\sigma}$. Then by Lemma 4.1, there are $\sigma_{1},\ldots,\sigma_{n}\in S_{n}$ such that ${\bf u}_{\sigma_{i}}\in L$ for $i=1,\ldots,n$ and such that $F_{\sigma_{1},\ldots,\sigma_{n}}$ is not identically $0$. But since ${\bf u}$ satisfies (4.3), we have $F_{\sigma_{1},\ldots,\sigma_{n}}({\bf u})\not=0$. Therefore, the vectors ${\bf u}_{\sigma_{1}},\ldots,{\bf u}_{\sigma_{n}}$ are linearly independent. Hence $L=K^{n}$.

Our claim shows that at least $n$ proper linear subspaces of $K^{n}$ are needed to cover the set ${\bf u}_{\sigma}$ $(\sigma\in S_{n})$. Therefore, the set of non-degenerate solutions of (4.1) cannot lie in the union of fewer than $n$ proper subspaces.\

## References

- [1]  A. Bérczes, *On the number of solutions of norm form equations*, Period. Math. Hungar. 43 (2001), 165-176.
- [2]  F. Beukers, H.P. Schlickewei, *The equation $x+y=1$ in finitely generated groups*, Acta Arith. 78 (1996), 189-199.
- [3] J.-H. Evertse, *Decomposable form equations with a small linear scattering*, J. reine angew. Math. 432 (1992), 177–217.
- [4] J.-H. Evertse, K. Győry, *On the numbers of solutions of weighted unit equations*, Compos. Math. 66 (1988), 329–354.
- [5] J.-H. Evertse, K. Győry, C.L. Stewart, R. Tijdeman, *$S$-unit equations in two unknowns*, Invent. Math. 92 (1988), 461–477.
- [6] J.-H. Evertse, H.P. Schlickewei, W.M. Schmidt, *Linear equations in variables which lie in a multiplicative group*, Ann. Math. 155 (2002), 807-836.
- [7]  M. Laurent, *Équations diophantiennes exponentielles*, Invent. Math. 78 (1984), 299–327.
- [8]  G. Rémond, *Sur les sous-variétés des tores*, Compos. Math. 134 (2002), 337-366.
- [9] H.P. Schlickewei, C. Viola, *Generalized Vandermonde determinants*, Acta Arith. 95 (2000), 123-137.

[^1]: For $K=\overline{{\mathbb{Q}}}$, Rémond [8, Thm. 1] showed that the set of solutions of (2.1) is contained in the union of at most $(nd)^{n^{3}m^{3m^{2}}(r+1)}$ families ${\bf x}H$, where $r$ is the rank of $\Gamma$, $X$ has dimension $m$, and where each polynomial $f_{i}$ has total degree $\leqslant d$. Probably his result can be extended to arbitrary fields $K$ of characteristic $0$ by means of a specialization argument.
