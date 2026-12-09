---
name: theory/models_computation/source_elimination/L5481_shadow_cycle_compilation
desc: "An integral dyadic shadow return compiles into a literal merger for an unbounded packet family."
tags: []
sources: []
id: L5481
statement: "Let T be the shortcut 3x+1 map. Let l>=1, C>0 odd, n=2^(3l+1)C-5, and suppose n has literal parity word w=(OOE)^l OE v, where v has length L and q odd letters. Set gamma=T_v(-7/2), using the formal affine letters. Suppose an inverse word u of length L+1 with k odd letters sends gamma to -R, and set s=2l+1+q-k. If R=1 and s>=1, then p=2^s C-1>0 and T^(3l+L+2)(n)=T^(L+1+s)(p). If R is 5, 7 or 10 and s>=0, then for every integer 0<=b<=floor(s/2), m=3^(s-2b)8^b C-R>0 and T^(3l+L+2)(n)=T^(L+1+3b)(m). All the stated inverse paths are literal; no additional ternary guard is required. In particular, 9^l C=13 mod64 gives the positive odd companion p=2^(2l-1)C-1<n/8 with T^(3l+7)(n)=T^(2l+5)(p)."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:30:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5481_shadow_cycle_compilation

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_proof|_proof]]: A dyadic cut isolates the remaining odd allowance; two negative cycles then give explicit integer companions.

[[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/evidence/_index|evidence/]]: Literal finite checks of the shadow compiler, its two parameterized families, original weights and native controls.

***

The [proof](_proof.md) is author-recorded, tier 0. It establishes a conditional
compiler for finite shadow returns and two complete parameterized families.
It does not establish that every positive source has a suitable return.

The formal forward letters are E(x)=x/2 and O(x)=(3x+1)/2. An inverse word
uses E(x)=2x and O(x)=(2x-1)/3, in its written order. The shadow is evaluated
over the rationals; the proof separately establishes every integer guard.
In particular, the shadow is allowed to be positive before the inverse
prefix returns it to a negative cycle.

For R=5, 7 and 10, the inverse cycles are respectively EOO, OEO and OOE.
For R=1 the inverse letter O fixes the shadow -1. It consumes the remaining
powers of three and produces the cofactor companion in the statement.

The fixed-point family has two clocks totalling 5l+12. If 3 divides n,
the canonical ranks satisfy rho(pi(p))<rho(pi(n))/6. The proof also gives
a family with three independent positive parameters l,j,h and word

    (OOE)^l OE (OOE)^j E O^h EE,

which merges with p=(3n-5)/4 and has p<3n/4 and O(1+log n) total cost.
If 3 divides n, it also has rho(pi(p))<3 rho(pi(n))/4. Without that
hypothesis the canonical rank can increase: l=j=h=1,C=535 gives
n=8555,p=6415 with ranks 5704 and 6416. Its j=2,h=1 specialization is
[[theory/models_computation/source_elimination/L5480_uniform_packet_companion/_index|L5480's packet companion]].

The retained l=50,C=61 fixed-point witness has no forward value or
canonical-rank decrease through the meeting. The merger is therefore
useful before ordinary forward descent, even for the stronger rank test.
The [evidence](evidence/_index.md) checks literal words, inverse guards,
signed finite occupation boundaries, the witness and four native control
cycles. It supplies no independent verification or global extinction claim.

The [[research/models_computation/recursive_source_guards/_index|recursive source-guard sketch]]
uses the compiler while keeping the missing global selection argument open.
The compiler alone gives no uniform bound on the suffix length L; its
logarithmic cost is proved only for the displayed parameterized families.

## Roadmap

The stated conditional shadow-cycle merger compiler and parameterized families are closed at author standing (tier 0; no independent review or Lean formalization). Proving a global selection theorem with uniform suffix-length control in [[research/models_computation/recursive_source_guards/_index|the recursive source-guard sketch]] remains open.
