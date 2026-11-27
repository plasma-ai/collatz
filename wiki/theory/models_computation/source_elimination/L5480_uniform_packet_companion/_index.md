---
name: theory/models_computation/source_elimination/L5480_uniform_packet_companion
desc: "A fixed post-exit guard admits a literal three-quarter contraction for every packet length."
tags: []
sources: []
id: L5480
statement: "Let T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. For every integer l>=1 and positive odd C with 9^l C=639 mod2048, put n=2^(3l+1) C-5 and p=(3n-5)/4. Then p is a positive odd integer smaller than 3n/4, and T^(3l+12)(n)=T^(3l+10)(p). The literal forward word of n is (OOE)^l OE OOEOOEEOEE, and the inverse word from the meeting to p is OEEEOEOEEOO (OOE)^(l-1) OO. If 3 divides n, then rho(pi(p))<(3/4)rho(pi(n)), where pi(x)=(k+s,v) for x+1=2^k 3^s v with gcd(v,6)=1 and rho(j,v)=2^j v."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T19:36:00Z
updated: 2026-10-26T19:37:10Z
---

# theory/models_computation/source_elimination/L5480_uniform_packet_companion

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/_proof|_proof]]: A fixed inverse prefix followed by a repeated negative-cycle word cancels the packet expansion exactly.

[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/evidence/_index|evidence/]]: Exact literal regressions, a long-packet witness, and four native control cycles for the parameterized companion.

***

The [proof](_proof.md) is author-recorded, tier 0. It gives a guarded infinite
family, not global coverage or a solution of the conjecture. No external
theorem, independent verification or Lean proof is used.

Here O and E denote one shortcut step of the indicated parity. An inverse
word is read from the meeting value, with E sending x to 2x and O sending
x to (2x-1)/3 when x=2 mod3. The odd count of the displayed inverse is
2l+5, less than the forward count 2l+6. Its legality needs no ternary
reserve of the original source.

The [[research/models_computation/recursive_source_guards/_index|recursive guard sketch uses the family as a complete arithmetic rule]]
while leaving coverage of successive unresolved families open. The change
of forward meeting is outside the first-exit scope of L5253.

At l=20, C=5791 the source is n=13353136866356501676027 and the companion
is p=10014852649767376257019. Every forward value through the meeting is
at least n, and every odd forward value has canonical rank at least n+1.
The meeting value 25061169263138493089123 is odd. Thus this exact witness
gives a merger before ordinary forward value or canonical-rank descent.

Run the finite evidence from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5480_uniform_packet_companion/evidence/main.py

## Roadmap

The stated family is proved at author tier 0. Global coverage requires a
recursive rule for the complementary original-source guards; that obligation
remains on the linked research page.
