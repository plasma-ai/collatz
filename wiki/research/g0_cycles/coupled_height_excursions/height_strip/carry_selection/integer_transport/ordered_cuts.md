---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts
desc: "Single-reference resets and exact cyclic-cut certificates for arbitrary words; selecting a strict cut from an admitted ordinary source remains open."
tags: []
sources: []
created: 2026-10-27T21:55:03Z
updated: 2026-10-27T23:57:30Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/ordered_cuts

***

The changing-height ordinary-U half-target implication remains open.
The route here excludes a source by comparing two of its actual physical
phases. It retains both complete cyclic arcs and avoids an unknown target
or a fixed return alphabet. Its identities and conditional consumer are
proved at author standing; its source-conditioned cut supplier is open.

## End-to-end argument

1. Keep one primitive positive ordinary unit source with totals (2t,2a),
   D=2^a-3^t>0, a<2t, changing absolute half-height, and global leastness
   among nonfixed positive cycles. Its h, ell, r, alpha, S and unoriented
   U are those of the same source, with U_t=-U_0.
2. For any two distinct phases i,j, compute the determinant J_ij from
   the physical arc A from i to j and its complement B. This retains
   every affine reset and its actual order. Full U makes z_ij=J_ij/M
   integral, M=2^a+3^t. **Held:** x_j-x_i=z_ij/D.
3. Compare the common forward exponent context and its first mismatch.
   If its total is c and the first unequal exponents have minimum b,
   put d=c+b. **Held:** v_2(z_ij)=d. Ordinary phases require the
   quotient z_ij/(D*2^d) to be a nonzero odd integer. With
   v=v_3(z_ij), they require z_ij/(D*2^d*3^v) to be a nonzero
   integer coprime to six.
4. **GAP:** supply a pair with 0<|z_ij|<D*2^d, or with
   0<|z_ij|<D*2^d*3^v, from the admitted source and leastness.
   Neither full U, the determinant identity nor the tested finite sets
   provides this strict inequality universally.
5. Such a pair contradicts ordinary source integrality and excludes the
   admitted source. On the least-source domain this exclusion and the
   desired half-target implication have the same endpoint: the held
   literal target consumer already contradicts leastness whenever a legal
   q is supplied. No strictly weaker keystone classification is claimed.

[[theory/g0_cycles/L2699_cyclic_cut_valuation_certificates/_index|L2699 proves steps 2 and 3]].
The direct modular/literal construction remains a parallel route to a
legal q; there is no proved dichotomy that failure of every cut supplies q.

## Ordered resets without products of center denominators

For a physical word W write W(y)=lambda_W*y+beta_W, with
lambda_W=3^|W|/2^sum(W) and beta_W=rho(W)/2^sum(W). At one rational
reference k=r/q, q>0, define the integer

```text
R_k(W)=q*rho(W)-r*(3^|W|-2^sum(W)).
R_k(VW)=3^|W|R_k(V)+2^sum(V)R_k(W).
R_k(W)/(q*2^sum(W))=beta_W-k*(lambda_W-1).
```

[[theory/g0_cycles/L2698_balanced_ordered_reset_growth/_index|L2698 proves these identities and the exact growth counterexample]].
There is no inherent product of expanding-center denominators in this
representation. The size of the actual ordered reset remains uncontrolled.
The two-pole expansion also makes the limit of a simpler recursion explicit:
for distinct centers k_B,k_E and slopes b,e,

```text
E^m(B^p(Y))=b^p*e^m*(Y+k_B)+e^m*(k_E-k_B)-k_E.
```

Centering at one pole removes only one run parameter. It does not give a
repetition-free expression at both distinct poles. This is a failure of
that proposed simplification, not a prohibition on ordered elimination.

Use the expanding paired B witness in the refutation of L2697 and the
paired C return from the return-word assets. Their second physical words are

```text
B=(1,1,1,1,1,1,1,1,2,2,1,1,3,5), C=(1,3).
F=B^4 C: length 58, total 92, slope f<1.
E=B^5 C: length 72, total 114, slope e>1.
```

Append E when the current total slope is at most one and F otherwise.
Then f<=lambda_n<=e, but beta_n grows linearly, between the explicit
bounds of L2698. Moreover 29s-46L=-6 times the number of E macros,
which is unbounded below; s/L tends log_2(3). Thus bounded slope and
a fixed finite collection of centers do not imply the constant intercept
or positive exponent-surplus bounds of the solved return envelopes.

The paired source PRE MID W_n SUF preserves the signed seam
(3,1)->(-3,-1), with one U crossing and maximum absolute height three.
It has t=23+|W_n|, a=40+sum(W_n), and D>0 since
(3^23/2^40)e<1. Eight exact examples, n=1,2,4,8,16,32,64,128,
are primitive and full-U. Every one has reduced denominator f_D=D>1;
the examples with n>=2 have minimum above one. Their gate at actual
forcing is one, so they have shorter targets and are not globally least
controls. No infinite primitivity claim is needed for the reset theorem.

At n=1,8,128 an ordinary integer seam Y in the rational seam's exact
dyadic cylinder gives positive ordinary local paths from (8Y+1,Y).
Every exponent is exact and the terminal U seam holds, but the swapped
physical endpoints do not close. The missing global S condition persists.

## Cancellation between cuts

The determinant is

```text
J_ij=rho(A)*(2^sum(B)-3^|B|)-rho(B)*(2^sum(A)-3^|A|),
x_j-x_i=J_ij/(D*M).
```

This replaces a global reset size bound by a local difference of two
complete ordered affine arcs. If their forward contexts agree for l
letters of total c, subtraction gives

```text
kappa=(x_j-x_i)/2^c=(x_(j+l)-x_(i+l))/3^l.
```

An ordinary source requires kappa in Z minus zero. One sufficient test
chooses l with 3^l greater than the whole source width and looks for a
repeated context. A stronger implementation sorts the terminal values
within each identical-context class. A class with m elements must have
diameter at least (m-1)*3^l in an ordinary source. Adjacent gaps below
3^l certify exclusion without a bound on the overall width.

The first unequal exponents strengthen this test: their smaller valuation
b supplies the extra factor 2^b. The common context may now be empty.
For the word (1,3), the phases are 5/7 and 11/7; no nonempty context
repeats, but the first-mismatch quotient is 3/7. At actual forcing seven
the quotient is three. This example tests the operation's strengthening;
it is outside the changing-height and a<2t target domain.

## Exact controls for the new operation

Each selected quotient below is recomputed from both arcs, not inferred
from a denominator label. Full-U examples have integral J/M; near-sources
missing the M conductor need not have that property.

| Source | Unit dyadic quotient | Denominator of J/M | Missing premise |
| --- | --- | ---: | --- |
| denominator 11 | 3/11 | 11 | Entire U |
| denominator 24917 | 1561/24917 | 24917 | Entire U |
| denominator 1753, all absolute U>1 | 17/1753 | 1753 | Entire U |
| forcing 59 | 13/59 | 59 | Entire U |
| forcing 2741 | 155/2741 | 2741 | Entire U |
| W1016 | 237/6487 | 1 | Ordinary unit S |
| W2337 | -1402322807/43295774645 | 1 | Ordinary unit S |
| L1077 | 26240045583/37338417127 | 439291 | Both conductors |

All actual-forcing quotients are nonzero odd integers. L1078 is a local
pair of paths, with no closed source to input into this determinant.

All sixteen native controls, the 135 retained full-U words and 25 retained
empty full-U cells have arbitrary-cut certificates. Among the latter two
sets, half-pair dyadic certificates exist for 121/135 and 24/25;
adding ternary cancellation gives 125/135 and 25/25. These are finite
counts on the exact retained words, not probabilities or source coverage.

The weaker global-width context test succeeds on 132/135 and 25/25;
sorting within context classes succeeds on all 160. Four longer sources
PRE A^n MID C^m SUF test local cancellation in a different regime:

| (n,m) | (t,a) | Global-width context length | Local context length | Local exponent total |
| --- | --- | ---: | ---: | ---: |
| (1501,303) | (3631,5755) | 173 | 7 | 11 |
| (949,190) | (2301,3647) | 114 | 7 | 11 |
| (397,77) | (971,1539) | 54 | 7 | 11 |
| (1628,329) | (3937,6240) | 186 | 6 | 9 |

All four have minimum above one, full U and nonordinary S. The tests use
no logarithmic estimate. Seven small controls with previously qualified
leastness also admit cuts, but none repeats an (h,U) state on a proper
half-period arc. Their single U crossing therefore does not establish
an internal-circuit reduction. Thirty-two further exact discovered words
have context certificates; their retained list is not an exhaustive
forcing or period classification.

## Failed suppliers and remaining input

[[theory/g0_cycles/L2700_full_u_local_cut_obstruction/_index|L2700 supplies one full-U counterexample to two local suppliers]].
Its minimum is 727/233>1 and min|U|=3. None of its eight antipodal
pairs gives a strict dyadic or mixed core. Unrelated cuts 0,1 do give
15/233. The same source has an explicit shorter forcing-233 target,
so neither ordinary unit membership nor global leastness is retained.
The failure rules out the stated local relaxations only.

[[theory/g0_cycles/L2704_full_u_local_spacing_supplier/_index|L2704 also refutes selection only at repeated signed states or at real gaps below two]].
Its denominator-499 source defeats both alternatives while unrelated cuts
give 17/499. [[theory/g0_cycles/L2705_integral_u_return_centers/_index|L2705 refutes the automatic-integral-center repair]]:
equal signed return states can have nonintegral physical centers even at
the actual forcing. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/full_phase_carries|full-phase and unrestricted-cut continuation]]
retains the repaired operation, these counterexamples, and exact finite
samples without turning successful samples into coverage.

The [unbounded signed graph and its finite tests](signed_bridge_tests.md)
remove the fixed-return-alphabet restriction. They still provide no
uniform bound on the source or on context diameters.

A further repair uses the entire dyadic residue of a phase gap with
arbitrarily high precision. [[theory/g0_cycles/L2701_complete_residue_gap_equivalence/_index|L2701 proves this detects exactly nonintegral gaps]],
and, because a<2t supplies an exponent-one edge, exactly nonordinary
sources. On full U it simply detects missing ordinary S. This is an
equivalent test of the unresolved premise, not a source-conditioned proof.

The next required input is a strict bound for some arbitrary cut, using
the admitted source and leastness, or a direct legal-q selection. The
bounded cut operation is tested and unrefuted as a continuation. Its
successful examples do not prove a universal supplier. The generic
spacing and valuation lemmas also hold for the usual 3x-1 and 5x+1
cycles and accept all six controls. Their primitive even-even antecedents
are absent; that absence supplies no sign or multiplier separation.
