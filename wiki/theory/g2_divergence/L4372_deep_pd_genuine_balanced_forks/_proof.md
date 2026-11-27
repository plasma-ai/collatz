---
name: theory/g2_divergence/L4372_deep_pd_genuine_balanced_forks/_proof
title: "Proof: Genuine balanced forks from deep pd descents"
desc: "Unbounded pd depths together with H2 force asymmetric raw forks with nonzero source and nonzero first failure; a positive source formula and fixed-exit invariance isolate the remaining height problem."
tags: []
sources: []
created: 2026-10-26T22:00:00Z
updated: 2026-10-26T22:00:00Z
---

# Proof: Genuine balanced forks from deep pd descents

***

Use the shortcut map T(x)=(3x+1)/2 for odd x and x/2 for even x,
on one positive integer seed. Put z_t=x_t+1, d_t=v_2(z_t), and
B_t=3d_t-2t. A time t is present-dominated (pd) when B_t>=B_u for all
u>=t. H2 means that for some fixed integer V there are cofinally many
pd times of depth at most V. These are original times and depths.


Write P_t=3^O(t), alpha_t=P_t/2^t and c_t=E_t/P_t,
so z_t=alpha_t(z_0+c_t). Each even-x step increases c_t
strictly, while each odd-x step leaves c_t fixed.

## Occurrence and exact image

The pd descent geometry supplies an occurrence theorem without finite total deposits.

Assume one divergent positive Collatz orbit has cofinal pd times of
depth at most V and unbounded pd depths. For every integer
d>=max(V,2), put D=d+2. There are cofinally many excursions reaching
pd depth at least D and subsequently a pd depth at most V. The
last-crossing argument of L4367 gives, in each such excursion,
three consecutive original pd cuts of exact depths d+2,d+1,d:
indeed floor((3D+1)/5)<=d. Choose two separated occurrences. From
the first take the triple a,a+1,a+2, and from the second take its
depth-d cut b. These lie in distinct odd runs.

All four cuts share the raw word 1^d. At its end write their values

    e_1=z_(a+d), e_2=z_(a+1+d)=(3/2)e_1,
    o_1=z_(a+2+d)=(9/4)e_1, o_2=z_(b+d).

Their depths are respectively 2,1,0,0. Put

    delta_E=e_1-e_2, delta_O=o_1-o_2,
    g=gcd(delta_E,delta_O)>0,
    gamma=(delta_O,-delta_O,-delta_E,delta_E)/g.      (BF)

The first two and the last two coefficients each have sum zero, and
gamma balances the current values. Distinct states on the divergent
integer orbit give delta_O!=0; delta_E!=0 follows already from its
depths. Hence every shifted raw sum through d is zero, and the first
failure at d+1 is exactly

    N_(d+1)=delta_E delta_O/g != 0,
    v_2(N_(d+1))=v_2(delta_O),                      (NV)

because v_2(delta_E)=1 and v_2(delta_O)>=1. The factor in the
first-failure formula is (3-1)/2=1. The coefficients are primitive.

**Genuineness is forced, rather than separately hoped for.** Let
alpha=3^O(a+d)/2^(a+d), beta=3^O(b+d)/2^(b+d), and let c_a,c_b
be the ordinary prefix deposits at the starts of the two odd runs.
They are constant through the respective common odd words. Since an
even step occurs between the runs and its deposit is positive,
c_b>c_a. The homogeneous source of the current balanced sum is

    S_current = alpha beta (c_b-c_a)/(2g) > 0.       (GS)

For a direct calculation, e_1=alpha(z_0+c_a) and
o_2=beta(z_0+c_b). The source is

    (delta_O/g)(1-3/2)alpha
      -(delta_E/g)(9/4)alpha+(delta_E/g)beta
      = (alpha o_2-beta e_1)/(2g),

which is (GS). The initial source is (2/3)^d S_current and is
nonzero. Its complete original-seed polynomial is consequently a
nonzero multiple of Z-z_0. This rules out the formal-zero dependence
for this asymmetric three-plus-one choice.

There is also a two-plus-two version: take depths d+1,d in the first
run and d+2,d in the second. Its current source is
3 alpha beta(c_a-c_b)/(4g), again nonzero. The three-plus-one version
is preferable for the present continuation because it includes the
finite ratio-improvement witness. Taking the SAME depth separation
in both runs instead would make the source zero, reproducing the
constant local-profile annihilator. The asymmetry is essential.

**Exact scope.** Original starts are globally pd; no shifted endpoint
is declared pd. Nonzero evaluation and precision refer to the same
first failure d+1. Ordinary-integer divergence supplies distinct
states, and the actual +1 branch supplies strict increase of the
prefix deposit between runs. A formal word or a density law supplies
neither complete prefix at the fixed seed. In the quinary control,
the multiplier ratios become 5/2 and 25/4 and the first failure gains
the factor (5-1)/2=2; the primitive-height issue remains. Signed
cycles do not have the assumed unbounded pd excursions or distinct
states. No control is excluded by the occurrence theorem alone.

## Fixed exits and the height gap

The theorem supplies cofinally many genuine non-scalar forks at
arbitrarily large common-word orders in the unbounded-depth case.
It supplies no estimate for their full primitive height. In
particular, increasing d while keeping the same two odd-run exit
times changes nothing: if the exits are u=a+d+2 and v=b+d, the
first-failure endpoints are

    (u-1,u,u+1,v+1),

independent of d. The current values, (BF), the complete first-failure
pair, and its primitive surplus are all unchanged. Long common-word
length is not an independent precision bonus on fixed exits.

What must now be controlled is the moving-exit family: the contact
v_2(o_1-o_2), the positive source in (GS), the other complete
coefficient, and their entire gcd on the SAME nonzero image (NV).
The positive finite ratio improvement shows that separate pair bounds
cannot replace this coupled image. The two-block occurrence proof
removes one obstruction to testing that selected-height estimate in
the unbounded-depth branch; it does not supply the estimate itself.
The bounded-depth branch remains outside this occurrence argument.
