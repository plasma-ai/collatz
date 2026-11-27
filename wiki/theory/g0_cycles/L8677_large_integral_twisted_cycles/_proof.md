---
name: theory/g0_cycles/L8677_large_integral_twisted_cycles/_proof
desc: "Primitive positive rational unit cycles with integral oriented differences and variable separations have unbounded minimum."
created: 2026-10-28T11:35:00Z
updated: 2026-10-28T11:35:00Z
---

# theory/g0_cycles/L8677_large_integral_twisted_cycles/_proof

An oriented pair is $(X,Y)$ with $Y=2^tX-z$. A label-preserving
edge to separation $t'$ has

$$z'=(3z+2^t-1)/2^b,\qquad (e_X,e_Y)=(b+t'-t,b).$$

A label-exchanging edge has

$$z'=-(3z+2^t-1)/2^b,\qquad (e_X,e_Y)=(b-t,b+t').$$

Here $b=v_2(3z+2^t-1)$ and all physical exponents must be positive.
These are identities of the two original unit rows, not freely
selected matchings. At $A=(1,-1)$ there is the loop $L$ with
$b=1$ and physical exponents $(1,1)$. The return $R_A$ is

| edge | $b$ | exchange | $(e_X,e_Y)$ |
|---|---:|---|---|
| $(1,-1)\to(4,-1)$ | 1 | no | $(4,1)$ |
| $(4,-1)\to(3,3)$ | 2 | no | $(1,2)$ |
| $(3,3)\to(1,-1)$ | 4 | yes | $(1,5)$ |

Its actual scalar maps are
$L(X)=(3X+1)/2$ and $R_A(X)=(27X+25)/128$.
An odd list of $r$ returns, with $a_j$ loops before each, has half
length $k=3r+\sum a_j$ and half exponent sum $B=k+4r$.
Following one physical label for two traversals gives a positive-word
unit cycle of length $2k$ and sum $2B$, whenever $2^B>3^k$.
The return relation $Y=2X+1$ at the cut ensures that the two traversals
are the same connected physical matching. The retained evidence
constructs the word and checks all its rows and paired values directly.

To obtain an unbounded family put $r=3^n$ and choose $k$ to be the
largest odd integer not divisible by three below
$\theta r$, where $\theta=4/\log_2(3/2)$. For sufficiently large
$n$, $6r<k<7r$ and $0<\theta r-k<6$. Also
$\gcd(k,r)=1$ and $\gcd(k,k+4r)=1$.
Take balanced floor increments

$$a_j=\left\lfloor\frac{(j+1)(k-3r)}r\right\rfloor
       -\left\lfloor\frac{j(k-3r)}r\right\rfloor\in\{3,4\}.$$

The macro map $R_A L^{a}$ has positive coefficients

$$\rho_a=\frac{3^{a+3}}{2^{a+7}},\qquad
\delta_a=\frac{3^{a+3}-2^{a+1}}{2^{a+7}}\ge\frac{713}{1024}.$$

Write $\Lambda=B\log2-k\log3$. Then
$0<\Lambda<6\log(3/2)$ and $\prod_j\rho_{a_j}=e^{-\Lambda}<1$.
Every cyclic partial sum of the balanced increments differs from its
mean by less than one. Every partial product of at most $r$ consecutive
macro slopes is therefore greater than
$(2/3)e^{-\Lambda}>(2/3)^7$. The affine fixed-point formula is a
sum of $r$ positive intercepts multiplied by such partial products,
divided by $1-e^{-\Lambda}<1$. Each anchor consequently exceeds
$r(713/1024)(2/3)^7$.

Inside a block, loops increase the positive anchor, the first $R_A$
step is at least $3/16$ of it, and the next step increases that value.
The other actual sheet has $Y=2^tX-z$: at $(4,-1)$ it is larger;
at $(3,3)$ its value is $8X-3> X$ because the preceding first two
steps give $X>1/2$. The final smaller value is the next anchor.
Thus every original vertex is at least $3/16$ of an anchor and

$$\min_i x_i\ge\frac{713r}{93312}\longrightarrow\infty.$$

Since $\gcd(2k,2B)=2$, a nonprimitive word could only repeat twice.
That would force $x_k=x_0$, contrary to $x_k=2x_0+1$ at the cut.
The words are primitive. These are rational cycles; no ordinary integer
countercycle is claimed. The explicit choice $r=7,k=47$ also gives
$K=94,E=150$ and minimum
$158660406498704493967595/11190117503999658421781>14$.

Variable separation is essential to the counterexample. It does not
refute the constant-separation statement L8674.
