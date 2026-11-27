---
name: theory/g1_tower/L3208_paid_maximal_odd_content/_proof
desc: "Author-recorded proof of two guarded frontier directions attain maximal odd content at an explicit height price, also within each dyadic stratum."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:30:00Z
---

# theory/g1_tower/L3208_paid_maximal_odd_content/_proof

***

Take the chart $V$ constructed in L3206 and put $X=B_HV$. For every
$t$ coprime to three, $z_t=X(3,t)$ is primitive, odd-slope, on the
frontier, and satisfies $3\mid a,3\nmid b$. Its cost is at most
$(15+8|t|)\sigma_2$. Write
$A=\operatorname{adj}(J)Xe_1$, $B=\operatorname{adj}(J)Xe_2$.
The Cramer numerator pair is $3A+tB$.

For each prime $p\ge5$ dividing $k$, $J$ has rank one modulo $p$:
its entries have gcd one, and its determinant vanishes. Hence its adjugate
is a nonzero rank-one matrix, while $X$ is invertible modulo $p$.
If $B$ is zero there, $A$ is nonzero and no $t$ is bad; otherwise at
most one class of $t$ makes both numerators zero. Avoid that class.

Modulo three, the second column of $X$ is $(0,\text{unit})$. Thus $B$
is zero exactly when both slopes of $J$ are divisible by three. In that
case every admissible direction loses at least one factor three in L3207's
formula. Here $A\not\equiv0\pmod3$; at least one of $t=1,2$ makes
$A+t(B/3)$ nonzero modulo three, attaining exactly the unavoidable loss.
If $B$ is nonzero, every $t$ coprime to three avoids a common factor
three in $3A+tB$. This proves the upper bound and a method to attain it.

Fix a good class $t_0\in\{1,2\}$ modulo three and put $t=t_0+3u$.
Each of the $\omega$ primes excludes at most one class of $u$. In an
interval of $T$ consecutive integers, inclusion-exclusion and CRT give
at least

$$T\prod_{p\mid k,\ p\ge5}(1-1/p)-2^\omega
\ge T(4/5)^\omega-2^\omega$$

admissible values. Take $T=2\,3^\omega+1$; the lower bound is at least
two. Their positive $t$ values are at most $6\,3^\omega+2$. They
give independent directions, because $\det((3,t_1),(3,t_2))\ne0$.
The cost bound follows from $15+8t$. It is $k^{o(1)}$, since $k$ is
at least the product of $\omega$ distinct primes and hence at least
$\omega!$. This is not claimed to be subpolynomial in the cut index.

For a specified variable dyadic stratum let $u_0=(\rho_I-\rho)/Q$.
Write the columns of $V$ as $v_1,v_2$, and set
$A_2=u_0v_{1,1}+v_{1,2}$, $B_2=u_0v_{2,1}+v_{2,2}$.
Then $B_2$ is odd and

$$\frac{a\rho_I+b}{Q}=3A_2+B_2t.$$

For $j=0$ impose zero modulo $2^K$; for $j>0$ impose $2^{K-j}$
modulo $2^{K-j+1}$. Each imposes one class modulo the stated $2^b$.
CRT combines it with the good mod-three class. In the progression of
step $3\,2^b$, each prime $p\ge5$ still excludes at most one class
of the parameter. The same count gives two positive $t$ values no
greater than $3\,2^b(2\,3^\omega+1)$, proving the bound. Fixed-stratum
cases need no extra dyadic restriction.

There is no constant substitute based only on an arbitrary norm, image
index and guards. Fix $Q=2,\rho=1$ and source norm $g(w)=\|w\|_1$,
so $\sigma_2=2$. For any $B_0$, list all primitive guarded odd-first
$w=(a,b)$ of cost at most $B_0$, up to sign. Give each a distinct prime
$p_w\ge5$ not dividing $a$, and choose $A$ by CRT so
$Aa+2b-a\equiv0\pmod{p_w}$. With $K_0=\prod p_w$ take image
columns $(1,-A),(0,K_0)$. A physical target $z=(a,2b-a)$ then has

$$L(z)=K_0/\gcd(K_0,Az_1+z_2).$$

Every listed direction misses maximal odd content $K_0$. The theorem
still supplies such content, but every attaining direction costs more than
$B_0$. This abstract counterexample is not asserted to be a carry image
with its induced coefficient norm; additional carry structure could improve
the price. It refutes no H1 or L527 statement.
