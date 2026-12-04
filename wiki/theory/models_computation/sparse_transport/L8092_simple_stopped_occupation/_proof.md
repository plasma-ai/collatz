---
name: theory/models_computation/sparse_transport/L8092_simple_stopped_occupation/_proof
desc: "Complete author argument and exact limitations."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# theory/models_computation/sparse_transport/L8092_simple_stopped_occupation/_proof

***

Killing ends a stopped path; its stopped occupation has no terms after
that time. Equivalently, take tau_y no later than its killing time.

For a subset T of sources, simplicity of each stopped path gives

    ||U_N(T)||_infty <= sum_(y in T) a_y,
    ||U_N(T)||_1 <= N sum_(y in T) a_y,
    ||U_N(T)||_2 <= sqrt(N) sum_(y in T) a_y.               (1)

Different paths may merge; no cross-source disjointness is assumed.
If every positive-weight path stops, a finite set F of sources has a finite
total stopped occupation mass K_F. Triangle inequality and (1) imply

    ||U_N||_2/sqrt(N) <= K_F/sqrt(N)+sum_(y notin F) a_y.

Let N tend to infinity and then exhaust the summable source by finite F.
The result is o(sqrt(N)) in norm. Conversely, a positive atom a_y on an
infinite simple stopped path supplies N distinct occupied states, so
||U_N||_2^2>=a_y^2 N. Positivity prevents cancellation of this diagonal.

Define b=sum_(tau_y finite, exit not killed) a_y delta_(Q^tau_y y),
including untouched sources as tau_y=0. Exact time accounting gives

    w_N(a)=U_N+sum_(tau_y finite) a_y
                    w_((N-tau_y)_+)(delta_(Q^tau_y y)).

Each delayed exit occupation is bounded by its full N-horizon occupation,
so w_N(a)<=U_N+w_N(b) pointwise. Minkowski gives the stated implication.
This keeps all later exits, resets and unequal-time mergers inside w_N(b).
Raw exits alone do not suffice if an internal stopped path is infinite:
a no-exit simple ray has b=0 but positive linear internal energy.

## The first moment is unnecessary

Take disjoint chains of length 4^j with source atom 2^-j, j>=1. The
total source is summable, while total stopped occupation is in neither
ell1 nor ell2. For m=floor(log_4 N), direct summation gives

    ||U_N||_2^2=sum_(j>=1)4^-j min(N,4^j)
               =m+N/(3*4^m)=O(log N).

For comparison, a single atom a on a cycle of period p has energy
a^2((p-r)q^2+r(q+1)^2) when N=pq+r. The cycles of the 3x-1 and
5x+1 burst maps therefore retain quadratic energy; a simple ray retains
a^2 N. The theorem cannot eliminate either by ignoring an internal
survivor or an actual exit.
