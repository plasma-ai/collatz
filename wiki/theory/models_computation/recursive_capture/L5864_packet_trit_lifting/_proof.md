---
name: theory/models_computation/recursive_capture/L5864_packet_trit_lifting/_proof
desc: "Exact author argument and scope for L5864."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:30:00Z
---

# theory/models_computation/recursive_capture/L5864_packet_trit_lifting/_proof

***

For a balanced transfer evaluated at the ordinary positive reference 7 put

    z=B_y(7)=10*2^a-y-1.

By (P3), z>0. A tail of slope gamma<2^(-a) sends z to a nonnegative integer
owner m with m+1<10, hence m<=8. All completed S orbits of 0,...,8 have union

    {0,1,2,3,4,5,6,7,8,11,17,26}.

For a>=2, (P3) gives z>=30, outside this union. At a=1 the only possible
native y is 4 (the candidate 3 has odd first-return division count), so z=15,
also outside the union. At a=0, y=2 and z=7; strict slope would give m<7,
and the completed orbits of 0,...,6 avoid 7. No such tail exists at any depth.

Now let n=q8^t-3, n=7 mod 3^s, n>=s3^s. A tail with <=s divisions legal
at B_y(n) is legal at B_y(7). The preceding argument excludes every strict
slope, and the numerical-to-slope bound excludes a first numerical capture with non-strict slope.
Together with the packet budget bound this proves:

    no inverse word at S^(2t)(n) captures n with <=2t+s divisions,
    for EVERY t and with unbounded P depth.               (P6)

The obstruction depth counts uncancelled original trits, not the huge
packet clock. This strengthens the direct-only reverse-minimum obstruction;
it does not exclude depths beyond the actual agreement with 7, and it does
not exclude a later packet exit. `transfer_checks.py` completes 72 direct
finite inverse queries with t,s=1,...,6 and two literal CRT representatives
per pair, and retains all the small positive reference orbits.
