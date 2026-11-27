---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/local_edits
desc: "Separated literal edits repair single-block limits at the source gcd, while complete cap-six full-determinant tests expose the unfilled ordinary condition."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/local_edits

For a source word w let $D=2^A-3^K$, $N=N_w$ and
$G=\gcd(D,N)$. The
[[theory/g0_cycles/L2543_local_block_numerator_range/_index|sharp block range]]
shows exactly when a single same-count contiguous edit is too small
to preserve a chosen modulus. Two disjoint edits have additive numerator
differences, so their residues can cancel without either vanishing.
The target is the complete edited word; its full literal return is then
checked, followed by its actual primitive rank and conductor.

The retained complete source words are in `evidence/assets/paired_edits.json`.
Half-open intervals use zero-based indices. The following paired edits
have the same primitive period as the original source and strictly
smaller maximum, retaining its exact conductor.

| G | Original period | First edit | Second edit | gcd(Delta N,D) |
| --- | ---: | --- | --- | ---: |
| 91 | 174 | [0,2) to 21 | [34,40) to 121222 | 91 |
| 497 | 102 | [0,4) to 1311 | [21,27) to 212113 | 2485 |
| 2435041 | 58 | [0,5) to 22113 | [28,34) to 211212 | 138999121542547 |

The last gcd is $2^{46}+3^{29}$, a proper factor of
$D=(2^{46}-3^{29})(2^{46}+3^{29})$. In every row, preserving
G on the rational source falls short of a difference divisible by
all of D. The complete search over one or two nonoverlapping,
nonwrapping blocks of lengths two through six finds no changed
full-D pair on any of these three words. This is a finite edit-domain
result on rational sources, not a nonexistence theorem for ordinary ones.
Here the tested condition is specifically $\Delta N=0\pmod D$.
The more general projected transport can use
$N_{\rm target}=\lambda N_{\rm source}\pmod D$ with
$\lambda\ne1$; the zero-pair result does not exclude it.

Independent termwise CRT correction is even more restrictive on a
binary source. If every $r_j$ is a multiple of
$L=\operatorname{ord}_p(2)\ge2$, literal positivity requires
$r_j-r_{j+1}\le a_j-1\le1$. A nonconstant cyclic vector of
multiples of L has a downward jump at least L, a contradiction.
Thus that particular termwise correction is constant. Joint residue
cancellation is outside its hypothesis and is the paired repair above.

## Short modular relations and literal placement

For coprime counts, choose integers u,v with $uK-vA=1$ and put
$z=2^u3^{-v}\pmod D$. Then $z^K=2,z^A=3$, and

$$
N_w=P_w(z),\qquad
P_w(T)=\sum_{j=0}^{K-1}T^{A(K-1-j)+KS(j)}.
$$

A modular collision among short sums does not by itself give two
literal words. Exponent residues must have the prescribed classes
modulo K, the corresponding prefixes must be integral, their successive
differences must be positive, and the final seam must close.
The exponent interval also needs care: for w=4111 the exponents are
$(21,30,27,24)$, exceeding $AK=28$. A balanced cut satisfying
$S(j)\le jA/K$ gives the smaller interval; arbitrary cuts do not.
Reducing exponents modulo AK is invalid because $z^{AK}=2^A$ need
not be one. The general safe bound is
$0\le e_j\le2AK-K^2-A$.

Bounded two- and three-term collision searches, followed by literal
prefix placement tests, supplied no uniform source-conditioned law.
Small integer identities such as $2+3=1+4$ can account for many raw
modular hits. This is a failed construction attempt, not a theorem
that every short relation is trivial or that every supplier is dense.
The retained constructive replacements are the separated edits and
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/convolutions|joint phase-label projection]].
