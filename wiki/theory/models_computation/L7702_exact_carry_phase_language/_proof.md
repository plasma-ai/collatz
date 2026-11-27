---
name: theory/models_computation/L7702_exact_carry_phase_language/_proof
title: "Reachability from a fixed ordinary odd source"
desc: "The exact guard reconstructs one positive source, instead of merely accepting a locally compatible residue."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T03:49:07Z
---

# Reachability from a fixed ordinary odd source

***

Let \(P\ge1\) be the value of the binary prefix with its leading marker,
and let \(0\le v<2^j\) be the value of the \(j\)-bit suffix, allowing
leading zero bits. Then \(n=(aP+d)2^j+v\). A state reached by the
specified phase has value \(au+c\), since the initial dynamic rule takes
the source \(2u+1\) to \(au+c\), and all swaps preserve value. This
proves necessity.

Conversely, suppose \(n\equiv c\pmod a\). Set

\[
 r=\frac{d2^j+v-c}{a}.
\]

The numerator is an integer multiple of \(a\). It is greater than
\(-a\) and less than \(a2^j\), so \(0\le r<2^j\).
Hence \(u=(n-c)/a=P2^j+r\ge1\). Its binary word consists of the
canonical prefix for \(P\) followed by exactly \(j\) bits for \(r\).
The positive odd source \(2u+1>1\) ends in \(t\). Applying \(t\to c\)
gives `binary(u) c`. There are at least \(j\) binary symbols before
the new digit, so exactly \(j\) adjacent carry swaps are legal.
They leave the prefix for \(P\) unchanged and move the digit into the
desired position. For a fixed \(P\) and \(j\), the expression
\((aP+d)2^j+v\), with \(0\le d<a\) and \(0\le v<2^j\), has a
unique pair \((d,v)\). Value preservation therefore gives exactly
\(U d V\).

Regularity follows by a finite-state scan recording the represented value
modulo \(a\) and whether exactly one base-\(a\) digit has occurred.
The representation starts at the ordinary integer one throughout. In
particular, the sufficiency statement is stronger than arbitrary local
residue compatibility: it reconstructs the same integer source for the
entire finite sequence. The signed and quinary cases use their own values
of \(c\); their literal cycles remain in the corresponding languages.
