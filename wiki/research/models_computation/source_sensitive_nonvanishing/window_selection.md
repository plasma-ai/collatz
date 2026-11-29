---
name: research/models_computation/source_sensitive_nonvanishing/window_selection
title: "Window selection with an original source price"
desc: "A nonzero kernel direction must pay the fixed source; eventual noncollision and coarse normal-order density do not bound the last weighted minimum."
tags: []
sources: []
created: 2026-10-28T22:54:28Z
updated: 2026-11-29T08:31:40Z
---

# Window selection with an original source price

***

Keep `zeta=x+1=36t-4`, `s_i=d_i-8=1-epsilon_i`, and
`Z_i=115zeta_i+172`. Then

    qZ_(i+1)-pZ_i=-4140s_i.

For the length-L constant-window lattice Gamma_(T,L), put

    sum_i gamma_i s_(i+j)=t(gamma), 0<=j<L,
    H_lambda(gamma)=sum_i |gamma_i|lambda^i,
    Y(gamma)=sum_i gamma_i Z_i-36t(gamma).

All endpoints through T+L are retained. Exact iteration proves

    q^L | Y(gamma),
    |Y(gamma)| <= (115zeta_0+208)H_lambda(gamma).             (W1)

The constant 208 follows from `Z_i<=lambda^i Z_0` and `36|t|<=36H_lambda`.

Let C have rows `s_(i+j)-s_i`, `1<=j<L`, and let f_i=Z_i-36s_i. If
Y vanishes on the whole rational kernel of C, then f is in its row space.
Applying `qE-p` to that row identity gives a nonzero recurrence of degree
at most L for s on rows `0,...,T-1`. Nonzero follows by back substitution:
the coefficients of the row combination must all vanish if the resulting
polynomial vanishes identically, leaving the nonzero term 4608(X-1).
Consequently, if

    D_L=det(s_(i+j))_(0<=i,j<=L) != 0, T>=L+1,

then Y is nonzero on some kernel direction, and the last weighted
successive minimum satisfies

    (115zeta_0+208) mu_(T,L) >= q^L.                         (W2)

This proves existence of a nonzero direction, not that every gamma or
every reduced basis vector is nonzero. It leaves the three zero fixtures
untouched. The integer kernel spans the real kernel because C is rational.

The repetition lemma is also valid: an actual y-source with a prefix
agreeing with `UV^infinity` through N letters, `|U|=a, |V|=b`, obeys

    q^N <= p^a(p^b-q^b)(y0+1).

The periodic rational source is in [-1,0], so its difference from y0>0
cannot vanish. In particular an infinite source has pairwise distinct
length-n windows at starts through floor(7.5n) for all sufficiently large n.
This is a lower-complexity bound, not an upper bound or a forced repetition.

For completeness, the Kronecker step does not need a new unrefereed premise.
If the last nonzero principal Hankel determinant has order h, solve its
h by h system for a recurrence and extend the first 2h entries. If the
first discrepancy is at 2h+j, column operations on the Hankel matrix of
order h+j+1 leave the original nonsingular h block and an antitriangular
block whose antidiagonal is that discrepancy. Its determinant is nonzero,
a contradiction. Thus the whole series is rational. A bounded finite-valued
rational sequence is eventually periodic by its finite recurrence states.
An actual positive source cannot have such a word. Therefore its set of
nonzero D_L is infinite. This gives no density bound on those indices.

The precise open WB remains

    liminf_(L in K(s)) (log2 mu_(2L,L) - 7L) = -infinity,

for every aperiodic binary word with the eventual noncollision property.
WB and W2 imply GE_bin. A stronger effective version with a linear margin
and controlled good indices would be needed to give an explicit
root-credit clock. WB's present qualitative statement does not supply that
price. No equivalence to a strictly weaker keystone has been established.

For clarity, if A(X)=sum_(1<=j<L) alpha_j(X^j-1) is the
row-space combination, the forced recurrence polynomial is

```text
Q(X)=(128X-243)A(X)+4608(X-1).
```

It has degree at most L and Q(243/128)=4608(243/128-1)!=0. The
first L+1 Hankel rows therefore rule it out. The factor q^L in Y
comes from qY_(j+1)=pY_j on the actual integral endpoints.

To derive the eventual noncollision threshold, two equal length-n
windows at starts a<a+b imply agreement with UV^infinity through
N=a+b+n. The repetition inequality gives
7n<=(a+b)log2(lambda)+log2(y0+1). When a+b<=7.5n the coefficient
7-7.5log2(lambda) is positive, so a fixed positive source forbids
these collisions for all sufficiently large n. This is a lower
complexity restriction, not a forced-repetition statement.

For a general positive y-source, Z_i=36(y_i+1) gives the same argument
without requiring an integral physical zeta coordinate. The upper
price becomes 36(y0+2)H_lambda. This is the scope used in the
published-problem implication, distinct from the native GE coset.


## Limits of finite density and weighted volume

Finite noncollision does not force a good Hankel index in the interval
needed by the original clock argument. `evidence/util/recurrences.py` retains
binary periods a of length 61 and b of length 67. Interleave them on even
and odd positions for a prefix of length B=4096, then use a fixed sampled
tail solely to test windows. This prefix is annihilated by

    (X^122-1)(X^134-1), degree 256.

Hence D_L=0 for every 256<=L<=2047. Nevertheless all length-n windows at
starts through floor(7.5n) are distinct for every tested
256<=n<=1365. The required interval roughly [0.209B,B/3] contains no
good index at all. The full periodic continuation has period 8174, larger
than B; a long recurrence need not have a short literal period.

This refutes that finite word-only density inference. It does not refute
the alternative 'pay the deficient case', nor an eventual density statement
with additional source hypotheses. It does not construct an infinite
ordinary source.

The deficient case here is paid. A squarefree common
annihilator is

    P=lcm(X^122-1,X^134-1)
     =Phi_1 Phi_2 Phi_61 Phi_122 Phi_67 Phi_134,

of degree 254 and coefficient norm 122. It fits J=3842 residual positions.
`evidence/util/cyclotomic.py` constructs one exact positive compatible source,
reconstructs that integer from the retained periods, and replays all 28672 native shortcut steps
without passing through a halt. Its source has 28669 bits, inverse root is
that same source, depth 4096 and switch count 2102. The selected ordinary
form N is nonzero and divisible by 128^3842. Its exact weighted price gives
a source bound of about 26658.63 bits. There is no contradiction because
the actual source price is larger.

[[research/models_computation/guarded_mod8_termination/pade_degenerate_windows/_index|Through a balanced block code the same interleaving reaches the 8/9 two-block model]],
where it refutes a repeat lemma for degenerate windows.

At the unchanged physical integer n=36t0-5, write

    q^h N=A_y y0+B_y,
    A_n=115A_y, B_n=251A_y+36B_y,
    A_n n+B_n=36q^h N.

After removing the entire content, the retained primitive form is nonzero
and has precision 28674. Its size is fully charged, not assumed useful at
that enormous source. This tests original-coordinate integrality and
content, not a new CRT representative per endpoint.

Exact lattice probes test dual certificates, pivot minors, Hankel
volume and sparse column relations. Integer kernel rank and membership
are checked before a reduced basis is used. Such a basis gives an
upper bound, never an optimum. A rational dual vector gives a lower
bound only with its full norm and dimension price; no converse
transference assertion is assumed. Random samples have near-coordinate
weighted bounds, while periodic-defect samples may have expensive last
directions. Neither kind establishes or refutes the eventual-noncollision
liminf. In particular determinant volume cannot replace the last
successive minimum by an average. See the deterministic lattice probe.

The coarse normal-order ratio in L10896 is a source-paid repair of the
failed word-only index shortcut. It leaves the weighted bound itself
open. Proving that a particular short relation exists, or that some
kernel direction evaluates nonzero, does not prove that both properties
hold for one affordable direction.


The epsilon-coordinate [mixed-sign lift proposal](quotient_lifts.md)
retains the exact rank-two image and the additional original-source zero
line. Its bounded-mass word-only shortcut is refuted by L10903; its
nonnegative every-normal-index shortcut is refuted by L10905. Neither is
L10901, and neither refutes the weighted liminf with growing mass. The
unconditional cofactor lift still has a superexponential loss at large
normal order. The cheap mixed-sign lift and effective original-root credit
remain the open quantities.
