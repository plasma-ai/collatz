---
name: theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/guarded_memory
desc: "Complete one- and two-block incoming-memory affine tests retain all ternary divisors; neither finite class supplies a joining-compatible improvement."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:08:58Z
---

# theory/models_computation/pair_trace/L6075_fixed_affine_shadow_classification/guarded_memory

These finite classifications allow different intercepts at different incoming
states but keep one leading coefficient and one output clock per block.
They do not assert stabilization at arbitrary memory depth.

Let p=243, q=128 and d_e=106+e for e in {0,1}. Let C be the set of 21
literal seven-bit, five-odd carries. For one incoming block write
x=(Ah+B_e)/p with A a positive integer and B_e integers. The complete
incoming residue is h=d_e/q modulo p. For every old state e and next
digit d the required output carry is

~~~text
c_(e,d)=(A*d_d+q*B_d-p*B_e)/p in C.
~~~

All choices are found by selecting c00,c01,c10 in C, requiring
c11=c10+c01-c00 in C, and solving

~~~text
A=p*(c01-c00)-q*(c00-c10),
B0=(106A-p*c00)/115, B1=B0+c00-c10.
~~~

Retain only A>0, integral B0, and the four complete source and output
guards. The resulting list has 33 maps. Its least A is 2176=17*128.
Starting after two original GE blocks, the completion ratio is 27A/65536,
whose minimum is 459/512: the delayed a=17 copy. Exhausting all output
prefixes gives no ratio below one for a leading coefficient supported
on primes two and three. Every map with a phase ratio below one has a
factor 17 in A.

For two incoming blocks let e range over 00,01,10,11 and put
x=(Ah+B_e)/p^2. Retain the full residue

~~~text
h=(p*d_old+q*d_new)/q^2 modulo p^2.
~~~

For edge (e0,e1,d), the carry is
(A*d_d+q*B_(e1,d)-p*B_(e0,e1))/p^2. Selecting four carries forces

~~~text
A=q^2*c100-(p^2+pq+q^2)*c000+pq*c010+p^2*c001.
~~~

Then c000 determines B00, c001 determines B01, and c010 determines
B10. The selected c100 equation is checked, as is c101. One further
carry c011 determines B11; the two remaining carries are checked.
This enumerates every solution in the stated integer-numerator class.
There are 60 maps and eight guarded transitions per map. The least A
is 278528=17*128^2 and the completion ratio, starting after three
original blocks, is 27A/8388608, again with minimum 459/512.
All 480 actual transitions retain the whole divisor p^2=3^10.
The same phase comparison finds no improving two-three-unit coefficient,
and every improving map has a factor 17.

The evidence enumerates these finite carry systems, verifies integrality on
each incoming residue, and replays the resulting words on one CRT source
per transition. The affine equations and periods extend each replay to
its entire arithmetic cylinder. Positivity is enforced by a sufficiently
large positive lift, rather than assumed for arbitrary small coordinates.
No arbitrary-memory classification or new source-intersection theorem is
inferred.
