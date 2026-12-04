---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/ancestry_amplification
desc: "Ancestry amplification retains two integer gaps; its critical martingale and completed forest do not provide a signed source-entry estimate."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/ancestry_amplification

***

The target remains all-start smaller-source JOIN, equivalent to the
Collatz conjecture. The argument below concerns no divergence only;
positive nontrivial cycles are a separate obligation. All derivations
are author-recorded. No weaker keystone or class-A countermodel is claimed.

## Summatory Green input

Use the actual positive-integer function G_s of
[[theory/models_computation/pair_trace/L6066_green_source_flux/_index|L6066's Green construction]],
with 1<s<2 and zero additional source exponent. If
sum_(x<=B)G_s(x)<=CB, its term from the original m at x_t gives

```text
A_t(m)^s<=G_s(x_t)<=C*x_t=C*L_t(m)*A_t(m),
A_t(m)<=(C*L_t(m))^(1/(s-1)).
```

Thus this assumption supplies a uniform excursion bound. Finite
completion and unbounded clock on a divergent three-map orbit
contradict it. No strict logical separation from no divergence has
been proved merely by observing this quantitative consequence.

The weaker summatory condition
sum_(x<=B,x nonperiodic)G_s(x)=o(B^s) also excludes divergence:
along a divergent m at B=x_t, its normalized contribution is
L_t(m)^(-s), with positive limit. Necessity of this summatory condition
is unknown here. The weaker pointwise condition G_s(x)=o(x^s) on
nonperiodic endpoints is already equivalent to no divergence in L6066.

A proposed converse by dominated convergence fails at its tail bound.
If all orbits are eventually periodic, each fixed source visits only
finitely many nonperiodic endpoints, but the available normalized tail
beyond m>M is only B*sum_(m>M)m^(-s), because each source can have up
to B nonperiodic visits below B. The factor B is unpaid. A quantitative
occupation bound could repair this step; qualitative eventual
periodicity does not supply that estimate here.

The exact signed word correction and the long-head remainder in
[green_boundary.md](green_boundary.md) remain open. L6068 refutes the
literal Haar constant, not every larger O(B) constant.

## Critical law and dependent branches

For p=3 or 5 group inverse steps into one odd step with h>=1 total
steps. Define

```text
P_p f(z)=sum_(h>=1,2^h*z=1 mod p) (p/2^h)*f((2^h*z-1)/p),
W_j=P_p^j 1.
```

With independent h_i satisfying Pr(h_i=h)=2^(-h), put
X_p=sum_(i>=1)p^(i-1)*2^(-h_1-...-h_i) in Z_p. Splitting the
series gives X_p=(1+pX_p')/2^h, hence
W_j(z)=p^j Pr(X_p=z mod p^j). Thus W_j is a mean-one martingale
for the residue filtration. Its conditional expectation uses linearity
in a shared next digit, not independence of inverse siblings. The
general grouped clock moment is p^(s-1)/(2^s-1), distinct from the
one-shortcut-step expression 2^(-s)(1+p^(s-1)).

At p=3, W_1=(0,1,2) on residues modulo 3. The first two enabled
children of a root in 2 mod 3 have labels y and 4y+1, so their next
masses have covariance -1/3, not zero. Exact summation gives

```text
W_2=(0,8,16,0,11,4,0,2,22)/7 on residues modulo 9,
integral W_2^2=15/7.
```

This is the Syracuse offset law, not a new independent branching
process. No outside smoothing theorem is imported as a premise about
one integer. The random-series identity above is derived directly.

## Bounded critical certificates and pointwise recovery

The no-L2 argument behind
[[theory/models_computation/tao_power_rate/L1159_stationary_collision_growth/_index|L1159's stationary collision obstruction]]
can be re-derived here. If a nonzero stationary probability density f
were in L2, write
g_h(x)=3*f((2^h*x-1)/3)*1_(2^h*x=1 mod 3). Each square norm is
3||f||_2^2. In f=sum_h 2^(-h)g_h the diagonal terms alone exhaust
||f||_2^2, since 3 sum_h 4^(-h)=1. Every off-diagonal product must
vanish. But infinitely many even-h images of {f>0} have the same
positive Haar measure and lie in one residue class. They cannot be
pairwise disjoint, a contradiction.

A bounded nonnegative critical subsolution P_3 f>=f with positive
Haar integral therefore fails: integration forces equality and gives
the forbidden L2 density after normalization. This includes nonzero
finite-state lower certificates. The positive-integral qualification
is essential. The Haar-null function 1_{-1} satisfies P_3 f>=f because
its h=1 contribution at -1 is 3/2. Point-supported certificates are
not excluded by the overlap argument.

Even very fast L1 convergence does not give an integer trace bound.
Fix an ordinary positive r and define, up to its immaterial value at r,

```text
f(z)=(3/4)*(3/2)^v_3(z-r),   f_j=E(f | residues modulo 3^j).
f_j(r)=(3/2)^j,
||f-f_j||_1=1/(3*2^j),
||f_n-f_m||_1<=1/(3*2^m) for n>=m.
```

Geometric summation normalizes f. On the ball at r the conditional
mean is (3/2)^j and outside it f_j=f. The negative deviation inside
that ball occurs on its valuation-j shell and has integral 1/(6*2^j);
the positive deviation has equal integral. Conditional Jensen gives
the last inequality. Thus even exponential L1 approximation allows
diverging values at the selected integer. This is a counterexample
to an averaged-to-pointwise inference, not to the specific Syracuse
recursion. That arithmetic is what a repair must use.

For p>=5 prime the formal offset law is singular by an entropy count.
Almost surely the partial sums of h_i are eventually <=(2+epsilon)j.
There are at most 2^((2+epsilon)j) such sequences, since each has
probability at least 2^(-(2+epsilon)j). Their residue balls modulo p^j
have total Haar measure at most (2^(2+epsilon)/p)^j. For small enough
epsilon these are summable. The eventual covers have a Haar-null
full-law support. This does not imply density zero of the ancestors
of every particular positive integer in the five-map.

## Hub reduction and its two gaps

Let anc(z) include z and every positive source whose forward orbit
visits z, and write d_ for lower natural density. Define
H_c={z:d_(anc(z))>=c}. Incomparable endpoints have disjoint ancestor
sets, so finite lower-density superadditivity bounds the width of H_c
by floor(1/c). At most floor(1/c) cycles meet H_c.

If H_c is infinite, remove its finitely many cycle vertices. Countable
finite-width Dilworth follows by compactness from the finite theorem
and gives an infinite chain. Either one member has infinitely many
forward successors in the chain, producing a divergent positive orbit,
or the chain has an infinite backward direction. Fill the intervening
steps: ancestor-set nesting keeps every intermediate point in H_c.
Both alternatives must remain. Decreasing density-one sets [j,infinity)
have empty intersection, so continuity of lower density cannot discard
the backward ray. This set example is not a BX countermodel.

Let P assert positive lower density of anc(z) for every z not divisible
by 3. Let HUB assert that no positive orbit has infinitely many distinct
points in any H_c. Under P a hypothetical divergent minimum-completion
representative has a first post-odd point in 2 mod 3 with some density
c>0; ancestor nesting puts every later point in H_c. Thus P and HUB
exclude divergence. Conversely no divergence implies HUB. Under P,
HUB is therefore no-divergence-equivalent; without P only the indicated
one-way implication has been proved here. No strict separation is claimed.

The positive-density assertion P and the fate of the small integer
whose ancestors are amplified are both open. A power-law ancestry
floor is not P. Nor does average descent decide that small integer's
fate after a positive-density set descends through it.

## Completed-forest test and next input

A constant-label all-odd ray at lambda=-1 cannot be backward-completed
with locally finite sizes and Ax2: its forced odd predecessors satisfy
s(Ox)<=(2/3)(s(x)+C1), and so either repeat, making a cycle, or give
infinitely many bounded-size vertices. Periodic symbols, however, do
not force periodic labels: lambda(g_t)=(3/2)^t-1 is an exact counterexample.

[[theory/models_computation/pair_trace/L6069_changing_label_forest/_index|L6069 constructs that changing-label repair and identifies its complete selector]].
It proves the algebraic BX laws and Ax2, together with a sublinear
fractional size count. Local finiteness is equivalent to finite selector
visitation by every actual divergent positive orbit. A positive-density
fixed basin still requires positive upper density of some actual
integer's ancestors. Ax1 and Ax3 are unpaid. This is neither an AMP-BX
countermodel nor an exclusion of all such models.

The next useful estimate must control visits or signed entry on the
same original positive integer, or construct an early changed head
with its complete ternary conductor and weighted improvement. A larger
selector census or free residue selection does not pay this input.
The full cone's image order, radius, margin, numerical content and extra
precision remain mandatory. The new finite evidence is run with
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6069_changing_label_forest/evidence/main.py`.

The 3x-1 cycle retains clock 9/8 and defeats a universal selector
payment; cycles remain outside the no-divergence reduction. The
five-map's singular formal law supplies no integer density verdict.
Original starts 27 and 31 and all incoming source guards remain fixed.
