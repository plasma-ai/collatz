**Stochastic Models for the $3x+1$ and $5x+1$ Problems**

*Alex V. Kontorovich* $^{*}$

Department of Mathematics

Brown University

Providence, RI

alexk@math.brown.edu

*Jeffrey C. Lagarias* $^{\dagger}$

Department of Mathematics

University of Michigan

Ann Arbor, MI 48109-1109

lagarias@umich.edu

(October 7, 2009)

*Abstract*

This paper discusses stochastic models for predicting the long-time behavior of the trajectories of orbits of the $3x+1$ problem and, for comparison, the $5x+1$ problem. The stochastic models are rigorously analyzable, and yield heuristic predictions (conjectures) for the behavior of $3x+1$ orbits and $5x+1$ orbits.

**1. Introduction**

The $3x+1$ problem concerns the following operation on integers: if an integer is odd “multiply by three and add one,” while if it is even “divide by two.” This operation is given by the *Collatz function*

$$
C(n)=\left\{
\begin{array}{cl}
3n+1 & \text{if } n\equiv 1\pmod{2},\\[4pt]
\dfrac{n}{2} & \text{if } n\equiv 0\pmod{2}.
\end{array}
\right.
\tag{1.1}
$$

The $3x+1$ problem concerns what happens if one iterates this operation starting from a given positive integer $n$. The unsolved $3x+1$ *Problem* or *Collatz problem* is to prove (or disprove) that such iterations always eventually reach the number $1$ (and therefter cycle, taking values $1,4,2,1$). This problem goes under many other names, including: *Syracuse Problem*, *Hasse’s Algorithm*, *Kakutani’s Problem* and *Ulam’s Problem*.

---

$^{*}$ AVK received support from an NSF Postdoc, grant DMS 0802998.  
$^{\dagger}$ JCL received support from NSF Grants DMS-0500555 and DMS-0801029.