---
name: theory/models_computation/L9590_finite_ordinary_error_carries/_proof
title: "Proof of L9590"
desc: "The ordinary maximum makes anchor carries integral; finite physical pairs detect all possible returns and reconstruct integral certificates."
created: 2026-10-28T09:40:00Z
updated: 2026-10-28T09:40:00Z
---

# Proof of L9590

Write cyclic source indices modulo k. The source's literal identity is

    2^ell_j n_(j+1)=m n_j+s.

Given y_j odd and positive and e_j integral, put
c_j=n_j-2^e_j y_j. Since m+s>=2, the integer m y_j+s is positive
and even. Define

    t_j=v2(m y_j+s),
    y_(j+1)=(m y_j+s)/2^t_j,
    e_(j+1)=e_j+t_j-ell_j.

Then the next carry is exactly

    c_(j+1)=(m c_j+s(1-2^e_j))/2^ell_j.                 (1)

Thus the evolution uses the actual ordinary source gaps and the literal
odd target map. There is no residue-independence assumption.

## Every scale has an integer anchor seed

A closed state orbit visits source phase zero. Suppose its carry there
is a nonintegral dyadic a/2^h in lowest terms, h>=1. Since N is an
ordinary integer, N-c has valuation -h and odd part

    y=2^h(N-c)>=2(N-R)>N.

This contradicts the strict odd cap. Therefore c is an integer in
[-R,R], and N-c is positive. Its unique decomposition determines
e=v2(N-c) and y=oddpart(N-c). These are all possible anchor states;
no bound on a common dyadic scale has been imposed. The argument does
not apply to rational unit labels or formal 2-adic phases.

## Finite termination includes every winding

Starting at each anchor state, reject if |c_j|>R or y_j is outside
0<y_j<N. There are only k(N-1)/2 possible remaining pairs (j,y_j).
Their evolution is deterministic and independent of e. On the first
repeated pair, either the exponents agree, closing a full state orbit,
or they differ by a nonzero integer delta. In the latter case, the
physical pair follows its same periodic path forever and its exponent
changes by delta on each repetition. No full state can subsequently
repeat. Rejecting that seed loses no closed orbit. A later collar exit
is also harmless to this conclusion.

Every closed orbit within the collar is reached by one of the anchor
seeds, and every accepted return is checked before being used. This
proves completeness and termination for the stated family, without
claiming that some seed survives.

## Integral rows and all shortcut phases

For an accepted full-state loop choose

    b=max(0,1-min_j e_j),  C=2^b,
    epsilon_j=C c_j,       d_j=2^(b+e_j-1).

Here the index traverses the whole loop, including all source laps.
Since c_j=n_j-2^e_j y_j, every epsilon_j is an integer and every d_j
is a positive integral power of two. Equation (1) gives

    C n_j-epsilon_j=2 d_j y_j,
    s C+m epsilon_j-2^ell_j epsilon_(j+1)=2s d_j.       (2)

The loop traverses a source laps for some a>=1. Summing the exponent
increments gives sum t_j=ap; there are ak odd steps. Each literal odd
step has t_j>=1 and expands to the shortcut word 1 followed by t_j-1
zeros. All its phases are positive integers and have exactly these
parities, because t_j is the actual valuation. Closure gives, for the
entire output word u,

    (2^(ap)-m^(ak)) y_0=s S_u,

where S_u is its full affine numerator at offset one. This is literal
full-modulus integrality, not transmission only through a common factor.

Every native cycle under the stated m,s hypotheses has complete maximum
(m N+s)/2: between odd phases it only halves, and
(m y+s)/2>=y for every positive odd y. A strict odd cap therefore
gives a strict cap on every output phase, including even successors.

For a nonterminal positive unit 3x+1 source, every n_j>1. Multiplying
the source identities and canceling the phases yields

    2^p=product_j(3+1/n_j)<4^k.

Hence p<2k. The output has the same slope p/k, so its word cannot be
a repetition of the terminal type (2,1). Its least period may be
smaller than ap; no least-period increase is needed for the descent.
