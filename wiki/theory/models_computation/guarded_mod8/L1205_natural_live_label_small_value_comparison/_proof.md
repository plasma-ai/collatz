---
name: theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof
desc: "Nonnegative detour coefficients, conditional marker tails and a minimum-configuration comparison."
tags: []
sources: []
created: 2026-10-24T15:00:00Z
updated: 2026-10-24T20:00:10Z
---

# theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_proof

## 1. Premises, conventions and proof structure

Write T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. A guarded
step has source n not congruent to 7 modulo 8. For a binary word w
below the leading 1, the natural value is u^T N_w c, using ordinary
sum-product over nonnegative integers. A component means a strongly
connected component of the union of the two matrices' support graphs.

The following precise premises are consumed:

- [[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_index|L1202]]
  gives 0/1 products inside each trimmed component under exactly the
  weak-step and mod-3 hypotheses of L1205.
- Sections B, D and F of
  [[theory/models_computation/guarded_mod8/L1201_sparse_arctic_rule_removal_obstruction/_proof|the L1201 proof]]
  supply finite positive Terras segments, linear rule-use counts,
  uniform short-window smoothing conditional on an arbitrary fixed
  prefix, and the endpoint digit-counting bound. Only these arithmetic
  inputs are used; no arctic value comparison is applied to natural values.
- [[theory/models_computation/guarded_mod8/L1204_live_label_mask_and_block_pairs/_index|L1204]]
  supplies the 50 target-specific expanding pairs, their nonzero swap
  constants, and the outside-E4 invariant. Here
  E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}.

These premises have author-recorded proofs. The argument below has the
same standing. The finite path decomposition follows the mechanism of
Section 12 of
[[../library/nashida_2026_arctic_interpretation_barriers/_index|Nashida r5]],
with its arithmetic transfer to the stated guarded families supplied
explicitly. The source is an unrefereed lead; its theorem claims and
reported formal checks are not premises.

The argument first partitions weighted paths into marker-containing
sojourns and intervening detours. Their stationary means give finite,
nonnegative coefficient tensors indexed by reachable configurations.
Zero coefficients eliminate their terms exactly, including on exceptional
words. Repeated conditionally fresh packets control long detours in the
finite Terras numerals. Minimizing degree and then coefficient forces a
configuration with no positive-degree terms. On arbitrarily long members
of every required family the starting value is therefore a fixed constant.
This is stronger than the small-value inequality needed in L1205.

In the construction, X,Y denote a fixed pair, with independent block
probabilities 3/10 and 7/10. For a B target they are U,W. Constants may
depend on the automaton and the chosen pair; no effective bound or
uniform bound across all automata is claimed.

## 2. A marker and a finite monoid

Assume L1205's hypotheses. L1202 gives internal 0/1 products after trimming
irrelevant indices. Write q for the number of remaining indices. If q=0
the conclusion is immediate.

Call a cyclic component survivable if no word kills its internal matrix.
For every other cyclic component select a killing word. Concatenate them;
append a digit to kill acyclic singleton components as well. A word that
contains this concatenation kills every nonsurvivable internal product.

On the union Qs of survivable components, let mu(w) be the block diagonal
matrix of internal products, with all inter-component entries deleted.
The matrices have entries 0 or 1, and multiplication agrees with Boolean
multiplication. They form a finite monoid M. Choose an element of its
minimal nonempty two-sided ideal K, and a word representing it. Append
this word to the killing word and take a positive idempotent power. We
obtain a nonempty marker a such that

    mu(a)=e, e^2=e, e in K,
    a kills every nonsurvivable internal component.

Finite monoid powers have an idempotent positive power because their
eventually periodic powers have an exponent divisible by the period.
Containing a puts a word's mu-image in K.

Here are the finite algebra facts needed later, with proofs.

1. eMe is a group. If h is in eMe, minimality gives e=xhy. Multiplying
   by e on both sides gives e=(exe)h(eye) in the finite monoid eMe.
   In a finite monoid a one-sided inverse is a two-sided inverse (the
   corresponding multiplication map is a bijection). First (exe)h,
   then h, is therefore invertible.
2. If s in K and se=s, left multiplication by s is injective on matrices
   y satisfying ey=y. Indeed choose e=asb in M. The elements eas and
   ebe of eMe multiply to e, so (ebe)(eas)=e too. Applying this left
   inverse to sy=sy' recovers y=y'. This argument applies to arbitrary
   Boolean matrices y, not just elements of M.
3. A state s in K is recurrent under right multiplication by letters.
   For m in M, minimality gives s=a s m b. Put h=mb and choose n with
   h^n idempotent. Iteration gives s=a^n s h^n, hence s h^n=s. Thus
   multiplying sm by b h^(n-1) returns to s.

Define a finite interval-recovery function Theta(s,A,t) as follows. If
there is y with ey=y and sAy=t, return Ay; otherwise return the zero
Boolean matrix. When A in M and Ae=A, sA belongs to K and
(sA)e=sA, so item 2 makes the possible y unique. Consequently, if an
interval begins at i, contains a marker ending at r, and ends at j, then

    mu(w[i,j)) = Theta(mu(w[0,i)), mu(w[i,r)), mu(w[0,j))).

The actual y=e mu(w[r,j)) witnesses this equality. We will only evaluate
Theta on actual interval data when claiming it describes a path.

If Qs is empty, q consecutive copies of a kill every contributing path:
a path has at most q-1 component changes, so some copy is read entirely
inside a killed component. V is then zero on the chosen top window and
the theorem follows directly. Henceforth Qs is nonempty.

## 3. Exact nonnegative path decomposition, including killed paths

Choose R=q+1 and P=a^R. Consider words below the leading 1 of the form

    w = P h y P z,                 theta = |w|-|z|,

where y,z are fixed and h is arbitrary. Later yPz is the common low
suffix of the two integers. Define s_p=mu(w[0,p)). After the first a,
every s_p lies in the recurrent right class B=eM. At theta, s_theta e=s_theta.

Expand every matrix into its internal-component and crossing parts. A
path has at most q-1 crossings. In the top P choose its first copy of a
with no crossing; in the low P choose its last such copy. These exist
by pigeonhole. Every contributing path stays in a survivable component
on those two unbroken copies.

Call a sojourn long if its digit interval contains a, and short otherwise.
Between the selected top and low copies, list the long sojourns. Every
transition between consecutive long sojourns is a detour: its first edge
crosses a component, all intermediate sojourns are short, and its last
edge enters the next long sojourn. The case of no detour is allowed.
The number d of detours is at most q-1. This decomposition is unique
for a path; killed components occur among its short sojourns.

For precision, let D(w) count paths consisting of a crossing edge
followed by zero or more short sojourns each ending in a crossing. It is
computed recursively by

    Pre(empty)=I,
    Pre(v)=sum_{j<|v|} Sh(v[0,j)) N_out(v[j]) Pre(v[j+1,|v|)),
    D(bv)=N_out(b) Pre(v),

where Sh(v) is the block-diagonal internal matrix on v if v avoids a,
and is the zero matrix otherwise. Thus Pre counts exactly the specified
short-sojourn paths, including paths through nonsurvivable components.

A detour beginning at p and ending at p+b is extended to the end p+r
of the first full occurrence of a starting at or after p+b. Its label
records five finite data:

    lambda=(s_p, mu(w[p,p+b)), mu(w[p+b,p+r)), i, i'),

where i,i' are its starting and ending indices. The range r can be
unbounded, but the label set is finite. For a possible label with first
entry s define

    xi_lambda(r,p) = [s_p=s] g_lambda(r,w[p,p+r)),

where g sums D(v[0,b))_{i,i'} over 1<=b<r with the recorded mu-images,
v[b,r) containing a, and v[b,r-1) not containing a. It is zero unless
|v|=r. It is a nonnegative integer.

Fix a skeleton gamma: the selected top/low copies, their indices j0,j1,
and the detour count d. Initial and final pieces have fixed bounded
length, so their total weights In_gamma(j0), Out_gamma(j1) are constants.
They count paths breaking every earlier top copy, respectively every
later low copy. Each intervening long sojourn is recovered by Theta:
use the top copy for the first one, each recorded first marker for the
next one, and s_theta for the last endpoint. The last chosen low-copy
endpoint has state s_theta, since the rest up to theta is a power of e.

Multiplying these 0/1 recovered entries with In and Out defines a
nonnegative integer chi_gamma(s_theta,lambda_1,...,lambda_d). In detail,
if lambda_k=(s_k,beta_k,A_k,i_k,i'_k), its long-sojourn factors are

    Theta(s_before_top,e,s_1)[j0,i_1],
    Theta(s_k beta_k,A_k,s_(k+1))[i'_k,i_(k+1)]  (k<d),
    Theta(s_d beta_d,A_d,s_theta)[i'_d,j1].

Here s_before_top=e except for the first top copy, where it is I.
The initial and final constants can be written explicitly. Set
G=N_a-mu_full(a), where mu_full retains all internal components,
including the killed ones. If the selected top and low copies have
indices i,j in {0,...,R-1}, then In is u^T G^i at the beginning of
the top copy, and Out is G^(R-1-j) N_z c at the end of the low copy.
G counts paths with at least one crossing during that marker copy.
An entry is declared zero unless both indices are in the same
survivable component. For d=0 the sole factor is
Theta(s_before_top,e,s_theta)[j0,j1].

Let t0 be the end of the selected top copy and t1 the end of the selected
low copy. The exact identity is

    V(w) = sum_gamma sum_(lambda_1,...,lambda_d) chi_gamma(s_theta,lambda)
             sum_{t0<=p1, p_k+r_k<=p_(k+1), p_d+r_d<=t1}
                   product_k xi_(lambda_k)(r_k,p_k).                 (D)

All ranges are positive. Empty products contribute the degree-zero terms.
This follows by the unique path partition just described; conversely an
admissible tuple specifies detours with enough room for their recorded
markers and hence the recovered long sojourns. It counts each path once. At the last sojourn the constraint
p_d+r_d<=t1 implies its entry is at or before t1-|a|, so the selected
low marker copy is indeed unbroken. This boundary condition is not
an extra assumption hidden in the partition.

There are constants C,d0,c0, depending only on the automaton, with

    g_lambda(r,v) <= C(r+1)^d0;
    g_lambda(r,v)>0 implies v has an a-free factor of length >= r/c0-1.

For the first bound, expand at the at most q-1 crossing positions: there
are polynomially many choices, internal weights are at most one, and
crossing weights have a fixed bound. Summing over b adds a factor r.
For the second, a detour has at most q short sojourns and q crossing
digits; the wait from its end until its first full marker has an a-free
prefix of length r-b-1. If every such a-free part had length at most L,
then r <= (q+2)(L+1). This includes transient and killed contributions.

## 4. Coefficients and exact disappearance of zero-mean terms

Let the finite automaton on B=eM read fair independent digits. It is
irreducible, possibly periodic. For any bounded function phi(s,v) of its
state and the next J digits, let Q(phi) be its stationary mean.

The facts needed here are elementary finite-chain facts. Its stationary
distribution is positive on every state. Time averages converge in mean
square, uniformly over starting states. One proof augments the state by
the next J digits, solves the finite Poisson equation for the centered
observable, and writes its sum as a bounded boundary difference plus a
martingale whose variance is O(L). Periodicity does not obstruct the
equation on the mean-zero subspace. Equivalently, take a positive power
on each cyclic class and use its strictly positive transition bound.

Put

    phi_(lambda,J)(s,v)=[s=first(lambda)] sum_{1<=r<=J} g_lambda(r,v[0,r)),
    Q_(lambda,J)=Q(phi_(lambda,J)),
    Q_lambda=lim_J Q_(lambda,J).

The limit is finite. Uniform digits lack a on a length-L interval with
probability at most (1-2^(-|a|))^floor(L/|a|), by disjoint |a|-blocks.
The preceding polynomial bound and a union over at most r+1 possible
locations give a summable polynomial-times-exponential bound for the
mean contribution of range r. All the finitely many labels are covered.

More importantly, if Q_lambda=0, then

    g_lambda(r,v)=0 for every r,v whenever first(lambda) lies in B.   (Z)

Indeed every truncated mean is zero, every state has positive stationary
mass, and every finite future word has positive probability. A sum of
nonnegative terms can vanish only if every one does. A label outside B
has xi=0 at every admissible position in (D).

Define, for any possible final state s,

    C_d(s)=(1/d!) sum_{deg gamma=d} sum_lambda
                     chi_gamma(s,lambda) product_k Q_(lambda_k).

For d=0 this is V0(s), the sum of the degree-zero constants. If C_d(s)=0,
every term of degree d in (D) is EXACTLY zero on every word of that
configuration: either chi=0 or some Q_lambda=0, to which (Z) applies.
Nonnegativity is essential here. Rare excursions
with positive weight have positive detour mean; they are not zero-mean
terms that can reappear on exceptional words.

If all positive-degree C_d(s) vanish, V(w)=V0(s) exactly, with no
randomness assumption on h. Otherwise let d(s) be the largest degree
with C_d(s)>0, and C(s)=C_(d(s))(s).

## 5. From short windows to detour averages

A useful deterministic consequence of the finite-chain mean-square law
is the following. Fix phi and epsilon. Choose a large fixed block length
B. For a word v of length B+J let

    E(v)=sum_{s in B} |sum_{p<B} phi(s after v[0,p),v[p,p+J)) - Q(phi) B|.

Its uniform average is o(B), by the finite-chain law, and its maximum is
O(B). A long digit string whose (B+J)-windows have empirical distribution
close to uniform therefore has small total E over its windows. Divide a
prefix of the string into B-blocks in each of the B possible offsets.
Each actual block error is bounded by E for its window, whatever the
entering state. Average over offsets and bound the two unfinished ends.
This gives, simultaneously for every prefix length n<=L and every initial
state in B,

    |sum_{p<n} phi(s_p,w[p,p+J)) - Q(phi)n| <= epsilon L + O(B+J).     (L)

The sum of E over a subinterval is at most its sum over the full interval;
this is why the same bound controls all prefixes. This proof requires
only fixed-word frequencies, not an independence assertion about the
actual entering states.

Apply (L) to all finitely many truncated detour functions. L1201 Section D
gives the required word frequencies for the Terras part, and the uniform
free bits give them with arbitrarily small exceptional probability.
Section 6 handles the tails omitted by the truncation.

Finally, suppose nonnegative sequences Xi_1,...,Xi_d have bounded total
mass O(L) and their partial sums differ from Q_j n by at most eta L for
every n<=L. Repeated summation by parts gives

    sum_{p1<...<pd<L} product Xi_j(p_j)
       = (product Q_j) L^d/d! + O(eta L^d + L^(d-1)).                (I)

To see this, induct on d, write the d-th sum as
sum_p Xi_d(p) I_(d-1)(p), and integrate the polynomial main term against
the partial sums of Xi_d. Nonnegativity bounds the accumulated induction
error by the total mass. Constants depend only on d and the mass bound.
For bounded truncations, imposing gaps at least J removes only O_J(L^(d-1))
tuples. Thus (D), (L), and (I) give both upper bounds using full detour
sums and lower bounds using truncated, separated detours.

## 6. Conditional packets prove the required long-tail estimate

The required tail estimate applies to U/W and
to EVERY X/Y pair of L1204. Write bmax for the maximum block length.

The form of L1201 Section D that is needed is:

    For each fixed number n2 of terminal blocks and each delta>0,
    there is n0 such that n1>=n0 fresh independent blocks before
    those terminal blocks make their newly added Terras digits
    delta-close to uniform, conditional on ANY earlier block prefix
    and on ANY fixed terminal block word of n2 blocks.               (M)

The quantifier over the earlier prefix is essential. Here is why the
inherited calculation has it. For each pair, exchanging XY and YX gives

    r_(phi XY chi)-r_(phi YX chi)
       = -2^(m_phi+nu) c 3^(-a_phi-a_X-a_Y) mod 2^m,

with c odd and nonzero. Distinct late pairs give distinct valuations.
The early fresh Y-count contributes 9^(-Y_early), since a_Y-a_X=2.
Its distribution modulo the finite order of 9 becomes arbitrarily close
to uniform after finitely many fresh trials. The fixed old prefix only
adds an odd multiplier and an arbitrary translation. Averaging the
interval-square discrepancy over an odd coset removes the translation;
the first differing swap coin fixes the valuation of a difference, so
averaging its odd multiplier is exact. Increasing finitely many late
pairs makes the identical-coin exception arbitrarily small. All these
choices are for fixed window length, before the total k grows.

For U/W, nu=9. For all live-copy X/Y pairs, nu=8 and c may differ; odd c
just changes the coset. Blocks have odd-count difference 2 and length
difference 3 in every case. The cut length is bounded by n2*bmax; taking
the maximum of finitely many constants handles every fixed terminal
word. This proves the uniform-prefix transfer used in (M).

Choose n2 so that each cut has at least |a| digits. Under uniform digits
the chance that its first |a| digits equal a is 2^(-|a|). Choose the
error in (M) below half this probability. Divide the random blocks into
packets of n1+n2 blocks, each with its last n2 blocks as the cut. A hit
means the cut contains a. Conditional on the ENTIRE earlier block word,

    P(packet is a miss | earlier blocks) <= rho < 1.

Consequently any specified consecutive run of h packet misses has
probability at most rho^h, by conditional expectation, with no independence
of the hits assumed. A packet has at most B=bmax(n1+n2) digits. An a-free
interval of length L covers at least floor(L/B)-2 complete packets, so
the number of possible beginnings of long a-free intervals is bounded
by a constant times the count of the corresponding runs of misses.
The incomplete end packet costs only a fixed extra factor or a union
over O(L/B) possible run starts. Hence its expected count is at most

    C(k+1)(L+1) rho^(max(0,floor(L/B)-3)).                            (T)

This is exponential in the physical digit length L. It does not require
mixing a growing window in a single packet.

The starting numeral consists of uniform free bits, a Terras interval,
and three fixed-length zones (top, rho, common low suffix). Their total
length C0 is fixed. If a nonzero detour has range r, its a-free subinterval
of length at least r/c0-1 has, for large r, a subinterval of length
L_r >= r/(3c0)-O(C0) entirely inside the free or Terras part. Charge it
to the beginning of that subinterval. At most r+1 detour beginnings
can be charged to one such position. The weight per detour is polynomial
in r. Uniform free bits have the usual exponential avoidance bound;
(T) gives the Terras bound. Therefore, for every tail cutoff J, with Xi truncated at the numeral boundary,

    E sum_p sum_{r>J} xi_lambda(r,p) <= (F+k+1) t(J),
    t(J) -> 0,                                                     (Tail)

uniformly in k, in the contents of the fixed-length rho zone, and in
the permitted free length F. The constants may depend on the fixed
initial prefix and the total length C0 of the bounded zones. No tail
bound uniform over unbounded initial-prefix lengths is asserted. A union over the finitely many labels and
Markov's inequality give any desired small exceptional probability and
any desired coefficient epsilon in front of F+k+1, by choosing J first.
Boundary-spanning detours were included in the charging argument.

If F is selected after the parity-block word, use the two charged
parts separately. The free-digit bound holds for each fixed block word
and its selected F; the Terras charge does not depend on F. For the
endpoint families below, a deterministic envelope F<=Ck+C' holds,
including the bounded phase correction. Apply that envelope before
taking expectations over block words. Thus the Markov steps do not
condition the tail estimate on the configuration event being sought.

Only the tail after a fixed cutoff becomes small. The total contribution
of all marker-free excursions need not be sublinear; short excursions
are counted in the positive detour means.

## 7. Realizable configurations with a common top and bottom

Use (M), or the fixed-window consequence in L1201 D, to choose a fixed
parity-block prefix beta0 whose zero-padded Terras residue of length s
contains P. Write those s low digits as yPz. Require s>=7.

Set the fixed top digits below the leading 1 to P followed by eight zeros.
Thus K=|P|+9 and tau=val(1 P 0^8). The starting point has the form

    x0=r+2^m t,   x1=c+3^a_count t,
    t=tau*2^(n'-K)+2^s v+rho0,
    rho0=(r_beta0-c) 3^(-a_count) mod 2^s,
    n'=2m+s+Delta+j,  F=n'-K-s,  0<=v<2^F.

The symbol a_count denotes the parity word's odd count, not the marker a.
The formula matches both endpoints modulo 2^s.

Augment the monoid state by the running numeral residue modulo 3, starting
at (I,1) and reading digits below the leading 1. The transition is

    (s,r) -> (s mu(b), 2r+b mod 3).

Every state with monoid coordinate in K is recurrent in this augmented
automaton. A returning word for the monoid coordinate exists by Section 2;
the residue action of any word is a permutation of order dividing 6,
so repeating the return word six times returns both coordinates.

Let c_top be the state after P, and c_free the state after P0^8. They
belong to the same recurrent class. Let Cfg be the finite set of states
(s,r) reachable from c_top with se=s and with

    end(s,r)=2^|z| r + val(z) != 0 mod 3.

It is nonempty: middle words 0 and 1 give numerals differing by
2^(|yPz|), so at least one is prime to 3. The actual configuration is
read at theta, immediately before z. A word P h yPz is prime to 3 exactly
when its configuration belongs to Cfg.

For any c=(s,r) in Cfg and any intervening word h, the word hP acts on
s by right multiplication by e mu(h)e, a group element of eMe. Some
power returns s; multiplying the exponent by 6 returns the residue too.
Thus a state d in the same recurrent class satisfies d*(hP)=c.

In a finite irreducible digit automaton, every compatible target is reached
by a uniformly positive fraction of words of every sufficiently large
compatible length. Take a power of the transition matrix that is strictly
positive on each cyclic class and its minimum entry; later powers retain
that lower bound. Let p be the period, and c_conf>0 a common bound.
Choose j in {0,...,p-1} so that F has the required phase. This makes

    P_v(config(x0)=c) >= c_conf                                    (C)

for every fixed parity-block word, uniformly in k. Here h is rho0 followed
by the nonfixed Terras digits and y. It is independent of F and j, so
there is no circular phase choice. End configurations are minimized only
over Cfg, not over independently chosen and possibly unreachable data.

## 8. Endpoints begin with the same P on a fixed positive event

Choose epsilon_top>0 so small that, whenever

    1 <= 3^a_count / 2^e0 <= 1+epsilon_top,

multiplication of any t with top window 1 P 0^8, followed by the addition
0<=c<3^a_count, leaves the top window 1P unchanged. For example
epsilon_top=2^(-|P|-2) works. Writing tau0=val(1P), the sufficient bound is

    (1+epsilon_top)(2^8 tau0+1) < 2^8(tau0+1).

The mantissa event has probability bounded below by a positive constant
c_top_event independent of k. Fix a finite number B0 of final random
blocks. Their odd counts include a fixed value minus 2j, 0<=j<B0.
Because 2 log_2 3 is irrational, choose B0 so that these rotations meet
the required small arc from every starting phase. One suitable block
pattern has probability at least min(p_X,p_Y)^B0. This works for U/W
and every X/Y pair and is uniform in the earlier prefix.

On this event x0 and x1 both have the exact decomposition shape P h yPz.
Their mod-3 units agree in admissibility, since T preserves primality to 3.
Both configurations lie in Cfg. We need no unproved matching of their
global group coordinates.

## 9. Uniform estimates and the minimal-degree comparison

For x0, combine Sections 5–6. Given eta>0 and a desired exceptional
probability, first choose the truncation J so that the detour tails and
Q_lambda-Q_(lambda,J) are small. Then choose a fixed short-window length
for the finitely many truncated functions, and finally take k large.
The free and Terras intervals occupy all but O(1) digits. For every label,

    |sum_{p<n} Xi_lambda(p) - Q_lambda n| <= eta ell0   (n<=ell0),
    sum_p Xi_lambda(p) <= C ell0,

outside the chosen small exceptional sets. Initial positions before the
first a may be set to zero: they are never admissible in (D).

For x1 no long-tail upper bound is needed. Write x1=h1*2^n'+varpi and
choose b=floor(log_2 3^a_count)-K-Delta. Its middle F bits are exactly
uniform as v varies, because multiplication by the odd number 3^a_count
is bijective modulo 2^F. The low b bits of h1 differ from uniform in
total variation by at most (7/2)2^(-Delta), as counted in L1201 F.
All other digits occupy O(1) positions. The same finite-state averages
therefore hold for truncated detours on those two long intervals, for
every entering state in B. Dropping all other nonnegative detours gives
the lower estimate. Gaps of size J cost O_J(ell1^(d-1)).

The polynomial bounds are consequently, for each fixed configuration c
of positive degree d(c), and any epsilon>0,

    V(x0) <= (C(c)+epsilon) ell0^d(c)       if config(x0)=c,
    V(x1) >= (C(c')-epsilon) ell1^d(c')     if config(x1)=c'.         (E)

For the upper bound, degrees greater than d(c) vanish EXACTLY by (Z);
lower degrees are absorbed as k grows. For the lower bound retain just
degree d(c'), with finite truncation large enough to approximate C(c').
All constants and exceptional probabilities can be chosen for the finite
configuration set simultaneously.

The intersections are legitimate. Fix P, beta0, Cfg, c_conf, and
c_top_event first. Choose sigma-bad probabilities below c_top_event/4
and v-bad fractions below c_conf/4, including the free-bit tail bound.
If (Tail) is used as a joint bound rather than split into its two charged
parts, first make its joint failure probability smaller than
c_top_event*c_conf/16. A second application of Markov to the conditional
bad-v fraction then gives exactly such a sigma-bad set. The v expectation
is uniform for each fixed sigma and its chosen F, so no conditioning on
the sought configuration is made during the tail estimate.
Choose Delta so its total-variation error meets that requirement. Then
choose k large. The top-mantissa event intersects the good sigma events;
for such a sigma, the configuration event (C) intersects the good v events.
The choice of j changes lengths by at most p-1 and preserves every bound.
Neither independent chunks nor independent endpoint values are asserted.

The family arithmetic supplies, simultaneously, constants delta,A,c_use>0
such that

    ell1-ell0 >= delta k,    ell0,ell1 <= A k+O(1),
    target uses >= c_use k.                                        (U)

For U/W these are high-probability block events from L1201 B. For X/Y
both blocks expand, every block contains its targeted dynamic window,
and the same all-Y-run rotation argument counts each B rule. The fixed
prefix does not affect the positive linear asymptotics.

Suppose every configuration in Cfg has positive degree. Choose c0 of
least degree d>=1 and, among those, least leading coefficient C>0.
Steer x0 to c0 by (C). If x1's configuration has larger degree, its lower
bound eventually exceeds the upper bound at x0. If it has degree d,
its coefficient is at least C, and ell1/ell0 >= 1+delta/(2A) for large k.
Choose epsilon so

    (C-epsilon)(1+delta/(2A))^d > C+epsilon.

Again (E) gives V(x1)>V(x0). Both cases contradict weak descent along the
actual finite segment, after taking all its points above the cutoff H.

Therefore some c0 in Cfg has all positive-degree coefficients zero.
For EVERY starting word of that configuration,

    V(x0)=V0(s(c0))=:B_V,

an exact constant. Choose arbitrarily large k, a sigma with the rule-use
events, and v in the configuration event. Then B_V<c_use k. This proves
L1205 for the chosen pair. The argument applies separately to the base
pair and each of the 50 pairs; constants may depend on the target pair.

## 10. Finite positive witnesses and scope

Every witness is x0=r+2^m t with ordinary integers r,t and t>=2^m.
For a prefix of i steps the current value is at least 2^(m-i)t.
Thus all intermediate integers exceed any chosen cutoff as k grows.
Choosing a unit configuration makes the start prime to 3; every subsequent
value remains prime to 3. This is where the zero-on-multiples mask agrees
with the original value when the lemma is applied to an interpretation.

The shared s>=7 low bits give x1 the initial seven parities of beta0.
Every parity window meeting the last endpoint consequently extends in a
concatenation of the chosen no-111 blocks. Every point including x1 lies
outside E4. These are actual finite positive canonical derivations with
a left marker. No left-infinite numeral or 2-adic realization replaces
the integer witnesses.

The conclusion is an obstruction to a specified scalar natural-value
argument. It supplies neither termination nor a nonconvergent integer
trajectory. The cycles of the 3x-1 and 5x+1 controls remain present.
The arithmetic premises above use the particular +1 map and its block
families. Calibration systems lack the required families through all
retained target rules and are not excluded by this argument.

Finite diagnostic examples and exact path-partition tests are described in
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/diagnostics|the diagnostic note]].
They test individual formulas and failure modes, not the quantified proof.
