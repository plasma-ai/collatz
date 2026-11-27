---
name: research/models_computation/relational_induction/original_price_clauses/progression_returns
desc: "Original-conditioned mixed returns, decreasing clauses, and exact finite-certificate boundaries with complete coverage still open."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T16:01:10Z
---

# research/models_computation/relational_induction/original_price_clauses/progression_returns

[[research/models_computation/relational_induction/original_price_clauses/_index|..]]

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/_index|evidence/]]: Exact original-bank census, native affine witnesses, all-q suffix checks, finite terminal reductions and altered-map controls.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/exponent_clauses/_index|exponent_clauses/]]: Original-priced exponent clauses, finite-phase obstructions, and native unbounded-run junctions with complete coverage still open.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/first_paid_clock|first_paid_clock]]: The window sibling identity, an exact finite first-paid census, and the distinction between endpoint classification and eventual closure.

[[research/models_computation/relational_induction/original_price_clauses/progression_returns/terminal_boundary|terminal_boundary]]: A closed pure-power head subclass, actual one-odd terminal families, and the precise limits of a uniform incoming-prefix repair.

***

The target is convergence of every positive integer under
T(x)=x/2 for even x and (3x+1)/2 for odd x. The original price n
and genuine top-bit head h=n-2^floor(log2 n) remain fixed. Strong
induction permits replacing the selected head by any proved positive
integer m<n. A later state of that head can exceed n without becoming
a new induction call.

The [first-paid-clock analysis](first_paid_clock.md) distinguishes
exact finite classifications from eventual closure. It supplies nine
full-guard affine clauses and three useful coarse original progressions.
The construction below retains the complete source provenance through
unbounded native runs. All results are author-recorded.

## Argument and exact open link

1. Strong induction supplies convergence certificates for all positive
   originals smaller than n. Finite entry of the source into any of
   their trajectories closes n. This unrestricted semantic existence
   statement is equivalent to Collatz.
2. The genuine top-bit prefix and its exact difference are supplied by
   [[theory/models_computation/relational_induction/L8264_top_bit_head_reduction/_index|L8264]].
   Native advancement, full-guard affine clauses and composition of
   actual meetings are sound. They do not by themselves ensure a
   future paid endpoint.
3. The three original progressions below admit an unbounded
   normalization to the actual mixed pair (9u+2,u), with u on an
   already paid original's trajectory. Every first-exit type has an
   exact transition formula.
4. On one specified escape,
   [[theory/models_computation/relational_induction/L8277_guarded_block_returns/_index|L8277 gives a return for every repetition count]],
   closes q=1 and gives strictly decreasing guarded returns for q=2,3.
   [[theory/models_computation/relational_induction/L8278_progression_power_boundary/_index|L8278 closes all power-of-two normalized heads]]
   on the three progressions. Other certificate shapes need different
   rules; the [terminal analysis](terminal_boundary.md) gives one
   full-family repair and two restricted fixed-prefix obstructions.
   The [exponent clauses](exponent_clauses/_index.md) give an exact finite-phase obstruction, a twelve-letter post-ladder closure and two parameterized cycle-lift closures on explicit subguards of the residual exponent families. Their complements remain open.
5. **[GAP coverage]** No theorem supplies a paid terminal or another
   applicable decreasing return on every reachable guard. This
   includes other residues for q=2,3, the q>=4 endpoint relations,
   other first-exit types, and source histories outside these original
   progressions.
6. **[GAP trace]** No sound global trace for all nonclosing transitions
   is established. The local returns strictly decrease u and consume
   the existing paid head's certificate, but other transitions may
   stutter or require another head. The complete genuine-head
   certificate cannot be transferred by an unsupported clock bound.

Total local guard coverage together with a sound global decreasing
trace would prove convergence. Semantic existence of a finite paid
certificate already implies convergence by induction; it does not
require a second, separate trace theorem after it has been proved.
The two formulations of the coverage obligation must stay distinct.

## The three ordinary original interfaces

For Q>=0 set n=256Q+a and m=(243n+c)/256=243Q+b_a, where

| a | c | b_a | Source word F_a |
| ---: | ---: | ---: | --- |
| 159 | 19 | 151 | OOOOOEOO |
| 239 | 35 | 227 | OOOOEOOO |
| 103 | 59 | 98 | OOOEOOOO |

Each word has data (2187,9c+2048,256), is native on the full
original progression, and reaches 9m+8. Here 0<m<n.

For any positive m put r=v2(m+1), w=(m+1)/2^r and M=3^r w-1.
Both m and 9m+8 have exactly r initial odd letters and reach M
and 9M+8. The center M is positive even. The native EE exit when
M=0 modulo 4 sets u=M/4; the native EO exit when M=2 modulo 4
sets u=(3M+2)/4. Both paths then give (9u+2,u).

The ternary provenance is exact. On the a=239,103 progressions,
v3(u+1)=1 on both exits. For a=159 this also holds when r>=1;
at r=0 it is zero on EE and three on EO. Indeed

    EE: 4(u+1)=3^r w+3;
    EO: 4(u+1)=3*(3^r w+1),

and v3(w)=v3(m+1)=0,1,2 in the three respective progressions.
The boundary cases r=0,1 follow directly from m modulo 243.
These valuations are retained hypotheses, not density estimates.

## Complete first-exit partition

For any u>=1 write k=v2(u+1)=3q+s with s in {0,1,2}, and put
z=(u+1)/2^k. The simultaneous prefixes, including q=0, give

    9u+2 --(OEO)^q--> X=3^(2q+2)*2^s*z-7,
    u ------O^(3q)--> Y=3^(3q)*2^s*z-1.

The next complete source run is determined as follows.

| s | Native next word | Exact run length |
| ---: | --- | --- |
| 0 | E^e | e=v2(3^(2q+2)z-7)>=1 |
| 1 | O^e | e=1+v2(3^(2q+1)z-1)>=2 |
| 2 | O E^e | e=1+v2(3^(2q+3)z-5)>=2 |

All valuation arguments are positive. The formulas follow by taking
v2(X), v2(X+1), or the valuation after the first O. They give a
total transition partition, not paid closure of its endpoints.

The special escape D=EEEEOOEO in L8277 occupies s=0 and
3^(2q+2)z=183 modulo 256. Its head suffix table has period 64,
but its coefficients and offsets still grow with q. In particular
both q=2 and q=3 give (Z,9Z-5), not (Z,3Z-2). The whole q=1
guard merges with the existing paid head, without any new supplier.

## Original prices on the alternative supplier

When 3 divides z on D, the literal word O^(2q+1) E O^5 EE
from p=2^(2q+1)*(z/3)-1 also reaches Z. Exact valuation one is
not needed for this word identity. However its original price is

    EE: p=alpha*n+beta,
        alpha=3^(r+4)/2^(r+q+9),
        beta=3^(r-1)*(c+256)/2^(r+q+9)+2^(-q-1)-1;
    EO: alpha=3^(r+5)/2^(r+q+9),
        beta=3^r*(c+256)/2^(r+q+9)+2^(-q-1)-1.

For q=2, all native EE guards with r>=8 and EO guards with r>=6
have alpha>1 and beta>0. Thus this supplier is genuinely unpaid,
despite the original m being paid.

An exact hard original is

    n=5877953775, m=5579463935, r=8, exit EE,
    u=35748889535, z=558576399,
    p=5958148255>n, Z=42947106491.

It is divisible by 9 and has no smaller clock-zero ancestor, since
every ancestor of a positive multiple of 3 is a larger doubling.
The selected mixed pair has signature defect 17 in the sense of
[[theory/models_computation/relational_induction/L8275_affine_identity_signature/_index|L8275's conditional identity criterion]].
This does not leave the original uncovered: its literal source word
OOOOEOOOOOOOOOOOEEOEOOEOEEEEOOEOOOEOOEEOOEEEE first descends
at clock 45 to 3821831132. Its slope 3^28/2^45 is less than one,
so the full native progression is a paid clause.

The evidence also retains the EO original 1717482735, whose selected
supplier 2321219743 is unpaid but whose source descends at clock 37;
and two r=12 originals paid through different incoming words. These
are alternatives on full guards, not a proof of uniform affordability.

## Actual original lifts of the decreasing returns

The q=2 return has an actual original lift

    n=1161502473745647, m=1102519926250751,
    u=7064094957159359, v=5097640906730879.

Source and paid head reach (9v+2,v) at clocks 47 and 39.
Adding any nonnegative multiple of 1266637395197952 to n
preserves the full guard and payment of m. Here v>n: the return
consumes the previously paid head certificate, not a newly affordable
call C(v). L8277 proves v<u on the whole return guard.

The q=3 lift has

    n=56187017487938799, m=53333770506129407,
    u=1729965352267329023, v=1404438215437390103,

with source and head clocks 54 and 46 and original period
162129586585337856. The exact literal words, slope comparisons and
CRT lifts are regenerated by the [evidence](evidence/_index.md).
A partial grammar of these returns terminates at a merger or an
uncovered leaf. Termination of that partial grammar does not cover
the leaves.

## Controls and remaining construction

Every new initial progression has n=3 modulo 4 and requires OO.
For both 3x-1 and 5x+1 shortcuts, the first image of such an n is
even, so the second O fails its native guard. The return at Z=27
likewise requires OO, whereas the control first values are 40 and 68.
The genuine top-bit pairs (5,1) and (17,1) remain disjoint for both
altered maps. No mere finiteness of a numeral or head certificate
closes those branches.

All original and substitute parameters are ordinary positive integers.
Full source guards and original price inequalities are explicit.
An infinite collection of finite CRT realizers is not one ordinary
infinite survivor. The tested repair is to preserve certificate shape,
then change a paid original or refine an exponent guard when a terminal
rule fails. Complete closure of the other endpoint relations and the
two residual one-odd exponent families remains open.

B2 remains an optional sufficient bound, with its converse from C
unknown. Ordinary GE_bin, E3 and E11 exclusions remain separate open
obligations. No implication to another recognized external open
problem is known beyond the stated C equivalences and B2=>C.
