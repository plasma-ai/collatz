---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/banks
desc: Extra-conductor signed banks repair exact odd-capped cells, while complete finite source bounds expose the need for mixed excess stems.
tags: []
sources: []
created: 2026-10-27T10:35:00Z
updated: 2026-10-27T10:35:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/banks

***

## Exact banks beyond the incoming odd cap

Let \(U=110\). If the positive \(3x-1\) map first takes \(M\) to 5
by word \(a\), with \(2r\) odd symbols and length \(3r+d\), then
\[
 B_a(n)=2^d(n+5)-M,\qquad
 F_a(B_a(n))=F_{U^r}(n).
\]
[[theory/spine_potential/L1560_excess_conductor_bank_census/_index|L1560]]
proves positivity, full integrality and
\(d\geq0,\ M-1\leq4(9/4)^d\).
Prepending \(h\) odd steps needs \(3^h\mid B_a(n)+1\) and gives
\[
 m=\frac{2^h(B_a(n)+1)}{3^h}-1,\qquad
 \gamma=\frac{3^h}{2^{h+d}}.
\]
Unit pruning reads the next ternary digit. All earlier clock loss is
included in \(\gamma\).

For \(M=76\), \(a=0010010\), \(r=1,d=4\), the bank is \(16n+4\).
Taking \(h=7\) gives
\[
 m=(2048n-1547)/2187,\qquad \gamma=2187/2048.
\]
Its integral cells are \(n\equiv2050\pmod{2187}\); the unit cells are
2050 and 4237 modulo 6561, while 6424 gives a nonunit donor.
With literal source prefix \(110\), these are
\(n=8611\) or \(43603\bmod52488\).
The least donors are 8063 and 40831. The source word has length 3
and the donor \(11111110010010\) has length 14.

Any common continuation is allowed, including
\(U^{j-1}(10)^6 1\). Thus this construction repairs fully guarded
subprogressions of the
[[theory/spine_potential/L1554_all_length_capped_optimal_family/_index|odd-capped hard family]]
while using seven additional odd symbols and eleven additional
letters. The exact test at \(j=4096\) constructs an ordinary
12314-bit source by the Chinese remainder theorem and replays both
whole words. No single infinite source is inferred from these
finite-cylinder realizers.

The same macro cannot simply be reapplied at the end of a completed
\(110\) period. The input guard has \(v_3(n+5)=1\), whereas the output
has \(v_3(T^3(n)+5)\geq2\). Other banks or endpoints are not excluded.

## Complete stem comparison and actual repairs

At a pure \(U^j\) endpoint, every improving source satisfies \(m<n+5\).
The all-odd stem also satisfies \(2^h<n+5\) and
\(2^{h+d}<3^h\), bounding both its length and the signed bank.
L1560 supplies the full finite comparison: among 1000 unit sources
up to 12000 starting with \(U\), 449 have such a stem and 494 have
an arbitrary improving unit head. These counts hold over all incoming
lengths, because every possible better source is included and its
whole orbit completes.

The bank \(M=19\), \(a=10010\), has \(r=1,d=2,B=4n+1\).
At \(n=1435\), stem \(11111011\) takes 671 to \(B(n)=5741\),
and \(a\) takes it to 1615. The whole gain is \(2187/1024\);
one even step in the excess stem is necessary.
At \(n=3379\), stem \(110111011\) from 3163 repairs the one-even
rule's failure, giving gain \(2187/2048\).
The exact minimum requirements at 1211 and 8539 are four and seven
even steps. This finite table does not prove an unbounded requirement.

An exploratory code uses 314 verified signed banks with \(d\leq9\),
all-odd lengths \(1\leq h\leq18\), and a 2000-step discovery cutoff
for each signed source. Its 122 undominated full ternary guard cells
have mass \(19875314/43046721\); unit pruning gives mass
\(39914470/129140163\). These are exact measures of the generated
finite code, not a completeness assertion about all signed paths or
a coverage statement for a fixed positive source.
The separate complete census in L1560 uses its proved first-entry
length bounds, not that exploratory cutoff.

## Remaining link

Every longer head at a pure-period endpoint decomposes into a bank
and an unrestricted excess stem. This is a search description, not
an existence theorem. At any fixed endpoint the improving sources
already lie in a finite set; merely increasing conductor does not
force a new bounded source to appear. A successful rule must control
the actual changing endpoint or use a different paid source rank.
The [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|proper-height route]]
does the latter and retains its own universal coverage gap.
