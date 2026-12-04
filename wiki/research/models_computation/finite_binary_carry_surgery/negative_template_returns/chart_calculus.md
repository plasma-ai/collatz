---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus
desc: "Exact affine negative-template charts, cyclic type conservation, finite-catalogue limits, and original-source resonance guards."
created: 2026-10-27T21:34:28Z
updated: 2026-10-28T10:35:19Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus

The target is exclusion of nonterminal positive integer cycles of
T(x)=x/2 on even integers and (3x+1)/2 on odd integers. The claims below
are author-derived, without independent verification. No universal
splice supplier is established.

## Affine charts and physical guards

The literal local test starts with these ordinary source and output rows:

    source: 4079,6119,9179,13769,20654,10327,15491,23237,
            34856,17428,8714,4357;
    output: 2031,3047,4571,6857,10286,5143,7715,11573,
            17360,8680,4340,2170.

At every row, 2y=x+v, where v follows the negative unit cycle from -17.
The final residual is 2170-2031=139. An eleven-step changed-word splice
continues from (x,y,v)=(4357,2170,-17) to (173,86,-1), with four odd
steps on each side and an exact class identity. This is an extension
of the open path, not closure: neither source 4079 nor its output is
periodic. The local evidence checks every row, the residual and the
continuation's slope and constant identity.

For an integer reference v and positive rational slope rho, write

    F(v,rho)(x) = v + rho*(x-v).

Use rho=3^r/2^h, initially r>=0 and h>=1. A chart is integral exactly
when 2^h divides x-v. Its source and output are actual ordinary integers;
their parities are read separately. Reference v need not be a fixed point
or a cycle phase for the algebra. The original negative unit phases are

    -1;
    -5,-7,-10;
    -17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34.

For signed r,h, reduce rho=a/b with positive coprime a,b. The exact
ordinary integrality guard is b dividing a*x+(b-a)*v. A denominator in
this chart is paid at the same original source; no independent residue
choice and no rescaling of the map is permitted.

Let a source word w of length alpha have k odd letters and affine map
(3^k*x+c_w)/2^alpha. Let the output word u have length beta, k' odd
letters, and carry c_u. An edge between charts (v,r,h) and (v',r',h')
is an identity on a nonempty parity class precisely when its slopes
and constants agree. The slope conditions are

    r' = r+k'-k,          h' = h+beta-alpha.

The constant condition is obtained by substituting the two affine word
maps in T_u F(v,rho) = F(v',rho') T_w. It is an ordinary rational
equality, not a congruence in place of equality. All input and output
parities remain separate guards. For r=0 at both endpoints, this reduces
to k'=k and beta-alpha=h'-h, with

```text
2^h*c_u = c_w + (2^h'-1)*2^alpha*v' - 3^k*(2^h-1)*v.
```

The residue class of x modulo 2^(alpha+h') fixes both complete words
when r,r'>=0 and h,h'>=1: alpha+h'=beta+h. A finite residue check
therefore checks a whole class. Checking one value alone without the
slope conditions would not do so.

## Full cyclic boundary

Retain source phase a modulo its primitive period p in each chart state.
An identity-only closed chain that advances the source by Np returns to the exact same
chart applied to the exact same original x_a. It closes the output
label, with no residual left unpaid. Summing the two slope equations gives

    total output length = Np,
    total output odd count = Nk.

Every nonempty chain has positive length on both sides: otherwise the
nonnegative edge lengths and their equal totals would force every edge
to be empty. Thus unequal local clocks and unequal local odd counts do
not change the type ratio of a closed identity chain.

An actual-point chart coincidence is a different kind of edge and may
change the total type. The
[[theory/models_computation/L8437_guarded_coincidence_clock_balance/_index|switch clock balance law]]
gives the corresponding correction and an explicit complete offset-five
witness. Its source-conditioned unit attachment remains open; type
conservation here applies only to the identity edges just specified.

If the source is a positive cycle, its homogeneous period multiplier
is A=3^k/2^p<1. A closed output word of the same total type has positive
carry B and fixed point B/(1-A^N)>0. Hence positivity is automatic for
a successfully closed physical-word chain; positivity of arbitrary open
chart paths is a separate condition. This removes the need to assume a
large external verified range merely to establish positivity of a closed
negative-template assembly.

For an ordinary nonterminal positive source,

    2^p = product over odd x of (3+1/x) < 4^k,

so E=2k-p>0. A closed identity output has E_out=N*E>0 and cannot be a
repeat of {1,2}. The output may nevertheless have a larger maximum.
If a certified output row is smaller than the source minimum, its cycle
has a smaller minimum. Choosing a nonterminal integer cycle of least
minimum then gives a valid contradiction. It is enough to certify such
an output row anywhere; a chart at the source minimum is only one
sufficient device and can miss valid descents.

For positive rational controls in lowest terms with denominator q
coprime to six, a dyadic chart whose numerator guard is paid preserves q
exactly. The guard prevents an additional denominator power of two;
adding an integer and dividing by a power of two cannot cancel a prime
factor of q. A control with q>1 is not an ordinary unit integer source.
Native offset-q cycles retain offset q if their numerators are used as
integers.

## A finite catalogue cannot obtain large source-specific resonances

For the original r=0 charts, allow endpoint matches without demanding
equal slopes. Put Q=max(beta+h,alpha+h') and

```text
A = 3^k' * 2^(Q-beta-h) - 3^k * 2^(Q-alpha-h'),
B = 2^(Q-alpha-h') * [c_w + 2^alpha*(2^h'-1)*v']
      - 2^(Q-beta-h) * [3^k'*(2^h-1)*v + 2^h*c_u].
```

The exact guard is A*x=B, together with both physical words, all
ordinary divisibilities, positivity, and whichever height or minimum
inequality is being consumed. For A=0, a match requires B=0 and gives
the class identities above. For A!=0 it singles out one source value;
it does not create a freely chosen residue lift.

If alpha,beta<=L, 1<=h,h'<=H and |v|,|v'|<=K, then every A!=0 match obeys

    |x| <= 2^(H+1)*(K+1)*3^L.

Proof: A is a nonzero integer. For a word of length t,
0<=c_w<=3^t-2^t. The four absolute contributions to B are at most

    2^(Q-1)*((3/2)^L-1),   K*2^Q,
    K*2^Q*(3/2)^L,         2^Q*((3/2)^L-1).

Their sum is less than 2^Q*(2K+2)*(3/2)^L, and Q<=L+H. Thus
|x|=|B/A|<=|B| has the claimed bound. This is a restriction on fixed
K,L,H, not a prohibition of source-dependent long edges or larger
references. A type-changing repair above that bound has to grow one
of those parameters or change its chart class.

Dropping slope equality also introduces zero-output loops: advancing a
whole source period with beta=0 returns a chart without constructing
any output cycle. A strongly connected component certifies an output
only if it contains a positive-output edge on a closed walk. Even a
genuine output may have nonpositive excess, so terminal exclusion must
then be proved separately. Type conservation cannot be reused after
its premise has been removed.

## Bounded zero-run obstruction

For r=0 identities with nonzero integer references V, let
R=max(v2(|v|):v in V), and let alpha,beta<=L with L>=2. A closed chain
cannot read a source zero run of length greater than 2L+R-3.

Indeed, after the preceding odd letter, its first chart in a long zero
run lies at source position a<=L-1. If more than R source zeros remain,
write t=v2(|v|)<=R. The chart guard forces h<=t and its output has
v2(y)=t-h. Until a source odd letter is consumed, all edge output odd
counts vanish. If the source advances d through these zero-only edges,
the output advances d+h_new-h, and therefore

    d <= (t-h)+h-1 = t-1 <= R-1.

The final edge that consumes the next source odd letter can start at
most L-1 source zeros before it. Thus the run length is at most
(L-1)+(R-1)+(L-1). For runs violating this bound the condition that
more than R zeros remain at the first chart is automatic.

Including v=0 permits indefinite tracking of even source tails, but
then y=x/2^h=T^h(x) at that chart. Any closed output containing it is
the original source cycle, so this does not repair a strict-minimum
descent. Arbitrarily deep negative preimages escape the fixed-R bound;
their size and positivity costs still need to be paid.

The conjectured universal supplier remains open: the complete ordinary
unit source must force a closed chain with an actual minimum decrease.
These local identities, resonance guards and bounded obstructions do not
force it. Explicit valid block families are in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions|block substitutions]].

The local finite checks and their limits are described in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|the evidence page]].
