---
name: theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_proof
title: "L12953: Exact source energy, width release and overlapping carry accounting"
desc: "Exact source energy, width release and overlapping carry accounting."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T02:48:28Z
---

# L12953: Exact source energy, width release and overlapping carry accounting

***

All helper and asset filenames below refer to the `util/` and `assets/`
directories of `wiki/research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/`.

## 1. A fixed full width

Fix one original, one width K and u_j>0 for 0<=j<=K. Put

    y_j=Gamma_j/u_j,    f_(i,j)=h_(i+j)/u_j.

For a coefficient vector beta with source 1 and old carry rows zero,
a_j=u_j beta_j satisfies <a,y>=1, <a,f_i>=0. Let V_h be the span of
f_0,...,f_(h-1), q_h=y-proj_(V_h)y, and d_h=||q_h||_2^2. While d_h>0,
the minimum squared Hilbert cost is

    E_h=1/d_h,    a_h=q_h/d_h.                         (HE)

The full original source is retained: beta_j=a_j/u_j and the rational
original vector is v_j=beta_j/lambda_(4j). If u_j^2 is rational, the
minimizer beta is rational, even when u_j itself is not. Clearing all
denominators of v gives an integer c with actual S=X dot c. Literal
transport forces 16^h|S. No width or source-image quotient is discarded.

Orthogonalize the new row against V_h, obtaining p_h, and write

    zeta_h^2=<y,p_h>^2/||p_h||^2,
    d_(h+1)=d_h-zeta_h^2.

A dependent new row has zeta_h=0 and costs zero. If d_(h+1)>0, the
minimum correction from a_h to a_(h+1) is perpendicular to a_h and has
squared norm

    eta_h^2=E_(h+1)-E_h
           =zeta_h^2/(d_h d_(h+1)).                   (EI)

It is exactly the projected-residual correction, not an unprojected-row
estimate. In particular

    E_H=E_0+sum_(h<H)eta_h^2.                          (EB)

This pays the initial boundary E_0, the actual full width K and the
terminal record at H+K. A row making d_(h+1)=0 makes the source infeasible;
its cost is infinity, not zero. Positive/negative repeated-state controls
can reach that case and must be reported as such.

## 2. Widening has a separate, exact term

Let E_(h,K) denote (HE). If K is enlarged to K', pad the old minimizing
vector by zero and recompute the minimum with the old rows at full new
width. The padded old vector is feasible in the enlarged affine solution
set. The new minimum is the orthogonal projection of zero onto that set,
so it is perpendicular to the difference between the two feasible vectors.
Pythagoras therefore gives

    omega_h^2=E_(h,K)-E_(h,K')

is the squared norm of the difference. After adding row h at that new
width,

    E_(h+1,K')=E_(h,K)-omega_h^2+eta_h^2.              (WE)

The new columns, their h-shifted carries and the terminal state are all
present in this identity. Ignoring omega while calling an adaptively
widened sequence an orthogonal martingale is wrong. Conversely it is
not necessary to pay an artificial positive rounding term: actual-S
normalization still permits exact rational corrections.

## 3. The sufficient infinite budget

On a hypothetical survivor with finite Gamma and sum u_j^(-2)<infinity,
y and every f_i lie in one fixed Hilbert space l2. The definitions above
therefore make sense at full infinite width; every finite list of
constraints is independent by nonrationality. The fixed-space increments
are orthogonal as in (EI). The precise sufficient budget is

    E_0+sum_(h>=0)eta_h^2 < infinity.                  (SB)

If SB holds, the minimizing vectors have a uniform Hilbert bound. For
each h, truncate a_h and restore its finitely many exact constraints on
independent fixed columns; then approximate the resulting finite beta
rationally within its rational affine constraint set. The costs approach
E_h. Clearing denominators gives actual integer relations with all
endpoints paid. The Hilbert consumer HC in L12951 excludes
the survivor.

Equivalently, one may seek finite witnesses for arbitrarily large H,
each using one full K_H and the complete budget (EB), uniformly bounded
over H. Compactness uses the same fixed weights u_j across H. Taking an
H-dependent weight that becomes noncoercive is not permitted.

This is a weaker functional budget than absolute summability of the
strict-exponential correction charges. It makes orthogonal energy and
Bessel's identity available. It remains a whole-target upper supplier,
not a K claim and not an established upper bound on the finite optimum.

## 4. The attempted Bessel bound and its failure point

At a fixed width or in the fixed Hilbert space, Bessel gives

    sum_h zeta_h^2 <= ||y||^2=d_0.

It does not bound the paid energy in (SB): each term is divided by
d_h d_(h+1). It permits the remaining source projection d_h to tend to
zero. A uniform reserve d_h>=delta_m>0 would imply SB, but that reserve
is exactly the unproved source-direction estimate, not a consequence
of Bessel or of y_j>=m/u_j. Orthogonal projection onto a complement of
positive carry rows is not order-preserving; even one nonzero positive
row makes a nonzero orthogonal residual sign-changing.

For the two literal nonrational formal controls, L12949 forces E_h to tend
to infinity at full width, so Bessel's available budget is exhausted:
d_h tends to zero. Thus Bessel plus literal carries, summable h and
positive finite Gamma cannot prove the reserve. An arithmetic estimate
must use admission by one unchanged ordinary positive integer.

The exact finite tests in energy_tests.py are aimed at the identities,
the projected denominator, width payment and the attempted automatic
reserve, not at another census of unrestricted optima.

## 5. First tests and the paid widening repair

All tests use u_j=j+1, native literal multipliers and actual source
clearing. The source becomes infeasible at height 1 for m=1, height 3
for m=-5 and height 11 for m=-17; these are retained repeated-state
controls, not discarded singular systems. The other tests are m27 and
m31 at H6,K8, m63728127 at H12,K20 and H20,K28, native five m7 at
H8,K12, and the all-odd finite prefix of 2^255-1 at H8,K12.

For m27,H6,K8 the remaining squared source projection is approximately
0.0259662635528 times its initial value. The final energy is therefore
more than 38 times the initial energy. The proposed transfer of Bessel's
bound to a paid-energy budget of one initial cost is false on this exact
ordinary-source record. The raw Bessel identity itself remains valid.

At m63728127,h10, widening K18 to K24 before adding the next row releases
about 52.3188812150 times that row's energy charge. The exact rational
identity WE and both squared norms were verified. This demonstrates why
width cannot be ignored when reading a decreasing finite cost.

The coherent ledger in width_ledger.py uses K_h=h+8 from h10 to h26.
Its gross row energy is approximately 1.52847799014 times the initial
energy; gross width release and total positive variation are approximately
1.04229896315 and 1.25933148236 times the initial energy. Energy
increases at new heights 17,19,20,21,22,23,24,25. The final source after
full integer clearing has 2260 bits. Every original row and endpoint is
retained in the deterministic calculation and exact output.

A proved sufficient repair is to control only the positive net charges:

    sum_h (eta_h^2-omega_h^2)_+ < infinity.             (NB)

Together with the initial energy, NB bounds every E_h and feeds L12951.
This avoids paying an unnecessary gross absolute variation, while every
width term is still computed and charged through WE. Automatic
nonincrease is false on the listed heights; NB remains open.

## 6. Why a free shift-contraction repair is unavailable in this norm class

On row sequences v use the diagonal Hilbert norm
sum_j |v_j|^2/u_j^2. The constant source is continuous only if
sum u_j^(-2)<infinity. The left shift has norm at least u_k/u_(k-1)
for each k>=1, as a single-coordinate vector shows. If it were a
contraction, u would be nonincreasing, contradicting that summability.
Its powers also cannot be uniformly bounded: applying the n-fold shift
to the vector at coordinate n gives norm ratio u_n/u_0, and u_n tends
to infinity. For the tested u_n=n+1 the ratio is exactly n+1.

This refutes only the proposed uniform shift-contraction argument in
these diagonal Hilbert norms. It is not a ban on other norms, on a
source-specific estimate, or on all functional-analytic methods. Adding
a separate evaluation at infinity would restore a cheap source atom,
but would not realize that atom by a bounded finite HC family.

The arithmetic repair actually tested next is the overlapping-carry comparison in L12956:
charge the net increments to a complete, already summable overlapping
literal carry budget. Its comparison is the current open input.

## 7. Complete overlapping-carry summation

Use u_j=j+1 and the exact width ledger WE. At old height h let K_(h+1)
be the full new width, let omega_h^2 be the squared norm released by
widening, eta_h^2 the new-row correction energy, and set

    P_h=(eta_h^2-omega_h^2)_+,
    I_h=sum_(j=0)^K_(h+1) h_(h+j)/(j+1)^2.             (CI)

Every h_(h+j)=16^(h+j)b_(h+j)/3^O_(h+j+1) is a literal four-step
increment at this same original. The last term requires the full terminal
state X_(h+K_(h+1)+1), which is retained. A repeated core is not collapsed
into a reused value. There is no source or multiplier reset.

**Complete summation bound, proved.** If Gamma_n tends to finite Gamma,
then, for arbitrary finite chosen widths,

    sum_(h>=h0) I_h
      <= (sum_(j>=0)(j+1)^(-2)) sum_(n>=h0)h_n
      = zeta(2) (Gamma-Gamma_h0).                     (CB)

This is a nonnegative double sum. A fixed carry h_n appears only at pairs
h+j=n, with total weight at most sum_(j>=0)(j+1)^(-2). Dropping rows or
endpoints is unnecessary. No disjointness of the overlapping records is
assumed, and no numerical value of Gamma or zeta(2) is needed by the
conditional argument. The elementary upper bound sum_(j>=0)(j+1)^(-2)<=2
can be used instead.
