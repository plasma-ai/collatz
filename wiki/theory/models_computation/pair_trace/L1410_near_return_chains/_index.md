---
name: theory/models_computation/pair_trace/L1410_near_return_chains
desc: "Near-return chains exclude locally controlled subcubic-log landing corrections even with arbitrary valuation and fixed-modulus dependence."
tags: []
sources: []
id: L1410
statement: |
  Let T be the shortcut 3x+1 map, A_t(x) the number of odd entries among
  x,T(x),...,T^(t-1)(x), c_t(x)=A_t(x)-t/2 and rho=log(2)/log(3). Let
  L>=8 and A be integers with 0<L*rho-A<1/L, and let K>k>=1 be integers
  with K>=2 and k<=L. There is a positive integer m with
  2^(KL)<=m<3*2^(KL) such that, writing y_i=T^(iL)(m): for each 0<=i<k
  the first descent min{t>=1:T^t(y_i)<y_i} equals L and
  c_L(y_i)=A-L/2>(rho-1/2)L-1; 3^(-k/L)m<y_k<m; v_2(m+1)=v_2(y_k+1)=2
  and v_3(m+1)=v_3(y_k+1)=0; and m is congruent to y_k modulo 2^((K-k)L).
  Consequently, if a real function f on the positive integers and a real C
  satisfy c_tau(x)<=f(x)-f(T^tau(x))+C at every x>=2 with finite first
  descent tau, then f(m)-f(y_k)>k((rho-1/2)L-1-C). More generally, for
  every fixed integer M>=1, every real p with 0<=p<2, and ell(x) equal to
  log(x) or log(x+1), no function
  f(x)=F(v_2(x+1),v_3(x+1),x mod M,ell(x))+Rem(x) satisfies that landing
  inequality for any C if Rem is uniformly bounded and there are finite
  D_0,D_1>=0 such that F(2,0,xi,s)-F(2,0,xi,s') is at most
  D_0+D_1*(1+s)^p*(s-s') for every residue xi and all s>=s'>=0 with
  s-s'<=1.
status: proved
tier: 0
depends_on: [L1409]
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T00:49:58Z
---

# theory/models_computation/pair_trace/L1410_near_return_chains

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L1410_near_return_chains/_proof|_proof]]: Concatenated near-return words give consecutive positive first descents with fixed valuations, nested low bits and small total drop.

[[theory/models_computation/pair_trace/L1410_near_return_chains/evidence/_index|evidence/]]: Exact certificates for stacked near-return first descents with fixed valuation pairs and nested low bits.

***

Here log is the natural logarithm. Integers L,A as in the statement exist
with L arbitrarily large, by
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof|L1409's
one-sided approximants]]; the first are L=8,65,485,24727.

The final sentence contains every quadratic polynomial in log x, log(x+1),
log u(x) or log R(x) whose coefficients depend arbitrarily on the two
valuations, where u(x)=(x+1)/(2^a 3^b) is the odd unit cofactor and
R(x)=3^a(x+1)/2^a the run-end value plus one (at a fixed valuation pair
these logarithms differ from log(x+1) by constants). It contains the cross
term q(a,b)log x, arbitrary finite-valued dependence on the valuations and
on x modulo any fixed positive integer, and powers of these logarithms
of degree less than three with the stated local modulus. The modulus is
an essential hypothesis: a growth bound alone does not control oscillation.
This strictly contains L1409's excluded class.

**Dependency roles.**
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_index|L1409
supplies the one-sided approximants and their expanding-prefix words]].

## Standing and significance

Author-recorded proof, tier 0; no independent verification is claimed.
The [proof](_proof.md) concatenates L1409's near-return word, so that k
consecutive first descents each pay centered count about (rho-1/2)L while
the total multiplicative drop stays below 3^(k/L).

With M(x)=sup_t c_t(x), a first-descent induction would pay the landing
term of M(m)=max(max_(j<L)c_j(m), c_L(m)+M(y)) by f(m)-f(y). Choosing
K=L and k=floor(eps*L), for fixed 0<eps<1, forces oscillation of order
log m between endpoints agreeing in a fraction tending to 1-eps of
their low bits. This is a necessary oscillation, not a theorem that every
possible representation must inspect a specified number of bits.

The theorem does not refute a logarithmic or polylogarithmic bound on M,
the Collatz conjecture, or every payment by a cubic or higher power of log x.
No uniform success of those powers is proved. The prefix bound in the same
induction and the distinction between landing and prefix payment are
explained in
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|the
full-unit and survivor-payment analysis]].

## Controls and integrality

Every witness is one positive integer whose first KL parity bits are
prescribed by an exact residue, with a mod-3 choice fixing its valuation
pair. The positive affine intercept gives both the expanding proper
prefixes and the lower bound on each landing. Different witnesses refute a
uniform supplier statement only; none is a divergent orbit. The argument is
an obstruction and transfers no convergence statement to the 3x-1 or 5x+1
maps.

## How to verify

Read the proof. From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1410_near_return_chains/evidence/main.py`.
The exact finite evidence checks chains at L=8,65,485,24727 and endpoint
agreement for moduli with binary, ternary and coprime factors. It does not
replace the infinite argument.

## Roadmap

The stated obstruction is proved at author standing. Explicit full-unit
corrections that also control prefixes and cumulative signed payments
remain open on the linked research page.
