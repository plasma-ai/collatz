depth $k$ (under iteration of $T^{-1}$) as $a$ varies were computed for $k\leq 30$ in Applegate and Lagarias (1995a). These data appear to have a much narrower spread around the mean value $\left(\frac{4}{3}\right)^k$ of leaves in a $3x+1$ tree of depth $k$ than is predicted by (repeated draws from) the branching process models of Lagarias and Weiss (1992). Rigorous asymptotic results are given for the branching process models.

The paper also derives formulas for the expected number of leaves in a $3x+1$ tree of depth $k$ whose root node is $a$ $(\bmod 3^\ell)$. A 3-adic limit is proved to exist almost every-  
where as $k\to\infty$, the expected number of leaves being $W_\infty(\alpha)\left(\frac{4}{3}\right)^k$ where the function $W_\infty:\mathbb{Z}_3^\times\to\mathbb{R}$ almost everywhere satisfies the 3-adic functional equation

$$W_\infty(\alpha)=\frac{3}{4}\left(W_\infty(2\alpha)+\psi(\alpha\bmod 9)W_\infty\left(\frac{2\alpha-1}{3}\right)\right),\tag{*}$$

in which $\psi(\alpha)=1$ if $\alpha\equiv 2$ or $8(\bmod 9)$ and is 0 otherwise. (Here $\mathbb{Z}_3^*=\{\alpha\in\mathbb{Z}_3:\alpha\not\equiv 0(\bmod 3)\}$). It is conjectured that $W_\infty$ is continuous and everywhere nonzero. It is an open problem to characterize solutions of the functional equation $(*)$.

9. Jacques Arsac (1986), *Algorithmes pour vérifier la conjecture de Syracuse*, C. R. Acad. Sci. Paris 303,Serie I, no. 4, (1986), 155–159. [Also: RAIRO, Inf. Théor. Appl. 21 (1987), 3–9.] (MR 87m:11128).

This paper studies the computational complexity of algorithms to compute stopping times of $3x+1$ function on all integers below a given bound $x$.

10. Charles Ashbacher (1992), *Further Investigations of the Wondrous Numbers*, J. Recre-  
ational Math. 24 (1992), 1–15.

This paper numerically studies the “MU” functions $F_D(x)$ of Wiggin (1988) on $x\in\mathbb{Z}^+$ for $2\leq D\leq 12$. It finds no exceptions for Wiggin’s conjecture that all cycles of $F_D$ on $\mathbb{Z}^+$ contain an integer smaller than $D$, for $x<1.4\times 10^7$. It tabulates integers in this range that have a large stopping time, and observes various patterns. These are easily ex-  
plained by observing that, for $n\not\equiv 0(\bmod D)$, $F_D^{(2)}(n)=\frac{n(D+1)-R}{D}$ if $n\equiv R(\bmod D)$, $-1\leq R\leq D-2$, hence, for most $n$, $F_D^{(2)}(n)>n$, although $F_D$ decreases iterates on the average.

11. Arthur Oliver Lonsdale Atkin (1966), *Comment on Problem $63-13^*$*, SIAM Review 8 (1966), 234–236.

This comment gives more information of the problem of Klamkin (1963) concerning iteration of the original Collatz function, which is a permutation of the positive integers. Adding to the comment of Shanks (1965), he notes there is a method which in principle can determine all the cycles of a given period $p$ of this map. This method determines upper and lower bounds on the integers that can appear in such a cycle. By computer calculation he shows that aside from the known cycles of periods 1, 2, 5 and 12 on the nonnegative integers, there are no other cycles of period less than 200.

He gives an example casting some doubt on the heuristic of Shanks (1965) concerning the possible lengths of periods. He shows that for the related permutation $f(3n)=4n+3, f(3n+1)=2n, f(3n+2)=4n+1$, which should obey a similar heuristic, that