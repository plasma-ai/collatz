---
name: theory/models_computation/L7700_minimum_ancestor_separation/_proof
title: "Finite reduction for the minimum-ancestor separation"
desc: "Canonical predecessors reduce the universal inverse-continuation question to a complete finite forward exclusion."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Finite reduction for the minimum-ancestor separation

***

The statement and conventions are on the [[theory/models_computation/L7700_minimum_ancestor_separation/_index|claim card]].

For odd \(h\), write \(h+1=3^k u\), where \(3\nmid u\).
Since \(h+1\) is even, \(u\) is a positive even integer. Therefore
\(c=2^k u-1=\rho(h)-1\) is positive and odd. For \(0\le j\le k\),

\[
 O^j(c)=3^j2^{k-j}u-1.
\]

Every source with \(j<k\) is odd and exceeds one. Thus this is a legal
initial odd run from \(c\) to \(h\). If \(h\) is an ancestor of \(x\)
with \(\rho(h)\le x\), then \(1\le c<x\) reaches \(x\).
Consequently exclusion of all such \(c\) proves \(m(x)>x\).
The empty ancestor \(h=x\) has \(\rho(x)=x+1\), giving equality.
This reduction covers arbitrary inverse words and arbitrary ancestor size.

The finite exclusion is recomputed by `evidence/main.py` using
`evidence/util/ancestor_union.cpp`. An array records resolved starts below
\(x\), initially only one. For each unresolved start, follow the literal
shortcut orbit, checking for \(x\) before consulting the array. On meeting
a resolved value, mark the traversed values below \(x\) resolved.
Inductively each marked value reaches one and avoids \(x\). A positive
hit is reported with its path. A final scan requires every array cell
from one through \(x-1\) to be marked. Thus a completed no-hit run proves
the required universal assertion over this finite interval.

The program permits at most 100000 uncached steps per path and checks an
unsigned 128-bit odd-step temporary before storing a 64-bit state. Either
limit being exhausted is an error, never a negative answer. The complete
calculation resolves 79031088 starts, evaluating 133281480 new edges; its
largest visited integer is 237318849425546 and its longest uncached path
has 376 edges. These reported counts describe the computation; rerunning
the source, rather than accepting the counts, is the evidence. A positive
control detects \(15\to23\); a negative control resolves the 26 starts
below 27 while avoiding 27.

For the other head, \(I_2(y)+1\) has 3-adic valuation fifteen.
Applying \(I_2\), then fifteen \(I_1\) operations to \(y\), gives
\(p=15400959\). Each operation is checked for integer divisibility and
replayed forwards with the halt guard. Thus \(T^{17}(p)=y\).
Since \(v_3(p+1)=0\), \(m(y)\le p+1=15400960\).
The checker also verifies both meetings with \(z\), the canonical-head
conditions, and \(v_3(y-x)=1\). This completes the author-recorded
computational proof. It uses the actual positive integer map; no density
argument or change of CRT representative enters the exclusion.
