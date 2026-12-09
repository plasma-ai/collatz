---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/proof_sketch
desc: |
  A sufficient inverse-Hankel inequality for the full pole gap,
  the obstruction to a generic spectral-order reduction, and exact
  limitations of periodic amplification and short-contact examples.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-12-09T03:15:45Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/proof_sketch

The target is the complete [WP implication](_index.md), including its
contact constant and shrinking radial gap. The held conclusion is
[[theory/g1_tower/L857_binary_contact_pole_product/_index|the geometric-mean bound and its same-modulus consequence]].
The other links below are explicitly conditional or failed attempts.
All new arguments here are author-recorded by Plasma AI.

## A sufficient matrix inequality with the required constant

*Status:* Unconditionally refuted by
[[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_index|L13738 (tier 0)]]
(`log_2 S_h = (1/4) h^2 - h + 3/4 + log_2 3 + O(h 2^(-h/2)) = Theta(h^2)` on
`w_m = 1^(m-3) 0 1^m 0^(m+1) 1^(m+1)`, `h = 2m + 1`).

For a binary prefix of length $2h-1$, write

$$
c_i=2^{s_i},\qquad Z_i=i-s_i,\qquad e_i=c_i2^{-i},\qquad
H_e=(e_{i+j})_{0\le i,j<h}.
$$

Whenever $H_e$ is nonsingular, define

$$
S_h=2^{-Z_{2h-2}}
 \left\|\boldsymbol e_{h-1}^{\mathsf T}H_e^{-1}\right\|_1,
$$

where $\boldsymbol e_{h-1}$ is the last coordinate vector. A concrete
sufficient hypothesis is the existence of fixed constants
$0\le a<1/8$ and $b\ge0$ such that every such prefix satisfies

$$
\log_2 S_h\le ah\log_2h+bh. \tag{HS}
$$

This is open. In particular, an exponential bound $S_h\le B^h$
would suffice, but no such bound is assumed. The statement ranges over
finite binary Hankel matrices, including ones that do not extend to a
long-contact rational model; it is therefore a stronger sufficient
input than a bound restricted to the models that WP needs.

Here is the exact implication from (HS) to WP. Let $R=P/Q$ be a
reduced rational model, $h=\deg Q\ge1$,
$t=\max(0,\deg P-h+1)$, and let $\zeta$ be a pole of least
modulus. Put $w=2\zeta$ and suppose $|w|<1$. The matrix
$H_e=(e_{t+i+j})_{i,j<h}$ is nonsingular by the argument in L857.
Replacing $c_i$ by $c_{t+i}/c_t$ leaves
$2^{-Z_{t+2h-2}}\|\boldsymbol e_{h-1}^{\mathsf T}H_e^{-1}\|_1$
unchanged, so (HS) applies to this shifted quantity, denoted $S$.

Factor $Q(z)=(1-z/\zeta)A(z)$, and reverse the coefficient vector
of $A$, whose degree is $h-1$. Multiplying it by the unnormalized
Hankel matrix computes coefficients of $A R=P/(1-z/\zeta)$ at
indices $t+h-1+i\ge\deg P$. Taking the last coordinate after
inverting, and then scaling the Hankel rows and columns by powers of
two, gives the exact identity

$$
Q(0)=P(\zeta)w^{-(t+h-1)}
 \left(H_e^{-1}(w^{-i})_{0\le i<h}\right)_{h-1}. \tag{1}
$$

This identity does not require simple poles.

Extend the prefix by arbitrary binary ratios, obtaining a series
$F$ analytic in $|z|<1/2$. For $n\ge K$, each term contributing
to $[z^n]QF$ has coefficient index at least $K-h$. Consequently

$$
|P(\zeta)|
\le N(Q)2^{-Z_{K-h}}\frac{|w|^K}{1-|w|},
\qquad N(Q)=\sum_j|Q_j|2^{-j}. \tag{2}
$$

Coprimality makes $P(\zeta)\ne0$. Combining (1) and (2), with
$L=\log_2(1/|w|)$ and $C_Q=Q/Q(0)$, yields

$$
(K-t-2h+2)L
\le\log_2N(C_Q)+\log_2S
 +Z_{t+2h-2}-Z_{K-h}+\log_2\frac1{1-|w|}. \tag{3}
$$

For $K\ge t+3h-2$ the difference of the two $Z$ terms is
nonpositive. Since $\zeta$ has least modulus,

$$
N(C_Q)\le(1+1/|w|)^h\le2^{h(L+1)}.
$$

If $|\zeta|<1/4+\delta^{-1/4}$ and $\delta$ is sufficiently
large, then $|w|<3/4$ and
$L\ge1-\log_2(1+4\delta^{-1/4})=1-o(1)$.
Using $t+3h\le3\delta+1$, (HS) and (3) imply

$$
(K-3\delta+1)L
\le a\delta\log_2\delta+(b+1)\delta+2. \tag{4}
$$

At $K\ge(\delta/8)\log_2\delta$, the left side of (4) is
at least $(1/8-o(1))\delta\log_2\delta$. This contradicts
$a<1/8$. Constant $Q$ has no poles. Thus (HS), if proved, gives
the complete eventual WP gap and its
[conditional whole-plateau substitution](j2_substitution.md).

The ordinary cofactor/Hadamard estimate does not prove (HS). It
retains a term of order $(h/2)\log_2h$, before paying general dyadic
window variation. Monotonicity of $e_i$ does not make $H_e$ positive
definite: the word $10$ gives
$H_e=\left(\begin{smallmatrix}1&1\\1&1/2\end{smallmatrix}\right)$,
with negative determinant. Row differences give sparse geometric
jump sizes, but no uniform bound with leading coefficient below
$1/8$ follows from those facts alone.

The precise remaining question is whether (HS) holds, or whether its
failure can be confined to prefixes whose poles and contact still
satisfy WP. A counterexample to (HS) alone would not refute WP.

## Why a generic spectral-order reduction does not close the gap

After the polynomial transient, a rational sequence satisfies a
finite recurrence. The binary rule gives the exact identities

$$
D_n=(f_{n+1}-f_n)(f_{n+1}-2f_n)=0
$$

through the retained prefix. For simple characteristic roots,
$f_n=\sum_i A_i\lambda_i^n$, the diagonal terms in $D_n$ have
coefficients $A_i^2(\lambda_i-1)(\lambda_i-2)$ at modes
$\lambda_i^{2n}$. The coefficient of the cross mode
$(\lambda_i\lambda_j)^n$ is

$$
A_iA_j\{2\lambda_i\lambda_j-3(\lambda_i+\lambda_j)+4\}.
$$

The full symmetric-square recurrence can have $h(h+1)/2$ distinct
modes. A large characteristic root does not reduce that number. For
example, choose distinct primes greater than four as all the
$\lambda_i$ and set every $A_i=1$. Unique factorization makes every
unordered product distinct, and all the displayed coefficients are
nonzero. Every mode is then fast and the order remains quadratic.
This example is not a binary-prefix model or a counterexample to WP;
it refutes only an order reduction based on spectral size alone.

Thus annihilating the entire defect at its generic order does not
reach logarithmic contact. An individual fast mode also cannot be
declared visible without a lower bound on its amplitude and control
of cancellations. A useful successor must incorporate the exact
binary identities into such a bound; the generic spectral calculation
has not done so. Multiple roots add polynomial factors and provide no
missing order reduction.

## A periodic amplification construction is excluded

Suppose finitely many sequences satisfy
$a_j(n+p_j)=A_j a_j(n)$ with $A_j>0$, and form their coefficientwise
product $f_n$. With $L=\operatorname{lcm}(p_j)$,

$$
f_{n+L}=A f_n,\qquad A=\prod_j A_j^{L/p_j}.
$$

Its generating function has denominator $1-Az^L$ before reduction.
After cancellation, every remaining pole still has modulus
$A^{-1/L}$. The same is true after a finite transient. L857 therefore
proves WP eventually for any such reduced pair, regardless of how
large $L$ is compared with its reduced degree. The
[same-modulus width argument](j2_substitution.md) also excludes these
models directly from the exceptional branch.

The proposed mechanism was to hide amplification through several
periods and gain contact faster than reduced degree. Cancellation
cannot evade the common-modulus bound. Retrying with larger periods
cannot produce the required asymptotic counterfamily. A different
construction would need poles of genuinely different moduli.

## An exact mixed-modulus family still misses the contact threshold

[[theory/g1_tower/L858_short_binary_contact_small_poles/_index|L858]]
does give coprime integer models of arbitrarily large degree $h$, with
a negative pole of modulus less than $2^{3-h}$ and pole geometric mean
$2^{-1+1/h}$. Its contact is exactly $2h$ and its next ratio exceeds
two. The family meets WP's contact threshold only for $h\le2^{16}$;
it cannot decide the eventual statement.

It also tests the inverse-Hankel proposal more precisely than a pole
census. For the matrix from that family's first $2h-1$ coefficients,
one has

$$
S=2N(Q_h)=3+2\sum_{i=1}^{(h-2)/2}b_{2i}\le3^h. \tag{5}
$$

To see the first equality, solve the proper order-$h$ recurrence using
the $h$ by $h$ Hankel matrix. Changing its last prescribed coefficient
from $T$ to $2T$ gives the denominator $1-2z$. The difference of the
two denominator vectors is $T$ times the last column of the Hankel
inverse, with reversed coordinates. Weighted coefficient norm gives
$S=2N(Q_h-(1-2z))=2N(Q_h)$ from the coefficient signs in L858.
The formula for the sum follows from its alternating definition of
$u_h$. Finally $b_j\le3^j$ gives the displayed exponential upper bound.

Thus this family's large inverse row still satisfies an exponential
bound and is compatible with (HS). Its tiny pole does not increase its
contact. The failed construction suggests no legitimate extrapolation
to the logarithmic threshold: such an extrapolation must supply new
binary coefficients without paying comparable reduced degree.

## Current route choice and reopening condition

The same-modulus case is settled at author level. The general WP
statement is neither proved nor refuted, and no asymptotic family
meeting all of its hypotheses has been constructed.

The remaining promising input is individual-root information for
mixed-modulus models, such as (HS) or its restriction to the long
contact and small-pole locus. A further attempt should begin with a
new quantitative bound on that locus, or an explicit family whose
contact-to-degree ratio grows at least logarithmically. Larger finite
root lists, another periodic product, or a smaller pole at contact
$2h$ do not meet this reopening condition.
