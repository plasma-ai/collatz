---
name: research/g0_cycles/changing_mass_trace/binary_targets
desc: "A whole-target binary reduction sketch, its rational counterexamples, and the remaining ordinary-integer core condition."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# research/g0_cycles/changing_mass_trace/binary_targets

***

This is an alternative sketch toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]. The
all-period rational supplier is formally refuted in [[theory/g0_cycles/L2902_rational_binary_target_supplier/_index|L2902]].
All finite inputs below belong to the [[research/g0_cycles/changing_mass_trace/evidence/_index|shared
evidence package]]. Neither integer-specific gap is claimed solved.

Call an accelerated word binary here when its letters belong to {1,2}; this
is distinct from a shortcut parity word. The proposed replacement sketch was:

    nonbinary integer countercycle
      -> [GAP B1] smaller nontrivial binary integer cycle;
    binary integer countercycle
      -> [GAP B2] arithmetic contradiction.

Together these statements would prove L526. Neither is established. An
unrestricted smaller-cycle supplier is target-equivalent, but no strictness
classification of these two restricted statements is claimed.

### Fixed-cell compression fails over the rationals

For a source with conductor Delta and G=gcd(Delta,rho), an affine target over
Z[1/6] in the same cell requires G|rho(target). The primitive source

    (1,1,1,1,1,4,3), (K,A)=(7,12), Delta=1909=23*83,

has G=23, reduced denominator 83, and odd numerators
(109,205,349,565,889,1375,263). None of the 21 binary target words has numerator
zero modulo 23. Thus arbitrary-word gcd divisibility cannot simply be
compressed into the binary alphabet.

Adding the necessary nontrivial-integer size guard does not repair this.
The literal 3x+5 cycles through 187 and 347, divided by 5, are primitive
positive rational 3x+1 cycles with (K,A)=(17,27), G=1015513 and minima
187/5 and 347/5. Their full exponent words and vertices are retained in the shared witness asset.
None of the C(17,10)=19448 binary targets has numerator divisible by G.
Both controls have every state above 3. They are still rational controls,
not counterexamples to an integer-conditioned B1.

### Changing slope and period does not give a uniform rational repair

At forcing 59 the primitive odd cycle is

    (217,355,281,451,353,559), exponents (1,2,1,2,1,3).

Dividing by 59 gives a positive rational 3x+1 source with minimum 217/59>3
and maximum 559/59. Any positive target of reduced denominator dividing 59
and strictly smaller maximum has the form n/59 with n odd and 1<=n<=557.
Its literal successor is

    n -> (3n+59)/2^v2(3n+59).

This is a COMPLETE finite vertex domain, with no cutoff on possible target
period. In its subgraph retaining only exponent 1 or 2, the only cycle is
59->59, the trivial value 1. The checker constructs and verifies a rank on
all 279 vertices: rank(59)=0; every other vertex either exits the permitted
subgraph at rank 1 or has rank 1+rank(successor). The largest rank is 8.

An independent whole functional-graph traversal on the same bounded interval
also finds the nonbinary cycle

    (1,31,19,29,73,139,119,13,49,103,23),

but no other binary cycle. Thus the failure is not a limited-period target
search. It survives any finite chain of denominator-preserving affine
operations, and includes all possible integer targets as a subdomain.
It does not refute a rule whose premise uses q=1 in an essential way.

The post-mortem is precise: balancing exponents is not a harmless arithmetic
normalization. Even allowing all target slopes and periods cannot guarantee
a smaller nontrivial binary target on the rational domain. A subsequent
binary reduction must use full ordinary integer closure beyond denominator
preservation; there is no supplied construction of that kind here.

### The binary return and an attempted integer-core repair

For a binary positive integer source, put u=(x-1)/2. A nontrivial source has
u>=1, and its recurrence becomes

    u'=(3u+1)/2,   u odd;
    u'=3u/4,      u=0 modulo 4.

Residue 2 modulo 4 is forbidden. These are the first two branches of the
ternary return S considered in the existing return-coordinate route. The smaller coordinate is not a new original-map
cycle: mapping back by 3u+2 gives T(x), an original source phase.

Every cycle of this restricted map contains an odd u, since a cycle of the
homogeneous 3u/4 branch is impossible at positive values. Between odd states,
nu2(3u+1)=2a+1 is odd and the exact return is

    G(u)=3^a*(3u+1)/2^(2a+1),
    nu3(G(u))=a.

Writing consecutive odd states u_j=3^a_(j-1)*m_j yields

    2^(2a_j+1) m_(j+1)=3^(a_(j-1)+1) m_j+1.    (B)

On an ordinary positive integer cycle each m_j is odd, prime to 3, and
m_j=2 modulo 3, hence m_j>=5. This is a genuine use of ordinary integrality.
The inverse return is also exact:

    u_j=(2^(2a_j+1)*m_(j+1)-1)/3.

However, replacing integer membership by the bound m>=5 and these local
congruences fails. The mechanical binary word

    e_i=floor((i+1)*485/306)-floor(i*485/306), 0<=i<306,

is primitive and positive. Its rational source, the restricted return,
all 127 odd-return states, the valuation transport, and (B) hold exactly.
Every ternary-free core exceeds 5, but their common denominator is nontrivial.
The shared checker reconstructs every exact core fraction. The smaller fixture (1,2,2) has
restricted return (9/5,16/5,12/5), and odd-return core 1/5, so it alone would
not have refuted the improved size guard; the 306-letter fixture does.

The proposed core-size inequality therefore stops before excluding even
the binary rational comparison class. The missing input is a global
restriction on the ordinary INTEGER cores in (B), not another lower bound
on their real magnitudes. A uniform strict inequality from that system has
not been obtained. This does not prohibit an integer-specific arithmetic
argument for B2.
