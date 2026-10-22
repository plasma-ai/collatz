---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_supplier_composition
title: Composing binary spans and parity cylinders with one literal seed
desc: |
  Paid separating pairs and bounded common models exclude explicit
  logarithmic-depth subclasses. Weighted state bounds give a conditional exit.
  A paid cover across depth changes forces cofinal formal rank two.
  Parity cylinders retain a distinct cofinal arithmetic gap, and
  determinant-one matrix normalization fails at its paid budget; a
  polynomial-determinant scalar construction remains open.
tags: []
sources: []
created: 2026-10-21T18:58:00Z
updated: 2026-10-21T18:58:00Z
---

# Composing binary spans and parity cylinders with one literal seed

This is an author-recorded composition by Plasma AI, tier 0. It joins
the explicit pair in
[[theory/g1_tower/L941_proper_binary_contact_spans/_index|L941]],
the bounded model in
[[theory/g1_tower/L942_binary_hankel_weighting/_index|L942]], and the sparse
models and coefficient counterfamily in
[[theory/g1_tower/L943_sparse_binary_contact_models/_index|L943]] and
[[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_index|L944]]
to the existing literal consumer. It also gives the paid cross-depth
cover and places the separate cylinder construction beside those implications.
The restricted-family
exclusions are consequences of those author-standing inputs, not an
independent verification or an exclusion of every arbitrary word.
The full [[theory/spine_potential/L527_g1_tower_kill/_index|L527 target]]
remains open.

## One word, one seed, and three different prices

For arbitrary bits b_j retain the actual word

```text
d_j=floor(log_2(j+1))+6,
a_j=floor(d_j log_2 3)-2,
g_j=a_j-d_j+b_j,
w=1^(d_0)0^(g_0)1^(d_1)0^(g_1)... .
```

The membership proof in
[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|L824,
Section 6]] puts every such word in DIV*/TENDING at author standing.
Suppose its original literal seed is one fixed rational nu=p/B, with
B positive and odd. The moving literal is y_k=Z_k-1, and Y_k=B y_k
is integral. If r_k is the start of run k and A_k=sum_(j<k)d_j, set
E_k=A_k log_2 3-r_k. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/literal_span_separation/_index|signed-height consumer]]
gives, for this same seed,

```text
k<=E_k<3k,
c_nu 2^E_k<=|y_k| eventually,
|Y_k|<=(|p|+2B)2^E_k,
H(y_k)<=C_nu 2^E_k.
```

Here H(A/B_k)=max(|A|,B_k) for a reduced fraction with B_k>0.
The lower bound uses the exact depths v_2(y_k+1)=d_k and fixed B.
It is not an inference from TENDING alone. None of these identities
equates a convergent real model with a literal 2-adic value.

At depth d put D=3^d, a=floor(log_2 D)-2, x=2^a,
q=x/D and u=2^d/D.
Always 1/8<q<1/4. The windows and currencies are distinct:

| Construction | Start and length | Paid object |
| --- | --- | --- |
| Local contact span | k=2^n, d=n+6, M=ceil(16k/d) | Degree L<=5M/8+o(M), nominal joint coefficient height H=D^floor(M/4); complete-prefix inflation exp(O(M)) |
| Whole-plateau relation test | M=2^n, k=M-1, d=n+6 | Original normalized integer weights, final cube height 2^(4M) |
| Parity-cylinder separation | M=2^n, k=M-1, d=n+6 | The same numerator Y_k and residue modulus 2^(aM+s_M); no auxiliary contact row |

An ordinary coefficient bound in the first row is not the weight
bound in the second. The matrix-clearing factor C used below is not
the fixed seed denominator B.

## An explicit logarithmic-depth subclass does compose

At a cofinal set of the local scales, choose L_0 within one below
floor(5M/8) such that M-L_0 is even. Put

```text
h=(M-L_0)/2, alpha=2^h, p_0=2h+1=M-L_0+1.
```

Require the actual M-1 transition bits starting at k to agree with
the periodic transition pattern 1^h 0^(h+1). All other bits are free.
These restrictions are compatible: M/k tends to zero, so the selected
windows are disjoint and fit their constant-depth plateaus eventually.
They define infinite words even though h changes with the window.

For such a window write H_M(z)=sum_(j<M)c_j z^j, c_0=1 and
c_(j+1)=2^(b_(k+j))c_j. L941 constructs integer pairs R_0=(P,Q)
and R_1=(W,V) with

```text
P=sum_(j<p_0)min(2^j,alpha)z^j, Q=1-alpha z^p_0,
P V-Q W=alpha^e z^M(z-alpha),
e=floor((M+h+2)/p_0),
deg R_i<=L_0,
height(R_i)<=H_*=8(p_0+1)alpha^(e+2)=2^O(M),
Q_i H_M-P_i divisible by z^M.
```

Here M>=2p_0-1 holds eventually. The finite contact uses only the
specified M-1 bits; the last gap is still allowed to be either choice.
Both rows lie in the original allowed height H eventually. At the
actual q their determinant is nonzero, because q is neither zero
nor alpha. Thus the nonzero linear functional

```text
ell_k(P_i,Q_i)=y_k Q_i(q)+(1-u)P_i(q)
```

cannot vanish on both rows, for either sign of the rational seed.

The complete height and valuation calculation stays on that selected
row. Write y_k=A/B_k in lowest terms, with B_k dividing B. For a
common degree cap L=floor(5M/8), the cleared integer is

```text
I_i=B_k D^(L+1) ell_k(P_i,Q_i),
v_2(I_i)>=aM,
|I_i|<=4 H(y_k) H_* D^(L+1),
aM-log_2[4 H(y_k) H_* D^(L+1)]
    >=(2log_2 3-3)k-o(k) -> infinity.
```

The last inequality even permits replacing H_* by H exp(O(M)).
The contact identity is cleared before division by Q_i(q), so it
does not discard any denominator valuation. The selected nonzero
integer would eventually have absolute value less than 2^(aM), a
contradiction. Every word in this explicitly restricted subclass
therefore has no rational literal seed, conditional only on the
stated author-standing interfaces.

The actual approximation error is also controlled on these rows:
with N(Q_i)=sum_j |(Q_i)_j|2^(-j), finite convolution gives

```text
|Q_i(q)H_M(q)-P_i(q)|<=N(Q_i)(2q)^M/(1-2q).
```

For R_0 the known periodic model separately satisfies
1<=P(q)/Q(q)<2 and
|H_M(q)-P(q)/Q(q)|<=(2q)^M/(1-2q). This is a comparison
extension of each finite window, not the actual infinite continuation.
The integer membership map on either row is
W_j=c_(L+1-j)(Q_i)_j in the normalized contact kernel. Reversing
that map multiplies the same pair by c_(L+1)<=2^(L+1), an
absorbed exp(O(M)) cost. The W_j notation here denotes integer weights.

L941 also proves that the complete affordable span here is proper.
That fact does not obstruct this exclusion: the missing direction is
detected at alpha, while the paid pair separates at q. No theorem
identifying a proper span with one rational-function line is used.

## The cheap core gives a conditional low-degree exit

The [cheap-core construction](affordable_lattice_width/projected_binary_selection/cheap_core.md)
starts with the saturated integer weight kernel and a growing cube.
Its certified generators have joint height B_0=2^o(Md), inside the
original paid span. If this core has rank one over Q(z), primitive
reduction yields a coprime integral model (P_*,Q_*), contact e,
v=M-e and

```text
p_*=max(deg P_*,deg Q_*), p_*+v<=3M/8+o(M),
height(P_*,Q_*)<=C_0=2^L sqrt(L+1)B_0=2^o(Md).
```

The row z^v(P_*,Q_*) restores full contact M at height C_0 and
degree at most L. It is an actual paid member, so primitive contact
loss is not omitted in the literal form. If Q_*(q)=0, coprimality
gives direct separation. Otherwise, with s=deg Q_*, integrality gives

```text
|Q_*(q)|>=D^(-s),
|P_*(q)/Q_*(q)|<=C_0 D^s/(1-q).
```

Consequently a cofinal set of these same windows satisfying
s<=eta M for one fixed eta<1/(16 log_2 3) gives literal
nonvanishing by signed growth. The degree bound 3M/8+o(M) alone
is insufficient. Formal rank two with an evaluated line is another
open branch. No intersection of independently supplied cofinal sets
is assumed.

There is a different sufficient condition at proportional denominator
degree. The [weighted state certificate](affordable_lattice_width/projected_binary_selection/hankel_certificate.md)
uses this SAME primitive model and its actual contact e. For s>=1 set

```text
t=max(0,deg P_*-s+1), N=e-t-2s+1,
K=(c_(t+i+j)), K_N=(c_(t+N+i+j)), 0<=i,j<s,
S=K^(-1)K_N.
```

The cheap-core degree bound makes N positive eventually, and
coprimality makes K invertible. If an invertible real matrix E obeys
||E S E^(-1)||_F<=beta^N for one fixed beta<4 on a cofinal set
of these windows, the certificate gives

```text
Q_*(q)!=0,
|P_*(q)/Q_*(q)|<=(4C_0/3)(1-beta/4)^(-s)=2^o(k).
```

Signed growth then makes the literal form nonzero on the restored
row z^v(P_*,Q_*). This row retains full contact M, cap L and
its original height. Its nonzero literal selects a generator of the
complete paid span; the selected generator keeps its own height,
integer-weight membership and aM valuation. The height margin above
therefore gives a contradiction on this same cofinal set. The matrix E
changes only analytic coordinates; no condition-number bound or new
integer-row price is used. The cofinal weighted inequality remains open
for arbitrary binary models. It supplies no relation avoiding the
derivative functional in the formal-rank-two/evaluated-line branch.

The [[theory/g1_tower/L942_binary_hankel_weighting/_index|complete family in L942]]
already satisfies that weighted inequality with beta=3. More directly,
its primitive model has full binary contact M, degree
15 floor(M/42)<L eventually, coefficient height 2^O(M), and
1<P(q)/Q(q)<2 at the actual q. Thus words whose local transition
bits agree cofinally with this family's finite prefixes have no
rational literal seed, by the SAME row and integer contradiction.
Their cofinal dyadic windows are compatible and all other bits remain
arbitrary. No infinite rational continuation of a finite model is used.
The family's raw state norm exceeds 4^N eventually; this defeats the
unweighted certificate, while preserving the bounded-value exit.

## Sparse models and the failed coefficient extension

The [[theory/g1_tower/L943_sparse_binary_contact_models/_index|sparse-model theorem]]
supplies another class on these same constant-depth windows. Let m be
the primitive model's contact capped at M, p its joint degree and s
its denominator degree. The cheap-core inequality gives
p+(M-m)<=3M/8+o(M), hence p<=3m/8+o(m). If the denominator
has at most four nonzero terms, m>p+s holds eventually. After a common
sign change,

```text
Q_*(0)=1, Q_*(q)>=1/4, N(Q_*)<=4,
height(P_*,Q_*)<=4 times 2^p,
|H_M(q)-P_*(q)/Q_*(q)|<=16(2q)^m/(1-2q).
```

The same integral row z^(M-m)(P_*,Q_*) has full contact, degree
p+M-m<L and height below H eventually. Its bounded actual model
value supplies the signed literal nonvanishing, and its denominator
width is at least (2q)^(M-m)/16. The original height, aM
valuation and integer-weight interface are those already stated
above. Thus a cofinal occurrence of this sparse class excludes a
rational seed for the word in question. No cofinal sparsity theorem
for arbitrary choices is assumed.

The [[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_index|complete coefficient counterfamily]]
shows why a coefficientwise extension is not a general supplier.
At every sufficiently late dyadic-start window of one binary word,
the entire paid contact lattice is generated by shifts of a primitive
model with Q_0=1 and Q_2 tending to infinity. It defeats every fixed
bound |Q_j|<=|Q_0|A^j, including the permitted height enlargement
and nonnegative sublinear cap slack. Nevertheless its model value is
in (1,2), and its original paid denominator has width greater than
7/(12 times 2^r), with r=O(log M). These are explicit exits from
the counterfamily, not evidence against the actual-value supplier.

The [factor-sensitive successor](affordable_lattice_width/projected_binary_selection/sparse_models.md)
charges the full degree of each uncontrolled integer irreducible
factor and bounds the actual value. The required bound on that
charged degree remains open. Neither this successor nor the sparse
theorem gives evaluated separation for a formally rank-two core.
The constant-depth hypotheses also require a separate transfer to
the crossing coefficients below.

The counterfamily has formal rank one at its disjoint dyadic-start
windows. This is consistent with cofinal formal rank two on the
all-start cover below; the assertions concern different selections
of windows. Neither implication intersects unrelated cofinal sets.

## A cover across depth changes

The [overlapping-model identities](affordable_lattice_width/projected_binary_selection/model_gluing.md)
can propagate models when their contact and degree inequalities hold
on a connected cover. The original dyadic-start windows above are
disjoint. The [cross-depth construction](cross_depth_cover/_index.md)
supplies a different cover at every late integer start, including the
actual changes in d, q and 1-u. Its odd clearing F 3^M costs
O(M+d) bits, so its complete cheap cores have coefficient height
2^o(k) and retain the same aM literal valuation and positive margin.
The full ambient integer contact lattice and the cube's membership
map are explicit; constant-depth binary weights are not transported
without a new proof.

On this cover a common model has degree plus lost contact at most
3M/8+o(M). Rescaling to the physical variable gives the exact
overlap identity across a depth change. An eventually rank-one chain
would make one physical tail series rational, but that series has
coefficient 3-valuations -sum_(i=0)^j d_(k+i), which decrease
faster than linearly. A rational series cannot have those valuations.
Thus formal rank two occurs cofinally for EVERY logarithmic choice
word, at author standing. Removing individual common evaluation zeros
also keeps the cap, contact and price.

This resolves the cover interface, while leaving evaluated separation
on those same cores open. Across the change, their coefficients are
c_j before it and kappa c_j lambda^(j-ell) after it, with
lambda=2^(a(d+1)-a(d))/3 and kappa=v_(d+1)/v_d.
A pure binary local supplier cannot be applied to this enlarged
family without checking that interface. Formal rank two alone is not
an independent evaluated pair or a bound on its common scalar.

## Parity cylinders retain a separate cofinal estimate

For a whole plateau use M=2^n, k=M-1, d=n+6. In the following
formula b_i means the actual b_(k+i). Put F=D-2^d and

```text
s_j=sum_(i<j)b_i,
T_b=sum_(j<M)2^s_j x^j D^(M-1-j),
N_b=2^(aM+s_M),
R_b(B)=(-B F T_b (D^M)^(-1)) mod N_b,
Delta_b(B)=min(R_b(B),N_b-R_b(B)).
```

The [cylinder identity](parity_cylinder_separation/_index.md) proves
D^M Y_k=-B F T_b+N_b Y_(k+M), hence |Y_k|>=Delta_b(B).
It therefore gives the following sufficient implication, with no
contact-lattice membership hypothesis:

```text
for each fixed odd B, some epsilon>0 and cofinally many n satisfy
min_(b in {0,1}^M) Delta_b(B)>2^((3+epsilon)M)
    => no rational literal seed for any logarithmic-depth choice word.
```

The implication follows from |Y_k|<=(|p|+2B)2^E_k and E_k<3k.
Its cofinal hypothesis is open. An unbounded ratio
Delta_(actual window)(B)/2^E_k along the same fixed-seed windows
also suffices; it is not supplied by changing p or B between tests.

The [finite account](parity_cylinder_separation/finite_results.md)
exhausts four small plateau lengths and tests bounded-height separation
through M=128 for B=1,3,5,7. Raw cylinders, terminal-odd refinements
and next-depth refinements have different moduli. They cannot be
identified, and none supplies an infinite past or future. The
[exact join of two prefix lists](parity_cylinder_separation/height_search.md)
retains the signed interval, inverse and long-gap count. Its cofinal
rejection statement at height 2^(25M/8) would suffice, but is unproved.

The [carry-state obstruction](parity_cylinder_separation/carry_states.md)
rules out an exact sequential finite-state transducer for its specified
stationary address map. It does not rule out a sound height-dependent
interval cover. Such a cover, preserving the same B and every possible
hit, is the explicit successor to test against the retained finite
witnesses. Counting cylinders alone does not locate their least signed
representatives.

## The determinant-one matrix test fails at its paid budget

The [normalization argument](whole_plateau_descent/selective_relations/matrix_normalization/_index.md)
first excludes coefficients integral at 2 at degree t<=M/4-2.
Its [full-prefix pole proof](whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/_index.md)
also excludes the rational determinant-one construction with an even
clearing factor. For p_0=M/2, t<=t_*=ceil(4M/(3d)), U(0)=I,
det U=1 and integral W=C U, the full binary prefix forces

```text
v_2(C)>=(p_0-t-1)a,
log_2||W||_1>=((log_2 3)/2+o(1))Md.
```

This exceeds the required 2M+o(M) budget. The proof uses the exact
scalar identity below, with R=Dz-x and (P_0,Q_0)=U(1+zR,1):

```text
H_U=P_0/Q_0+z^(p_0+1)R/Q_0^2 mod z^M,
```

both halves of the prefix, and the Bezout identity supplied by det U=1.
It needs no literal sign or integrality hypothesis, and no conjectural
linear contact-to-integrality theorem. The conclusion is a failed
construction link; it excludes no additional literal word class.

The [polynomial-determinant successor](whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/nonconstant_determinant.md)
uses U with rows (1,P_0-(1+zR)) and (0,Q_0). It has det U=Q_0
and the linear equation

```text
Q_0 H_M-P_0=z^(p_0+1)R mod z^M.
```

Its inverse is not required to be a polynomial matrix. This removes
the proved Bezout cost, while retaining the original paid norm of C U,
nonzero Q_0(q), and the SAME positive integer comparison
xi=-(1-u)P_0(q)/Q_0(q). The conditional conductor argument still
covers the full weight cube if those properties can be supplied.
A retained integral-prefix control shows that the determinant-one
valuation bound does not extend to this matrix. It fails binary
positivity and does not supply the target construction.

Thus the polynomial-determinant scalar pair, an affordable several-row
relation, the actual-q supplier for arbitrary local windows, evaluated
separation on the cofinal cross-depth rank-two cores, and the cofinal
cylinder estimate remain distinct unsupplied links. The paid cover
itself is supplied above. General DIV*/TENDING coverage is an additional gap.
A local matrix construction would still supply no common original seed
or counterexample to the restricted-family exclusion above.

## Evidence and standing

The [projected-span evidence](affordable_lattice_width/projected_binary_selection/evidence/_index.md)
reconstructs the determinant, whole-span and weighted-state certificates,
including their full-contact literal rows and integer-weight maps.
The [cylinder evidence](parity_cylinder_separation/evidence/_index.md)
recomputes the finite domains and endpoint controls. The
[normalization evidence](whole_plateau_descent/selective_relations/matrix_normalization/evidence/_index.md)
retains the failed scalar witness and paid arithmetic controls. The
[pole-cost evidence](whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/evidence/_index.md)
checks both full-prefix formulas and the normalization and determinant
scope controls; the universal exclusion is its owning argument.
The [cross-depth evidence](cross_depth_cover/evidence/_index.md) checks
the odd clearing, full ambient lattice, physical overlap and same-row
literal and error formulas, including both depth-rounding cases.
Their finite executions do not supply any of the open cofinal estimates.
The displayed exclusion composes the explicit algebraic family and
the signed literal consumer; all its provisional standing is inherited.
