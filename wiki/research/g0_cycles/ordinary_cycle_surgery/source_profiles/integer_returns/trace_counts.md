---
name: research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/trace_counts
desc: "The normalized first trace is a full-admission count; finite native binary dictionaries and exact target bounds do not supply an ordinary extra zero."
tags: []
sources: []
created: 2026-10-29T03:56:00Z
updated: 2026-10-29T03:56:00Z
---

# research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/trace_counts

***

For a positive reference word e with K,A and D>0, the reference phases
may be rational. Let Tr_e,c(H) count one-lap closed paths of the integer
graph with x_i<=U<=2^H x_i and v2(U)<=H. The
[[theory/g0_cycles/L10818_normalized_return_trace/_index|exact trace
formula]] is

    Tr_e,c(H)=sum_(f:D|c*rho(f)) max(0,H-osc_e(f)+1),
    osc_e(f)=max_i(B_f(i)-B_e(i))-min_i(B_f(i)-B_e(i)).

Since osc_e(f)<=b=A-K, the first difference at H=b counts every indexed
admitted f once. Restricting to binary f gives the binary count. The
normalized count does not retain the reference phases and depends on c
only through D/gcd(D,c).

| Reference e; c | H | Full traces | Binary traces | Normalized full count |
| --- | --- | --- | --- | --- |
| (1,1,2,2,2,2); 59 | 3,4 | 64,100 | 16,22 | 36 |
| Same; 177 | 3,4 | 64,100 | 16,22 | 36 |
| Same; 413 | 3,4 | 64,100 | 16,22 | 36 |
| Same; 295 | 3,4 | 244,370 | 40,55 | 126 |
| (1,2,2); 5 | 1,2 | 6,12 | 4,7 | 6 |
| (1,1,3); 5 | 1,2 | 4,10 | 2,5 | 6 |
| (1,2,2), (1,1,3), or (3,1,1); 1 | 1,2 | 0,0 | 0,0 | 0 |

The first three phase-zero intervals contain 3316,9946,23206 integers.
Their traces agree. Increasing native source volume at a fixed admission
modulus does not force an increasing trace. This rejects such an
unbounded volume lower bound, not every constant bound or source-marked
trace. Ordinary source closure would supply known zeros, but the scalar
normalization does not manufacture another zero from them.

## Bounded native supplier test

For each primitive indexed binary source with K<=15, D>0 and A<2K,
let G=gcd(D,rho(e)). Every one of the 17734 sources has a same-count
nonbinary target f with G|rho(f). They occupy 42 count cells and 67
modulus groups. The retained witness per group is checked against an
independent product enumeration of every source and a direct target
numerator sum. This is finite native coverage, not an ordinary theorem.

Forty separately detected binary cycles with odd forcing c<=199 also
have retained strict same-count targets. Their discovery searched initial
odd states only up to 50000, so the list is not all sources for those c.
The evidence reconstructs the forty exact pairs; it does not infer a
complete source census from that search.

An exact upper bound for any native target with K,A is

    max y <= floor(c*((2^(b+1)+1)*3^(K-1)-2^A)/D).

To prove it, use B_0=0 and B_i<=b+i for i>=1 in each rotated positive
affine numerator. The resulting geometric sum is
(2^(b+1)+1)3^(K-1)-2^A, attained by placing all excess first. This
bound makes a chosen native target search finite; it neither supplies
an admitted target nor bounds the original ordinary source.
