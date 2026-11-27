---
name: research/spine_potential/paid_excursion/paid_ancestry/asymptotic/run_payments
desc: "Exact failures of local run payment, and conditional ordinary-moment bounds from a uniform run margin or primitive run estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:17:18Z
---

# research/spine_potential/paid_excursion/paid_ancestry/asymptotic/run_payments

All implications here have author standing. The uniform suppliers remain
open. In particular, the conditional incompatibilities below do not
refute either supplier separately and do not prove L529.

Follow one positive integer m under the shortcut map T, with odd branch
(3x+1)/2. Put x_u=T^u(m), lambda_u=3^o_u/2^u, and let sigma(m) be
the first u with lambda_u<1. A prefix is live when u<sigma(m).
Let N_u be its primitive-factor count and R_u the number of maximal
odd runs meeting it, including a partial terminal run. Primitive
boundaries are the suffix minima of its coefficient sequence, including
time zero. Set q=8/5 and theta=65/64, so q theta=13/8.

The proposed **run price RP** is one constant C>=1 such that

    q^N_u theta^R_u <= C(x_u+1)

for every positive m and every live u. Dropping theta^R gives the
uniform source price U in the
[[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/_index|whole argument]].
RP is a stronger sufficient hypothesis, with no necessity or
strictly-weaker classification. A constant depending on m cannot be
substituted for C in its uniform consequences.

## The exact charge and two false repairs

A complete odd run and its following even run have the form

    z_i+1=2^k_i v_i,   v_i odd,
    z_(i+1)=(3^k_i v_i-1)/2^e_i.

Their full shifted-height correction is

    c_i=log(1+(2^e_i-1)/(3^k_i v_i)),
    log((z_(i+1)+1)/(z_i+1))
      =k_i log(3/2)-e_i log2+c_i.

If Delta N_i is the change of the original prefix's primitive count,
the debit is

    d_i=Delta N_i log q+log theta-k_i log(3/2)+e_i log2-c_i.

At a complete-run endpoint, RP is exactly
sum_i d_i<=log(m+1)+log C. For a partial final run use its actual
lengths and trailing even steps; e=0 gives c=0. If its odd part is
unfinished, the corresponding v need not be odd, but the identity is
unchanged. Charge log theta once at the start of each odd run. This
identity retains the original and both boundaries. It is not an
independent upper bound: estimating its cumulative debit is the gap.

Local nonnegative revenue is false. The live path 3,5,8,4 has word110,
N=R=1 and shifted-height gain5/4, smaller than q theta=13/8. More
generally, m=8^r-5 admits W=(110)^r with endpoint9^r-5 and N=R=r.
Indeed x'+5=(9/8)(x+5), and the remaining powers of eight give each
literal native block. All coefficient prefixes are above one. Then

    (x_(3r)+1)/((m+1)(q theta)^r)
      =(9^r-4)/((8^r-4)(13/8)^r) -> 0.

Thus no constant total repair makes these local gains pay every run.
RP itself is not contradicted: its endpoint inequality is
(13/8)^r<=9^r-4. Initial source payment cannot be discarded.

The next repair, an odd-letter budget
K<=log2(m+1)+aR+b with fixed a,b, is false even for two runs.
For J>=2 put

    t=2*3^(J-1),   w=(2^t-1)/3^J,   m=2^J w-1.

The identity v3(2^t-1)=1+v3(t)=J makes w a positive odd integer.
The actual word is 1^J 0 1^(t-1) 0: its intermediate states are
2^t-2, 2^(t-1)-1, 3^(t-1)-1, and (3^(t-1)-1)/2.
Both even runs have length exactly one. Its first complete-run
coefficient is (3/2)^J/2>1 and its final coefficient is
3^(J+t-1)/2^(J+t+1)>1, so every prefix is live. Here K=J+t-1 and R=2,
whereas

    2^K/(m+1)=(3^J/2)*2^t/(2^t-1)>3^J/2.

The excess K-log2(m+1) is unbounded. Nevertheless RP at C=1 holds
on every prefix of this entire family: N<=K, x_u>=m, R_u<=2, and

    q^K theta^2/(m+1)
      =(theta^2/q)(12/5)^J(4/5)^t/(1-2^-t)<1.

The last comparison is exact at J=2, and its ratio at J+1 to that
at J is less than (12/5)(4/5)^(2t)<1 for t>=6. These varying
positive sources are counterexamples to the proposed uniform budget,
not one infinite orbit.

## Fixed run count leaves a growing-constant gap

Conditional on the author-recorded
[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_index|L5196 fixed-burst arithmetic budget]],
each fixed r has a constant C_r with
K<=(5/4)log2(m+1)+C_r for prefixes meeting at most r odd runs.
An unfinished last odd run can be extended to its complete run.
Consequently

    q^N theta^R/(x_u+1)
      <=q^C_r theta^r(m+1)^(beta-1),
    beta=5log q/(4log2)<1.

The strict comparison is q^5<16. This supplies a finite uniform
price within each fixed-r class. It gives no uniform control as r
grows. Sublinear C_r=o(r) for the all-orbit statement is false:
the positive cycle of1 has k_i=e_i=1 and requires C_r>=r-5/4.
Those long prefixes are not live. A live-only uniformization is
therefore still open, but the fixed-dimensional result does not
supply it or authorize resetting its constant at every cut.

## Primitive count does not bound run count

For e>=1 let r be least with 9^r>2^(3r+e), and set

    A=the least positive representative of 5*9^(-r) modulo2^e,
    m=8^r A-5,   z=(9^r A-5)/2^e.

A is odd. The literal word W=(110)^r 0^e is admitted at m: after
j blocks its state is 9^j 8^(r-j) A-5, and the defining congruence
pays all e final even steps. Its terminal coefficient
c=9^r/2^(3r+e) lies strictly between1 and9/8. Every nonempty proper
coefficient prefix exceeds c: before the last tail it is at least
9/8, and inside that tail it is at least2c. Thus W is live and
primitive, with N(W)=1 and R(W)=r tending to infinity.

Every original prefix still pays RP at C=1. Each completed110 block
adds one primitive factor; within a block the count is at most one
higher than at its endpoint, and the final even tail only removes
boundaries. Hence N_u<=r+1 and R_u<=r. Positive live carry gives
x_u+1>=m+1, while

    q^(r+1)theta^r=q(13/8)^r<=4^r<=8^r-4<=m+1.

This refutes R<=aN+b for every fixed a,b, even under complete prefix
payment. It does not refute a logarithmic endpoint bound: these
examples have R of order log z. For e=1, m=262139, z=265718,
R=6 and the length is19.

## A uniform run margin implies every ordinary stopping moment

Assume RP. The height part of
[[theory/spine_potential/paid_excursion/L9030_source_price_finite_stopping_bound/_index|L9030]]
applies after dropping the run margin. Write

    K0=8/(1-2^(-1/40)),
    B_m=m exp((K0/3)m^(-1/40)),
    rho=log(3/2)/log(16/15)<7,
    H_m=B_m[C(B_m+1)]^rho.

Every live state is at most H_m. L9030 first bounds the distinct
initial segment. After a repeat every subsequently visited cycle
state has already occurred below H_m; this does not apply a
distinct-state estimate to repeated laps. RP now gives
R_u<=log(C(H_m+1))/log theta.

Every odd run has length at most log2(H_m+1), since its initial
state plus one is divisible by the appropriate power of two.
Every even run has length at most log2 H_m. These statements
include partial terminal runs. A nonempty live prefix begins odd;
an even original has sigma=1. Thus it has at most R_u even runs,
and

    u<=2R_u log2(H_m+1),
    sigma(m)<=1+2log2(H_m+1)log(C(H_m+1))/log theta.

Since C is uniform, H_m<=D_C m^8 for a finite D_C. Therefore
sigma(m)=O_(C,theta)((1+log m)^2). This concerns coefficient
stopping, not the delay to1, and does not prove L526.

The actual finite parity count retained in L9030 gives, with
a=483/500 and T=floor(log2 X),

    X^(-1) #{m<X:sigma(m)>t}<=2a^t,   0<=t<=T.

Let Y_X=A_(C,theta)(1+log X)^2 bound all these sigma(m). For any
fixed p>0, splitting the ordinary moment at T gives

    X^(-1) sum_(1<=m<X) sigma(m)^p
      <=2 sum_(t>=0)((t+1)^p-t^p)a^t+2a^T Y_X^p.

The series converges and the last term is
O(X^(-epsilon)(1+log X)^(2p)), epsilon=-log2 a>0. Hence every
fixed positive ordinary moment is uniformly bounded, including
the eighth. All remaining mass is paid at a true uniform cap;
no Haar-to-ordinary interchange occurs.

The mixed supplier M of the whole argument forces an unbounded
capped eighth moment by
[[theory/spine_potential/paid_excursion/L9026_mixed_supplier_stopping_consequence/_index|L9026]].
Consequently **M and RP cannot both hold**, at the retained author
premises. This does not refute M or RP individually. U alone gives
only the smaller L9030 moment; a free run margin cannot be added to U.

## The remaining primitive-run input

A concrete repair, **PR**, asks for uniform a,b>=0 such that every
positive native primitive word V ending at z satisfies
R(V)<=a log(z+1)+b. The numerical trial is 2^R(V)<=(z+1)^8.
It is open and not classified as strictly weaker than L529.

Assuming U and PR, the primitive boundary states of a live prefix
increase and are at most its endpoint x. Runs may merge across cuts,
so the globally quantified PR gives

    R(prefix)<=sum_V R(V)<=N[a log(x+1)+b]
      <=[log(C(x+1))/log q][a log(x+1)+b].

Every factor is an admitted ordinary path; PR's global constants,
not an individual source constant, authorize these applications.
With the same H_m this is O((1+log m)^2). Paying each run's actual
length gives sigma(m)=O((1+log m)^3). The preceding moment split,
with a cubic logarithmic cap, again bounds every fixed ordinary
moment. Since M implies U, **PR implies not-M** at these premises.
PR alone is not shown to imply U, RP or L529, nor conversely.

The elementary estimate R(V)<=(length(V)+1)/2 proves the numerical
trial only when length(V)+1<=16log2(z+1). The missing range is
long admitted primitive words beyond this endpoint precision.
The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/common_endpoint|tall-interior family]]
rules out a linear interior-height shortcut. The fixed-r budget
does not bound r, and the family above rules out paying r by N.
What remains missing is a uniform arithmetic bound on internal run
interfaces with the actual original admission and endpoint retained.

## Finite stopping without the uniform source price

At the author-level fixed-run premise L5196,
[[theory/spine_potential/paid_excursion/L11382_primitive_runs_finite_subpower_consumer/_index|PR alone yields uniform subpower primitive lengths and finite stopping bounds]],
without U. It also bounds every fixed ordinary moment restricted to
finite stopping times. Infinite stopping values are omitted, not
excluded. The argument uses the source-uniform run-height estimate
L11381 and the subpower equivalence L11379. The stronger
polylogarithmic conclusion without U remains open.

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/_index|native new-low analysis]]
retains complete stopping excursions and the actual endpoint costs.
Its many-run family refutes every contraction-weighted local
logarithmic run charge while paying a periodic source bound.
The arbitrary mixed-source PR estimate is still open as L11383;
neither this conditional consumer nor its finite evidence supplies it.

## Delay and first-arrival scope

Let d_T(n) be the delay to1, or infinity when1 is never reached.
For n>=2, sigma(n)<=d_T(n): if j=d_T(n) is finite, then
1=lambda_j n+eta_j with eta_j>=0, hence lambda_j<1.
Under M, L9026 supplies, for sufficiently large X=27^r, at least
X^kappa/(2C) distinct n<X with sigma(n)>d X^alpha, where
kappa=2log q/(3log3), alpha=kappa/3 and d>0 depends only on C.
One can choose such an n>=X^kappa/(4C). These n tend to infinity,
and d_T(n)/log n>d X^alpha/log X tends to infinity. Thus

    M implies limsup_(n->infinity) d_T(n)/log n=infinity.

The published
[[../library/kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich--Lagarias Scaled Stopping Constant Conjecture]]
therefore implies not-M. The precise source locators are map(1.2),
Definitions2.3--2.5, equations(2.9)--(2.10), and Conjecture4.1,
equation(4.8), which predicts a finite constant approximately41.677647.
Only the conjecture's statement is used; it is not a proved premise.
No additional Collatz assumption is needed for this conditional
incompatibility. M remains mathematically open.

The primitive first-arrival envelope E(X) in common_endpoint.md is
finite by its finite-pair argument even without a stopping theorem.
When max_(1<=n<X)sigma(n) is finite, E(X) is at most that maximum.
The converse is unproved: E constrains endpoints below X, whereas
an original below X may reach larger endpoints. A small E bound is
therefore not identified here with an all-integer stopping bound.

## Exact tests and native controls

The [[research/spine_potential/paid_excursion/paid_ancestry/asymptotic/evidence/_index|retained executable evidence]]
checks the local family at r=1,2,4,8,16,32; the two-run family at
J=2,...,8; and the primitive family at e=1,2,3,4,8,16,32,64,
whose R values are6,12,18,24,48,95,189,377. It retains actual parity,
both endpoints and every original prefix price. The eleven exact
finite optima test RP, the trial PR on every terminal primitive
factor, and the finite height/run algebra. The observed finite
carry bound in that diagnostic is not an all-horizon certificate.
The whole-prefix trial logarithmic run bound is also checked at
the retained three-block original and at 2^3988*407-1. No finite
success is used as a uniform supplier.

For native minus, 5,7,10,5 has N=R=r after r laps, so RP fails at
r=4 since (13/8)^4>6. Its reflection similarly blocks an
absolute-value formulation. PR alone is not refuted by this cycle;
its consumer needs native positive U and L9030. For native five the
primitive ceiling is5/2, so q=8/5 cannot be used in the required
q>ceiling comparison. No sign or multiplier is transported.
