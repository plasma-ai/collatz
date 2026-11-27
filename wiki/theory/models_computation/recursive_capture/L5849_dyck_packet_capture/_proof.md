---
name: theory/models_computation/recursive_capture/L5849_dyck_packet_capture/_proof
desc: "Exact argument and scope for L5849."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5849_dyck_packet_capture/_proof

***

Use x+1 coordinates for the fixed inverse head. Direct composition gives

    H0(w)=(32768*w-15383)/729,
    H0 g(x)+1=27*(x+3).

The congruence mod 27 makes n integral. The first three o steps are
literal and their endpoint plus3 equals q*8^a. Each ou packet divides
that shifted value by 8 and multiplies it by 9, so after a packets the
state is x=q*9^a-3. The tail u^3(ou)^3 is literal exactly when
27*x+192=0 mod 32768: first 64|x, then the endpoint after u^3 plus3
is divisible by 512. This is equivalent to q*9^(a+1)=-37 mod 32768.

H0 g(x)=27*x+80 is an integer. A failed inverse division leaves
negative 3-adic valuation, which P preserves and U/V decrease. Thus
integrality at the end forces every intermediate ternary guard.
All states are nonnegative, since a guarded V starts at least 2.
The head endpoint plus1 is 3^(2a+3)*q, so the final V run is guarded
and gives m+1=2^(2a+3)*q=(27*n+43)/2^a.

For a>=6, m<n follows from (2^a-27)n>43-2^a. For a=5 it is enough
that n>11/5; every positive q in the stated domain has n>2. Also
m>=0. CRT gives one nonempty n cylinder modulo2^(3a+18) for each a.

F_a is balanced with every prefix having #o>=#u. Such a prefix has
slope (3/2)^(#o-#u)*(9/8)^#u>=1. The companion at -3 after o^3 and
a packets is -3-(19/4)*(9/8)^a. After u^3 it is
-81/64-(513/256)*(9/8)^a<=-837/256<-3; earlier u prefixes are still
smaller. Every following packet and its o prefix preserve x<=-3.
The initial prefixes do too. Thus this single family defeats the
proposed slope, negative-companion and Dyck avoidance conditions.

For the delayed stem, n=45 mod 81 makes t=(64n-45)/81 an integer
congruent to 35 mod 64, and the literal word oouu gives n. For a>=6,
the endpoint is no larger than its a=6 expression; at a=6,
t-m=(1909n-1179)/5184>0. The congruence can be imposed by
q=1258*8^(-a-1) mod 2187, independently of the binary q guard.
At a=5 the explicit triple
(t,n,m)=(173237305507,219253464783,184995110911) has t<m<n;
therefore the earlier original must not be silently replaced by n.

For a preceding packet, let c_a be the F_a cylinder modulo2^(3a+18),
choose s>0 with s*9^r-3=c_a in that modulus, and put N=s*8^r-3.
The r packets reach X=s*9^r-3. The family endpoint is
(27*s*9^r-38)/2^a-1. If r>=1 and a>=r+5, its leading ratio against
s*8^r is at most (27/32)*(9/16)^r<=243/512. Since s*8^r>=8,
this dominates the remaining positive constant, which is less than 2
in m-N. Hence m<N. The s cylinder is nonempty by invertibility of 9.
It is a proper guard: s=12 or60 gives X=1 mod 8 and cannot start o^3.

This is a particular packet-to-odd reset, comparable to L5820's
opoupu/PVPVU bridge. It does not prove global coverage by such resets.
