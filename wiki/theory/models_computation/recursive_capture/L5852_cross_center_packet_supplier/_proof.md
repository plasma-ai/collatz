---
name: theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier/_proof
desc: "Exact argument and scope for L5852."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5852_cross_center_packet_supplier/_proof

***

[[theory/models_computation/L5843_affine_count_decoder/_index|The fixed-count decoder L5843 supplies]] all reduced heads sending
-D/2^d to zero in v=-(x+1). Their binary count is d: after removing
terminal V's that fix zero, the reverse forward word begins u/p,
so its zero offset has odd numerator and exactly that dyadic denominator.
The decoder tests every possible ternary count at that binary count.
This is a finite supplier for the specified center change only.

Each head gives H g(-3)=-1, hence H g(x)+1=gamma*(x+3), where
gamma=3^d3/2^e2 by the forward/inverse counts. If b is the forward
binary count, g(x)+1 has denominator2^b before reduction. The literal
integer value at X=q*9^r-3 differs from g(-3)+1 by
3^a*q*9^r/2^b, of valuation2-b. The assumption g(-3)+1>0 gives
b>2: words of binary count at most2 send the companion -3 below-1.
Thus the reduced denominator of g(-3)+1 is 2^(b-2), so e2=2.

For a general displayed e2<=2 the same calculation gives

    H g(X)+1=2^(2-e2)*3^(2r+1+d3)*(q/12).

For K=2r+1+d3>=0 this is a positive integer divisible by 3^K.
Its integrality forces every intermediate head guard: negative
3-adic valuation cannot disappear under P/U/V. The final V run is
therefore literal and yields the stated endpoint. Its ratio is

    (m+1)/(q*8^r)=2^(d3-e2-r)*(2/3).

The sufficient threshold in the statement makes this ratio at most
1/6 and q*8^r>=96, leaving ample strict margin for m<n=q*8^r-3.
It also forces K>=0. It is sufficient, not a necessary threshold.

The binary guard of g depends only on X mod 2^b. Multiplication by q
reduces the required modulus for9^r to 2^(b-2). The elementary identity
v2(9^(2^j)-1)=j+3 gives the asserted exponent period, including the
small moduli. Thus each rule is an exact periodic exponent cylinder
with explicit finitely many possible threshold exceptions.

For example q=12, r=2 mod 32 admits g=opoopuo, H=PPUU,
gamma=27/4 and sufficient r>=3. For q=60, r=11 mod 32 admits
g=opoppu, H=PVUVU, gamma=1/12 and sufficient r>=1.
The evidence retains full finite guard catalogues; it leaves their
complements unclassified beyond the chosen binary budgets.
