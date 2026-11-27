---
name: theory/g0_cycles/L8688_maximal_order_matched_norm/_proof
desc: "At maximal Frobenius order every prime-power norm contribution is detected at the matched root."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# theory/g0_cycles/L8688_maximal_order_matched_norm/_proof

Here normalization means choose an integer $t$ making every exponent of
$\rho^t\Phi$ nonnegative and reduce using $\rho^K=2$. Since $(K,E)=1$,
the exponents $KS_j-Ej$ occupy all residue classes modulo $K$. Thus
$\Omega$ has exactly one nonzero power-of-two coefficient in every position.
Changing $t$ only multiplies its norm by a power of two. Also
$|N(\rho-1)|=1$, so $F$ has the same valuations at primes of $D$.

Choose integers $u,v$ with $uK+vE=1$ and put $\tau=2^u3^v$ modulo $p^a$.
All these powers are units because $p\nmid6$. The relation $2^E=3^K$
gives $\tau^K=2$ and $\tau^E=3$ modulo $p^a$. Modulo $p$, all other
roots of $X^K-2$ are $\tau\zeta$ with nontrivial $K$th roots $\zeta$.
The order assumption makes them one Frobenius orbit; hence

$$Q(X)=\frac{X^K-2}{X-\tau}$$

is irreducible of degree $K-1$ modulo $p$.

If $\Omega$ vanished at a foreign root, its degree and nonzero coefficients
would force it to be a scalar multiple of $Q$. The coefficient at $X^r$
multiplied by $\tau^r$ would then be constant. Substituting the source
terms makes all $2^{S_j}3^{-j}$ constant modulo $p$. Consecutive ratios,
including the cyclic last ratio using $2^E=3^K$, give $2^{e_j}=3$ for
every $j$. A letter one would imply $2=3$, impossible. Thus the entire
foreign norm factor is a $p$-unit.

Since $p\ne K$, the polynomial is separable modulo $p$. Its matched
linear root has a unique lift to $\mathbb Z_p$; the other factor remains
coprime to $\Omega$. Evaluating at this root agrees, modulo $p^a$, with

$$\Omega(\tau)=\tau^t\sum_j2^{S_j}3^{-j}
 =\tau^t3^{1-K}C.$$

The multiplier is a unit. The norm's other factors and $\rho-1$ are
$p$-units, proving the truncated valuation equality for the full power
$p^a$. No square-free-to-prime-power inference is needed.

The case $p=K$ is excluded: the separability argument does not apply there.
For $E<2K$, the required letter one follows from positivity of all letters.
This lemma detects the original matched integrality condition; it gives no
strict norm bound and does not complete the coprime supplier.
[[theory/g0_cycles/L8689_unrestricted_prime_matched_norm/_index|The exact foreign-factor counterexample]]
shows that the maximal-order hypothesis cannot simply be deleted.
