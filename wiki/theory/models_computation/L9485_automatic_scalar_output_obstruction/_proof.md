---
name: theory/models_computation/L9485_automatic_scalar_output_obstruction/_proof
title: "Proof of the automatic scalar-output obstruction"
desc: "Bounded doubling limits have finite range for a synchronous function; positive odd blocks force more strict drops than that range permits."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of the automatic scalar-output obstruction

***

All automata below read least-significant-first, with numeric alignment.
Reversal of the complete convolution transfers regularity to the other
reading direction. Write |n| for binary length and give output zero length
one. The proof has two distinct pumping steps.

## A finite-range lemma for stabilized outputs

Let the graph of h be recognized by a Q-state synchronous automaton. Let
A be any set of positive integers such that, for each y in A, the sequence

    h(2^j y),       j>=0,

is eventually constant, with value c_y. Then the set of values c_y has
at most Q elements.

For each y choose j beyond its stabilization threshold with j>=|c_y|+Q.
Fix an accepting run on (2^j y,c_y). Between positions |c_y| and j-1
the input is zero and the output is padding. This interval contains a
nonempty loop at some state q_y. Split the run at the start of this loop.
The prefix has input all zeros and already contains the entire output c_y;
the suffix has output padding only and input a block of zeros followed by y.

If q_y=q_z, splice the prefix for y, arbitrarily many repetitions of its
zero-input/padding-output loop, and the suffix for z. This is an accepting
run on

    (2^(a+p*t) z, c_y),       t>=0,

for fixed integers a>=0 and p>=1. For large t the input is above z's
stabilization threshold, so functionality gives c_y=c_z. There are only Q
possible cut states. The splice preserves canonical encodings: all output
digits lie in the prefix and all nonzero input digits in the suffix.

## Every unit outside V has a stabilized doubling output

Suppose h satisfies the claimed weak and strict inequalities. Define the
regular relation

    P={(n,m): n,m outside V and h(n)>=h(m)}.

Its regularity follows by taking two copies of the functional graph,
comparing their outputs numerically and projecting out those outputs, with
canonical padding normalization. These are finite-automaton product and
projection operations. Let Q be a state count for a recognizer of P.

Fix y outside V with 3 not dividing y. Saturation puts 2^j y outside V
for every j, and the even inequalities make h(2^j y) nondecreasing in j.
Choose k with 3^k>2^(k+Q+1)y. The elementary identity
v3(4^(3^t)-1)=t+1 shows that 2 generates the units modulo 3^(k+1).
Choose j>=1 arbitrarily large with

    2^j y=-1 (mod 3^(k+1)),
    B=(2^j y+1)/3^k,       x=2^k B-1.

Then B is an odd positive multiple of 3, x is a ternary unit, and

    T^i(x)=3^i 2^(k-i) B-1       (0<=i<=k).

The first k sources are odd and exceed one; the endpoint is 2^j y.
Forward invariance of V and the endpoint's exclusion put this whole block
outside V. Weak monotonicity therefore gives P(x,2^j y).

The inequality defining k gives x<2^(j-Q), so between the end of x
and the start of the top word y there are at least Q zero columns on
the target track, with the source track padded. Pumping one loop in this
interval gives

    P(x,2^(j+p*t)y)       for all t>=0

and some p>=1. Thus the nondecreasing natural sequence h(2^e y) has a
subsequence whose indices tend to infinity and whose values are bounded by
h(x). The whole sequence is bounded and eventually constant.

Apply the finite-range lemma to all such y. Their limits lie in a finite
set, hence have a common bound M. Since h(y)<=lim_j h(2^j y),

    h(y)<=M       for every ternary unit y outside V.

No claim of a bound on nonunits is made. Indeed the automatic function
h(n)=n when 3 divides n and h(n)=0 otherwise is weakly decreasing under
all halted Collatz edges and is unbounded on the nonunits.

## Unbounded odd blocks contradict that bound

Choose k>H+M+1 and choose j>=1 with 2^j=-1 modulo 3^(k+1).
Put B=(2^j+1)/3^k and x=2^k B-1. The same literal identity gives k
odd steps followed by a pure halving path from 2^j to one. Consequently
T^i(x) has exactly k-i odd steps remaining for 0<=i<=k. Every one
of these states is a ternary unit: the initial state is -1 modulo 3
because B is divisible by 3, and all subsequent states with i>=1
are also -1 modulo 3 until the final even endpoint.

For i=0,...,k-H-2, both endpoints of the odd edge
T^i(x)->T^(i+1)(x) lie outside L_H and hence outside V. There are
k-H-1>M such edges. The hypotheses force h to decrease strictly at
each, starting from h(x)<=M and remaining nonnegative. This is impossible.

## Exact scope of the two pumpings

The first pumping lemma uses the graph of a single-valued natural output.
Regularity of the comparison h(n)>=h(m) alone cannot replace that
hypothesis. The second pumping concerns an overrelation: its pumped pairs
need not belong to x's actual orbit. Their acceptance bounds h at genuine
positive targets, and the halving chains between those targets supply
monotonicity. No infinite 2-adic path is substituted for an ordinary orbit.

Saturation is used to keep every doubling of y outside V. The bound
V subset L_H supplies arbitrarily many odd edges still outside V in one
explicit terminating block. Dropping either assumption requires a new
argument. Native signed and quinary cycles already obstruct all-edge
well-founded certificates; the present theorem does not infer convergence
from the failure of those controls.
