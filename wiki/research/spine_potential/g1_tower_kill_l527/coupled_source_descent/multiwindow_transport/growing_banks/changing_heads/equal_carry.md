---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/equal_carry
desc: Dyadic zero-offset compounding with exact bridge words and a bounded-offset scope distinction.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/equal_carry

***

[[theory/g1_tower/L3908_equal_carry_bridge_obstruction/_index|L3908 supplies the exact bridge law and its ramp obstruction]].


The following edges satisfy the exact bridge law and have literal integer realizers. Words are
chronological, and b counts later leading odds consumed by the transfer.

| r | r' | g | b | u' |
| --- | --- | --- | --- | --- |
| 1 | 2 | 000000000 | 2 | 000111010000 |
| 2 | 3 | 000000000010 | 3 | 01011101011000000 |
| 3 | 3 | 0000000000100 | 5 | 010111010110100010000 |

The equal carries are 4599, 138159 and 2238759 respectively. In row 2
the lengths are 15 and 17, and even counts 11 and 10. A length-ten gap search cannot include this edge.

Start at a final run-exit half donor and compose rows 1 and 2 backward.
With three depth-12 runs, the complete words have t=59, L=56, the same
odd count, and F_v((n+1)/8)=F_w(n+1). A literal example is

    n=422122033012346879,
    u=52765254126543359,
    T^59(n)=T^56(u)=329727144524491667.

The retained checker constructs the full words by the displayed substitution and replays the literal sources. Two more
uses of row 3 give a five-window eighth donor with t=109, L=106; an
input is 125987443271316479684288640520191 and its donor is
15748430408914559960536080065023.

For the general composition, if the current donor word v starts with b
odds, replace that prefix by 1^(D-r')u' and prepend 1^D g to the original
word. EC* proves the new identity. Require D>=r' and adequate leading
odds at the later cut. Increasing run depths are allowed. Row 3 can
therefore carry an eighth donor through any finite number of such
windows. This neither supplies an infinite ordinary realizer nor
infinitely many primitive heads for one source.


These edges refute a general noncompounding inference from a bounded
gap search. No occurrence theorem forces these gaps on a fixed H1 orbit.

A bounded coherent inverse-offset path along a long pure run can be
cyclic without exhausting finite paths whose initial height grows with
the run. The homogeneous filter b_(i+1)=2b_i/3 has integral paths
b_i=2^i 3^(D-i)z, 0<=i<=D, for every nonzero integer z. These
pass D steps with zero padding. Availability as a legal original-source
bank is a separate, open condition. The retained checker tests
D=4,12,40,160 and z=-1,1,7.
