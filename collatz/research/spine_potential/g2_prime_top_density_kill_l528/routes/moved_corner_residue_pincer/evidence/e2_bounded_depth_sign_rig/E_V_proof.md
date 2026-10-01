---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/evidence/e2_bounded_depth_sign_rig/E_V_proof
title: The bounded-depth event \(\mathcal E(V)\) and the separator frontier
desc: |
  Candidate proof, awaiting adversarial audit: for a globally
  depth-bounded plus-lane word with convergent ledger, a
  positive-integer realizer is equivalent to bounded returns of the
  normalized quantity G_j 2^{-rho_j} at infinitely many prefixes —
  the E(V) equivalence grounding the SIGN-RIG leg's separator
  frontier.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# The bounded-depth event \(\mathcal E(V)\) and the separator frontier

***

## Precise result

**Ladder label: candidate proof awaiting adversarial audit.**

Let \(w=((d_1,g_1),(d_2,g_2),\ldots)\) be an infinite plus-lane block
word.  At prefix \(j\), write

\[
q_j=3^{D_j},\quad M_j=2^{N_j},\quad
\Gamma_j=c_j/q_j,\quad
\epsilon_j=M_j/q_j=2^{-\rho_j}.
\]

Let \(n_j\) be the least positive solution of
\(q_jn+c_j\equiv0\pmod {M_j}\).  Put
\(\delta_j=d_{j+1}\), and let \(n_j^+\) be the least positive solution
of

\[
q_jn+(c_j+M_j)\equiv0\pmod {M_j2^{\delta_j}}.
\]

The unified display defines the integer \(G_j\in[1,q_j]\) by

\[
G_jM_j2^{\delta_j}=q_jn_j^++c_j+M_j. \tag{U+}
\]

Define the explicit rate variable

\[
Z_j:=G_j2^{-\rho_j}=G_jM_j/q_j.
\]

Assume:

1. \(1\le\delta_j\le V\) for every \(j\);
2. NT: \(\rho_j\to\infty\);
3. the convergent ledger: \(\sum_j2^{-\rho_j}<\infty\).

Then the following are equivalent:

* \(w\) is realized by one \(n\in\mathbb Z_{>0}\);
* there are \(B<\infty\) and infinitely many \(j\) with \(Z_j\le B\);
* \(Z_j\) is bounded on a tail.

Thus the strongest exact bounded-depth arithmetic event is

\[
\boxed{\mathcal E(V):\quad \liminf_{j\to\infty}
       G_j2^{-\rho_j}<\infty.}
\]

It is not merely necessary: on this subface it is equivalent to
positive-integer realization.  Its negation is the exact repulsion
target \(Z_j\to\infty\).

Moreover, if \(n\) realizes \(w\), then for every sufficiently large
\(j\),

\[
n_j=n_j^+=n,\qquad
v_2(q_jn+c_j+M_j)-N_j=\delta_j\in[1,V], \tag{E1}
\]
\[
Z_j=2^{-\delta_j}
       (n+\Gamma_j+\epsilon_j). \tag{E2}
\]

There is some \(\delta\in\{1,\ldots,V\}\) and an infinite subsequence
on which

\[
Z_j\longrightarrow 2^{-\delta}(n+\Gamma_\infty)>0. \tag{E3}
\]

Equations (E1)–(E3) are the promised explicit arithmetic event forced
by a bounded-depth realizer.

## Proof

Dividing (U+) by \(q_j\) gives the exact normalized display

\[
2^{\delta_j}Z_j=n_j^++\Gamma_j+\epsilon_j. \tag{1}
\]

The augmented congruence reduces modulo \(M_j\) to the ordinary prefix
congruence.  Hence \(n_j^+\) belongs to the same prefix cylinder as
\(n_j\), and therefore

\[
n_j\le n_j^+. \tag{2}
\]

The prefix cylinders nest, so their least positive representatives
\((n_j)\) form a nondecreasing integer sequence.

Suppose \(Z_j\le B\) along an infinite set.  By (1), positivity, and
\(\delta_j\le V\),

\[
n_j\le n_j^+\le2^VB
\]

along that set.  A nondecreasing integer sequence bounded along an
infinite cofinal set is eventually constant, say \(n_j=n\).
The stabilized \(n\) lies in every prefix cylinder.  The
one-class-per-prefix parity correspondence then says that this single
positive integer follows every finite prefix, hence realizes \(w\).
This is exactly the gate's monotone-ladder conversion; no
i.o.-versus-all slack remains.

Conversely, suppose \(n>0\) realizes \(w\).  Since \(N_j\to\infty\),
eventually \(2^{N_j}>n\), so the least representative of the prefix
cylinder is \(n_j=n\).  If \(x_j=(q_jn+c_j)/M_j\) is the odd anchor
after the prefix, the next prescribed odd-run depth is exactly
\(\delta_j=v_2(x_j+1)\).  Therefore

\[
v_2(q_jn+c_j+M_j)=N_j+\delta_j,
\]

and \(n\) belongs to the augmented cylinder modulo
\(2^{N_j+\delta_j}\).  Once that modulus exceeds \(n\), its least
positive representative is \(n_j^+=n\).  Formula (1) is now (E2).

The exact increment law

\[
\Gamma_{j+1}-\Gamma_j
=\epsilon_j\bigl(1-(2/3)^{d_{j+1}}\bigr)>0
\]

and the convergent ledger give a finite
\(\Gamma_\infty\).  NT gives \(\epsilon_j\to0\).  Thus (E2), together
with \(\delta_j\le V\), bounds \(Z_j\) on a tail.  Some value of the
finite-valued sequence \(\delta_j\) occurs infinitely often; (E3)
follows on that subsequence.  This proves every implication.

## Separator instance \(V=4\)

### Exact affine survivor normal form

**Ladder label: candidate elementary derivation, machine-checked on a
complete residue period.**

A positive odd anchor has letter \(C=(4,2)\) exactly when

\[
x=128u+79,\qquad u\in\mathbb Z_{\ge0}.
\]

Indeed \(x+1=16m\) with \(m\) odd, and
\(v_2(81m-1)=2\) iff \(m\equiv5\pmod8\).
The two macro maps on anchor values are

\[
F_{CA}(x)=\frac{729x+905}{512},\qquad
F_{CB}(x)=\frac{2187x+2971}{1024}.
\]

Demanding that the output be the next \(C\)-anchor,
\(F(x)=128v+79\), gives, respectively,

\[
729u+141=512v,\qquad 2187u+741=1024v.
\]

Solving these odd-coefficient congruences yields the exact induced
branches

\[
\begin{array}{ll}
Q_0=CA:&u=512a+299\longmapsto v=729a+426,\\
Q_1=CB:&u=1024a+945\longmapsto v=2187a+2019.
\end{array} \tag{S}
\]

The intermediate anchor is respectively \(11\bmod16\) (letter \(A\))
or \(7\bmod32\) (letter \(B\)), so (S) is an iff, not merely a
necessary endpoint congruence.  Modulo \(1024\), the complete domain is
the three classes \(299,811\) for \(Q_0\) and \(945\) for \(Q_1\).
Both outputs satisfy

\[
v\equiv21\pmod {27}. \tag{S27}
\]

Consequently every survivor after its first macro lies in that fixed
3-adic slice.  Intersecting (S) with (S27) sharpens the next transition
to

\[
\begin{array}{ll}
u=13824b+4395&\longmapsto v=19683b+6258,\\
u=27648b+4017&\longmapsto v=59049b+8580.
\end{array}
\]

Thus separator realization is exactly the existence of a
nonnegative-integer orbit surviving forever under these two sparse
affine branches.  This normal form exposes both completions sharply
(a \(2\)-adic domain of density \(3/1024\), followed by the forced
\(3\)-adic slice), but it does not itself exclude a survivor.  Proving
that this survivor set is empty is another exact form of the same
uniform obligation, not yet a reduction to a known theorem.

**Ladder label: finite exhaustive computation, executed here; no
asymptotic inference.**

For \(Q_0=CA,Q_1=CB\), with
\(A=(2,1),B=(3,1),C=(4,2)\), the driver exhausts every binary code
through 18 macros.  It checked 1,048,572 letter prefixes and all
\(2^{18}=262,144\) terminal codes.  Every prefix passed A1, (U+), (1),
(2), exact endpoint valuation bookkeeping, and reconstructed CLOSURE.
The final minimum over all terminal prefix cylinders is

\[
5\,232\,865\,939\,422\,905\,485\,557\,157\,476\,364\,108\,269\,441\,619\,407
\]

(152 bits), attained by code `001010010100111111`.  The independently
composed affine survivor cylinders impose the exact next-\(C\)-anchor
condition as well.  Their stronger horizon-18 minimum is

\[
240\,581\,296\,654\,689\,464\,261\,141\,698\,613\,899\,986\,860\,422\,322\,383
\]

(158 bits), attained by code `100010100001000110`.  Consequently any
positive integer realizing an infinite separator word must be at least
this latter integer.  The smallest terminal \(Z_j\) is the exact fraction
stored in `assets/results.json` (approximately
\(2.08146\cdot10^{45}\)); the minimizing code is
`110001100001100000`.  No branch kept \(n_j\) unchanged for more than
four consecutive letter extensions within this tree.

This does **not** kill the separator family.  The minimizing codes
change with the horizon, and a sequence of finite lower bounds supplies
no word-uniform asymptotic estimate.  The precise unresolved obligation
is

\[
\forall b\in\{0,1\}^{\mathbb N},\qquad
Z_j(b)\longrightarrow\infty.
\]

By the theorem above, that obligation is exactly separator
nonrealizability, not a discounted surrogate.  The finite code tree
only verifies a realizer-free initial range; the adaptive infinite
branch remains the obstruction.

## Sign and scope audit

The `+1` enters twice: it makes every \(\Gamma\)-increment strictly
positive, and it is the `+M_j` in (U+), representing
\(M_j(x_j+1)\).  On the \(3x-1\) twin both signs change; the real
ledger limit lies on the other side and this proof's positive
\(\Gamma\) bounds cannot be transported.  The ghost has no positive
integer cylinder realizer, so it satisfies the repulsion conclusion
rather than contradicting it.  The statement is wordwise universal;
there is no almost-all/all transition.

Evidence and exact re-run command are in `FORMULATION.md`.
