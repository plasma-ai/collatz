---
name: theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_proof
desc: "Proof of L2071: integer ordinary affine maps, odd prime-power repetition, and a positive CRT lift with sufficient binary precision."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_proof

[[theory/g0_cycles/L2071_constant_height_finite_congruence_closure/_index|Claim]]

***

## Integer affine coefficients

At a normal edge $Y'=(3Y+d)/2^e$. At a reversal $e>H$ and
$3U-d(B-1)=2^ez$ with $z$ odd. Therefore

$$\kappa_U=\frac{3U+d}{B}=2^{e-H}z+d$$

is an odd integer, and the high ordinary branch satisfies

$$Y'=\frac{3X+d}{2^{e+H}}=\frac{3Y+\kappa_U}{2^e}. \tag{1}$$

Allowing negative $\kappa_U$ is essential. Composition gives
$f(Y)=(NY+K)/Q$ by the integer recurrence

$$K_{i+1}=3K_i+\kappa_iQ_i,\qquad
Q_{i+1}=2^{e_i}Q_i,\qquad K_0=0,\ Q_0=1,$$

where $\kappa_i=d$ on normal edges. Every rotated nonempty word has
odd $K$, so every rational fixed phase is a 2-adic odd unit with odd
denominator $D=Q-N$. Here $D\ne0$ since a positive power of two cannot
equal a positive power of three.

An actual integer closed source would require $D\mid K$. The proof
below does not replace that requirement by congruence closure.

## Odd repetitions and the CRT lift

Write the odd part of $L$ as $L_gL_b$, where $L_b$ contains the full
prime-power factors of $L$ whose primes divide $D$. On $L_g$, the
fixed residue $K/D$ exists because $D$ is invertible.

If $p^k\mid L_b$, then $p$ is odd and $p\nmid NQ$. Over this modulus
the affine map has slope $\rho=N/Q\equiv1\pmod p$ and translation
$\tau=K/Q$. The odd-prime binomial identity gives

$$v_p(\rho^j-1)=v_p(\rho-1)+v_p(j),\qquad
v_p(1+\rho+\cdots+\rho^{j-1})=v_p(j). \tag{2}$$

The statements are read in the $p$-adic rationals, whose denominators here
are units. They also follow directly by clearing powers of $Q$ and
applying the binomial formula. Taking $j=L_b$ makes $f^j$ the identity
modulo each of these prime powers. This $j$ is odd.

Let $v=v_2(L)$. Choose the initial integer $Y_0$ by CRT to equal
$K/D$ modulo

$$2^{aj+v+1}L_g,$$

and choose any residue modulo $L_b$. The moduli are coprime.
At phase $i$ of $W^j$ with partial exponent total $A_i$,
the difference from the rational fixed phase is
$3^i(Y_0-K/D)/2^{A_i}$. The chosen binary precision makes the phase
an odd integer: the affine numerator has denominator only a power of two,
and the remaining binary precision is at least $v+1$.
Since $U_i$ is the exact prescribed odd integer, $X_i=BY_i+U_i$ is
also an odd integer.

Equation (1) and its companion for $X'$ now show the literal valuations.
On a normal edge both next values are odd after division by $2^e$.
On a reversal they are odd after division by $2^{e+H}$ and
$2^{e-H}$, respectively. Thus the paired segment follows the prescribed
ordinary branches exactly.

Add a sufficiently large positive multiple of the CRT modulus to $Y_0$.
At each phase this increases $Y_i$ by a positive amount and $X_i$ by $B$
times that amount. Both
$X_i-Y_i=(B-1)Y_i+U_i$ and
$B^2Y_i-X_i=B(B-1)Y_i-U_i$ increase. The rational cone therefore
gives a positive integer cone at every phase.

Modulo $L_g$ the endpoint has the fixed residue; modulo $L_b$ it
returns by construction; and the retained binary precision gives return
modulo $2^v$. Since $U$ returns exactly, both ordinary endpoint labels
close modulo $L$. There are an odd number of reversals in $W^j$.

When $Q>N$, choosing $Y_0>K/D$ gives

$$f^j(Y_0)=K/D+(N/Q)^j(Y_0-K/D)<Y_0.$$

The constructed segment then strictly descends and does not close exactly.

## Exact denominator-prime obstruction

Suppose $p\mid D$ and $b=v_p(K)<v_p(D)=a$. From (2), the coefficient
of $Y$ in the fixed congruence $f^j(Y)=Y\pmod{p^k}$ has valuation
$a+v_p(j)$, while its constant term has valuation $b+v_p(j)$.
A linear congruence is solvable if and only if the latter is at least
$\min(k,a+v_p(j))$. Since $b<a$, this is equivalent to
$b+v_p(j)\ge k$. This proves the last assertion.

Consequently $\forall L\,\exists j$ does not imply that a fixed $j$
works for all moduli, and does not produce an ordinary integer cycle.

## Exact controls and scope

For $W=CQ_0$ from L2068 the rational pair has

$$t=27,\quad a=43,\quad
Y_*=\frac{2107304472897125}{1170495537221},\qquad
1170495537221=43\cdot53\cdot513600499.$$

Its least phase is $353468753402269/1170495537221>301$.
The exact integer difference component has 45 vertices when all allowed
outgoing reversals are retained. The return includes
$517\to-95$, $-67\to29$ and $-95\to79$; negative and large positive
outputs both occur.

The evidence constructs common paired lifts for moduli
$2^{12}3^4\cdot5\cdot7$, $2^{12}3^4\cdot43$, and
$2^8 3^5\cdot43^2$, with respectively $1,43,1849$ repetitions.
Every phase and literal valuation is checked. All three endpoint pairs
strictly descend and only close modulo the specified modulus.
This is a forcing-31 control, not a unit-forcing large-output source.

The one-letter identity also holds with any odd multiplier in place of
three. The evidence re-derives reversals for $3x-1$, $5x+1$ and negative
$3x+1$ values. No exclusion is deduced from that equivariant identity.

A graph retaining exact $U$, finitely many residues of $Y$, positive common
paired liftability and unrestricted periods cannot exclude this residue
cycle. An actual bound on $Y$, an exact global minimum, or the divisor
$D\mid K$ carries information absent from those projections.
