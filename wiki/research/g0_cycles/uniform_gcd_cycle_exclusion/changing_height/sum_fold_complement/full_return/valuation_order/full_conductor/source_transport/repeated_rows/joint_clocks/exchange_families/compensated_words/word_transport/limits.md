---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/limits
desc: "Exact realization, selector, finite-search and residue limits of the complete-word construction."
tags: []
sources: []
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:25:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/limits

***

## Free numerator solutions do not realize a word

At H=3 use gamma=(5,2,5), old flags {0,3,5} on gamma squared, and
minimum forcing f=13653891641. Put X=4096,Y=27,P=233. The old block
signed numerators are -215,215. Replace only the second by the free
integer 135. The full signed numerator becomes K=547155, divisible by
its full residual five; the squared increment 80^2 also passes the norm
condition. Both magnitudes are at most P. The unsigned numerator is unchanged.
The initial data are

    S=7036670133, W=3116923173,
    l=5076796653, sigma=244984185.

They are positive odd integers and satisfy the initial inverse cone.
Nevertheless the only even admissible flag sets on gamma are empty and
{0,2}, giving signed numerators -233 and 215. The candidate 135 is not
realizable. Unsigned injectivity fixes gamma when P=233 and the clocks
are fixed. Thus full congruences, a norm bound and an initial integral
positive grid do not supply complete word realization. This counterexample
is in changed forcing and refutes only that enlarged implication.

The exact unsigned decoder uses
P(a_0,...,a_(n-1))=3^(n-1)+2^a_0 P(a_1,...,a_(n-1)).
For n>1 the suffix numerator is odd, so a_0=v2(P-3^(n-1)). Reject a
nonpositive difference, a nonpositive exponent or an exponent exceeding
the remaining positive budget; strip and repeat. The last numerator must
be one and the remaining exponent positive. This is a necessary and
sufficient inverse, not a congruence heuristic.

## Finite whole-copy failure and its repair

For the reference source `active_sum_and_difference`, n=326,b=517,H=4,
the same-forcing residuals are qminus=7,qplus=X+Y,qM=5. Every replacement
whose maximum is below the old maximum has S_i<17*max_old. This yields
an exact upper bound on the unsigned numerator of a proposed block.
Combining that bound with the sharp fixed-clock range and full unsigned
congruences gives a finite list of possible complete numerators.

At cuts {0,311,312,325}, changing either entire copy while retaining the
other gives 56009 nonzero candidates in those necessary maximum boxes;
none decodes to a positive word. For the 455 four-position proposals at
positions {311,312,313,325}, an unrestricted other complete word in the
same necessary maximum box gives 2880383 nonzero congruence candidates;
none decodes. The 150 zero-increment admissions force repeated words.
These are failures of the stated searches. They exclude neither shorter
primitive periods with larger maximum nor simultaneous unrestricted changes
of both blocks. L2373 supplies the latter repair on this same source.

At clocks (10,16), enumerate all k=2 plus bases and sort by decreasing
number of letters above four, increasing maximum letter, then left word.
For the first five bases, use exactly the 104 cyclic cuts of the specified
27G/77N order from L2373 and require 21 reversals. Their counts are

| Base index | Unsigned admissions | Signed admissions | Strict descents |
| --- | ---: | ---: | ---: |
| 0 | 13 | 0 | 0 |
| 1 | 9 | 0 | 0 |
| 2 | 15 | 0 | 0 |
| 3 | 17 | 0 | 0 |
| 4 | 9 | 9 | 9 |

The exact bases are regenerated from all positive compositions, and each
signed count is obtained by complete finite dynamic programming on the
actual word. This refutes a selector over these cuts for every base; it
does not assert failure for other orders or generators. The fifth base
is the complete primitive-sum repair.

## The common fixed residue has a small modulus

For the G,N of L2372, suppose normal N, normal G and G with its high
letter reversed all fix one residue z modulo q, with gcd(q,6)=1. In
normalized signed residue coordinates, N forces z=7 modulo q. The
other two fixed-point defects are

    7(1024-729)+1145=3210,
    7(1024+729)-121=12150.

Their gcd is 30, hence q divides five. This proves a limitation of this
specific common-fixed-residue shortcut, not of all residue trajectories.

A unit adjacent-swap difference also fails to imply full support at fixed
clocks. The two words G_L N_L and N_L G_L have numerators 17473 and
14263, differing by 3210, a unit modulo seven. Seven divides their
combined difference clock 2^13-3^8. Yet the only two orders give residues
{1,4}, not every residue modulo seven.

The tested high-letter repair enumerates

    u=(1^m,e,tail), H+1<=e<=H+4, 1<=m<=2e,
    length(tail) in {1,2,3}, tail letters in {1,2,3}, k in {2,14},

and decodes P(u)+k(2^sum(u)-3^len(u)) at the same clocks. Every accepted
partner is recomposed. The declared finite results are

| H | Tested pairs | Accepted minus pairs | k=2 pairs | Maximal odd three-free fixed-residue moduli |
| --- | ---: | ---: | ---: | --- |
| 4 | 4056 | 34 | 32 | 1,5,7,53 |
| 21 | 14664 | 18 | 18 | 1,5,7 |
| 40 | 26520 | 16 | 13 | 1,5 |
| 49 | 32136 | 34 | 34 | 1,5,7 |

For the last column retain N, its fixed residue seven, and require both
the normal and high-flag versions of u to fix it. For example H=40
admits u=(1^41,41,1) with k=2, length 43,total 83; its partner is
regenerated by the exact decoder. High-letter construction is therefore
possible, but this finite fixed-residue repair supplies no large actual
signed modulus. Seven cannot divide X^2+Y^2 for coprime X,Y, because
-1 is not a square modulo seven. Nonconstant residue paths remain open.

## Primitive descent may leave constant height

At forcing f=59,H=2, the primitive half word (3,1,1), flag {0}, gives
literal word (5,1,1,1,1,1) and states
(1399,133,229,373,589,913). Its sum fold has denominator five and its
normalized difference denominator 59 does not divide three. Among all
126 positive literal words of length six,total ten, precisely 36 give
ordinary cycles at this same f. The word (1,2,1,2,1,3) has states
(217,355,281,451,353,559), primitive period six and smaller maximum.
Its heights are nonconstant. Thus an inventory restricted to constant-height
operations does not exhaust primitive-sum descents in changed forcing.
No forcing-one exclusion or countercycle follows.

## Low digits without seed reachability

For odd H, B=2^H,d=B-1,lambda=(B+1)/3, write Y=Bq+lambda. Then
3Y+d=B(3q+2). Taking q=4B gives an eligible local event

    Y=4B^2+(B+1)/3, 3Y+d=2^(H+1)(6B+1).

At H=5 this is 4107 -> 193, valuation six. It is not seed generated:
the complete d=31 seed union has 18 states, maximum 131. A local low-digit
bound alone therefore fails; the missing seed-reachability invariant remains
unknown. The finite observations for odd H=5,...,21 have seed-union sizes
18,98,346,1512,5746,23826,96540,382508,1530217 and high-digit hit counts
1,1,0,1,2,0,2,1,0, all ineligible. These counts neither prove nor refute
a uniform carry invariant or U. The finite algorithm and exact invocation
are retained under the evidence contract.

## Controls and next input

The same word identities hold for multiplier five; positive 3x-1 cycles
through five and seventeen, their negative 3x+1 counterparts, the positive
5x+1 cycles through thirteen and seventeen, and (213,35)->(5,53) remain
explicit controls. H31 remains difference-only. H37 retains its actual
denominator 616318177 and held eligible bound 17. The held H49 repair and
six actual-height reset paths are in the parent evidence and retain their
scope. None of the new changed-forcing examples has the required actual
mean denominator dividing 2^H-1.

The tested repair is a word-generated residue path with a full clock budget,
followed by every physical phase and rank comparison. The needed input is
source-conditioned reachability at the forcing-one residuals. Its status
is unknown, not false and not supplied by high letters or a gcd argument.
