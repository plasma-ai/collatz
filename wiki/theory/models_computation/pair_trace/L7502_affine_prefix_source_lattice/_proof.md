---
name: theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice/_proof
desc: "The first odd step supplies the vertical generator, and the final odd coefficient supplies a horizontal generator by Bezout."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/models_computation/pair_trace/L7502_affine_prefix_source_lattice/_proof

***

Put Q=2^H and let L be the integer span in the statement. The affine
identity gives A_i*m+C_i=Q*x_i for each v_i=(A_i,C_i). Therefore L is
contained in the kernel of (A,C) -> A*m+C modulo Q.

Since m is odd,

```text
v_0=(Q,0),       v_1=(a*Q/2,c*Q/2),
2v_1-a*v_0=(0,c*Q).
```

For all three maps c is 1 or -1, so (0,Q) belongs to L. Also P_H is
odd, and Bezout gives integers d,e with d*P_H+e*Q=1. The vector
d*v_H+e*v_0 has first coordinate 1 and second coordinate congruent to
-m modulo Q, by the inclusion already proved. Subtracting an integer
multiple of (0,Q) yields (1,-m) in L.

Every (A,C) with A*m+C divisible by Q has the form
A*(1,-m)+((A*m+C)/Q)*(0,Q). Thus these two vectors generate the entire
kernel, proving equality. Their determinant is Q, so determinants of
two lattice vectors are integer multiples of Q.

In particular, if two such vectors both satisfy |A|<=X and |C|<=Y with
2XY<Q, their determinant has absolute value less than Q and must vanish.
The lattice does contain the short vector (1,-m), whose coordinates have
opposite signs. It cannot contain a vector with 0<A*m+C<Q, independently
of how many prefixes enter the combination.

The identity holds for finite prefixes that soon descend as well as for
surviving ones, and for both control maps. It is a limit on information
provided by an unrestricted span, not an impossibility theorem for signed
weights that additionally use order, positivity constraints or branch
advantages. The missing input for those mechanisms is a separate size
estimate; the span identity supplies none.
