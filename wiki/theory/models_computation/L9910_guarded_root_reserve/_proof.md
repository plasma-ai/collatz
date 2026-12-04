---
name: theory/models_computation/L9910_guarded_root_reserve/_proof
title: "Proof: A guarded natural reserve isolates its unpaid floor"
desc: "Actual inverse roots give a total nonlinear natural candidate with a proved exit branch and an exact remaining positivity condition."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Proof: A guarded natural reserve isolates its unpaid floor

***

In the first map the incoming digit is (-128u) mod 243 in {8,9}, when
present. Its predecessor (128u+d)/243 is positive and less than u.
In the other maps solve q u=p v+c for the two allowed c, and retain only
v in the stated domain. The two residues modulo p are distinct, so there
is at most one predecessor. Every allowed edge increases its source:
(p-q)v+c>0 on the stated domain. Repeated predecessors therefore terminate.
On a forward edge the root stays fixed and B increases by one.

L9907 gives R(u)-R(u')>=2 for the first map. For the 9/8 map,
u'/u<=(9+1/7)/8=8/7 and the exact integer inequality
8^100<2^20*7^100 implies a binary-height increase at most 20.
Thus its R drops by at least 80. For 2187/2048 and u>=18,
u'/u<=19747/18432 and 19747^100<2^10*18432^100 give a drop at least 90.
These estimates are uniform on the full positive domains, not finite fits.

The root credit C is invariant on every edge, so the same raw drop holds
for X. If X(u)<=0, both positive parts are zero. If X(u)>=1, its positive
part either retains the positive raw drop or decreases to zero. This proves
the claimed exact condition for clipping.

The period check is total by L9908. Its outcome is constant on a component
because it is computed from the invariant root, with K=h^2. When it reaches
a block exit after L steps, every vertex of that component is on the unique
root path before its terminal vertex. Thus B<=L, C+L-B is natural, and
it pays exactly one on every edge. In the other branch the positive part
is natural. Branch invariance and the clipping criterion give the necessary
and sufficient remaining positivity condition.

For the explicit growth family, s_j=88 modulo 243, so its incoming test is
157, not 8 or 9. Its outgoing digit is 8 and its image is
167+59049*2^j. For j>=7 that image is 39 modulo 128 and has no outgoing
edge. The root check therefore exits at L=1 and S(s_j)=100h^2+1.
This is a genuine quadratic output on infinitely many ordinary nonterminal
inputs. The distinction between output classes supplies no missing
payment inequality.

The open positivity is still a quantitative stopping obligation. Initially
S(s)=O(bitlen(s)^2), using L9908's bound in the exit branch. A strict natural
rank of this form would bound the component length by O(bitlen(s)^2).
Conversely a proved bound L(s)<=A(bitlen(s)+1)^2 would permit a larger
invariant credit, since the raw debit is at most 200 per edge in the first
map and at most 100 in the other two. No necessity for the coefficient
100, and no converse from bare termination to a quadratic bound, is claimed.


## Verification record

Author-recorded argument with exact finite checks under the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|shared evidence contract]]. No independent
examination, formal verification, or all-input clock floor is asserted.
