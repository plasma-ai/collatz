---
name: theory/g0_cycles/L9046_balanced_core_substitution/_proof
desc: "A balanced nonbinary core gives an exact conditional substitution on divisible two-runs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9046_balanced_core_substitution/_proof

***

Let Z be any positive nonbinary word of length d and sum 2d. Write
B=4^d-3^d, M=(N(Z)+B)/2, and reduce lambda=M/B=a/q. Put
mu=lambda-1 and phi(x)=lambda(x+1)-1. Then

    phi T_1 = T_1 phi,
    T_Z = phi T_(2^d) phi^{-1}.                         (6)

The first identity uses the fixed point -1 of T_1; the second follows by
matching slope 3^d/4^d and intercept N(Z)/4^d. Consequently any cyclic
concatenation of blocks 1^{r_i}2^{d m_i}, r_i,m_i>=1, has the target obtained
by replacing each 2^{d m_i} by Z^{m_i}, with

    q N_target = a N_source + (a-q)D.                  (7)

Counts are unchanged and the target is nonbinary. For a complete ordinary
source, the target is ordinary exactly when x=-1 mod q at a boundary.
This condition is automatic when gcd(q,D)=1: modulo q every two-run block
is identity and every one-run fixes -1, so the whole source equation gives
D(x+1)=0 mod q. In general it forces only q/gcd(q,D) to divide x+1; the
remaining admission is a real gap, not a consequence of separate residues.

Since q divides B, q is prime to six. Also q>1: q=1 would make N(Z)/B an
ordinary positive balanced cycle. For its positive odd integer states x_i,
4^d=product_i(3+1/x_i)<=4^d forces every x_i=1, hence Z all twos,
contrary to the hypothesis.
For an admitted ordinary binary source with at least one one, A<2K, so the
target cannot be the positive-one cycle. Primitive rank strictly decreases.

Useful exact examples, all tested on mixed one-run lengths and repetitions:

| Z | q | a | Native balanced cycle |
|---|---:|---:|---|
| 13 | 7 | 6 | 5,11 under 3x+7 |
| 132 | 37 | 34 | 31,65,29 under 3x+37 |
| 1232 | 25 | 22 | 19,41,37,17 under 3x+25 |

For q=7, if every two-run is even, admission is automatic unless the total
number R of ones is divisible by six. For q=37 and two-runs divisible by
three, it is automatic unless 36 divides R. These assertions follow from
the orders of 3/2 modulo 7 and 37. The 25 example escapes the at-most-one-five uniform-tail barrier, but needs x=-1 mod 25 and four-divisible
two-runs; it is not an unconditional binary supplier.


To justify the admission condition directly, divide the complete identity
by D for an ordinary source x=N(w)/D. The target value is
(a(x+1)-q)/q, which is integral exactly when q divides x+1 since
gcd(a,q)=1. Reducing the undivided integer identity modulo q gives
D(x+1)=0 modulo q. This is a statement about one complete source,
not an independent choice of boundary residues. Once admitted, literal
positive exponents give integrality at every rotation. Repeated sources
must first be reduced to their primitive roots before rank is compared.

The balanced 3x+7, 3x+37 and 3x+25 cycles are controls for the coefficient
forcing, not ordinary 3x+1 inputs. The positive unit-three argument for
A<2K and primitive rank is used only after whole-source admission.
