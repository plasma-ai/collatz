---
name: theory/models_computation/relational_induction/L8241_two_odd_run_supplier_decision/_proof
desc: "Author proof of L8241, including its exact arithmetic scope."
created: 2026-10-27T21:58:31Z
updated: 2026-10-27T21:58:31Z
---

# theory/models_computation/relational_induction/L8241_two_odd_run_supplier_decision/_proof

***

Initial even letters may be stripped from a candidate head, reducing it
and leaving a word with no more odd runs. Since y>=n, an all-even
word cannot work. Thus it suffices to consider one odd run, or

    O^a E^b O^c E^e,       a,c>=1, b>=1, e>=0.     (1)

The endpoints of the first and second odd runs give bounds determined
by n itself. Put

    L=ceil(log2 n),      U1=3^L-1,
    J=ceil(log2(U1+1)),  U2=3^J-1.

A native O^a from h requires 2^a to divide h+1. Since h+1<=n,
a<=L and its endpoint (3/2)^a(h+1)-1 is at most U1.
The second odd run starts below U1+1 and similarly ends at most U2.
Therefore 2^e y<=U2 bounds the final even run. This use of an
ordinary positive integer h is essential; it does not apply to 2-adic
or arbitrary rational heads.

For each integer e from 0 to floor(log2(U2/y)), let
v=v3(2^e y+1). The possible lengths of the last odd run are
1<=c<=v, with preceding state

    x=2^c(2^e y+1)/3^c-1.

It is positive. For each b from 1 to floor(log2(U1/x)), set

    a=v3(2^b x+1),
    h=2^a(2^b x+1)/3^a-1.

Discard a=0. The displayed h is integral and has native word (1).
Taking the maximal a is sufficient for an existence decision: if a
smaller positive odd count pays, increasing it up to the valuation
strictly reduces the head while keeping it positive and preserving a native
word. Thus failure at maximal a excludes every shorter first run.

One-run words are handled separately for each e by taking the maximal
a=v3(2^e y+1), testing h=2^a(2^e y+1)/3^a-1. The U2 bound is
safe also for this case; U1 suffices if only one-run words are requested.
Every candidate is checked for its whole value 0<h<n and its actual
native word. These finite loops prove the decision procedure complete
for the stated class, although they need not list every nonminimal donor.

For the stated pair use V=OOOOEOOOEEE, B=EO V^5, K=106 and
w=2009236638047708855. Direct arithmetic gives

    n=(2^168 w-47)/3,
    z=3^106 w-17,
    y=T_(B EOE)(z),
    T_(OOE V^15)(n)=z.

The source is the least positive CRT representative of the native word
B EOE and w=47*2^(-168) mod 9. Its compound guard is
v2((3^36-2^57)z+70*3^35-17*2^57)=59, as in
[[theory/models_computation/relational_induction/L8240_compound_refill_anchor_barrier/_index|L8240's full native residual]].
The retained exhaustive valuation check visits 6,855 middle-run cases
and finds no head. This finite calculation is part of the author proof
of the displayed counterinstance to two-run sufficiency, not a sample
standing in for an unrestricted inverse-tree search.

The same checker tests all eighteen least positive CRT instances with
r in {15,76}, compound repetition q in {1,2,5}, and source condition
w=47*2^(-(11r+3)) modulo 3^S for S in {2,8,12}. None has a
smaller two-run head at its specified endpoint. A separate forward-orbit
oracle agrees with the decision procedure on all 3,748 pairs
n in {16,32,80,128}, n<=y<=1000. The mathematical amplitude bounds
above, together with exact verification of the actual instance, justify
the counterinstance; no guessed run-length limit is used.
