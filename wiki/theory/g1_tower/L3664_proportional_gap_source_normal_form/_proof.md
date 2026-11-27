---
name: theory/g1_tower/L3664_proportional_gap_source_normal_form/_proof
desc: Explicit degree-three source relations give a unique degree-two normal form and refute nonzero-input
  escape. Proof and scope.
tags: []
sources: []
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3664_proportional_gap_source_normal_form/_proof

***

Use the field, sources and coefficient transform of L3663. Set
$V=HE_-$; it has both source root windows $m,\ldots,m+h$ and degree
$N+2$. Scaling the argument shifts each window one step, so

$$V(rv)=r^{N+2}H(v)E_+(v).$$

Consequently, for $U_j=v^j(E_--r^{N+j+3}vE_+)$,

$$H(v)U_j(v)=v^jV(v)-rv(rv)^jV(rv). \tag{1}$$

If $F(v)=\sum f_iv^i$, the transform
$\mathcal T F(z)=\sum f_ir^{-i(i+1)/2}z^i$ satisfies
$\mathcal T(rvF(rv))=z\mathcal T F(z)$, directly coefficient by
coefficient. Thus (1) transforms into
$(1-z)\mathcal T(v^jV)(z)$. Its value at $z=1$ is zero.
The value at $1$ of the degree-$m$ truncation after multiplication by
either theta source is the degree-$m$ coefficient of
$\mathcal T(v^jV)(z)\Theta(z_sz)$. By L3663's coefficient identity it
is zero because $V(r^{-m}/z_s)=0$. This proves all three vanishing
identities, hence also $C_{U_j}=0$.

## Source rank and uniqueness

For $j=0,1,2$ the coefficientwise $a$-orders of the three components are

$$
\alpha_j=(N+j)(N+j+1)/2,
$$

$$
\beta_{0j}=(N+j)(m+11)-m(m+21)/2,
\quad
\beta_{1j}=(N+j)(m+10)-m(m+19)/2.
$$

The first source's leading coefficient is a monomial times $1-t^{-6}$,
as proved in L3663; the second source's is a monomial, since only
$i=N$ attains its least order. The unique least assignment in the
$3\times3$ determinant uses $j=2$ for $A$, $j=0$ for $B_0$ and
$j=1$ for $B_1$. Swapping the two source assignments costs one power
of $a$. A swap involving $A$ costs more because its successive slopes
are $N+1,N+2$, strictly below $m+10$. The leading coefficient is
nonzero, even after reduction at a prime dividing $a$. This proves rank
three.

The $\ell-2$ relations $U_j$ have distinct degrees $j+3$ and nonzero
leading coefficients $-r^{N+j+3}$, so are independent. Dimension now
shows they span the whole kernel. Highest-degree elimination by these
relations gives a unique representative of degree at most two. This is
uniqueness for the full three-source map over the field. The subsequent
rational projection has additional kernel directions.

Each root $r^{-k}/z_s$ belongs to $\mathbb Z[1/2,t]$, with positive
powers of $a$. To eliminate a leading term, the coefficients that arise
are those of $vE_+$ and $r^{-(N+j+3)}E_-$. These also belong to
$\mathbb Z[1/2,t]$: the positive powers of $a$ from the latter factor
cancel its possible inverse powers. For fixed $\ell$ and
$m=5h+2\ell$, every exponent in these normalized relations is
$O_\ell(h)$. A fixed number of triangular eliminations therefore costs
$O_\ell(h)$ bits in both denominators and coefficient norms.

The nonzero $U_j$ become integral after rational denominator clearing,
with $O_\ell(h)$-bit coefficients, but retain zero output. They are
explicit counterexamples to inferring a useful auxiliary from a
nonzero solution of the nineteen homogeneous rationality equations.
A pigeonhole theorem that finds an arbitrary short kernel vector can
return one of these null directions.

This is a normal form for finite Padé auxiliaries over a degree-twenty
field. It does not reduce the original twenty rational theta
contributions to three or change a published source-count threshold.
No cofinal escaping-image norm is established.
