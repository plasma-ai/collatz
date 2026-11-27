---
name: research/models_computation/relational_induction/original_price_clauses/bounded_clauses
desc: "Exact bounded incoming-word decisions, their native counterexample, and the scope of a finite-bank shadow obstruction."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:03:37Z
---

# research/models_computation/relational_induction/original_price_clauses/bounded_clauses

***

An incoming word from an actual m<n can pay at source height x>=n.
A bound on its number of odd runs defines a complete finite search;
a bound chosen merely to stop a search does not.

## Complete bounded-run calculus

For price n>=2 the largest endpoint of a first odd run from odd
0<m<n is

    P(n)=max_a [3^a*w_a-1],
    w_a=largest positive odd <=floor(n/2^a),
    1<=a<=floor(log2 n).

Indeed m=2^a w-1<n exactly implies 2^a w<=n, and its first
odd run has length a. A partial odd run is bounded by its endpoint;
subsequent even steps only decrease. For a bound of j odd runs,
start with p_0=n-1 and define

    n_1=n, n_j=max(n,floor(p_(j-1)/2)+1) for j>1,
    p_j=max(p_(j-1),P(n_j)).

After a completed odd run at least one even step precedes the next
odd run. Its odd starting value is therefore strictly below n_j.
These formulas bound every endpoint of any word with at most j
odd runs. They are upper bounds, not claims that all maxima are attained.

For two runs the general nonempty-odd word is
O^a E^e O^c E^f, with a,c>=1,e>=1,f>=0. Reverse a target x by

    Z=2^f*x,
    u=2^c*(Z+1)/3^c-1,
    m=2^a*(2^e*u+1)/3^a-1.

The peak bounds limit f and e; divisibility limits c and a by the
ternary valuations of Z+1 and 2^e u+1. Check positivity, m<n
and all native letters. Single odd-run words are included separately.
Recursively removing the last odd run gives the same finite decision
for any fixed number of runs. A work cap raises an error, never a
negative answer. Even starting suppliers add no new successful branch
for x>=n, because their initial halvings reach a smaller odd supplier.

The evidence compares the complete reverse decision with independent
literal forward enumeration at all prices through 40 for two runs
(9888 endpoints), and through 30 for three runs (10729 endpoints).
This validates those finite domains; completeness of the parameter
bounds is the preceding mathematical argument.

## A native three-run failure with a longer repair

Let n be the least positive multiple of 9 native for

    W OOO EO (OEO)^10 E,
    W=OOE V^37 B^7 P,
    V=OOOOEOOOEEE, B=EO V^5, P=OOEOOEEEOOEOEEEO.

It has 859 bits. If k is its W endpoint, put
u=(9*(k+1)/8-1)/4 and x=9u+2. The original is hard through
its true top-bit clock, and the true head has an explicitly replayed
first-arrival certificate of 4886 steps. The complete three-run
incoming decision at x exhausts 48436 recursive states with no m<n.
The checker reconstructs n by this exact native word and CRT rule;
no cached search output is needed.

This does not refute arbitrary incoming closure. If G is the word in
[[theory/models_computation/relational_induction/L8270_fixed_core_price_region/_index|L8270]],
the positive integral inverse of (OOE)^8 G at 2k+1 is below this
same n. Appending O^4 EE meets x. The complete incoming word has
32 odd runs and is replayed literally. Thus the longer language repairs
the same instance where the three-run language fails.

For even-exponent Mersenne mergers, the two-run decision recovers the
true smaller head for every tested exponent from 4 through 40. The
exponent-4 merger also has the one-run supplier 13->20; no one-run
supplier exists in the tested exponents 6 through 40. These finite
calibrations are not claims about all exponents.

## A finite bank with bounded local clocks

In the native mixed escape write u+1=2^(3q)z, a=2q+2,
M=3^a z and X=M-7. A natural bank of paid helpers is

    m_d=2^(a+d)*(z/3)-1,
    m_d --O^(a+d)--> 3^(d-1)*M-1,

for finitely many fixed d with a+d>=1. At fixed r,t,s, sufficiently
large q makes every chosen m_d<n. This follows by substitution into
the unchanged-price formula: relative to L8267's helper, m_d+1
is multiplied by the fixed factor 2^(d+1), while its coefficient of
n decreases as 2^(-q). This is only a price statement; it says
nothing about a merger.

No fixed bounded local clock rule makes such a bank complete. At the
bookkeeping value M=1, the source is -6 and its native rational
orbit stays at most -1, eventually reaching -1. Each helper starts at

    2^(a+d)/3^(a+1)-1 > -1.

Both affine branches preserve the open interval (-1,infinity), so
none of these rational helper trajectories meets the source. All
denominators are odd. For any finite set of source and head clocks,
the unequal endpoint differences have finite 2-adic valuations.
Sufficient finite binary closeness of M to 1 preserves every tested
native word and makes the corresponding ordinary endpoint differences
nonzero. The full original prefix permits any such finite binary
condition: its native endpoint progression has odd increment after
the forced powers of two are divided out. CRT also preserves n=0
modulo 9. This produces actual positive originals defeating each
fixed bank and clock bound; it does not use a rational input as a
counterexample to convergence.

The retained first test fixes r=38,t=1,s=2,q=20, d=-5,...,5.
It imposes M=1 modulo 2^112 and constructs the least native
original by appending EOEE O^108 to its full prefix. This original
has 1013 bits, is hard, and its actual top-bit head certificate has
6316 steps. All eleven helpers are smaller than the original. No
source value through 16 local steps meets any helper value through
its a+d+16 steps, including the initial long odd run. The maximum
rational endpoint-difference valuation is 47; all values and guards
are recomputed.

The result concerns this finite bank with bounded clocks. Unbounded
native run macros, varying constants or other relational compositions
are outside its hypotheses. In particular, the exact unbounded repair

    M=1+2^e v,
    M-7 --EOEE--> T(2^(e-3)v-1)

pays whenever that new incoming head is below n. The
[[theory/models_computation/relational_induction/L8268_terminal_mersenne_price_gap/_index|full-provenance terminal family]]
shows where this repair's displayed price fails. Its entire r=38,t=1
family is nevertheless covered by the fixed-core composition in the
[terminal ladder analysis](terminal_ladders.md). Other native guards
remain open. No capped unsuccessful exploration is used as a negative
premise.
