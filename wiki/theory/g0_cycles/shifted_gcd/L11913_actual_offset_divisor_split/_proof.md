---
name: theory/g0_cycles/shifted_gcd/L11913_actual_offset_divisor_split/_proof
title: "Proof: The exact fixed-offset divisor split"
desc: "The actual offset has five certified prime factors, and ordinary closure splits over its 32 divisors."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# Proof: The exact fixed-offset divisor split

***

Use the conventions on the [claim page](_index.md).


## Divisibility with multiplicity

Write D=G*d0 and S=G*s0 with G=gcd(D,S), so gcd(d0,s0)=1.
Then D divides CS if and only if d0 divides C*s0, equivalently d0
divides C. Since d0 divides D, this is equivalent to d0 dividing
gcd(D,C). No prime power of D has been discarded.

Consequently the target implies exclusion at every positive offset
d dividing C, including offset one. Conversely all 32 such exclusions
imply the target. Restricting the offset-one case to gcd(D,C)=1
does not cover words with gcd(D,C)>1 and d0=1; the quantifier over
those words must remain in the divisor split.

## Exact factor certificate

The product of the five displayed distinct integers equals C. Their
primality is certified by `evidence/assets/selection_witnesses.json`
under the research owner named on the claim page. The recursive
certificate has 48 nontrivial nodes. Each node p supplies the complete
prime factorization of p-1 and an integer g satisfying

\[
g^{p-1}=1\pmod p,\qquad
\gcd(g^{(p-1)/\ell}-1,p)=1
\quad(\ell\mid p-1\text{ prime}).
\]

The leaves are p=2. To justify the criterion, take any prime r dividing p.
The order of g modulo r divides p-1, but cannot divide (p-1)/ell for
any prime ell dividing p-1. Thus its order is p-1; hence p-1 divides
r-1 and r>=p, forcing r=p. The checker independently multiplies each
factorization, checks every modular equation and gcd, and recursively
verifies its prime children. It uses no probable-prime premise.

## Scope

The algebra is valid for other offsets and multipliers as well; it supplies
no nonexistence theorem for them. The particular factors belong only to C.
The one positive ordinary integer enters when D dividing CS is interpreted
as the integer fixed phase with all prescribed rotations. The stronger
assertion d0>C is not adopted as the target.
