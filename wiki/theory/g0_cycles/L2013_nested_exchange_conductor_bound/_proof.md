---
name: theory/g0_cycles/L2013_nested_exchange_conductor_bound/_proof
desc: "Equal-total numerator differences accumulate factors, but their gcd with an odd total power stays small."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2013_nested_exchange_conductor_bound/_proof

***

Concatenation gives
$\rho_{UV}=3^{t_V}\rho_U+2^{a_U}\rho_V$.
Induction on $j$ therefore yields

$$
\rho_{B_m}-\rho_{A_m}
=(-1)^m d\prod_{j=0}^{m-1}(x^{2^j}-y^{2^j}).                \tag{1}
$$

Appending $X$ multiplies this difference by $y$, a unit modulo
$D_T=x^L-y^L$.

Because $x,y$ are coprime and $\gcd(L,2^j)=1$,
the Euclidean identity for differences of powers gives

$$
\gcd(x^L-y^L,x^{2^j}-y^{2^j})=x-y.
$$

Thus every prime in the gcd with the product in (1) divides $x-y$.
These primes are odd. For such a prime $\ell$, the binomial expansion
of $(y+(x-y))^L-y^L$, first for $\ell\nmid L$ and then successively
for each factor $\ell$ in $L$, gives

$$
v_\ell(x^L-y^L)=v_\ell(x-y)+v_\ell(L).
$$

Hence the gcd with the whole product divides $(x-y)L$, proving the
stated bound. This controls the whole conductor, including prime
powers; no selected-prime pass is substituted for it.

If both appended words satisfy the stated sum divisibility, their
difference in (1) implies

$$
x^L-y^L\le (2^H+1)|d|(x-y)L.
$$

On the other hand, $x>y>0$ and $L>1$ give

$$
x^L-y^L=(x-y)\sum_{i=0}^{L-1}x^{L-1-i}y^i
>(x-y)L y^{L-1}.
$$

Cancellation proves $3^{n(L-1)}<(2^H+1)|d|$.
With forcing $k$, the same argument inserts $k$ on the right.

If the two base twisted maps agree, all recursively concatenated
maps agree. For $m\ge1$ their parity is even; appending the odd
base block restores odd parity. This preserves the difference map,
not the full sum condition.

For $X=PQ$, $Y=QP$ with the loops used in
[[theory/g0_cycles/L2012_closed_twisted_loop_surgery/_index|the exact surgery controls]],
$n=3$, $a=7$, $d=-48$ and $H=2$. The necessary inequality
already fails at $m=1$. The evidence checks levels one through seven.
The theorem excludes unlimited nesting of this fixed pair; varying
the base blocks or middle words remains outside its hypotheses.
