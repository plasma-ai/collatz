---
name: theory/models_computation/L9731_long_run_transient_exit/_proof
title: "Long-P transient states and their native Q exit: proof"
desc: "An infinite height-decreasing native transient has an explicit Q exit and exact count debt, but finite ordinary fixtures reach the terminal cycle."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Long-P transient states and their native Q exit: proof

***

Assume every normalized source cut mentioned below, including the output of P^r and any following Q, is a positive integer congruent to10 modulo13. Put z=(13x-319)/93312, and that the chosen target input H(z) or G(z) is a positive odd integer. The source has the actual native prefix under discussion. Use L9717's states in normalized coordinates, with L=16628004660076039:

    mu=L/(16*13*3^21),
    H(z)=mu*z+3878620049053/135984591639,
    G(z)=mu*z+3728949257341/135984591639.

The two constant terms have exact native tails to 1/13:

    H-tail = 1,2,2,1,2,1,2,3,1,1,2,1,1,2,5,2,2,1,6,6,1,1,6
             (23 odd steps, 52 halvings),
    G-tail = 1,2,3,1,1,2,1,1,2,5,2,2,5,2,1,1,3,1,1,3,2,6
             (22 odd steps, 48 halvings).

The rational 1/13 has native exponent 4. This is used to derive finite
row identities, never as an ordinary nonterminal cycle.

An actual source P^r input has 2^(8r)|z. Since v2(mu)=-4, its target
input agrees with the corresponding constant through 8r-4 binary bits.
For every r>=8 the following target prefixes are therefore native:

    H-tail followed by 2r-15 copies of exponent 4,
    G-tail followed by 2r-14 copies of exponent 4.

Before each target exponent e in this prefix, the perturbation has valuation strictly greater than e: the initial difference has valuation at least8r-4 and every cumulative target sum is at most8r-8. Thus every displayed exponent is exact, not merely a divisibility lower bound. Each prefix has type (2r+8,8r-8), and both give the exact same endpoint

    R_r(z')=mu_r*z'+1/13,
    z'=P^r(z),
    mu_r=16L/(13*3^(3r+13))=256*3^(8-3r)*mu.       (T1)

All productions of each fixed tail, and the first subsequent exponent-4
step, are below T(x(z)) for z>=10, by exact affine slope and endpoint
comparisons. The later exponent-4 steps decrease labels above 1/13,
so this charges every production for all r, not just the tail. It
also keeps them below the unchanged global source maximum.

The source output has 3^(5r)|z' and z'=10 modulo13. Since L=9 modulo13,
(T1) is a positive odd integer there, and exceeds 1. In x coordinates
the coefficients of R_r belong to Z[1/6]; the apparent factor 13 in
its constant term cancels. Input H/G integrality is a separate guard:
it is not inferred merely from an integral endpoint. The certificate constructs actual ordinary finite sources with incoming AA for H or AB for G and a long outgoing P-run, and checks input integrality and every native label. The general statement is conditioned on the input state itself being a positive odd integer; endpoint integrality alone is not its justification. No finite source is called a cycle.

The family has the exact ladder step

    R_r -- source P / target (4,4) --> R_(r+1).

After P^r the target is short by 3r-8 odd steps and 8 halvings. Thus
this is a **transient with count debt**, not an admissible recurring
constructor. A closed supplier must restore both numbers.

## Same-type long-run extensions

Starting from either H or G, there is no same-type target row for
P^rQ when r>=8, even if its output affine constant is unrestricted. An additional finite certificate gives the same failure for r=3,...,7 when the next source letter is P; that following-P guard is part of this finite statement. For r>=8 the prefix in (T1) already consumes 8r-8 halvings in 2r+8
odd steps. A P^rQ row of type (5r+7,8r+11) would have only 19
halvings left for 3r-1 further odd steps. Since every odd step costs
at least one halving and 3r-1>19, it is impossible. This closes the
infinite range; the scan through r=64 is only a diagnostic.

It follows that simply adding offsets at the end of longer P-runs
cannot extend L9717 while keeping each such row's type. The missing
input is not a longer same-type parser: the construction needs a
different entry or genuine count restoration across a larger source.

## Q exit and count restoration

At a maximal P-run exit the actual Q input has
3^7 z'=-1 modulo2^11. Formula (T1) gives

    v2(3R_r(z')+1)=4+v2(Lz'+3^(3r+12))
                  =6 if r is even, 5 if r is odd. (T2)

The last equality follows already modulo8 after multiplying the inner
quantity by 3^7: L=7 modulo8, while 3^(3r+19) is 3 or 1 modulo8.
Let a_r denote the exponent in (T2). The one-step Q exit is

    J_r(z'')=mu'_r*z''+nu'_r,
    z''=Q(z'),
    mu'_r=mu_r*2^(11-a_r)/3^6,
    nu'_r=2^(4-a_r)/13-mu'_r/2048.                 (T3)

The coefficients are positive at r=8 and r=9 and remain so on each parity class as mu_r decreases geometrically; the exact rational comparisons are retained in the certificate. The actual output is a positive odd integer, and its one unhalved production is below the same original
height bound. This is a native exit through the expanding letter Q. **J_r is not a proved recurring compatible state.** The accumulated deficits are now 3r-2 odd steps and
19-a_r halvings. No count has been dropped.

A pure Q^s return from R_r to H or G with both deficits restored is
impossible for every s>=1. Write b=2187/2048 and nu for either H/G
constant. The required target slope and translation would be

    a_t=(mu/mu_r)b^s,
    beta_t=nu-mu/139+b^s*(mu/139-(mu/mu_r)/13).

The two parenthetical terms are negative: nu-mu/139<0 and
mu_r<139/13. Thus beta_t<0, whereas every positive exponent word
has a strictly positive translation. This is an algebraic obstruction
to this count-restoring identity, not an ordinary-cycle exclusion from
a negative real fixed point. Pointwise closures with different total
counts are outside its claim.

The retained finite mixed-return test returned to H/G after either

    Q P^h Q T, 1<=h<=1024, T in {AA,AAA,ABB},
    Q (A B^j)^k AA, 1<=j<=64,
      k in {1,2,3,5,8,13,21,34,55}.

For r in {8,9,10,12,16}, both return states were tested. If a source
exit has type (n_s,E_s) and normalized numerator C_s, exact debt
repayment forces

    n_t=n_s+3r-8, E_t=E_s+8,
    N_t=2^E_t*nu-3^n_t/13+256*mu*C_s.

There were 36480 candidates: 18239 nonintegral numerators, 7389
nonpositive numerators, 2 impossible count budgets, and 10850 positive
integral numerators whose unique native decoder failed. No decoded
exit was found. This decides only the displayed families and returns
to H/G; it is not a theorem that no source-dependent mixed exit exists.

## Terminal counterexamples and the open return

The conjectured shortcut "the reached R_r state itself excludes the
terminal cycle" is **false**. All ten actual finite-source fixtures
(H and G, r=8,9,10,12,16) enter R_r above 1 and then reach 1, in
260--479 additional odd steps. Every production through that terminal
arrival remains below T at the source's long-P-run entry. Thus even
ordinary integrality, the deep congruence

    13R_r(z')=1 modulo3^(2r-13),

and the whole-height charge do not supply nonterminality by themselves.
For example the G, r=8 fixture has

    source entry x=23977823907737252030059503773241730189673425490290555,
    reached R_8=100063670697215779082920289385837791667041951125,

which reaches 1 in 319 more odd steps. The complete exact source,
target prefix, endpoint, counts and maxima are reconstructed from the
small defining word in the retained `evidence/util/press_math.py`; the values alone are not the
evidence. This does not refute a guard using the complete cyclic source.

The remaining candidate is the explicit variable-center family J_r in
(T3), outside the old H/G return search. Its first native Q exit and height bound are proved above. To turn it into a supplier still requires a
source-dependent mixed return that restores both deficits and remains
ordinary and nonterminal, or a complete-source terminal-rejection
invariant. Merely enlarging the fixed H/G parser is not that input.
