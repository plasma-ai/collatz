---
name: theory/g0_cycles/shifted_gcd/L11933_long_periodic_source_criterion/_proof
title: "Proof of exact long-periodic source criterion"
desc: "Exact argument and scope controls."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Proof of exact long-periodic source criterion

***

Let a=3^266,b=2^422, K=5C with the actual C of L11928. The original
maps in reduced coordinates are z -> 3^(266+x)z/2^(422+x)+C, x in
{0,1}, with exact input valuations 422+x. For a word w, use products
P,Q, full intercept S and D=Q-P>0. Its rational closed phase is C*S/D.
D is prime to six. The complete past and future impose a simultaneous
residue rho_C modulo a product M of powers of two and three. Its periodic
closed phase satisfies those congruences, so

    D*rho_C-C*S=M*y,             y an integer.          (1)

The same holds at every cyclic phase, by rotating w.

## Exclusion implies the bound

At radius j=m-1, the complete future has length m and the past length
m-1 with its additional a condition. Direct multiplication gives
M=2PQ/3^x for the current letter x. Hence M>=2PQ/3, and M increases
with the radius. On the other hand

    S/(PQ)=sum_(i=1..m) 1/(P_i*Q_suffix_i)
            <=m/a^m<=1/a.

Here b>a, so each denominator in the sum is at least a^m. The exact
constant comparison 3K<2a gives KS<2PQ/3<=M, and in particular CS<M.

Assume exclusion at this word. Then y in (1) is nonzero. Since
rho_C>=0 and CS<M, it cannot be negative, so y>=1. Also CS>0, and thus

    M/rho_C<D<2^(423m)<=2^(423(j+1)).                   (2)

The positivity of rho_C follows as well from (1). Taking logarithms
proves the stated strict bound for every such long periodic window,
whether or not it satisfies 5rho_C<M.

## The bound implies exclusion

Suppose D divides CS. Its closed rational phase is a positive integer;
all rotated phases are integers with the exact guards. This also follows
directly from the full word sum: D is prime to six and the first dyadic
valuation of each rotated S is its prescribed input exponent. Thus the
word gives an ordinary cycle at C. In original coordinates every Z=5z.

Repeat the full contexts of any phase. Once their moduli exceed 5z,
the least simultaneous residues equal the same fixed integer z and are
qualified. Every increase of radius multiplies M by at least ab. The
exact comparison 3^1330>2^2108 gives ab>2^(4218/5), so log2(M/z)
grows by more than 843.6 per radius step. It eventually exceeds
423(j+1), contrary to the required bound. Hence no such closed phase
exists. This proves the converse, including the version restricted to
qualified windows and the single-period closing case.

## Quantifiers and controls

In context-length notation |ctx|=2j+1, the right side is
(423/2)|ctx|+423/2. The restriction j>=m-1 is essential to this proof.
An unrestricted bound log2(M/rho_C)<=lambda|ctx|+kappa with
lambda<421.6 is sufficient but not proved here, and no converse from
cycle exclusion to that all-context assertion is supplied. Merely saying
that a context belongs to some positive periodic word imposes no useful
restriction: enough A padding embeds any finite context in one.

The exact evidence checks 1269 positive-word/radius pairs, with word
length at most eight and radii m-1,2m,3m. Four changed-offset ordinary
cycles violate the bound at larger radii as expected. A bounded nested
sequence of least ordinary residues eventually fixes one integer source;
with future lengths growing it supplies a forward infinite path, and
with both sides growing a bi-infinite path. Excluding all such paths is
not supplied merely by the cycle statement. Neither finite tests nor
this equivalence establish the target at the actual C.
