---
name: theory/models_computation/L10947_guarded_compression_nonclosure/_proof
desc: "An ordinary guarded regular family makes binary-length parity after compression non-recurrent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T23:31:54Z
---

# theory/models_computation/L10947_guarded_compression_nonclosure/_proof

***

Use [[theory/models_computation/L10946_guarded_event_compression/_index|L10946's compression and complete event guards]].
Let c=6917 and L=176. For k>=0 take j=Lk and

    nu_k=256c*2^(7j)+1,    m_k=2c*2^(7j).

The identities 128^L=1 mod 115, 243^L=1 mod 64,
256c+1=98 mod 115, and 243c+1=0 mod 64 show that every nu_k is a
positive ordinary guarded source. It reaches a genuine flip after j
same-sign edges. Its compressed coordinate is C(m_k)=c243^(Lk).
The canonical binary source has a fixed low prefix, a zero block whose
length is linear in k, and a fixed high tail.

The reader q(u)=bitlength(u) mod 2 is a two-state natural reader. On this
slice its value is

    (floor(log2(c)+Lk log2(243))+1) mod 2.

This is not ultimately periodic. The number alpha=L log2(243) is
irrational, because a rational log2(243) would give an impossible equality
between positive powers of 2 and 3. For any proposed eventual period p,
the floor difference at k and k+p takes the two adjacent values
floor(p alpha) and floor(p alpha)+1 infinitely often: rotation by alpha
has dense fractional parts and p alpha is not an integer. Both differences
cannot be even.

A finite rational matrix reader on the fixed-prefix, repeated-block,
fixed-tail family has the form a M^k b, in either reading direction. By
Cayley–Hamilton it satisfies a finite deterministic linear recurrence.
A recurrence taking only values 0 and 1 is eventually periodic: the vector
of its consecutive values has finitely many possible states and determines
its next state. This contradicts the preceding paragraph.

For completeness the same argument applies directly to the original source
n, without assuming a change-of-coordinate closure theorem. Put
B=2^(7L), z_0=(4608c-21)/115=277161 and d=21(B-1)/115. Then d is an
integer with 2<d<B, and

    n_k=(4608c B^k-251)/115
       =z_0 B^k+d(1+B+...+B^(k-1))-2.

For k>=1 the base-B digits are a fixed low digit d-2, followed by k-1
copies of d, and fixed high word z_0. Each base-B digit is a fixed binary
block of width 7L=1232. A finite rational matrix reader again yields a
linear recurrence in k, giving the same contradiction.

This excludes blanket closure under the variable multiplication 243^j.
It does not exclude a specially structured return payer with a separately
proved pullback representation, or a representation permitting additional
unbounded passes. The numerical coordinate C itself is representable by
nonnegative registers; that fact is insufficient for arbitrary composition.
The short arithmetic constants and fixed-block identities are also checked
by L10946's executable evidence. No finite parity sample proves aperiodicity.
