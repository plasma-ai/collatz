---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin
title: "The fixed determinant margin at the full conductor"
desc: |
  A signed relation modulo a divisor g of 2^A-3^K, of determinant N at
  most AK, gives log2(g) < (A+N/K)/2+1. At g = Delta this bound and the
  L328 width bound involve only (A,K), so no relation with N <= 3AK/4
  exists modulo Delta once A >= 88+112 log2 K, cycle or not; below
  A = 2048, with Delta > 1, one exists only at (K,A) = (1,3), (2,4),
  (3,5), (5,8). Extracting the margin on survivors is excluding them.
  The least N is the order of <2,3> in (Z/Delta)^x modulo +-1, doubled
  at one small cell.
tags: []
sources: []
created: 2026-10-20T20:00:00Z
updated: 2026-11-25T14:15:46Z
---

# The fixed determinant margin at the full conductor

**Standing.** This elementary argument is Plasma AI's own deduction,
author-recorded and not independently reviewed. It sharpens the
quantitative consumer in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_sketch|whole-conductor
sketch]]. It proves an implication from a supplied relation, not the
existence of one. It also proves that at the full conductor the
relation does not exist on an explicit range of cells: there the
consumer and the L328 width bound involve only the exponent cell, so
the fixed margin fails modulo \(\Delta\) whether or not the cell
carries a cycle. On the integral domain \(g=\Delta\), so extracting
the margin on that range is the same as excluding every survivor
there; it is not an intermediate step toward L526. The source
qualifications are stated below; L526 remains open.

## Reducing a supplied signed relation

Let \(A,K\) be positive integers with \(2^A>3^K\), and let
\(g>1\) divide \(\Delta=2^A-3^K\). Suppose
\[
 2^u3^v\equiv\sigma\pmod g,\qquad \sigma\in\{1,-1\},
 \qquad 0<N=|Av+Ku|\le AK.                                  \tag{1}
\]
The modulus is prime to 6, so negative exponents are legitimate.
Inverting the relation if needed makes \(Av+Ku=N>0\), without
changing \(\sigma\). Subtract a multiple of \((A,-K)\) and write
the resulting vector as \((r,s)\), where
\[
 0\le r<A,\qquad As+Kr=N,
 \qquad L=\frac{A+N/K}{2},\quad N/K\le L\le A.                 \tag{2}
\]
Both \((r,s)\) and \((r-A,s+K)\) have sign \(\sigma\) modulo
\(g\) and determinant \(N\).

If \(r\le L\), use \((r,s)\). When \(s\ge0\), its positive
monomial is at most
\[
 2^r3^s\le2^{r+(A/K)s}=2^{N/K}\le2^L.
\]
When \(s<0\), clearing denominators gives \(2^r\) and
\(3^{-s}\), and
\[
 3^{-s}\le2^{-(A/K)s}=2^{r-N/K}\le2^L.
\]
If \(r>L\), use \((r-A,s+K)\). Its first exponent is negative
and its second is positive. Clearing denominators gives
\(2^{A-r}\) and \(3^{s+K}\); both are at most
\[
                  2^{A+N/K-r}<2^L.                            \tag{3}
\]

In all cases there are positive integers \(P,Q\le2^L\) with
\(g\mid P-\sigma Q\). Their difference for sign \(+1\) is
nonzero by unique factorization: equality would force the exponent
vector to be zero, contradicting \(N>0\). The negative sign gives
a positive sum. Also \(P\ne Q\), so the sum is strictly smaller
than \(2^{L+1}\). Consequently
\[
 \begin{aligned}
 \sigma=+1 &: \quad \log_2 g<L,\\
 \sigma=-1 &: \quad \log_2 g<L+1.                              \tag{4}
 \end{aligned}
\]
For any fixed \(0<\eta<1\), the bound
\(N\le(1-\eta)AK\) therefore gives
\[
                  \log_2 g<(1-\eta/2)A+1.                     \tag{5}
\]
No multiplicative-group order estimate or doubling of the signed
relation is required. A merely unspecified quadratic bound on \(N\)
does not imply a useful margin in (5).

Nothing in (1)--(5) refers to a word or a cycle. They use only
\(2^A>3^K\) and \(g\mid\Delta\), which makes \(g\) prime to 6
and gives \(2^A\equiv3^K\pmod g\).

## The margin at the full conductor

Use exactly the domain \(\Omega\setminus\mathcal E\) of the
combined sketch: primitive positive words other than \((2)\), with
\(\Delta>0\) and \(\Delta\mid\rho\), after subtracting only the
stated, qualified exclusions. There is no new exclusion in this
definition. On an actual survivor, \(g=\Delta\) and \(K<A<2K\).
Also \(g>1\): if \(2^A-3^K=1\), reduction modulo 8 rules out
\(A\ge3\), leaving only \((A,K)=(2,1)\) and the excluded word
\((2)\).

The width derivation in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/one_defect_uck_rung/uniform_closure|one-defect
closure]] consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective
measure]] to give
\[
               \log_2\Delta>A-10-14\log_2K.                   \tag{6}
\]
Its width lemma holds at every positive cell: it applies L328 at
\((p,q)=(A,K)\) and uses nothing about a word.
L328 is tier 1 for its recorded derivation from Rhin's published
Proposition; that tier does not verify Rhin's proof or computation.
Its Lean declaration proves the measure without that Proposition and
passes the axiom audit, but no whole-statement fidelity audit of it
is retained.

Now take \(g=\Delta\) in (4), and suppose a relation (1) modulo
\(\Delta\) has
\[
                             N\le3AK/4.                       \tag{7}
\]
Then (4) gives \(\log_2\Delta<7A/8+1\). This contradicts (6)
whenever
\[
                       A\ge88+112\log_2K.                     \tag{8}
\]
Neither (4) nor (6) uses a cycle. Hence at every positive cell
satisfying (8), no signed relation modulo \(\Delta\) satisfies (7),
whatever words the cell holds. For sign \(+1\) alone the threshold
is \(80+112\log_2K\). In particular \(A\ge2048\) suffices for
(8). To check this without decimal
logarithms, take \(2^j\le A<2^{j+1}\), where \(j\ge11\).
Since \(K<A\) at every positive cell,
\[
 88+112\log_2K<88+112(j+1)<2^j\le A.
\]
The middle inequality holds at \(j=11\); doubling its right side
dominates the increment 112 at each successive \(j\).

More generally, (5) and (6) show that a relation modulo \(\Delta\)
with \(N\le(1-\eta)AK\) requires \(A<(22+28\log_2K)/\eta\).
Without a fixed margin, the same comparison gives, for every signed
relation modulo \(\Delta\) with \(0<N\le AK\),
\[
             N>AK-(22+28\log_2K)K.                            \tag{9}
\]
For sign \(+1\), 22 improves to 20. This is a property of the
modulus \(\Delta\) at the cell, not a condition imposed by a cycle;
a cycle enters only by making \(g=\Delta\).

On an actual survivor \(g=\Delta\), so a relation (1) with (7)
supplied at a survivor is a relation (7) modulo \(\Delta\). Let
\(\mathcal S\) be the set of survivors whose cell satisfies (8).
The statement that every member of \(\mathcal S\) supplies such a
relation holds exactly when \(\mathcal S\) is empty: the comparison
above gives one direction, and the other is vacuous. At
\(g=\Delta\) the existence of the relation depends only on
\((A,K)\), and under (8) it fails. No property of a word can
supply it, and any proof that survivors supply it is a proof that
there are none on that range. Read instead as a statement about a
wider class of words, the premise asks for more than the exclusion:
by (4) it forces \(\log_2g<7A/8+1\) for every word of the class at
cells satisfying (8), while excluding survivors needs only
\(g<\Delta\). The tier-0
[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|L725
words, primitive and positive with almost full gcd]], exceed that
bound for \(n\ge16\).

If \(A<2048\), then \(K<2048\). The already consumed
[[../library/hercher_2023_no_mcycles_91/_index|Hercher all-cycle
odd-period floor]] excludes this range: Corollary 24, Table 1, the
final all-\(m\) row on printed page 16 of the JIS version gives more
than \(7.20\cdot10^{10}\) odd members for a nontrivial cycle.
This is the same statement used in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/integral_cycle_bound|seventeen-defect
comparison]], at claims-checked source standing with its cited proof
and computational inputs unverified here. The JIS Definition 4 uses
\(695\cdot2^{60}\), the held arXiv v3 uses \(704\cdot2^{60}\),
and the consumed all-\(m\) row agrees. Neither the at-most-91-minima
theorem nor a raised L4 or \(2^{71}\) premise is substituted.
Below \(A=2048\) the last section makes the floor unnecessary for
this consumer: by (13) and the 45-word check, no survivor there
supplies (7). This excludes no survivor.

With the floor consumed, every actual nontrivial cycle has
\(K>7.20\cdot10^{10}\), hence \(A>K>2048\), and its cell
satisfies (8). The premise that every survivor supplies (7) is then
equivalent to the emptiness of \(\Omega\setminus\mathcal E\), which
on the stated qualified exclusions is L526. Without the floor, the
premise is equivalent to the absence of survivors at every positive
cell, on L328 for \(A\ge2048\). In either form the fixed margin restates
the target rather than reducing it. No extraction is supplied by this
argument or by the
[integer-firing construction](_index.md).

## The least determinant at the full conductor

At \(g=\Delta>1\) the margin (7) is a bound on the order of a
subgroup. Let \(\Lambda\) be the set of integer vectors \((u,v)\)
with \(2^u3^v\equiv\pm1\pmod\Delta\). It is the kernel of
\((u,v)\mapsto2^u3^v\) from \(\mathbb Z^2\) to
\((\mathbb Z/\Delta)^\times/\{\pm1\}\), so its index is \(|H|\),
where \(H\) is the image of the subgroup generated by 2 and 3. It
contains \(w=(A,-K)\). Write \(w=cw_0\) with \(w_0\) primitive in
\(\Lambda\), and complete \(w_0\) to a basis \((w_0,b)\) of
\(\Lambda\), so \(|\det(w_0,b)|=|H|\). For
\(x=(u,v)=\alpha w_0+\beta b\),
\[
 Av+Ku=-\det(x,w)=-c\beta\det(b,w_0).
\]
The determinants of relations are therefore exactly the multiples of
\(c|H|\), and the least positive one is
\[
                     N_{\min}(A,K)=c\,|H|.                    \tag{10}
\]

The content \(c\) is 1 except at \((K,A)=(2,4)\), where \(c=2\).
If \(c\ge2\), put \(a=A/c\) and \(k=K/c\); then \(\Delta\)
divides \(2^a-3^k\) or \(2^a+3^k\). But \(0<2^a-3^k<\Delta\),
and factoring \(\Delta=2^{ac}-3^{kc}\) gives
\(\Delta\ge(2^a-3^k)(2^a+3^k)\), with equality only for \(c=2\).
So \(c=2\) and \(2^a-3^k=1\). Reduction modulo 3 makes \(a\)
even, and \((2^{a/2}-1)(2^{a/2}+1)=3^k\) forces
\((a,k)=(2,1)\). There \(\Delta=7\) and \(2^2\equiv-3\).

Thus at the full conductor (7) asks that \(c|H|\le3AK/4\): an
upper bound on the order of \(H\), a subgroup of
\((\mathbb Z/\Delta)^\times/\{\pm1\}\) that the cell alone
determines. Whenever \(c|H|\le AK\), (9) bounds it from below.

The [exact census](evidence/_index.md) computes (10) at all 401
positive cells with \(A\le36\) and \(\Delta>1\). It confirms each
value by an exhaustive search of every determinant up to \(AK\) and,
for \(\Delta<2^{20}\), by listing the subgroup. The margin (7) holds
at only four of these cells, \((K,A)=(1,3),(2,4),(3,5),(5,8)\).
The strip \(K<A<2K\) contains 78 of the cells, and the margin fails
at 76 of them; the exceptions are \((3,5)\) and \((5,8)\). At all
but six of the 401 cells, \(N_{\min}>AK\). Every cell has
\(A<88\), so (8) holds at none of them: the census is not an
instance of the proved implication. By itself it shows only that the
margin is also absent at almost every small cell; the last section
closes the whole range below \(A=2048\) with (4) and exact
computation, without a source input.

The [exact evidence](evidence/_index.md) checks the reduction on a
finite box with both signs, inversions and shifts, and recomputes the
census. The arguments above, not the sampled box or the census, prove
(4)--(10). No original denominator is replaced by a subword, a
cofactor or a normalized carry.

## Divisors of the conductor and the cells where the margin holds

The argument for (10) uses only \(g\mid\Delta\) and \(g>1\). For such
\(g\), let \(\Lambda_g\) be the lattice of integer vectors \((u,v)\)
with \(2^u3^v\equiv\pm1\pmod g\), let \(H_g\) be the image of the
subgroup generated by 2 and 3 in
\((\mathbb Z/g)^\times/\{\pm1\}\), and let \(c_g\) be the content of
\((A,-K)\) in \(\Lambda_g\). The determinants of signed relations
modulo \(g\) are then exactly the multiples of
\[
                    N_{\min}(g)=c_g\,|H_g|.                   \tag{11}
\]
If \(g'\mid g\), then \(\Lambda_g\subseteq\Lambda_{g'}\), so every
multiple of \(N_{\min}(g)\) is a multiple of \(N_{\min}(g')\):
\[
                    N_{\min}(g')\mid N_{\min}(g).             \tag{12}
\]
Within a cell the least determinant is largest, in the order of
divisibility, at the full conductor.

By (4), a relation with (7) modulo a divisor \(g\) forces
\(g<2^{7A/8+1}\). No divisor at or above \(2^{7A/8+1}\) has one, and
this uses no source. The conductor itself is at or above that bound
at every positive cell with \(47\le A<2048\). Indeed the comparison
of \(\Delta^8\) with \(2^{7A+8}\), in exact integers, gives
\(\Delta<2^{7A/8+1}\) at only 33 of the 1321484 positive cells with
\(\Delta>1\) and \(A<2048\), and the largest of the 33 is
\((K,A)=(29,46)\). An exhaustive search of every determinant up to
\(AK\) at those 33 cells finds a relation at six of them and the
margin (7) at four. With (8) for \(A\ge2048\) this gives the complete
list: a signed relation modulo \(\Delta>1\) satisfies (7) at exactly
the positive cells
\[
              (K,A)=(1,3),\ (2,4),\ (3,5),\ (5,8).            \tag{13}
\]
The list is exact below \(A=2048\). From there on it rests on L328,
as qualified above. The four cells hold 45 positive words, counting
rotations separately (12 up to rotation). The only one with
\(\Delta\mid\rho\) is \((2,2)\) at \((2,4)\), the square of the
excluded word \((2)\).

Proper divisors can satisfy (7). At the 401 census cells the
conductors have 3042 proper divisors greater than 1 in all, and (7)
holds modulo 754 of them. The largest is 16105, at
\((K,A)=(21,35)\) with \(\Delta=23899385165\). By (4) such a relation
bounds the divisor and nothing else.

The same lattice at an attained integral word of the \(3x-1\) map
shows no margin either. The cycle of 17 has word
\((1,1,1,2,1,1,4)\), \((K,A)=(7,11)\) and conductor
\(3^7-2^{11}=139\). There \(|H|=69\), the whole of
\((\mathbb Z/139)^\times/\{\pm1\}\), and the least determinant is
\(69>3AK/4\). This is a control on a different map, not a statement
about positive cells.

The program `margin_range.py` in the
[exact evidence](evidence/_index.md) recomputes every figure of this
section. The arguments above prove (11), (12) and the bound on
divisors; the list (13) below \(A=2048\) is a finite exact
computation.

**Post-mortem.** The plan was to extract (7) from an integral word
and let (4) contradict (6). It fails at the extraction, for a reason
that the consumer itself supplies. A signed relation modulo \(g\)
depends on the word only through the number \(g\). By (12) it is
hardest to have at the full conductor, and exact integrality puts
\(g\) there. By (13) it is then present only at four small cells,
none of which holds a primitive integral word. Neither a weaker
determinant bound nor a proper divisor repairs the plan: by (9) no
relation modulo \(\Delta\) has a determinant for which (4)
contradicts (6), and (4) bounds only the divisor it is given. A
surviving construction must produce an object that still depends on
the word when \(g=\Delta\), or a statement about the cell whose truth
is still open. This is a proved obstruction to the extraction, at
author-recorded standing, not an obstruction to excluding cycles. The
[route's post-mortem](../post_mortem.md) records what stands and the
decision.
