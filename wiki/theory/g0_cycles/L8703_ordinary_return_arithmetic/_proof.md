---
name: theory/g0_cycles/L8703_ordinary_return_arithmetic/_proof
desc: "The two-adic and three-adic valuations determine the only possible forward padding and backward edge."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L8703_ordinary_return_arithmetic/_proof

Let $t=v_2(n+c)$. The two summands in the numerator of $P_a^{(c)}$
have valuations $t$ and $a+1$. If these differ, the numerator has their
minimum as valuation, which is at most $a+1<a+8$. Integrality therefore
forces $t=a+1$. Writing $n+c=2^{a+1}z$ gives

$$P_a^{(c)}(n)=\frac{3^{a+4}z+c}{128}.$$

Here $z$ is positive odd. The output is an odd integer exactly when
the numerator is $128$ modulo $256$. Reduction modulo $81$ yields
$128n'=c\pmod{81}$, hence $n'\equiv50c\pmod{81}$.

If $n$ also has a preceding ordinary return and $3\nmid c$, then
$n+c\equiv51c\pmod{81}$, which has exact ternary valuation one.
Thus $v_3(z)=1$ and

$$v_3(128n'-c)=v_3(3^{a+4}z)=a+5.$$

On a closed unit orbit this holds at every anchor. In particular
$128n\equiv1\pmod{243}$, or $n\equiv131\pmod{243}$; oddness gives
$n\equiv131\pmod{486}$. For the incoming padding $b$, put
$W=(128n-1)/3^{b+5}$. Solving the preceding return gives uniquely

$$n_{\rm prev}=3\,2^{b+1}W-1.$$

This is positive odd and has the required outgoing padding. Further
backward continuation requires the incoming congruence at this new
anchor; it is not automatic.

Every closed unit anchor is at least $131$. Direct subtraction gives

$$
P_0(n)-n=\frac{83-175n}{256},\quad
P_1(n)-n=\frac{247-269n}{512},\quad
P_2(n)-n=\frac{737-295n}{1024}.
$$

They are negative for $n\geq131$. For $a\geq3$ the slope
$3^{a+4}/2^{a+8}$ is greater than one and the intercept is positive,
so $P_a(n)>n$ for every positive $n$. A least cyclic anchor must
therefore have outgoing padding at least three and incoming padding
at most two. The valuation identities give the stated conditions.

Combining $n\equiv131\pmod{486}$ with $n\equiv15\pmod{16}$ gives
$n\equiv1103\pmod{3888}$. Modulo $16\cdot3^8=104976$, these are
$1103+3888j$, $0\leq j<27$. Exactly one has
$128n-1\equiv0\pmod{3^8}$; the other 26 have valuation between five
and seven. This proves the residue-class description.

The forcing cannot be suppressed. For example, the exact fixed returns
$(c,n,a)=(175,83,0),(269,247,1),(295,737,2)$ obey the general formula
and persist indefinitely. A unit-specific survival bound is therefore
not a consequence of sparsity common to every forcing.
