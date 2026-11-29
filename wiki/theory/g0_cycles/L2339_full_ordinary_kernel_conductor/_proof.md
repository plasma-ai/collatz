---
name: theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_proof
desc: "Combining the unit divisibility and the propagated grid, with the exact denominator split and positive half-word reconstruction."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-11-27T16:34:15Z
---

# theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_proof

***

## The complete scalar conductor

Use the notation of L2338, with $r$ odd and all indices modulo $r$.
Its positive closed solution has

$$u_0=\frac{CK_0}{DM},\qquad
G_i=2^{T_i}u_i+3^{m_{i-1}}u_{i-1}=C\sigma_i.$$

Ordinary reconstruction requires both $DM\mid CK_0$ and $C\mid G_0$.
Assume first that the units are integral and work modulo $C$; both 2
and 3 are invertible. Set $w_i=2^{T_i}u_i$ and
$c_i=3^{m_i}2^{-T_i}$. Since $B^2=1\pmod C$, the unit recurrence is

$$w_{i+1}=c_ic_{i-1}w_{i-1}\pmod C.$$

Following indices $0,2,\ldots,r-1$ gives
$w_{r-1}=(\prod_{j=0}^{r-2}c_j)w_0$. Therefore

$$G_0=(1+P)w_0\pmod C,\qquad
P=\prod_i c_i=3^t2^{-(a-rH)}=B3^t2^{-a}\pmod C.$$

The last equality uses $B^r=B\pmod C$ and odd $r$. Multiplication
by invertible powers of two yields

$$C\mid G_0\quad\Longleftrightarrow\quad
C\mid(2^a+B3^t)u_0.$$

After substituting the kernel, the two original conditions are exactly

$$DM\mid CK_0,\qquad DM\mid(2^a+B3^t)K_0.$$

Together they say $DM\mid\gcd(C,2^a+B3^t)K_0$. The integers
$B-1$ and $B+1$ are coprime; reducing the second argument modulo them
gives $M$ and $D$, respectively. That argument is prime to three, so
removing $3^\rho$ from $B^2-1$ changes no common factor. Consequently

$$\gcd(C,2^a+B3^t)=\gcd(B-1,M)\gcd(B+1,D)=g_Mg_D=g.$$

Since $g\mid DM$, the combined condition is $Q\mid K_0$.
This derivation incorporates the grid. Unit integrality by itself has
not been substituted for the two conditions.

## Actual denominators and the two planes

Multiply the entire rational source by any positive odd integer $f$,
changing the ordinary forcing from 1 to $f$. The same linear equations
and grid derivation give ordinary integrality exactly when $Q\mid fK_0$.
Thus the least clearing factor is $Q/\gcd(Q,K_0)$. All original phases
have this common denominator: the literal affine step preserves an odd
denominator prime to three. These denominators divide $DM$, which is odd
and prime to three. This proves the asserted full denominator.

The normalized units satisfy

$$v_i=\frac gC u_i=\frac{K_i}{Q},\qquad
B^2 2^{T_i+T_{i+1}}v_{i+1}
=3^{m_i+m_{i-1}}v_{i-1}+gR_i.$$

Applying the same argument at any cut proves the one-cut equivalence and
the identical denominators of all $v_i$.

The complete sum $S_i$ has denominator dividing $D$, and the complete
difference $W_i$ has denominator dividing $M$, by their closed affine
returns (or the formulas below). Since $\gcd(D,M)=1$, those plane
denominators are coprime. Their least common multiple is the full phase
denominator: the inverse formulas $(S+W)/2$ and $(S-W)/(2B)$ add no odd
factor, and the phases already have odd denominators. The $D$ and $M$
parts of $Q/\gcd(Q,K_i)$ therefore split uniquely as

$$\operatorname{den}(S_i)=\frac{q_D}{\gcd(q_D,K_i)},\qquad
\operatorname{den}(W_i)=\frac{q_M}{\gcd(q_M,K_i)}.$$

The actual difference-height condition
$\operatorname{den}(W_i/(B-1))\mid B-1$ is equivalent to $W_i$ being
integral, hence to $q_M\mid K_i$. Likewise the full ordinary sum
condition is $q_D\mid K_i$. Under the former condition $J_i=K_i/q_M$
is integral and $v_i=J_i/q_D$. This is an arithmetic reduction on the
same complete source, not an inference from its coarse guards.

## Positive half-word coordinates

Cut immediately after a reversal. Write the positive numerator of its
length-$t$ normalized half word as $E+O$, assigning its terms alternately
to $E$ and $O$ when a reversal is passed. Explicitly, for exponents
$\beta_0,\ldots,\beta_{t-1}$, the term
$3^{t-1-j}2^{\beta_0+\cdots+\beta_{j-1}}$ lies in $E$ when the number
of preceding reversals is even, and in $O$ otherwise. Put

$$P=\frac{2^aE+3^tO}{DM},\qquad
Z=\frac{3^tE+2^aO}{DM}.$$

The unique closed oriented pair is

$$l=Z+BP,\qquad \sigma=Z+P/B,$$

and direct expansion gives

$$S=\frac{(B+1)(E+O)}D,\qquad
W=\frac{(B-1)(E-O)}M.$$

The affine swap equations verify these formulas. Both $P$ and $Z$ are
positive, so $0<\sigma<l<B^2\sigma$. Also $E$ is odd, $O$ is divisible
by $2^{H+1}$, and $a\ge H+1$. Thus $Z$ is an odd two-adic unit and
$P$ is divisible by $2^{H+1}$ in the odd-denominator rationals. Both
$l$ and $\sigma$ are odd two-adic units. The full positive exponent
word, or L2338's parity-cylinder reconstruction, supplies every exact
literal valuation at all interior phases.

In particular the equivalent pair of complete conditions is

$$D\mid(B+1)(E+O),\qquad M\mid(B-1)(E-O).$$

Their sufficiency does not assume ordinary integrality: if $S,W$ are
integers, the reconstructed $l,\sigma$ have only possible power-of-two
denominators and are already two-adic integers, hence ordinary odd
integers. The same literal transport gives every other ordinary phase.
Original primitive rank, global leastness, and the residual guards are
additional predicates, not consequences of this reconstruction.

## Controls and verification record

For odd prime multiplier $p$, replace 3 by $p$ and put
$\rho=v_p(B^2-1)$. With odd forcing $f$, the kernel contribution is
$fK$ and the clearing conductor uses $|DM|$. Positive returns require
$fD>0$; the minus-map controls must not be discarded by retaining the
plus-map sign restriction. The underlying algebra is not specific to an
exclusion for multiplier three.

This full proof is author-recorded, tier 0; no independent verification
is claimed, and the card's `lean:` field names the kernel formalization of
the statement. The linked evidence compares actual full and
separate plane denominators at every cut on 1209 positive rational
returns, three named controls, and a second literal affine implementation
on 2000 patterns. These finite tests do not prove the general identities
and do not assert a uniform exclusion.
