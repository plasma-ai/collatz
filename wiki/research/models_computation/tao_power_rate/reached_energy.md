---
name: research/models_computation/tao_power_rate/reached_energy
title: Reached energy and the remaining phase observation
desc: An exact loss identity, a necessary profile for failure of joint mixing, and finite actual-frequency tests
  of an open late-phase observation.
tags: []
sources: []
created: '2026-10-24T19:43:05Z'
updated: 2026-10-24T21:09:00Z
---

# Reached energy and the remaining phase observation

***

The [[theory/models_computation/tao_power_rate/L1168_reached_energy_observation/_index|reached-energy theorem]]
gives an exact way to charge phases without discarding cancellation within
one total height. It does not prove a uniform phase observation. The
[[theory/models_computation/tao_power_rate/L1169_coherent_early_heads/_index|early-head family]]
rules out expecting exponential unweighted energy by a fixed fraction
alpha<(log_2 3)/2 of the conductor. The remaining positive fraction can
still mix. Both statements concern the actual law, unlike a countermodel
with independent column residues.

## The next analytic input

At ambient conductor n, use actual c_j(A), E_j=sum_A|c_j(A)|^2,
g_j(A)=e(-xi 2^(-A)/3^(n-j+1)), and
W_j=sum_A|1-g_j(A)|^2|c_j(A)|^2. Exact filter algebra gives

    W_j<=5(E_(j-1)-E_(j+1)).

The open observation is: for some sigma/2<alpha<1 and delta,eta>0,
uniformly in primitive xi and ceil(alpha n)<=j<n at all sufficiently
large n,

    E_j>=exp(-eta n) implies W_j>=delta E_j.          (O)

The threshold allows an already small vector to enter a long quiet
interval. This sufficient statement is not known to be strictly weaker
than joint mixing. An accumulated observation can replace it:
sum_(j<n)W_j/E_(j-1)>=delta n would also force exponential energy decay.
No positive lower estimate of either kind is proved.

If (H) fails, L1168 supplies actual primitive frequencies with
log(1/E_n)=o(n). For all but o(n) columns their normalized reached
vectors are nearly invariant under shifting height by one and have most
of their quadratic mass near phase zero; their heights lie at 2j+o(n).
The exact recurrence still links every vector to c_0 and to the same xi.
This simultaneous profile is a sharper object to refute than arbitrary
near-constant test vectors. Excluding it still requires actual compatible
phases, including the cost of transitions between long quiet intervals.

The first tests below attempted to refute (O) with full small-conductor
censuses, compatible frequency lifts, and high-precision dyadic late
traps. None supplied a counterexample or a uniform proof. Replacing
surviving energy by the uncancelled height law fails as a proposed shortcut:
the surviving mass can move far from the unconditional mean when its
total energy is already exponentially small.

## An exact common path and its entropy gap

The [[theory/models_computation/tao_power_rate/L1171_unmarked_quadratic_path/_index|quadratic block comparison]]
also provides a simultaneous path formulation. For original independent
pair sums b_i and B_i=sum_(r<=i)b_r, put

    V_i(B)=|1-e_(3^(n-2i+2))(-xi 2^(1-B))|^2.

The actual terminal energy is bounded by

    E_n<=E product_(i<=floor(n/2))(1-V_i(B_i)/16).

This observes every output column without requiring b_i=3. Cauchy--Schwarz
is applied to the exact conditional-composition operator; the actual
quadratic heights are not replaced by original-walk probabilities.

There is an exact killed paired-height law as well. Its survival-conditioned
law Q_2 and the original independent-increment law P_2 satisfy

    D(Q_2||P_2)+(1/16)E_(Q_2)sum_i V_i <= log(1/E_n).

If (H) fails, these are actual common-frequency path laws with sublinear
relative entropy and expected phase cost. The open sufficient input is

    inf_nu [D(nu||P_2)+(1/16)E_nu sum_i V_i]>=c n       (EO)

for some c>0 uniformly in primitive xi at all sufficiently large n.
The elementary Gibbs identity identifies the infimum with
-log E exp(-sum_i V_i/16), so (EO) is equivalent at the level of a
positive rate to an exponential lower tail for the unmarked phase sum.
No converse from (H) to this positive supplier is asserted.

At an intermediate checkpoint, conditioning survival to the terminal
time gives r_j(A)h_j(A)/E_n, with a future survival factor h_j; it
does not give r_j(A)/E_j. An exponentially small original event still
has an exponential bound under a survival law of subexponential cost,
but polynomial exit rarity need not survive. The
[[research/models_computation/tao_power_rate/tree_and_pinning|pinning and tree comparison]]
locates the remaining global cost and the long-short-long restart test.

## The composition cost limits the joint rate

The [[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_index|conditioned-height ceiling]]
proves gamma<=I(sigma), approximately 0.05497947, for every rate in (H).
Its composition-tail and analytic-nonvanishing proofs need no numerical
certificate. It narrows the admissible ordinary-core exponent in L1162
to approximately 0.43803<=kappa<0.48808 at rho=sigma-1. It supplies no
estimate in that interval, no dyadic-extremality theorem, and no matching
upper rate. The bound concerns the full twist family; the untwisted
oscillation inequality does not force a bound for all twists.

## A dyadic-line recursion retaining the common frequency

Two is a primitive root modulo 3^n. Indeed its order is even, and
v_3(4^m-1)=1+v_3(m) gives order 2*3^(n-1). Write xi=2^L and set
F_n(L,tau)=Phi_n(2^L,tau), g_n(L)=e(-2^L/3^n). Conditioning on the
first letter gives exactly

    F_n(L,tau)=sum_(a>=1)2^(-a)e^(i tau a)
                                  g_n(L-a)F_(n-1)(L-a,tau).

Separating the a=1 term and shifting the rest gives

    F_n(L+1,tau)=(e^(i tau)/2)
                      [F_n(L,tau)+g_n(L)F_(n-1)(L,tau)].

The same recursion works on any line u2^L. Truncating each letter at
a_max and computing a backward-expanded window gives a deterministic
finite calculation. Its omitted probability is at most n*2^(-a_max);
floating roundoff is separate. The helper util/window.py implements this
recursion. The evidence compares it with a height-coefficient calculation
at n=10 and four twists. Those identities do not start an odd-core bound.

## Finite tests of the open observation

All computations below preserve the same xi throughout each run and start
from c_0. Heights are truncated at H=5n+64. The recursion is lower triangular
in height, so its entries through H are exactly the untruncated entries
before floating roundoff. The omitted l1 mass is at most 2^k(3/4)^H;
the omitted energy is at most its square, and omitted W is at most four
times that square. These bounds do not bound floating roundoff.

* `util/energy.py`: dyadic frequencies xi=u2^r, u in {1,5,13},
  0<=r<=3n, n in {40,80,120,160,200}, and split fractions .8,.85,.9,.95.
  Residues are exact integers before floating exponentials. The dissipation
  identity and constant-5 coercivity are checked at absolute tolerance
  5e-14 by the retained implementation. Ratios are recorded only above energy 1e-24.
  The smallest recorded ratio W/E is about .14621, at n=80,k=64,u=1,r=151,
  with energy about 2.1024e-22. This is a diagnostic, not a lower bound
  for all frequencies or conductors.

* `util/census.py`: every primitive frequency at n=6,8,10,12,
  at the distinct splits ceil(.8n), ceil(.85n), ceil(.9n). The nonterminal
  minima are as follows. At j=n, V_n is identically 3, so W_n/E_n=3 exactly.

  | n | j | minimum W/E, rounded | minimizing xi | energy there |
  |---|---:|---:|---:|---:|
  | 6 | 5 | .658699 | 166 | .00110506 |
  | 8 | 7 | .774484 | 794 | .000078284 |
  | 10 | 8 | .237312 | 5587 | .000188879 |
  | 10 | 9 | .788225 | 25271 | .0000046869 |
  | 12 | 10 | .217093 | 11174 | .00000351036 |
  | 12 | 11 | .693773 | 209561 | .00000060036 |

  Finite exhaustive coverage is not an asymptotic observation theorem.

* `util/beam.py`: an adversarial, nonexhaustive lift search from
  n=8 to 100 by twos at j=ceil(.85n), retaining 24 low-ratio frequencies,
  testing all nine lifts at the next conductor and adding the dyadic family.
  The energy floor is 1e-28. It found no ratio below .23008. Its weakest
  energies can be sensitive to double precision; no theorem depends on
  them. Every candidate is a complete actual frequency, not a sequence
  of independently favorable corners.

### A specific possible late trap

The following attempted counterexample to an unthresholded observation was
also tested. Set j=ceil(.85n), d=n-j+1, and r=floor(2j+(log_2 3)d/2).
At the ordinary heights near 2j the phase of xi=2^r is exponentially
small: if A<=r then it is 2^(r-A)/3^d. This initially suggested that energy
lost early might subsequently enter a broad quiet interval. It does not
control where the surviving quadratic mass lies.

`util/precision.py` runs this family at 100 decimal digits. It found:

| n | j | r | E_j, rounded | W_j/E_j, rounded | quadratic mean height |
|---|---:|---:|---:|---:|---:|
| 40 | 34 | 73 | 1.03386e-11 | 1.66854 | 72.9778 |
| 80 | 68 | 146 | 1.01223e-18 | 1.23784 | 145.1124 |
| 120 | 102 | 219 | 9.18410e-23 | .96016 | 217.2957 |
| 160 | 136 | 291 | 8.87079e-28 | .83347 | 288.7233 |

The reached energy is concentrated toward the upper edge A=r, far from
the unconditional mean 2j in these finite samples. The portion above that
edge still has non-small phases. The proposed replacement of the reached
energy by the uncancelled height law is therefore not supported by this
test. No asymptotic lower bound on the ratios follows from these values.
The final case was recomputed at 70 digits. All 30 printed digits agree
with the 100-digit output for energy, phase mass, their ratio, and quadratic
mean and standard deviation of the height. The script also reproduces this
comparison. These are precision checks, not interval certificates.

The implementations are under evidence/reached_energy; their JSON output
is regenerated under that directory's ignored output/ folder.
No finite sample proves (O), rules out every late trap, proves dyadic
extremality, or gives a uniform statement about ordinary cores.


## Evidence and scope

The [[research/models_computation/tao_power_rate/evidence/reached_energy/_index|evidence entry point]]
recomputes the finite observations and checks the exact sloping-exit,
core-one reentry, and accepted staircase witnesses. Full primitive
coverage in the energy census is 797,040 frequency/split instances.
The dyadic-line cross-check uses twists 0, 0.7, pi/2 and pi. It is
independent of any broader experimental grid and certifies no sampled
maximum over unsampled twists. The high-precision checks are not interval
enclosures. No scan is an asymptotic estimate.

Sign reversal conjugates the law and leaves the energy tests unchanged.
Filter dissipation also holds at base five, while L1167 excludes any
positive joint rate there. A proof of (O) must use the base-three
arithmetic and drift. These are residue-law statements; positive-integer
density enters only through the conditional theorem L1150. No single
integer orbit is controlled.

A next useful attack would derive a quantitative incompatibility between
the actual recurrence, subexponential terminal energy, and simultaneous
near-zero phases at heights 2j+o(n). Its first test is the early family of
L1169, which any conductor-dependent estimate must allow, and the late
dyadic samples above, which show why unconditional height weights are not
valid substitutes once the energy is small. The positive alternative is
still the actual growing-chain estimate; fixed-description counting and
pairwise logarithmic bounds do not supply it.
