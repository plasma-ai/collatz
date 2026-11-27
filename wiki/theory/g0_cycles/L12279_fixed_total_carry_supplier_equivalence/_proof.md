---
name: theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence/_proof
desc: "At fixed coprime totals, a positive valid-word carry supplier is equivalent to absence of ordinary unit cycles."
tags: []
sources: []
created: 2026-10-29T11:29:26Z
updated: 2026-10-29T11:29:26Z
---

# theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence/_proof

***

Put $\beta^K=2$, $\mathcal O=\mathbb Z[\beta]$ and
$\gamma=\beta^A-3$. A word has partial sums $B_j$, depths
$e_j=KB_j-Aj\ge0$, and $f_w=\sum_j\beta^{e_j}$. Coprime totals
make the minimum-depth rotation unique. All words here have positive
exponents; with $D>0$ their rational unit sources are positive.

Choose integers $u,v$ with $uK+vA=1$ and put
$r=2^u3^v\pmod D$. Since $D$ is prime to six and $2^A=3^K\pmod D$,
we have $r^K=2$ and $r^A=3$. Evaluation gives a surjection
$\mathcal O/(\gamma)\longrightarrow\mathbb Z/D\mathbb Z$.
The determinant of multiplication by $\beta^A-3$ has absolute value
$D$: multiplication by $\beta^A$ is one weighted cyclic permutation
because $\gcd(A,K)=1$, and the product of its weights is $2^A$.
Both quotients therefore have order $D$, so the surjection is an isomorphism.

With $S_w=\sum_j3^{K-1-j}2^{B_j}$, evaluation gives

\[
3^{K-1}f_w(r)=S_w\pmod D.
\]

Consequently $\gamma\mid f_w$ if and only if $D\mid S_w$, which is
exactly ordinary integrality of the word. All its labels are ordinary once
one is: the affine rows and the native-unit denominator give this directly.
Thus, for ordinary $w$, an integral $f_w-f_{w'}$ carry is equivalent to
ordinary $w'$.

The actual quotient coordinates from
[[theory/g0_cycles/L12277_valid_word_carry_descent/_index|L12277's valid-word identity]]
are $\Theta_i=2^{\nu_i}x_j>0$ with $i=-Aj\pmod K$.
They are positive integers for an ordinary source. An integral positive
carry gives $\Theta_w-\Theta_{w'}=Q$ and hence

\[
M(w')=M(w)-\sum_iQ_i\le M(w)-K,
\qquad M(w)=\sum_i\Theta_i.
\]

If the finite cycle set is nonempty, choose a member of least positive
integer mass. A target supplied as in the statement contradicts minimality.
If the set is empty, the supplier statement holds vacuously. This proves
both directions of the equivalence.

Forcing-independent descent is false even away from the mass minimum.
The complete ordinary offset cycle sets at $c=95,(A,K)=(11,5)$ and
$c=215,(A,K)=(19,9)$ have respectively three and two members. The first
has two positive edges but a nonminimal member without one; the second
has no positive edge at all. Exact words and coordinates are reconstructed
by the linked evidence. These are controls with their actual forcing, not
counterexamples to the unit-source problem.

**Scope.** Equivalence does not prove that a global compensated construction
is impossible. A descent proof can construct a second forbidden object
from the first. Sparse and downward failures retain only their declared
scopes. The noncoprime case and the uniform target supplier remain open.

**Verification record.** Author-recorded. The conditional mass identity is
the stated input from L12277. The evidence independently reconstructs the
two offset examples and a declared finite census; neither is a uniform proof.
