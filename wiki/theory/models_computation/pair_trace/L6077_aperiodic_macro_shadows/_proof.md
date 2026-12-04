---
name: theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_proof
desc: "Proof with full integer guards and the exact scope of the construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_proof

***

Use the complete carry convention and endpoint guard in
[[theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/_index|the literal head proof]]. A macro of length N, odd count O,
and carry C is copied by F(x)=p*x+q to a word of the same length and count
exactly when its output carry is D=p*C+(2^N-3^O)*q.

The two original maps are A(x)=(9x+5)/8 and B(x)=(81x+101)/64.
Substitution gives the complete table:

| p | q | Output on A | Output on B |
| --- | --- | --- | --- |
| 1/4 | -15/4 | 110 | 111001 |
| 3/8 | -41/8 | 101 | 110011 |
| 11/16 | -57/16 | 101 | 011110 |
| 9/16 | -115/16 | 011 | 100111 |

## The integer and completion guards

At every macro boundary the input begins with 1101, so its integer value
is 11 modulo 16. All four images are therefore integers. The first two
three-bit blocks are 110110 or 110101, whose least source residues modulo
64 are 59 and 43. Thus every boundary value is at least 43. The maps in
the table are positive and below the original on this domain.

The complete equation

```text
2^N*F(next_x)-D=3^O*F(x)>0
```

forces every output parity. Concatenation gives literal positive integer
orbits for every infinite macro sequence, including aperiodic ones.
The input and output clocks agree at macro boundaries and grow
geometrically. Their additive completion sums converge. Dividing
F(x_t)=p*x_t+q by that common clock proves L(F(n))=p*L(n).
In particular the first row has completion ratio 1/4. The outputs also
have bounded odd runs (at most four), so the residual predicates for
geometric orbits described in the source-reduction sketch are preserved.

A global completion minimum among divergent sources exists whenever that
set is nonempty: finite completion follows from the reciprocal mechanism,
L(n)>n, and only finitely many positive integers lie below any one chosen
completion. The smaller source contradicts such a minimum. This does not
exclude the code at an arbitrary source, since its shadow can leave the code.
The third row cannot join the original infinite orbit: any joining completion
ratio is a power of two times an integral power of three, whereas 11/16 is not.
No joining conclusion is made for the other rows.

For each finite macro prefix U, its substituted output V satisfies
T^|V|(F(n))=F(T^|U|(n)). This retains price p from the original source;
it does not reset the price at the end of U. A separate prehistory of clock
A_t still costs p*A_t.

## Exhaustion of the fixed affine class

Let D0 be the three-bit output carry and D1 the six-bit output carry.
Then q=5p-D0 and D1=17D0+16p. The three possible D0 are 5,7,10.
The complete six-bit, four-odd carry set is

```text
65,73,85,89,101,103,119,125,130,143,146,170,179,206,260.
```

Exactly the four displayed pairs have 0<p<1. The next macro 110101101
has length nine, odd count six and carry 1357. Its forced output carries
are 1153,1621,1706,2323, respectively. None is a nine-bit, six-odd carry.
This refutes extension in the specified fixed affine, matching-clock class.
Changing the state, length or odd count remains outside the refutation.

## Controls and evidence

The finite check exhausts macro words through eight macros. Four future bits
at the final boundary are required for denominator 16, so its positive source
cylinders append AA. It checks 14344 transitions with the whole divisor and
literal parities. The native minus and five realizers of ABA are 1157 and
3305; all four proposed donors fail integrality there. The minus cycle source
5 follows A forever, but (5-15)/4 is not integral. These restrictions are
essential to the positive-map conclusion.
