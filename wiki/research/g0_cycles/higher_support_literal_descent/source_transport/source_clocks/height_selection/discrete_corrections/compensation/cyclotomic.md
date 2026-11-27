---
name: research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/cyclotomic
desc: "Full prime-power accounting, source-dependent arc cancellation, the equal-three-block restriction and exact finite repair scopes."
tags: []
sources: []
created: 2026-10-29T01:36:28Z
updated: 2026-10-29T01:36:28Z
---

# research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/compensation/cyclotomic

***

Let g=gcd(K,A), k=K/g, a=A/g, X=2^a,Y=m^k and uk-va=1.
For prefixes S_i put H_i=ai-kS_i and J_i=ui-vS_i. Modulo the whole
D=2^A-m^K, [[theory/g0_cycles/literal_compensation/L10607_full_d_twisted_carry/_index|the twisted identity]] is

    C(e)=t^(a(K-1))*rho^(-u(K-1))*sum_i t^(-H_i)rho^J_i,
    t=2^u*m^(-v), rho=X/Y.

Modulo Phi_1=X-Y the rho factor is 1. Equality of normalized height
multisets therefore preserves the gcd of C with Phi_1, including all
prime powers, up to multiplication by a unit. At coprime counts,
H_i modulo K identifies i modulo K; normalization allows only a common
cyclic reanchoring. Thus the height multiset determines the word up to
rotation in that domain. This says nothing against changing heights.

For common-height arcs with lap shifts s_j, let T_j be their original
twisted contributions. Relative to a common shift s, the condition is

    sum_j (rho^s_j-rho^s) T_j = 0 mod d.

Congruent shifts modulo delta suffice when d divides Phi_delta(X,Y).
They are not necessary for this actual residual sum to vanish. If arc0
is held first and all marked offsets lie in[0,g), congruent shifts
modulo g force the identity permutation. This is only a statement about
that sufficient scalar test. The explicit unequal-arc source in
[[theory/g0_cycles/literal_compensation/L10608_unequal_arc_compensation/_index|L10608]] has shifts(0,1,-5)
and still preserves ALL of Phi_12(4,3)=193, with a strict native descent.

The valid narrower obstruction is
[[theory/g0_cycles/literal_compensation/L10609_equal_three_block_rigidity/_index|the equal-count three-block theorem]].
For equal blocks, the carry difference is X(X-Y)(c_V-c_W);
divisibility by P=X^2+XY+Y^2 and the strict bound abs(c_V-c_W)<XY
force V=W. Unequal arcs and height-changing corrections are outside
that proof's hypotheses.

Separate factor zeros likewise do not imply full admission. The
repetition(1,1,3)^5 vanishes at both Phi_1=5 and Phi_5=3841105 but
has root 19/5. For a repeated target z^n, use

    C(z^n)=E_n C(z),  E_n=D(z^n)/D(z),
    d|C(z^n) iff d/gcd(d,abs(E_n))|C(z).

At the full determinant this is precisely ordinary admission of the
lower word. Automatic cancellation of some factors does not disqualify
a shorter target; its primitive rank is measured against the unrepeated
source. Neither factor cancellation nor a source denominator change is
an ordinary-unit target by itself.

## Exact finite scopes

The following three-arc distribution counts use canonical primitive
source words and marked common-height levels with exactly three arcs.
Rotations of the source are excluded; different marked levels remain
different events. They are not independent samples or target classes.

| Counts and multiplier; modulus | Marked events | Source zero events | Both zero |
| --- | ---: | ---: | ---: |
| (10,20), m=3;181 | 5960 | 29 | 0 |
| (8,20), m=5;17 | 816 | 45 | 0 |
| (12,21), m=3;7 | 2280 | 336 | 24 |

One modulus 7 pair has blocks(1,1,1,4),(1,1,4,1),(4,1,1,1), with
carries 65,121,331, all 2 modulo 7. Its carries 7104097 and 5840737 share
conductor 4759 and have maxima 84179/4759 and 71219/4759. This does not
extend to the full third factor 33313=7*4759, consistently with the
equal-three-block theorem.

For two disjoint adjacent-letter swaps at positions i,j, the changes
are sums of terms

    Delta_i=m^(K-2-i)*2^S_i*(2^e_(i+1)-2^e_i).

Every cyclic anchor is included before target-class deduplication.
With a full primitive part already admitted in the source, the scopes
are:

| (K,A), primitive part | Source classes | Distinct tested targets | Part preserved | Full native lower targets |
| --- | ---: | ---: | ---: | ---: |
| (10,20),181 | 47 | 774 | 6 | 2 |
| (12,20),1753 | 2 | 23 | 0 | 0 |
| (14,24),6283=61*103 | 8 | 233 | 0 | 0 |

Among the six part-preserving cases in the first row, one gains an
extra factor 11 and fails full native admission; three fail rank; two
pass both guards. The paired example in
[[theory/g0_cycles/literal_compensation/L10614_block_commutator_admission/_index|L10614]] has total change
-181*1792 and native maxima 32471 to27935. Part preservation alone is
not the acceptance test.

For the common-height census at(12,24), restrict to marked levels with
three through six arcs and already193-admitted primitive sources.
The counts are578 source classes,10913 nonrotation permutation events,
and 48 events preserving the full193. There is no claimed universal
residue deficit law or probabilistic nonemptiness result.
