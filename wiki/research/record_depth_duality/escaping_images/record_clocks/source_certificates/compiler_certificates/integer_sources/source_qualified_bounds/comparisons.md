---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/comparisons
desc: "Signed and affine guarded sources extend the tested covered class while retaining every original price and leaving universal coverage open."
tags: []
sources: []
created: 2026-10-30T11:04:53Z
updated: 2026-10-30T11:04:53Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/comparisons

***

The [[theory/models_computation/L13109_source_bounded_polynomial_comparisons/_index|polynomial comparison theorem]] supplies the signed and affine guards and the source-sized scale bounds. Its proof gives the complete four-state graphs at denominators 73 and 217. The positive two-shift, signed three-shift and affine three-shift families require respectively

$$r^j<G,\quad r^j<2(G+2),\quad r^j<3G.$$

Their allowed later starts are also bounded in terms of the unchanged G.
Every candidate still retains the entire output window, input language,
initial residue and positive price A<G. All conclusions here are author-recorded.

## Fixed signed comparison

The construction in evidence/util/signed.py fixes one ordinary source

    G=170140419144395006672080573893167622741983384433902232395907951489412458616

and the cheaper output

    A=149164203085496992150865160673462025417629268544790998264905601305786265088
     =(64/73)G.

All 80 input guards and 82 output guards, every carry and the exact
identity are checked. The exact digit words and construction are in
evidence/assets/signed.json and its producer. The initial source is divisible by
73 and congruent to 8 modulo17.

This tests genuine complementarity at one declared source:

1. G/8>8^79. Every nonzero integer filter on EVERY retained window
   m+n<=80, including shifted windows, is unaffordable, regardless of
   its kernel equations.
2. The filed 1/17 comparison at start zero has a positive integral cheaper
   root, but the input starts 01, so its 00/11 tiling fails. The input also
   rejects the 0/11 tiling. Every originally cheaper start of all three
   filed 17 rules is checked and fails. Starts >=25, >=7, >=6 respectively
   are already unaffordable by native growth, so no untested later start
   of those rules repairs this prefix.
3. The same input prefix rejects all 119 nonnegative polynomial domains
   of degree <=6 and mass <=4 at its initial position, with every output
   initial state checked. This is only that specified bank, not all
   nonnegative polynomials or starts.
4. The 73 comparison passes the complete finite prefix at price 64/73.

The source is fixed before these prices are compared. Its finite positive
lift is a witness to the construction, not an eternal source. Its infinite
input-language qualification remains a separate hypothesis.

## Fixed affine comparison

The fixed ordinary source in evidence/util/affine_sums.py is

G=3474529425703694934610136125483541702231271935696006820355367023247313689254712256,
    A=1024746005737495280253680700603440870704153934951817679736145112847133991300928960
     =64(G-1)/217.

It has 84 retained input digits and 86 retained output digits. Every
guard, carry and affine identity is checked. G is 8 modulo 17 and zero
modulo 73, so the specified comparison banks have integral cheaper entrances and their
input-language failure is substantive:

- All six eligible filed-17 entrances (starts 0,2,4,12,14,24 for u=1)
  reject the full input prefix. The other originally cheaper candidates
  fail their residue. Native growth excludes all later starts of the
  three filed rules.
- The denominator-73, scale-one comparison rejects after three input
  updates at start zero and after two at start one. Every start at least
  two is already more expensive, including its possible negative carry.
- G/8>8^83, so every nonzero integer filter on every retained window
  m+n<=84 is unaffordable, irrespective of its kernel equations.
- The new comparison passes all 84 input updates at its actual original
  price A/G. The complete words and construction are in the JSON witness.

This is complementarity to the specified banks, not to every denominator
73 dilation or every positive polynomial at a later start. The fixture
is an ordinary finite source, not an eternal one.

## Word domains and finite merger

For a nonnegative integer polynomial k with k(0)>=1, k!=1, let its domain
consist of binary eta for which e=k(E)eta is binary.

- If a coefficient is at least two, the corresponding tail of eta is
  identically zero. The domain has entropy zero.
- Otherwise k has coefficients zero or one and contains 1+x^j for
  some j>0. Then eta_t eta_(t+j)=0. Each residue class modulo j is a
  golden-mean chain. There are at most C_k phi^N output prefixes of
  length N, where phi=(1+sqrt(5))/2.
- For k=1+x^j the bound is attained. A finite input prefix has at most
  2^j output preimages, since its first j output bits determine the rest.

The finite domain panel has 119 polynomials with mass <=4 and degree <=6; the signed fixture checks each domain directly. The elementary argument proves the entropy bound; no numerical spectral calculation is used as a premise. No domain has entropy log 2. A countable union
over k and starts cannot cover all formal binary words. This DOES NOT
disprove coverage of the ordinary eternal words.

The positive two-shift consumer keeps its arithmetic hypothesis explicitly.
If e_(s+t)=eta_t+eta_(t+j), eta_t eta_(t+j)=0, put

    S_j(eta)=sum_(i<j) eta_i 9^(j-1-i)8^i,
    A=(8^j g_s-S_j(eta))/(8^j+9^j).

The numerator must be divisible by the odd denominator, and A must satisfy
0<A<G. Uniqueness of the binary 2-adic source gives g_(s+t)=a_t+a_(t+j).
The rational formulas have bounded odd denominators; together with integral
A and the native recurrence this preserves every ordinary output guard.
No leading output bit is silently fixed: different leading runs carry
different residues. At a later start the slope at the original source is
r^s/(1+r^j), with its exact finite correction retained.

One attempted repair was to use only a finite recoding and then merge the
output into a later input state, avoiding an infinite tiling obligation.
It provides no new native comparison. Every positive native endpoint y
has at most one predecessor, since (8y-e)/9 is integral for at most one
e in {0,1}. If h_N=g_t and h_0<G, injectivity implies N>t and
h_(N-t)=G. The donor is an actual backward extension of the original.
At a least positive eternal original no such predecessor exists. The
claim that a finite patch can furnish a different merging donor is FALSE
for this native grammar; its exact failure is unique ancestry. The
predecessor formula was checked at every y<10000, in addition to its
one-line proof. This obstruction does not cover an infinite guarded
comparison that never merges.

## The uncovered class

A possible least positive eternal G remains uncovered if every candidate
in these source-bounded families fails its residue, positive original price,
or full input language, and every remaining paid informative kernel lacks
a complete terminating or periodicity certificate. This is an exact
qualified complement, not a proved nonempty class of eternal integers.
No fixed census or finite prefix decides the infinite qualification.

The rational sliding-window comparison
e_(t+a)-e_t=eta_(t+b)-eta_t preserves
C=sum_(j<b)eta_(t+j)-sum_(i<a)e_(t+i).
Its native entrance must additionally impose S_a(E)g=S_b(E)a+C.
Discarding C changes the comparison. The case a=1,b=3,C=1 gives the
affine rule above. Optional finite graphs at a<=6,b<=8,a+b<=13 show
no spectral enlargement beyond values near phi; those floating displays
are exploratory, not an all-parameter entropy theorem or arithmetic obstruction.
